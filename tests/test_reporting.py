"""Red-phase tests for interview_ops.reporting (CR-053 / AC-05)."""

from __future__ import annotations

import ast
import hashlib
import inspect
from pathlib import Path
from typing import Any

import duckdb
import pytest
from pydantic import ValidationError

from interview_ops import reporting
from interview_ops.reporting import (
    ClusterDomainReport,
    export_interview_report,
)

_ROLLUP_REQUIRED_KEYS: frozenset[str] = frozenset(
    {
        "schema_version",
        "repo",
        "domain",
        "generated_at_utc",
        "status",
        "metrics",
        "alerts",
    }
)
_UMBRELLA_SKILLS: tuple[str, ...] = (
    "Python",
    "Z3",
    "PyTest",
    "Docker",
    "DuckDB",
)


def _sha256_file(path: Path) -> str:
    """Return hex SHA-256 digest of a file for read-only invariance checks.

    Args:
        path: Path to the file to hash.

    Returns:
        Lowercase 64-character SHA-256 hex digest.
    """
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _seed_interview_duckdb(
    db_path: Path,
    *,
    vacancy_rows: list[tuple[Any, ...]] | None = None,
) -> None:
    """Create a vacancy pipeline DuckDB fixture for read-only report tests.

    Args:
        db_path: Destination path for the temporary DuckDB database.
        vacancy_rows: Optional rows for vacancy_pipeline_ledger.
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
        if vacancy_rows:
            con.executemany(
                "INSERT INTO vacancy_pipeline_ledger VALUES "
                "(?, ?, ?, ?, ?, ?, ?, ?, ?)",
                vacancy_rows,
            )
    finally:
        con.close()


@pytest.mark.ac("AC-05")
def test_cluster_domain_report_v1_strict_forbid_and_frozen() -> None:
    """Verify ClusterDomainReport v1.0.0 enforces extra=forbid and frozen."""
    report = ClusterDomainReport(
        repo="interview-ops",
        domain="interview_vacancy_pipeline",
        generated_at_utc="2026-12-18T09:15:00Z",
        status="OK",
        metrics={"total_vacancies": 2, "proposed_pool_count": 1},
        alerts=[],
    )
    assert report.schema_version == "1.0.0"
    assert report.repo == "interview-ops"
    assert report.domain == "interview_vacancy_pipeline"

    # INVARIANT: serialized keys must match executive_rollup.py v1.0.0 schema.
    dumped = report.model_dump(mode="json")
    assert set(dumped.keys()) == _ROLLUP_REQUIRED_KEYS

    # INVARIANT: frozen=True forbids post-construction mutation.
    with pytest.raises(ValidationError):
        report.status = "ERROR"  # type: ignore[misc]

    # INVARIANT: extra="forbid" rejects unknown payload fields.
    with pytest.raises(ValidationError):
        ClusterDomainReport.model_validate(
            {
                "schema_version": "1.0.0",
                "repo": "interview-ops",
                "domain": "interview_vacancy_pipeline",
                "generated_at_utc": "2026-12-18T09:15:00Z",
                "status": "OK",
                "metrics": {},
                "alerts": [],
                "rogue_key": "forbidden",
            }
        )


@pytest.mark.ac("AC-05")
def test_export_interview_report_missing_and_empty_db_warn(
    tmp_path: Path,
) -> None:
    """Verify missing or empty DB returns WARN with zero file creation."""
    missing_db = tmp_path / "missing_interview.duckdb"
    missing_rep = export_interview_report(
        missing_db, umbrella_skills=_UMBRELLA_SKILLS
    )
    assert isinstance(missing_rep, ClusterDomainReport)
    assert missing_rep.schema_version == "1.0.0"
    assert missing_rep.repo == "interview-ops"
    assert missing_rep.domain == "interview_vacancy_pipeline"
    assert missing_rep.status == "WARN"
    assert missing_rep.metrics["total_vacancies"] == 0
    assert len(missing_rep.alerts) >= 1
    # INVARIANT: missing DB read must never create a DuckDB file on disk.
    assert not missing_db.exists()

    empty_db = tmp_path / "empty_interview.duckdb"
    _seed_interview_duckdb(empty_db, vacancy_rows=[])
    sha_before = _sha256_file(empty_db)
    empty_rep = export_interview_report(
        empty_db, umbrella_skills=_UMBRELLA_SKILLS
    )
    assert _sha256_file(empty_db) == sha_before
    assert empty_rep.status == "WARN"
    assert empty_rep.metrics["total_vacancies"] == 0
    assert len(empty_rep.alerts) >= 1


@pytest.mark.ac("AC-05")
def test_export_interview_report_healthy_skill_analytics_read_only(
    tmp_path: Path,
) -> None:
    """Verify healthy DB exports OK, skill-gap metrics, and SHA-256 parity."""
    db_path = tmp_path / "interview_ok.duckdb"
    _seed_interview_duckdb(
        db_path,
        vacancy_rows=[
            (
                "VAC-2001",
                "Staff QA Verification Architect",
                "Nordic Systems",
                "proposed",
                "urgent",
                0.95,
                True,
                "Python,Z3,PyTest",
                True,
            ),
            (
                "VAC-2002",
                "Senior Automation Engineer",
                "Alpine Labs",
                "proposed",
                "high_fit",
                0.90,
                False,
                "Python,Docker,DuckDB",
                True,
            ),
            (
                "VAC-2003",
                "Principal SDET",
                "Baltic Cloud",
                "applied",
                "standard",
                0.82,
                False,
                "Python,PyTest",
                True,
            ),
        ],
    )
    sha_before = _sha256_file(db_path)
    report = export_interview_report(
        db_path, umbrella_skills=_UMBRELLA_SKILLS
    )
    sha_after = _sha256_file(db_path)

    # INVARIANT: read_only=True DuckDB connection must preserve file SHA-256.
    assert sha_before == sha_after
    assert report.schema_version == "1.0.0"
    assert report.repo == "interview-ops"
    assert report.domain == "interview_vacancy_pipeline"
    assert report.status == "OK"
    assert report.alerts == []

    metrics = report.metrics
    assert metrics["total_vacancies"] == 3
    assert metrics["proposed_pool_count"] == 2
    assert metrics["urgent_high_fit_count"] == 1
    assert metrics["by_status"]["proposed"] == 2
    assert metrics["by_status"]["applied"] == 1
    assert metrics["required_skill_frequency"]["Python"] == 2
    assert metrics["missing_skill_frequency"] == {}
    assert metrics["umbrella_cv_coverage_pct"] == 100.0
    assert metrics["umbrella_cv_recommendations"] == []
    assert metrics["ungrounded_cv_count"] == 0


@pytest.mark.ac("AC-05")
def test_export_interview_report_gap_warn_and_ungrounded_error(
    tmp_path: Path,
) -> None:
    """Verify skill gaps escalate to WARN and ungrounded CVs to ERROR."""
    db_gap = tmp_path / "interview_gap.duckdb"
    _seed_interview_duckdb(
        db_gap,
        vacancy_rows=[
            (
                "VAC-3001",
                "ML Platform Engineer",
                "Delta AI",
                "proposed",
                "urgent",
                0.78,
                True,
                "Python,Kubernetes,Rust,Terraform",
                True,
            ),
            (
                "VAC-3002",
                "Cloud Verification Lead",
                "Omega Cloud",
                "proposed",
                "high_fit",
                0.76,
                False,
                "Kubernetes,Rust,Go",
                True,
            ),
        ],
    )
    sha_gap_before = _sha256_file(db_gap)
    gap_rep = export_interview_report(
        db_gap, umbrella_skills=_UMBRELLA_SKILLS
    )
    assert _sha256_file(db_gap) == sha_gap_before
    assert gap_rep.status in {"WARN", "ERROR"}
    assert gap_rep.metrics["missing_skill_frequency"]["Kubernetes"] == 2
    assert gap_rep.metrics["missing_skill_frequency"]["Rust"] == 2
    assert gap_rep.metrics["umbrella_cv_coverage_pct"] < 70.0
    assert len(gap_rep.metrics["umbrella_cv_recommendations"]) >= 1
    assert any("GAP" in alert.upper() for alert in gap_rep.alerts)

    # Ungrounded CV claim violates Z3 grounding invariant -> ERROR status.
    db_err = tmp_path / "interview_ungrounded.duckdb"
    _seed_interview_duckdb(
        db_err,
        vacancy_rows=[
            (
                "VAC-3003",
                "Kernel Verification Lead",
                "Sigma Systems",
                "proposed",
                "urgent",
                0.80,
                True,
                "Python,Rust,Coq",
                False,
            ),
        ],
    )
    sha_err_before = _sha256_file(db_err)
    err_rep = export_interview_report(
        db_err, umbrella_skills=_UMBRELLA_SKILLS
    )
    assert _sha256_file(db_err) == sha_err_before
    assert err_rep.status == "ERROR"
    assert err_rep.metrics["ungrounded_cv_count"] == 1
    assert any("UNGROUNDED" in alert.upper() for alert in err_rep.alerts)
    assert any("GAP" in alert.upper() for alert in err_rep.alerts)


@pytest.mark.ac("AC-05")
def test_export_interview_report_accepts_in_memory_snapshot() -> None:
    """Verify snapshot mode returns valid ClusterDomainReport cleanly."""
    report = export_interview_report(
        vacancy_snapshot={
            "total_vacancies": 4,
            "proposed_pool_count": 2,
            "by_status": {"proposed": 2, "applied": 2},
            "urgent_high_fit_count": 1,
            "required_skill_frequency": {"Python": 2, "Z3": 2},
            "missing_skill_frequency": {},
            "umbrella_cv_coverage_pct": 100.0,
            "umbrella_cv_recommendations": [],
            "ungrounded_cv_count": 0,
        }
    )
    assert report.schema_version == "1.0.0"
    assert report.repo == "interview-ops"
    assert report.domain == "interview_vacancy_pipeline"
    assert report.status == "OK"
    assert report.metrics["total_vacancies"] == 4
    assert report.metrics["proposed_pool_count"] == 2
    assert report.alerts == []


@pytest.mark.ac("AC-05")
def test_reporting_module_has_zero_sandbox_init_imports() -> None:
    """Verify AST of interview_ops.reporting contains zero sandbox_init."""
    source = Path(inspect.getsourcefile(reporting) or "").read_text("utf-8")
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert not alias.name.startswith("sandbox_init")
        elif isinstance(node, ast.ImportFrom) and node.module:
            assert not node.module.startswith("sandbox_init")
