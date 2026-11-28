from __future__ import annotations

import json

import httpx
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from pydantic import ValidationError

from interview_ops.cegis import run_grounded_cv_cegis
from interview_ops.contracts import (
    ExperienceRecord,
    ResumeClaim,
    TailoredAnswerProposal,
)
from interview_ops.server import audit_cv_proposal
from interview_ops.verifier import verify_against_ssot


def _base_ssot() -> list[ExperienceRecord]:
    return [
        ExperienceRecord(
            record_id="exp_db_2025",
            company="Deutsche Bank",
            role="Lead Data QA",
            start_year=2023,
            end_year=2025,
            skills=["Python", "DuckDB", "Ragas"],
            summary="Built deterministic financial data QA pipelines.",
        )
    ]


def test_bug007_blocks_jd_skill_sneaked_into_bullet_text() -> None:
    ssot = _base_ssot()
    job_desc = "Requires Python, DuckDB, Kubernetes, and AcmeHyperGrid."
    proposal = TailoredAnswerProposal(
        target_role="AI QA Architect",
        claims=[
            ResumeClaim(
                source_record_id="exp_db_2025",
                company="Deutsche Bank",
                start_year=2023,
                end_year=2025,
                claimed_skills=["Python"],
                bullet_text=("Built Python pipelines on Kubernetes using AcmeHyperGrid."),
            )
        ],
        missing_required_skills=[],
    )

    verdict = verify_against_ssot(proposal, ssot, job_description=job_desc)
    assert verdict.status == "UNSAT"
    assert verdict.unsat_core, "Expected non-empty Z3 unsat_core diagnostics"
    joined = " ".join(verdict.violations).lower()
    assert "kubernetes" in joined
    assert "acmehypergrid" in joined


def test_bug007_blocks_canonical_tech_skill_without_job_description() -> None:
    ssot = _base_ssot()
    proposal = TailoredAnswerProposal(
        target_role="AI QA Architect",
        claims=[
            ResumeClaim(
                source_record_id="exp_db_2025",
                company="Deutsche Bank",
                start_year=2023,
                end_year=2025,
                claimed_skills=["Python"],
                bullet_text="Deployed Python jobs with Terraform and Kafka.",
            )
        ],
        missing_required_skills=[],
    )

    verdict = verify_against_ssot(proposal, ssot)
    assert verdict.status == "UNSAT"
    assert verdict.unsat_core, "Expected non-empty Z3 unsat_core diagnostics"
    joined = " ".join(verdict.violations).lower()
    assert "terraform" in joined
    assert "kafka" in joined


def test_bug007_rejects_inverted_years_in_contracts() -> None:
    with pytest.raises(ValidationError, match="start_year"):
        ExperienceRecord(
            record_id="exp_bad_dates",
            company="Acme Corp",
            role="Engineer",
            start_year=2025,
            end_year=2023,
            skills=["Python"],
            summary="Inverted timeline.",
        )

    with pytest.raises(ValidationError, match="start_year"):
        ResumeClaim(
            source_record_id="exp_db_2025",
            company="Deutsche Bank",
            start_year=2024,
            end_year=2021,
            claimed_skills=["Python"],
            bullet_text="Inverted claim timeline.",
        )

    same_year_rec = ExperienceRecord(
        record_id="exp_same_year",
        company="Acme Corp",
        role="Engineer",
        start_year=2025,
        end_year=2025,
        skills=["Python"],
        summary="Single-year engagement.",
    )
    assert same_year_rec.start_year == same_year_rec.end_year == 2025


@settings(max_examples=40)
@given(
    start=st.integers(min_value=1980, max_value=2030),
    end=st.integers(min_value=1980, max_value=2030),
)
def test_property_date_order_invariant(start: int, end: int) -> None:
    if start > end:
        with pytest.raises(ValidationError):
            ExperienceRecord(
                record_id="exp_prop",
                company="Acme",
                role="QA",
                start_year=start,
                end_year=end,
                skills=["Python"],
                summary="Prop test.",
            )
        with pytest.raises(ValidationError):
            ResumeClaim(
                source_record_id="exp_prop",
                company="Acme",
                start_year=start,
                end_year=end,
                claimed_skills=["Python"],
                bullet_text="Prop test.",
            )
    else:
        rec = ExperienceRecord(
            record_id="exp_prop",
            company="Acme",
            role="QA",
            start_year=start,
            end_year=end,
            skills=["Python"],
            summary="Prop test.",
        )
        claim = ResumeClaim(
            source_record_id="exp_prop",
            company="Acme",
            start_year=start,
            end_year=end,
            claimed_skills=["Python"],
            bullet_text="Prop test.",
        )
        assert rec.start_year <= rec.end_year
        assert claim.start_year <= claim.end_year


@settings(max_examples=30)
@given(
    suffix=st.text(
        alphabet="abcdefghijklmnopqrstuvwxyz0123456789",
        min_size=4,
        max_size=10,
    )
)
def test_property_unverified_jd_skill_in_bullet_is_unsat(suffix: str) -> None:
    skill_token = f"zxtool{suffix}"
    ssot = _base_ssot()
    job_desc = f"Senior QA Engineer requiring Python and {skill_token}."
    proposal = TailoredAnswerProposal(
        target_role="Senior QA Engineer",
        claims=[
            ResumeClaim(
                source_record_id="exp_db_2025",
                company="Deutsche Bank",
                start_year=2023,
                end_year=2025,
                claimed_skills=["Python"],
                bullet_text=f"Delivered Python validation using {skill_token}.",
            )
        ],
        missing_required_skills=[],
    )

    verdict = verify_against_ssot(proposal, ssot, job_description=job_desc)
    assert verdict.status == "UNSAT"
    assert verdict.unsat_core
    assert any(skill_token in v.lower() for v in verdict.violations)


async def test_cegis_fails_closed_on_persistent_jd_skill_sneak_in() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        bad = {
            "target_role": "AI QA Architect",
            "claims": [
                {
                    "source_record_id": "exp_db_2025",
                    "company": "Deutsche Bank",
                    "start_year": 2023,
                    "end_year": 2025,
                    "claimed_skills": ["Python"],
                    "bullet_text": "Built Python services on AcmeMeshX.",
                }
            ],
            "missing_required_skills": [],
        }
        return httpx.Response(
            200,
            json={"message": {"content": json.dumps(bad)}},
        )

    res = await run_grounded_cv_cegis(
        job_description="Requires Python and AcmeMeshX.",
        ssot_records=_base_ssot(),
        max_iters=3,
        transport=httpx.MockTransport(handler),
    )

    assert res.converged is False
    assert res.iterations == 3
    assert len(res.history) == 3
    assert res.final_verdict is not None
    assert res.final_verdict.status == "UNSAT"
    assert all(v.status == "UNSAT" and bool(v.unsat_core) for v in res.history)


async def test_cegis_fails_closed_on_persistent_inverted_years() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        bad = {
            "target_role": "AI QA Architect",
            "claims": [
                {
                    "source_record_id": "exp_db_2025",
                    "company": "Deutsche Bank",
                    "start_year": 2025,
                    "end_year": 2022,
                    "claimed_skills": ["Python"],
                    "bullet_text": "Built Python pipelines.",
                }
            ],
            "missing_required_skills": [],
        }
        return httpx.Response(
            200,
            json={"message": {"content": json.dumps(bad)}},
        )

    res = await run_grounded_cv_cegis(
        job_description="Requires Python.",
        ssot_records=_base_ssot(),
        max_iters=2,
        transport=httpx.MockTransport(handler),
    )

    assert res.converged is False
    assert res.iterations == 2
    assert res.final_proposal is None
    assert res.final_verdict is None
    assert res.history == []


async def test_cegis_repairs_jd_skill_sneak_in_using_z3_feedback() -> None:
    step = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal step
        step += 1
        if step == 1:
            bad = {
                "target_role": "AI QA Architect",
                "claims": [
                    {
                        "source_record_id": "exp_db_2025",
                        "company": "Deutsche Bank",
                        "start_year": 2023,
                        "end_year": 2025,
                        "claimed_skills": ["Python"],
                        "bullet_text": "Built Python checks with AcmeMeshX.",
                    }
                ],
                "missing_required_skills": [],
            }
            return httpx.Response(
                200,
                json={"message": {"content": json.dumps(bad)}},
            )

        body = json.loads(request.content.decode())
        assert "acmemeshx" in body["messages"][-1]["content"].lower()
        fixed = {
            "target_role": "AI QA Architect",
            "claims": [
                {
                    "source_record_id": "exp_db_2025",
                    "company": "Deutsche Bank",
                    "start_year": 2023,
                    "end_year": 2025,
                    "claimed_skills": ["Python", "DuckDB"],
                    "bullet_text": "Built Python and DuckDB QA checks.",
                }
            ],
            "missing_required_skills": ["AcmeMeshX"],
        }
        return httpx.Response(
            200,
            json={"message": {"content": json.dumps(fixed)}},
        )

    res = await run_grounded_cv_cegis(
        job_description="Requires Python, DuckDB, and AcmeMeshX.",
        ssot_records=_base_ssot(),
        max_iters=3,
        transport=httpx.MockTransport(handler),
    )

    assert res.converged is True
    assert res.iterations == 2
    assert len(res.history) == 2
    assert res.history[0].status == "UNSAT"
    assert res.history[0].unsat_core
    assert res.final_verdict is not None
    assert res.final_verdict.status == "SAT"
    assert res.final_proposal is not None
    assert res.final_proposal.missing_required_skills == ["AcmeMeshX"]


def test_mcp_audit_cv_proposal_forwards_job_description() -> None:
    ssot_json = [rec.model_dump() for rec in _base_ssot()]
    proposal_json = {
        "target_role": "AI QA Architect",
        "claims": [
            {
                "source_record_id": "exp_db_2025",
                "company": "Deutsche Bank",
                "start_year": 2023,
                "end_year": 2025,
                "claimed_skills": ["Python"],
                "bullet_text": "Built Python checks with AcmeOrbitDB.",
            }
        ],
        "missing_required_skills": [],
    }
    res = audit_cv_proposal(
        proposal_json=proposal_json,
        ssot_json=ssot_json,
        job_description="Requires Python and AcmeOrbitDB.",
    )
    assert res["status"] == "UNSAT"
    assert res["unsat_core"]
    assert any("acmeorbitdb" in v.lower() for v in res["violations"])


def test_multiword_ssot_skill_not_falsely_flagged() -> None:
    ssot = [
        ExperienceRecord(
            record_id="exp_inf_2024",
            company="Infineon",
            role="Automation QA",
            start_year=2023,
            end_year=2024,
            skills=["Python", "Selenium Grid"],
            summary="Built Selenium Grid harnesses.",
        )
    ]
    proposal = TailoredAnswerProposal(
        target_role="Automation QA",
        claims=[
            ResumeClaim(
                source_record_id="exp_inf_2024",
                company="Infineon",
                start_year=2023,
                end_year=2024,
                claimed_skills=["Python", "Selenium Grid"],
                bullet_text="Automated Python suites on Selenium Grid.",
            )
        ],
        missing_required_skills=[],
    )
    verdict = verify_against_ssot(
        proposal,
        ssot,
        job_description="Requires Python and Selenium Grid.",
    )
    assert verdict.status == "SAT"
    assert verdict.unsat_core == []
