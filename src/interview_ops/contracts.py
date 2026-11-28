from __future__ import annotations

from typing import Literal, Self

from pydantic import BaseModel, Field, model_validator


class ExperienceRecord(BaseModel):
    """Single Source of Truth (SSOT) record for a verified role or project."""

    record_id: str = Field(min_length=1, max_length=64)
    company: str = Field(min_length=1, max_length=128)
    role: str = Field(min_length=1, max_length=128)
    start_year: int = Field(ge=1980, le=2030)
    end_year: int = Field(ge=1980, le=2030)
    skills: list[str] = Field(min_length=1)
    summary: str = Field(min_length=1)

    @model_validator(mode="after")
    def _validate_date_order(self) -> Self:
        if self.end_year is not None and self.start_year > self.end_year:
            msg = f"start_year ({self.start_year}) must be <= end_year ({self.end_year})"
            raise ValueError(msg)
        return self


class ResumeClaim(BaseModel):
    """Factual claim in a generated resume or answer subject to Z3 verification."""

    source_record_id: str = Field(min_length=1, max_length=64)
    company: str = Field(min_length=1, max_length=128)
    start_year: int = Field(ge=1980, le=2030)
    end_year: int = Field(ge=1980, le=2030)
    claimed_skills: list[str] = Field(default_factory=list)
    bullet_text: str = Field(min_length=1, max_length=600)

    @model_validator(mode="after")
    def _validate_date_order(self) -> Self:
        if self.end_year is not None and self.start_year > self.end_year:
            msg = f"start_year ({self.start_year}) must be <= end_year ({self.end_year})"
            raise ValueError(msg)
        return self


class TailoredAnswerProposal(BaseModel):
    """Structured LLM proposal tailored to a target job description."""

    target_role: str = Field(min_length=1, max_length=128)
    claims: list[ResumeClaim] = Field(min_length=1, max_length=12)
    missing_required_skills: list[str] = Field(default_factory=list)


class FactAuditVerdict(BaseModel):
    """Z3 Fact-Checker verdict proving grounding or reporting UNSAT violations."""

    status: Literal["SAT", "UNSAT"]
    verified_claims: int
    violations: list[str] = Field(default_factory=list)
    unsat_core: list[str] = Field(default_factory=list)
