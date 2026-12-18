"""Read-only vacancy pipeline reporting and skill-gap analytics (FEAT-036)."""

from __future__ import annotations

from collections import Counter
from collections.abc import Mapping, Sequence
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

REPORT_REPO = "interview-ops"
REPORT_DOMAIN = "interview_vacancy_pipeline"
DEFAULT_UMBRELLA_SKILLS: tuple[str, ...] = (
    "Python",
    "Z3",
    "PyTest",
    "Docker",
    "DuckDB",
)

ReportStatus = Literal["OK", "WARN", "ERROR"]


class ClusterDomainReport(BaseModel):
    """Frozen v1.0.0 executive rollup contract for interview-ops."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    schema_version: Literal["1.0.0"] = "1.0.0"
    repo: str = Field(min_length=1, max_length=64)
    domain: str = Field(min_length=1, max_length=64)
    generated_at_utc: str = Field(min_length=1, max_length=64)
    status: ReportStatus
    metrics: dict[str, Any] = Field(default_factory=dict)
    alerts: list[str] = Field(default_factory=list)


def _utc_now_iso() -> str:
    """Return current UTC timestamp in ISO-8601 Z format."""
    return datetime.now(tz=UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _parse_skills(raw: str | Sequence[str] | None) -> list[str]:
    """Parse comma-separated or sequence skill lists into clean tokens."""
    if raw is None:
        return []
    if isinstance(raw, str):
        return [tok.strip() for tok in raw.split(",") if tok.strip()]
    return [str(tok).strip() for tok in raw if str(tok).strip()]


def _empty_metrics() -> dict[str, Any]:
    """Return zeroed baseline metrics for missing or empty sources."""
    return {
        "total_vacancies": 0,
        "proposed_pool_count": 0,
        "by_status": {},
        "urgent_high_fit_count": 0,
        "required_skill_frequency": {},
        "missing_skill_frequency": {},
        "umbrella_cv_coverage_pct": 0.0,
        "umbrella_cv_recommendations": [],
        "ungrounded_cv_count": 0,
    }


def _evaluate_alerts_and_status(
    metrics: Mapping[str, Any],
) -> tuple[ReportStatus, list[str]]:
    """Derive report status and structured alerts from vacancy metrics."""
    total = int(metrics.get("total_vacancies", 0))
    if total == 0:
        return "WARN", ["EMPTY_POOL: 0 vacancies available for analytics."]

    alerts: list[str] = []
    status: ReportStatus = "OK"

    ungrounded = int(metrics.get("ungrounded_cv_count", 0))
    if ungrounded > 0:
        status = "ERROR"
        alerts.append(
            f"UNGROUNDED_CV: {ungrounded} vacancy draft(s) failed grounding."
        )

    missing_freq_raw = metrics.get("missing_skill_frequency", {})
    missing_freq = (
        dict(missing_freq_raw) if isinstance(missing_freq_raw, Mapping) else {}
    )
    coverage_pct = float(metrics.get("umbrella_cv_coverage_pct", 100.0))

    if missing_freq or coverage_pct < 70.0:
        if status == "OK":
            status = "WARN"
        top_missing = sorted(
            missing_freq.items(), key=lambda kv: (-int(kv[1]), str(kv[0]))
        )[:5]
        gap_summary = ", ".join(f"{k}({v})" for k, v in top_missing) or "low"
        alerts.append(
            f"SKILL_GAP: umbrella coverage {coverage_pct:.1f}%; "
            f"missing {gap_summary}."
        )

    return status, alerts


def compute_vacancy_metrics(
    rows: Sequence[Mapping[str, Any]],
    *,
    umbrella_skills: Sequence[str] | None = None,
) -> dict[str, Any]:
    """Compute vacancy counts and proposed-pool skill-gap analytics."""
    if not rows:
        return _empty_metrics()

    verified = {
        s.strip()
        for s in (
            umbrella_skills
            if umbrella_skills is not None
            else DEFAULT_UMBRELLA_SKILLS
        )
        if s.strip()
    }
    verified_lower = {s.lower() for s in verified}

    by_status: Counter[str] = Counter()
    urgent_high_fit = 0
    ungrounded_count = 0
    proposed_rows: list[Mapping[str, Any]] = []

    for row in rows:
        st = str(row.get("status", "screened"))
        by_status[st] += 1
        if st == "proposed":
            proposed_rows.append(row)
        is_urgent = bool(row.get("urgent_flag", False))
        priority = str(row.get("priority", ""))
        if is_urgent or priority == "urgent":
            urgent_high_fit += 1
        if not bool(row.get("cv_grounded", True)):
            ungrounded_count += 1

    req_counter: Counter[str] = Counter()
    miss_counter: Counter[str] = Counter()
    total_occ = 0
    covered_occ = 0

    for row in proposed_rows:
        skills = _parse_skills(row.get("required_skills"))
        for skill in skills:
            req_counter[skill] += 1
            total_occ += 1
            if skill.lower() in verified_lower:
                covered_occ += 1
            else:
                miss_counter[skill] += 1

    if total_occ == 0:
        coverage_pct = 100.0
    else:
        coverage_pct = round(100.0 * covered_occ / total_occ, 2)

    sorted_missing = sorted(
        miss_counter.items(), key=lambda kv: (-kv[1], kv[0])
    )
    recommendations = [
        f"Add verified evidence for {skill} (needed in {count} proposed)."
        for skill, count in sorted_missing
    ]

    return {
        "total_vacancies": len(rows),
        "proposed_pool_count": len(proposed_rows),
        "by_status": dict(sorted(by_status.items())),
        "urgent_high_fit_count": urgent_high_fit,
        "required_skill_frequency": dict(
            sorted(req_counter.items(), key=lambda kv: (-kv[1], kv[0]))
        ),
        "missing_skill_frequency": dict(sorted_missing),
        "umbrella_cv_coverage_pct": coverage_pct,
        "umbrella_cv_recommendations": recommendations,
        "ungrounded_cv_count": ungrounded_count,
    }


def _read_duckdb_rows_readonly(db_path: Path) -> list[dict[str, Any]]:
    """Read vacancy_pipeline_ledger rows using read_only=True DuckDB mode."""
    import duckdb

    con = duckdb.connect(str(db_path), read_only=True)
    try:
        tables = {
            row[0]
            for row in con.execute(
                "SELECT table_name FROM information_schema.tables"
            ).fetchall()
        }
        if "vacancy_pipeline_ledger" not in tables:
            return []
        cursor = con.execute(
            "SELECT vacancy_id, title, company, status, priority, "
            "fit_score, urgent_flag, required_skills, cv_grounded "
            "FROM vacancy_pipeline_ledger"
        )
        cols = [
            "vacancy_id",
            "title",
            "company",
            "status",
            "priority",
            "fit_score",
            "urgent_flag",
            "required_skills",
            "cv_grounded",
        ]
        return [dict(zip(cols, rec, strict=True)) for rec in cursor.fetchall()]
    finally:
        con.close()


def export_interview_report(
    db_path: Path | str | None = None,
    *,
    umbrella_skills: Sequence[str] | None = None,
    vacancy_snapshot: Mapping[str, Any] | None = None,
) -> ClusterDomainReport:
    """Export a ClusterDomainReport v1.0.0 from DuckDB or snapshot data."""
    now = _utc_now_iso()

    if vacancy_snapshot is not None:
        metrics = dict(_empty_metrics())
        metrics.update(dict(vacancy_snapshot))
        status, alerts = _evaluate_alerts_and_status(metrics)
        return ClusterDomainReport(
            repo=REPORT_REPO,
            domain=REPORT_DOMAIN,
            generated_at_utc=now,
            status=status,
            metrics=metrics,
            alerts=alerts,
        )

    if db_path is None:
        return ClusterDomainReport(
            repo=REPORT_REPO,
            domain=REPORT_DOMAIN,
            generated_at_utc=now,
            status="WARN",
            metrics=_empty_metrics(),
            alerts=["NO_SOURCE: neither db_path nor snapshot provided."],
        )

    resolved = Path(db_path)
    if not resolved.is_file():
        return ClusterDomainReport(
            repo=REPORT_REPO,
            domain=REPORT_DOMAIN,
            generated_at_utc=now,
            status="WARN",
            metrics=_empty_metrics(),
            alerts=[f"MISSING_DB: database not found ({resolved.name})."],
        )

    rows = _read_duckdb_rows_readonly(resolved)
    if not rows:
        return ClusterDomainReport(
            repo=REPORT_REPO,
            domain=REPORT_DOMAIN,
            generated_at_utc=now,
            status="WARN",
            metrics=_empty_metrics(),
            alerts=["EMPTY_DB: vacancy_pipeline_ledger contains 0 rows."],
        )

    metrics = compute_vacancy_metrics(rows, umbrella_skills=umbrella_skills)
    status, alerts = _evaluate_alerts_and_status(metrics)
    return ClusterDomainReport(
        repo=REPORT_REPO,
        domain=REPORT_DOMAIN,
        generated_at_utc=now,
        status=status,
        metrics=metrics,
        alerts=alerts,
    )
