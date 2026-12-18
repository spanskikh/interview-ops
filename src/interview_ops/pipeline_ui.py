"""Zero-CDN Starlette UI for the 6-state vacancy pipeline (FEAT-036)."""

from __future__ import annotations

import html
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import HTMLResponse, JSONResponse, Response
from starlette.routing import Route

from interview_ops.pipeline_workflow import (
    CvPolishDraft,
    VacancyRecord,
    VacancyWorkflowSpec,
    build_cv_polish_draft,
    build_default_vacancy_spec,
    compile_vacancy_mermaid,
    verify_cv_polish_draft_z3,
    verify_vacancy_workflow_z3,
)
from interview_ops.reporting import (
    compute_vacancy_metrics,
    export_interview_report,
)

_INLINE_CSS = (
    "body{font-family:system-ui,sans-serif;margin:1.5rem;color:#111;}"
    "table{border-collapse:collapse;width:100%;margin-top:1rem;}"
    "th,td{border:1px solid #ccc;padding:0.4rem 0.6rem;text-align:left;}"
    "th{background:#f3f4f6;}pre{background:#f8fafc;padding:0.75rem;}"
)


@dataclass
class _PipelineRuntime:
    """In-memory runtime state scoped to one Starlette app instance."""

    spec: VacancyWorkflowSpec
    report_db_path: Path | None
    current_state: str
    vacancies: dict[str, VacancyRecord]
    history: list[dict[str, Any]] = field(default_factory=list)
    idempotency: dict[str, tuple[str, dict[str, Any]]] = field(
        default_factory=dict
    )


def _render_html_page(title: str, body_html: str) -> HTMLResponse:
    """Render a zero-CDN self-contained HTML5 page with inline CSS."""
    safe_title = html.escape(title)
    doc = (
        "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'>"
        f"<title>{safe_title}</title><style>{_INLINE_CSS}</style>"
        f"</head><body><h1>{safe_title}</h1>{body_html}</body></html>"
    )
    return HTMLResponse(doc)


def _parse_bool_param(raw: str | None) -> bool:
    """Parse common truthy query string flags."""
    if raw is None:
        return False
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def _request_fingerprint(payload: dict[str, Any]) -> str:
    """Return canonical JSON fingerprint for idempotency conflict checks."""
    canonical = {
        "role": payload.get("role"),
        "transition_id": payload.get("transition_id"),
        "vacancy_id": payload.get("vacancy_id"),
        "urgent_flag": payload.get("urgent_flag"),
        "claimed_skills": payload.get("claimed_skills"),
    }
    return json.dumps(canonical, sort_keys=True, separators=(",", ":"))


def create_vacancy_app(
    spec: VacancyWorkflowSpec | None = None,
    report_db_path: Path | str | None = None,
) -> Starlette:
    """Create the zero-CDN Starlette ASGI app for the vacancy pipeline."""
    active_spec = spec if spec is not None else build_default_vacancy_spec()
    db_path = Path(report_db_path) if report_db_path is not None else None
    runtime = _PipelineRuntime(
        spec=active_spec,
        report_db_path=db_path,
        current_state=active_spec.initial_state,
        vacancies={v.vacancy_id: v for v in active_spec.vacancies},
    )
    role_ids = {r.id for r in active_spec.roles}
    trans_map = {t.id: t for t in active_spec.transitions}
    terminal_set = set(active_spec.terminal_states) | {
        s.id for s in active_spec.states if s.is_terminal
    }

    async def health(_request: Request) -> Response:
        return JSONResponse(
            {
                "status": "ok",
                "workflow_id": runtime.spec.workflow_id,
                "current_state": runtime.current_state,
                "state_count": len(runtime.spec.states),
                "history_count": len(runtime.history),
            }
        )

    async def actions(request: Request) -> Response:
        role = request.query_params.get("role", "").strip()
        if not role:
            return JSONResponse(
                {
                    "error": "MISSING_ROLE",
                    "detail": "Query parameter 'role' is required.",
                },
                status_code=400,
            )
        if role not in role_ids:
            return JSONResponse(
                {
                    "error": "UNKNOWN_ROLE",
                    "detail": f"Unknown role: {role}",
                },
                status_code=400,
            )
        allowed: list[dict[str, Any]] = []
        if runtime.current_state not in terminal_set:
            for trans in runtime.spec.transitions:
                if (
                    trans.source == runtime.current_state
                    and role in trans.allowed_roles
                ):
                    allowed.append(
                        {
                            "transition_id": trans.id,
                            "action": trans.action,
                            "source": trans.source,
                            "target": trans.target,
                            "requires_cv_polish": trans.requires_cv_polish,
                        }
                    )
        return JSONResponse(
            {
                "role": role,
                "current_state": runtime.current_state,
                "allowed_actions": allowed,
            }
        )

    async def transition(request: Request) -> Response:
        try:
            raw_body = await request.json()
        except Exception:
            return JSONResponse(
                {"error": "INVALID_JSON", "detail": "Malformed JSON body."},
                status_code=400,
            )
        if not isinstance(raw_body, dict):
            return JSONResponse(
                {"error": "INVALID_BODY", "detail": "JSON object required."},
                status_code=400,
            )

        idem_key = raw_body.get("idempotency_key")
        fingerprint = _request_fingerprint(raw_body)
        if isinstance(idem_key, str) and idem_key:
            cached = runtime.idempotency.get(idem_key)
            if cached is not None:
                prev_fp, prev_resp = cached
                if prev_fp == fingerprint:
                    replay_body = dict(prev_resp)
                    replay_body["idempotent_replay"] = True
                    return JSONResponse(replay_body, status_code=200)
                return JSONResponse(
                    {
                        "error": "IDEMPOTENCY_CONFLICT",
                        "idempotency_key": idem_key,
                        "detail": "Key reused with different payload.",
                    },
                    status_code=409,
                )

        role = raw_body.get("role")
        transition_id = raw_body.get("transition_id")
        if not isinstance(role, str) or not isinstance(transition_id, str):
            return JSONResponse(
                {
                    "error": "MISSING_FIELDS",
                    "detail": "Fields 'role' and 'transition_id' required.",
                },
                status_code=400,
            )

        rbac_res = verify_vacancy_workflow_z3(
            runtime.spec,
            role=role,
            transition_id=transition_id,
        )
        if not rbac_res.sat:
            return JSONResponse(
                {
                    "error": "FORBIDDEN",
                    "role": role,
                    "transition_id": transition_id,
                    "unsat_cores": rbac_res.unsat_cores,
                    "violations": rbac_res.violations,
                },
                status_code=403,
            )

        trans = trans_map[transition_id]
        if (
            runtime.current_state in terminal_set
            or trans.source != runtime.current_state
        ):
            return JSONResponse(
                {
                    "error": "INVALID_STATE_TRANSITION",
                    "current_state": runtime.current_state,
                    "expected_source": trans.source,
                },
                status_code=409,
            )

        vacancy_id = raw_body.get("vacancy_id")
        if isinstance(vacancy_id, str) and vacancy_id:
            vacancy = runtime.vacancies.get(vacancy_id)
            if vacancy is None:
                return JSONResponse(
                    {
                        "error": "VACANCY_NOT_FOUND",
                        "vacancy_id": vacancy_id,
                    },
                    status_code=404,
                )
        else:
            vacancy = next(iter(runtime.vacancies.values()))

        draft: CvPolishDraft | None = None
        if trans.requires_cv_polish:
            base_draft = build_cv_polish_draft(
                vacancy, runtime.spec.umbrella_cv
            )
            raw_claimed = raw_body.get("claimed_skills")
            if raw_claimed is not None:
                if not isinstance(raw_claimed, list):
                    return JSONResponse(
                        {
                            "error": "INVALID_CLAIMED_SKILLS",
                            "detail": "'claimed_skills' must be a list.",
                        },
                        status_code=400,
                    )
                draft = CvPolishDraft(
                    vacancy_id=base_draft.vacancy_id,
                    claimed_skills=[str(s) for s in raw_claimed],
                    matched_skills=list(base_draft.matched_skills),
                    missing_skills=list(base_draft.missing_skills),
                    summary_bullets=list(base_draft.summary_bullets),
                )
            else:
                draft = base_draft

            polish_res = verify_cv_polish_draft_z3(
                draft, vacancy, runtime.spec.umbrella_cv
            )
            if not polish_res.sat:
                return JSONResponse(
                    {
                        "error": "CV_POLISH_UNGROUNDED",
                        "vacancy_id": vacancy.vacancy_id,
                        "unverified_claims": polish_res.unverified_claims,
                        "undisclosed_gaps": polish_res.undisclosed_gaps,
                        "unsat_cores": polish_res.unsat_cores,
                        "violations": polish_res.violations,
                    },
                    status_code=422,
                )

        prev_state = runtime.current_state
        runtime.current_state = trans.target

        updates: dict[str, Any] = {"status": runtime.current_state}
        if "urgent_flag" in raw_body and isinstance(
            raw_body["urgent_flag"], bool
        ):
            updates["urgent_flag"] = raw_body["urgent_flag"]
        updated_vacancy = vacancy.model_copy(update=updates)
        runtime.vacancies[vacancy.vacancy_id] = updated_vacancy

        event = {
            "previous_state": prev_state,
            "current_state": runtime.current_state,
            "transition_id": trans.id,
            "action": trans.action,
            "role": role,
            "vacancy_id": vacancy.vacancy_id,
        }
        runtime.history.append(event)

        resp_body: dict[str, Any] = {
            "previous_state": prev_state,
            "current_state": runtime.current_state,
            "transition_id": trans.id,
            "action": trans.action,
            "role": role,
            "vacancy_id": vacancy.vacancy_id,
            "history_count": len(runtime.history),
            "idempotent_replay": False,
            "cv_polish_draft": (
                draft.model_dump(mode="json") if draft is not None else None
            ),
        }
        if isinstance(idem_key, str) and idem_key:
            runtime.idempotency[idem_key] = (fingerprint, dict(resp_body))
        return JSONResponse(resp_body, status_code=200)

    async def rbac_matrix(request: Request) -> Response:
        matrix_rows: list[dict[str, Any]] = [
            {
                "transition_id": t.id,
                "source": t.source,
                "target": t.target,
                "action": t.action,
                "allowed_roles": list(t.allowed_roles),
                "requires_cv_polish": t.requires_cv_polish,
            }
            for t in runtime.spec.transitions
        ]
        mermaid = compile_vacancy_mermaid(runtime.spec)
        if request.query_params.get("format") == "html":
            rows_html = "".join(
                "<tr>"
                f"<td>{html.escape(t.id)}</td>"
                f"<td>{html.escape(t.source)}</td>"
                f"<td>{html.escape(t.target)}</td>"
                f"<td>{html.escape(t.action)}</td>"
                f"<td>{html.escape(', '.join(t.allowed_roles))}</td>"
                f"<td>{html.escape(str(t.requires_cv_polish))}</td>"
                "</tr>"
                for t in runtime.spec.transitions
            )
            body = (
                "<table><thead><tr><th>Transition</th><th>Source</th>"
                "<th>Target</th><th>Action</th><th>Roles</th>"
                "<th>CV Guard</th></tr></thead>"
                f"<tbody>{rows_html}</tbody></table>"
                f"<h2>Workflow Mermaid</h2><pre>{html.escape(mermaid)}</pre>"
            )
            return _render_html_page("Vacancy Pipeline RBAC Matrix", body)
        return JSONResponse(
            {
                "workflow_id": runtime.spec.workflow_id,
                "roles": [r.model_dump(mode="json") for r in runtime.spec.roles],
                "states": [
                    s.model_dump(mode="json") for s in runtime.spec.states
                ],
                "matrix": matrix_rows,
                "mermaid": mermaid,
            }
        )

    async def master_data(request: Request) -> Response:
        urgent_only = _parse_bool_param(
            request.query_params.get("urgent_only")
        )
        skill_filter = request.query_params.get("skill", "").strip()
        min_fit_raw = request.query_params.get("min_fit_score")
        min_fit: float | None = None
        if min_fit_raw is not None and min_fit_raw.strip():
            try:
                min_fit = float(min_fit_raw)
            except ValueError:
                return JSONResponse(
                    {
                        "error": "INVALID_MIN_FIT_SCORE",
                        "detail": "'min_fit_score' must be numeric.",
                    },
                    status_code=400,
                )

        filtered: list[VacancyRecord] = []
        for vac in runtime.vacancies.values():
            if urgent_only and not vac.urgent_flag:
                continue
            if skill_filter and not any(
                s.lower() == skill_filter.lower() for s in vac.required_skills
            ):
                continue
            if min_fit is not None and vac.fit_score < min_fit:
                continue
            filtered.append(vac)

        vac_dicts = [v.model_dump(mode="json") for v in filtered]
        filter_dicts = [
            f.model_dump(mode="json") for f in runtime.spec.search_filters
        ]
        md_dicts = [
            m.model_dump(mode="json") for m in runtime.spec.master_data
        ]

        if request.query_params.get("format") == "html":
            rows_html = "".join(
                "<tr>"
                f"<td>{html.escape(v.vacancy_id)}</td>"
                f"<td>{html.escape(v.title)}</td>"
                f"<td>{html.escape(v.company)}</td>"
                f"<td>{html.escape(v.status)}</td>"
                f"<td>{v.fit_score:.2f}</td>"
                f"<td>{html.escape(', '.join(v.required_skills))}</td>"
                "</tr>"
                for v in filtered
            )
            body = (
                "<p>Read-only master data catalog.</p>"
                "<table><thead><tr><th>ID</th><th>Title</th>"
                "<th>Company</th><th>Status</th><th>Fit</th>"
                "<th>Skills</th></tr></thead>"
                f"<tbody>{rows_html}</tbody></table>"
            )
            return _render_html_page("Vacancy Pipeline Master Data", body)

        return JSONResponse(
            {
                "read_only": True,
                "filters_applied": {
                    "urgent_only": urgent_only,
                    "skill": skill_filter or None,
                    "min_fit_score": min_fit,
                },
                "vacancies": vac_dicts,
                "search_filters": filter_dicts,
                "master_data": md_dicts,
            }
        )

    async def vacancy_reports(request: Request) -> Response:
        skills = runtime.spec.umbrella_cv.verified_skills
        if runtime.report_db_path is not None:
            report = export_interview_report(
                runtime.report_db_path, umbrella_skills=skills
            )
        else:
            mem_rows = [
                {
                    "vacancy_id": v.vacancy_id,
                    "title": v.title,
                    "company": v.company,
                    "status": v.status,
                    "priority": v.priority,
                    "fit_score": v.fit_score,
                    "urgent_flag": v.urgent_flag,
                    "required_skills": list(v.required_skills),
                    "cv_grounded": True,
                }
                for v in runtime.vacancies.values()
            ]
            metrics = compute_vacancy_metrics(
                mem_rows, umbrella_skills=skills
            )
            report = export_interview_report(vacancy_snapshot=metrics)

        payload: dict[str, Any] = {
            "read_only_db": True,
            "schema_version": report.schema_version,
            "repo": report.repo,
            "domain": report.domain,
            "generated_at_utc": report.generated_at_utc,
            "status": report.status,
            "alerts": list(report.alerts),
            **report.metrics,
        }

        if request.query_params.get("format") == "html":
            rows_html = "".join(
                "<tr>"
                f"<td>{html.escape(str(k))}</td>"
                f"<td>{html.escape(str(v))}</td>"
                "</tr>"
                for k, v in report.metrics.items()
            )
            body = (
                f"<p>Status: {html.escape(report.status)}</p>"
                "<table><thead><tr><th>Metric</th><th>Value</th></tr></thead>"
                f"<tbody>{rows_html}</tbody></table>"
            )
            return _render_html_page("Vacancy Pipeline Report", body)

        return JSONResponse(payload)

    routes = [
        Route("/health", health, methods=["GET"]),
        Route("/actions", actions, methods=["GET"]),
        Route("/transition", transition, methods=["POST"]),
        Route("/rbac-matrix", rbac_matrix, methods=["GET"]),
        Route("/master-data", master_data, methods=["GET"]),
        Route("/reports/vacancies", vacancy_reports, methods=["GET"]),
    ]
    return Starlette(routes=routes)
