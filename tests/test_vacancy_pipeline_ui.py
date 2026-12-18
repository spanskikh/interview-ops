"""Red-phase tests for FEAT-036 Vacancy Pipeline & UI (CR-053 / AC-05)."""

from __future__ import annotations

import ast
import hashlib
import inspect
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

import duckdb
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from pydantic import ValidationError
from starlette.testclient import TestClient

from interview_ops import pipeline_ui, pipeline_workflow, server
from interview_ops.pipeline_ui import create_vacancy_app
from interview_ops.pipeline_workflow import (
    VACANCY_PRIORITIES,
    VACANCY_ROLES,
    VACANCY_STATES,
    CvPolishDraft,
    PipelineVerificationResult,
    SkillGapPolishResult,
    UmbrellaCvProfile,
    VacancyRecord,
    VacancyWorkflowSpec,
    build_cv_polish_draft,
    build_default_vacancy_spec,
    compile_vacancy_mermaid,
    verify_cv_polish_draft_z3,
    verify_vacancy_workflow_z3,
)

_EXTERNAL_CDN_RE = re.compile(r"(?:https?://|//cdn\.)", re.IGNORECASE)
_SHA256_HEADER_RE = re.compile(r"^%%\s+sha256:\s+[0-9a-f]{64}$")
_EXPECTED_MCP_TOOLS: frozenset[str] = frozenset(
    {
        "audit_cv_proposal",
        "generate_verified_cv_claims",
        "hybrid_search_ssot",
    }
)


def _sha256_file(path: Path) -> str:
    """Return hex SHA-256 digest of a file for read-only invariance checks.

    Args:
        path: Path to the file to hash.

    Returns:
        Lowercase 64-character SHA-256 hex digest.
    """
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _seed_vacancy_duckdb(db_path: Path) -> None:
    """Create a minimal vacancy DuckDB fixture for read-only report tests.

    Args:
        db_path: Destination path for the temporary DuckDB database.
    """
    con = duckdb.connect(str(db_path))
    try:
        con.execute(
            "CREATE TABLE vacancy_pipeline_ledger ("
            "vacancy_id VARCHAR, title VARCHAR, company VARCHAR, "
            "status VARCHAR, priority VARCHAR, fit_score DOUBLE, "
            "urgent_flag BOOLEAN, required_skills VARCHAR, "
            "cv_grounded BOOLEAN)"
        )
        con.executemany(
            "INSERT INTO vacancy_pipeline_ledger VALUES "
            "(?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                (
                    "VAC-1001",
                    "Staff QA Automation Architect",
                    "Nordic Systems",
                    "proposed",
                    "urgent",
                    0.94,
                    True,
                    "Python,Z3,PyTest,Kubernetes",
                    True,
                ),
                (
                    "VAC-1002",
                    "Lead Verification Engineer",
                    "Alpine Labs",
                    "proposed",
                    "high_fit",
                    0.88,
                    False,
                    "Python,Docker,Kubernetes,Rust",
                    True,
                ),
                (
                    "VAC-1003",
                    "Principal Reliability Engineer",
                    "Baltic Cloud",
                    "applied",
                    "standard",
                    0.81,
                    False,
                    "Python,DuckDB",
                    True,
                ),
            ],
        )
    finally:
        con.close()


@pytest.mark.ac("AC-05")
def test_default_vacancy_spec_6_states_roles_and_mermaid() -> None:
    """Verify 6-state vacancy pipeline, roles, priorities, and Mermaid."""
    expected_states = (
        "screened",
        "proposed",
        "applied",
        "answered",
        "interview_scheduled",
        "interviewed",
    )
    assert len(VACANCY_STATES) == 6
    assert tuple(VACANCY_STATES) == expected_states
    assert set(VACANCY_ROLES) == {
        "candidate",
        "career_coach",
        "pipeline_admin",
    }
    assert set(VACANCY_PRIORITIES) == {"standard", "high_fit", "urgent"}

    spec = build_default_vacancy_spec()
    assert isinstance(spec, VacancyWorkflowSpec)
    assert spec.initial_state == "screened"
    assert spec.terminal_states == ["interviewed"]
    assert {s.id for s in spec.states} == set(expected_states)
    assert {r.id for r in spec.roles} == set(VACANCY_ROLES)
    assert len(spec.vacancies) >= 2
    assert len(spec.search_filters) >= 1
    assert len(spec.umbrella_cv.verified_skills) >= 2
    assert len(spec.master_data) >= 1

    mmd_first = compile_vacancy_mermaid(spec)
    mmd_second = compile_vacancy_mermaid(spec)
    assert mmd_first == mmd_second
    lines = mmd_first.splitlines()
    assert _SHA256_HEADER_RE.match(lines[0]) is not None
    assert "stateDiagram-v2" in lines
    for state_id in expected_states:
        assert state_id in mmd_first
    assert all(len(line) <= 85 for line in lines)


@pytest.mark.ac("AC-05")
def test_vacancy_spec_strict_validation_and_unique_ids() -> None:
    """Verify Pydantic extra=forbid, unique vacancy IDs, and score bounds."""
    spec = build_default_vacancy_spec()
    raw = spec.model_dump(mode="python")

    # INVARIANT: extra fields must be rejected by Pydantic extra="forbid".
    bad_extra = dict(raw)
    bad_extra["unexpected_field"] = True
    with pytest.raises(ValidationError):
        VacancyWorkflowSpec.model_validate(bad_extra)

    # INVARIANT: duplicate vacancy IDs must fail spec validation.
    bad_dup = spec.model_dump(mode="python")
    bad_dup["vacancies"].append(dict(bad_dup["vacancies"][0]))
    with pytest.raises(ValidationError):
        VacancyWorkflowSpec.model_validate(bad_dup)

    # INVARIANT: fit_score outside [0.0, 1.0] must fail validation.
    with pytest.raises(ValidationError):
        VacancyRecord(
            vacancy_id="VAC-BAD-01",
            title="Invalid Fit Vacancy",
            company="Test Corp",
            location="Berlin",
            remote_policy="remote",
            priority="standard",
            fit_score=1.45,
            urgent_flag=False,
            required_skills=["Python"],
            status="screened",
        )


@pytest.mark.ac("AC-05")
def test_z3_reachability_terminal_lock_rbac_and_cv_polish() -> None:
    """Verify Z3 reachability, terminal lock, RBAC, and CV polish proofs."""
    spec = build_default_vacancy_spec()
    ok = verify_vacancy_workflow_z3(spec)
    assert isinstance(ok, PipelineVerificationResult)
    assert ok.sat is True
    assert ok.unsat_cores == []

    # INVARIANT: shallow max_depth fails bounded reachability (INT-INV-01).
    too_shallow = verify_vacancy_workflow_z3(spec, max_depth=2)
    assert too_shallow.sat is False
    assert len(too_shallow.unsat_cores) >= 1
    assert len(too_shallow.violations) >= 1

    # INVARIANT: unreachable orphan state fails reachability with unsat_core.
    raw_orphan = spec.model_dump(mode="python")
    raw_orphan["states"].append(
        {
            "id": "archived_ghost",
            "label": "Archived Ghost",
            "is_terminal": False,
        }
    )
    orphan_res = verify_vacancy_workflow_z3(
        VacancyWorkflowSpec.model_validate(raw_orphan)
    )
    assert orphan_res.sat is False
    assert len(orphan_res.unsat_cores) >= 1

    # INVARIANT: outgoing edge from terminal interviewed fails terminal lock.
    raw_term = spec.model_dump(mode="python")
    raw_term["transitions"].append(
        {
            "id": "t_reopen_interviewed",
            "source": "interviewed",
            "target": "proposed",
            "action": "reopen_vacancy",
            "allowed_roles": ["pipeline_admin"],
            "requires_cv_polish": False,
        }
    )
    term_res = verify_vacancy_workflow_z3(
        VacancyWorkflowSpec.model_validate(raw_term)
    )
    assert term_res.sat is False
    assert len(term_res.unsat_cores) >= 1

    # INVARIANT: candidate cannot promote screened -> proposed (INT-INV-02).
    denied_cand = verify_vacancy_workflow_z3(
        spec,
        role="candidate",
        transition_id="t_screened_to_proposed",
    )
    assert denied_cand.sat is False
    assert len(denied_cand.unsat_cores) >= 1

    # INVARIANT: pipeline_admin cannot submit candidate application.
    denied_admin = verify_vacancy_workflow_z3(
        spec,
        role="pipeline_admin",
        transition_id="t_proposed_to_applied",
    )
    assert denied_admin.sat is False
    assert len(denied_admin.unsat_cores) >= 1

    # INVARIANT: career_coach cannot complete candidate interview.
    denied_coach = verify_vacancy_workflow_z3(
        spec,
        role="career_coach",
        transition_id="t_interview_scheduled_to_interviewed",
    )
    assert denied_coach.sat is False
    assert len(denied_coach.unsat_cores) >= 1

    # INVARIANT: pure-function CV polish draft is deterministic and grounded.
    vacancy = spec.vacancies[0]
    draft_first = build_cv_polish_draft(vacancy, spec.umbrella_cv)
    draft_second = build_cv_polish_draft(vacancy, spec.umbrella_cv)
    assert isinstance(draft_first, CvPolishDraft)
    assert draft_first == draft_second

    polish_ok = verify_cv_polish_draft_z3(
        draft_first, vacancy, spec.umbrella_cv
    )
    assert isinstance(polish_ok, SkillGapPolishResult)
    assert polish_ok.sat is True
    assert polish_ok.unverified_claims == []
    assert polish_ok.unsat_cores == []

    # INVARIANT: hallucinated skill in claimed_skills fails Z3 with core.
    bad_claim_draft = CvPolishDraft(
        vacancy_id=vacancy.vacancy_id,
        claimed_skills=[*draft_first.claimed_skills, "QuantumCobol9000"],
        matched_skills=list(draft_first.matched_skills),
        missing_skills=list(draft_first.missing_skills),
        summary_bullets=["Tailored bullet with unverified skill."],
    )
    bad_claim_res = verify_cv_polish_draft_z3(
        bad_claim_draft, vacancy, spec.umbrella_cv
    )
    assert bad_claim_res.sat is False
    assert "QuantumCobol9000" in bad_claim_res.unverified_claims
    assert len(bad_claim_res.unsat_cores) >= 1

    # INVARIANT: omitting a true required-skill gap fails Z3 verification.
    gap_vacancy = VacancyRecord(
        vacancy_id="VAC-GAP-01",
        title="Formal Methods Engineer",
        company="Proof Corp",
        location="Munich",
        remote_policy="hybrid",
        priority="high_fit",
        fit_score=0.86,
        urgent_flag=True,
        required_skills=[
            spec.umbrella_cv.verified_skills[0],
            "CoqTheoremProver",
        ],
        status="proposed",
    )
    dishonest_draft = CvPolishDraft(
        vacancy_id=gap_vacancy.vacancy_id,
        claimed_skills=[spec.umbrella_cv.verified_skills[0]],
        matched_skills=[spec.umbrella_cv.verified_skills[0]],
        missing_skills=[],
        summary_bullets=["Omitted CoqTheoremProver gap."],
    )
    gap_fail = verify_cv_polish_draft_z3(
        dishonest_draft, gap_vacancy, spec.umbrella_cv
    )
    assert gap_fail.sat is False
    assert len(gap_fail.unsat_cores) >= 1


@pytest.mark.ac("AC-05")
@settings(max_examples=12, deadline=None)
@given(
    verified=st.sets(
        st.sampled_from(["Python", "Z3", "PyTest", "Docker", "DuckDB"]),
        min_size=1,
        max_size=4,
    ),
    required=st.sets(
        st.sampled_from(["Python", "Z3", "Rust", "Kubernetes", "Docker"]),
        min_size=1,
        max_size=4,
    ),
    extra_claim=st.sampled_from(["Python", "Rust", "Fortran77"]),
)
def test_hypothesis_cv_polish_z3_grounding_invariant(
    verified: set[str],
    required: set[str],
    extra_claim: str,
) -> None:
    """Property: Z3 CV polish is SAT iff claimed skills are all verified."""
    umbrella = UmbrellaCvProfile(
        candidate_id="cand-hyp-01",
        verified_skills=sorted(verified),
        target_roles=["QA Architect"],
    )
    vacancy = VacancyRecord(
        vacancy_id="VAC-HYP-01",
        title="Verification Engineer",
        company="Hypo GmbH",
        location="Berlin",
        remote_policy="remote",
        priority="high_fit",
        fit_score=0.85,
        urgent_flag=False,
        required_skills=sorted(required),
        status="proposed",
    )
    base_draft = build_cv_polish_draft(vacancy, umbrella)
    assert verify_cv_polish_draft_z3(base_draft, vacancy, umbrella).sat is True

    claimed = sorted(set(base_draft.claimed_skills) | {extra_claim})
    mutated = CvPolishDraft(
        vacancy_id=vacancy.vacancy_id,
        claimed_skills=claimed,
        matched_skills=list(base_draft.matched_skills),
        missing_skills=list(base_draft.missing_skills),
        summary_bullets=list(base_draft.summary_bullets),
    )
    res = verify_cv_polish_draft_z3(mutated, vacancy, umbrella)
    if extra_claim in verified:
        assert res.sat is True
        assert res.unsat_cores == []
    else:
        assert res.sat is False
        assert extra_claim in res.unverified_claims
        assert len(res.unsat_cores) >= 1


@pytest.mark.ac("AC-05")
def test_starlette_pipeline_flow_cv_guard_and_rbac_fail_closed() -> None:
    """Verify full 6-state UI flow, CV polish guard, and 403 fail-closed."""
    spec = build_default_vacancy_spec()
    vacancy = spec.vacancies[0]
    client = TestClient(create_vacancy_app(spec=spec))

    health = client.get("/health")
    assert health.status_code == 200
    assert health.json()["current_state"] == "screened"
    assert health.json()["state_count"] == 6

    assert client.get("/actions").status_code == 400
    cand_actions = client.get("/actions", params={"role": "candidate"})
    assert cand_actions.status_code == 200
    assert cand_actions.json()["allowed_actions"] == []

    # INVARIANT: unauthorized role fails closed with 403 and zero mutation.
    denied = client.post(
        "/transition",
        json={
            "role": "candidate",
            "transition_id": "t_screened_to_proposed",
            "vacancy_id": vacancy.vacancy_id,
        },
    )
    assert denied.status_code == 403
    denied_body = denied.json()
    assert denied_body["error"] == "FORBIDDEN"
    assert len(denied_body["unsat_cores"]) >= 1
    assert client.get("/health").json()["current_state"] == "screened"

    # Step 1: pipeline_admin promotes screened -> proposed with urgent flag.
    promoted = client.post(
        "/transition",
        json={
            "role": "pipeline_admin",
            "transition_id": "t_screened_to_proposed",
            "vacancy_id": vacancy.vacancy_id,
            "urgent_flag": True,
        },
    )
    assert promoted.status_code == 200
    assert promoted.json()["current_state"] == "proposed"

    # INVARIANT: ungrounded CV polish claim fails closed (422), zero mutation.
    ungrounded = client.post(
        "/transition",
        json={
            "role": "candidate",
            "transition_id": "t_proposed_to_applied",
            "vacancy_id": vacancy.vacancy_id,
            "claimed_skills": ["HallucinatedFrameworkX"],
        },
    )
    assert ungrounded.status_code == 422
    ungrounded_body = ungrounded.json()
    assert ungrounded_body["error"] == "CV_POLISH_UNGROUNDED"
    assert len(ungrounded_body["unsat_cores"]) >= 1
    assert client.get("/health").json()["current_state"] == "proposed"

    # Step 2: candidate applies with grounded deterministic CV polish draft.
    applied = client.post(
        "/transition",
        json={
            "role": "candidate",
            "transition_id": "t_proposed_to_applied",
            "vacancy_id": vacancy.vacancy_id,
        },
    )
    assert applied.status_code == 200
    applied_body = applied.json()
    assert applied_body["current_state"] == "applied"
    assert isinstance(applied_body["cv_polish_draft"], dict)
    assert len(applied_body["cv_polish_draft"]["claimed_skills"]) >= 1

    # Steps 3..5: advance applied -> answered -> interview_scheduled -> done.
    remaining: list[tuple[dict[str, Any], str]] = [
        (
            {
                "role": "career_coach",
                "transition_id": "t_applied_to_answered",
                "vacancy_id": vacancy.vacancy_id,
            },
            "answered",
        ),
        (
            {
                "role": "candidate",
                "transition_id": "t_answered_to_interview_scheduled",
                "vacancy_id": vacancy.vacancy_id,
            },
            "interview_scheduled",
        ),
        (
            {
                "role": "candidate",
                "transition_id": "t_interview_scheduled_to_interviewed",
                "vacancy_id": vacancy.vacancy_id,
            },
            "interviewed",
        ),
    ]
    for payload, expected_state in remaining:
        resp = client.post("/transition", json=payload)
        assert resp.status_code == 200, f"Step failed: {resp.text}"
        assert resp.json()["current_state"] == expected_state

    # INVARIANT: terminal interviewed state exposes zero outgoing actions.
    for role in VACANCY_ROLES:
        acts = client.get("/actions", params={"role": role})
        assert acts.status_code == 200
        assert acts.json()["allowed_actions"] == []


@pytest.mark.ac("AC-05")
def test_idempotent_duplicate_transition_replay_and_409_conflict() -> None:
    """Verify duplicate transition replay is idempotent and conflict is 409."""
    spec = build_default_vacancy_spec()
    vacancy = spec.vacancies[0]
    client = TestClient(create_vacancy_app(spec=spec))

    payload: dict[str, Any] = {
        "role": "pipeline_admin",
        "transition_id": "t_screened_to_proposed",
        "vacancy_id": vacancy.vacancy_id,
        "idempotency_key": "idem-vac-001",
    }
    first = client.post("/transition", json=payload)
    assert first.status_code == 200
    first_body = first.json()
    assert first_body["current_state"] == "proposed"
    assert first_body["history_count"] == 1
    assert first_body["idempotent_replay"] is False

    # INVARIANT: identical replay must not double-mutate state or history.
    replay = client.post("/transition", json=payload)
    assert replay.status_code == 200
    replay_body = replay.json()
    assert replay_body["current_state"] == "proposed"
    assert replay_body["history_count"] == 1
    assert replay_body["idempotent_replay"] is True

    # INVARIANT: reusing key with mismatched payload returns 409 conflict.
    conflict = client.post(
        "/transition",
        json={
            "role": "candidate",
            "transition_id": "t_proposed_to_applied",
            "vacancy_id": vacancy.vacancy_id,
            "idempotency_key": "idem-vac-001",
        },
    )
    assert conflict.status_code == 409
    assert conflict.json()["error"] == "IDEMPOTENCY_CONFLICT"
    assert client.get("/health").json()["current_state"] == "proposed"


@pytest.mark.ac("AC-05")
def test_zero_cdn_master_data_filters_and_readonly_vacancy_reports(
    tmp_path: Path,
) -> None:
    """Verify zero CDN, master-data query filters, and read-only reports."""
    db_file = tmp_path / "vacancies.duckdb"
    _seed_vacancy_duckdb(db_file)
    sha_before = _sha256_file(db_file)

    client = TestClient(create_vacancy_app(report_db_path=db_file))

    # INVARIANT: write verbs on master-data and reports must return 405.
    assert client.post("/master-data", json={"id": "x"}).status_code == 405
    assert client.delete("/master-data").status_code == 405
    assert client.post("/reports/vacancies", json={}).status_code == 405
    assert client.delete("/reports/vacancies").status_code == 405

    md_resp = client.get("/master-data")
    assert md_resp.status_code == 200
    md_body = md_resp.json()
    assert md_body["read_only"] is True
    assert len(md_body["vacancies"]) >= 2
    assert len(md_body["search_filters"]) >= 1
    assert len(md_body["master_data"]) >= 1

    # Verify read-only search/filter query params narrow master-data results.
    urgent_resp = client.get("/master-data", params={"urgent_only": "true"})
    assert urgent_resp.status_code == 200
    urgent_vacancies = urgent_resp.json()["vacancies"]
    assert len(urgent_vacancies) >= 1
    assert all(v["urgent_flag"] is True for v in urgent_vacancies)

    skill_resp = client.get("/master-data", params={"skill": "Python"})
    assert skill_resp.status_code == 200
    skill_vacancies = skill_resp.json()["vacancies"]
    assert len(skill_vacancies) >= 1
    assert all(
        any(s.lower() == "python" for s in v["required_skills"])
        for v in skill_vacancies
    )

    high_fit_resp = client.get("/master-data", params={"min_fit_score": "0.9"})
    assert high_fit_resp.status_code == 200
    for item in high_fit_resp.json()["vacancies"]:
        assert item["fit_score"] >= 0.9

    rep_resp = client.get("/reports/vacancies")
    assert rep_resp.status_code == 200
    rep_body = rep_resp.json()
    assert rep_body["read_only_db"] is True
    for key in (
        "total_vacancies",
        "proposed_pool_count",
        "by_status",
        "urgent_high_fit_count",
        "required_skill_frequency",
        "missing_skill_frequency",
        "umbrella_cv_coverage_pct",
        "umbrella_cv_recommendations",
    ):
        assert key in rep_body, f"Missing vacancy report metric: {key}"
    assert rep_body["total_vacancies"] == 3
    assert rep_body["proposed_pool_count"] == 2
    assert rep_body["required_skill_frequency"]["Kubernetes"] == 2

    # INVARIANT: read_only=True DuckDB read must preserve byte SHA-256.
    assert _sha256_file(db_file) == sha_before

    # INVARIANT: missing DuckDB path must not create a file on disk.
    missing_db = tmp_path / "missing_vacancies.duckdb"
    fallback_client = TestClient(create_vacancy_app(report_db_path=missing_db))
    assert fallback_client.get("/reports/vacancies").status_code == 200
    assert not missing_db.exists()

    endpoints: tuple[tuple[str, dict[str, str]], ...] = (
        ("/health", {}),
        ("/actions", {"role": "pipeline_admin"}),
        ("/rbac-matrix", {}),
        ("/rbac-matrix", {"format": "html"}),
        ("/master-data", {}),
        ("/master-data", {"format": "html"}),
        ("/master-data", {"skill": "Python", "format": "html"}),
        ("/reports/vacancies", {}),
        ("/reports/vacancies", {"format": "html"}),
    )
    for path, params in endpoints:
        resp = client.get(path, params=params)
        assert resp.status_code == 200
        assert _EXTERNAL_CDN_RE.search(resp.text) is None, f"CDN in {path}"


@pytest.mark.ac("AC-05")
def test_vacancy_ui_rss_under_250_mb_no_sandbox_init_and_mcp_intact() -> None:
    """Verify RSS < 250 MB, zero sandbox_init imports, and 3 MCP tools."""
    for mod in (pipeline_workflow, pipeline_ui):
        source = Path(inspect.getsourcefile(mod) or "").read_text("utf-8")
        tree = ast.parse(source)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    assert not alias.name.startswith("sandbox_init")
            elif isinstance(node, ast.ImportFrom) and node.module:
                assert not node.module.startswith("sandbox_init")

    # INVARIANT: all 3 existing FastMCP tools in server.py remain unchanged.
    server_src = Path(inspect.getsourcefile(server) or "").read_text("utf-8")
    for tool_name in _EXPECTED_MCP_TOOLS:
        assert f"def {tool_name}(" in server_src

    probe_code = "\n".join(
        (
            "import pathlib, re, resource, sys",
            "from starlette.testclient import TestClient",
            "from interview_ops.pipeline_ui import create_vacancy_app",
            "client = TestClient(create_vacancy_app())",
            "assert client.get('/health').status_code == 200",
            "r = client.get('/actions?role=pipeline_admin')",
            "assert r.status_code == 200",
            "assert client.get('/rbac-matrix?format=html').status_code == 200",
            "assert client.get('/master-data?format=html').status_code == 200",
            "assert client.get('/reports/vacancies').status_code == 200",
            "proc_status = pathlib.Path('/proc/self/status')",
            "hwm_kb = None",
            "if proc_status.is_file():",
            "    txt = proc_status.read_text()",
            "    m = re.search(r'^VmHWM:\\s+(\\d+)\\s+kB$', txt, re.M)",
            "    hwm_kb = int(m.group(1)) if m else None",
            "if hwm_kb is not None:",
            "    rss_mb = hwm_kb / 1024.0",
            "else:",
            "    raw = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss",
            "    div = (1024.0 ** 2) if sys.platform == 'darwin' else 1024.0",
            "    rss_mb = raw / div",
            "print(f'{rss_mb:.2f}')",
        )
    )
    # WORKAROUND: Linux fork() inherits parent ru_maxrss across execve();
    # reading /proc/self/status VmHWM isolates true child peak RSS.
    out = subprocess.check_output(
        [sys.executable, "-c", probe_code],
        text=True,
    )
    rss_mb = float(out.strip())
    assert 0.0 < rss_mb < 250.0, f"Vacancy UI RSS {rss_mb:.2f} MB >= 250 MB"
