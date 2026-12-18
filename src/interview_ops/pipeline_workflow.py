"""Standalone 6-state vacancy pipeline workflow and Z3 verifiers (FEAT-036)."""

from __future__ import annotations

import hashlib
from typing import Literal, Self

import z3
from pydantic import BaseModel, ConfigDict, Field, model_validator

VACANCY_STATES: tuple[str, ...] = (
    "screened",
    "proposed",
    "applied",
    "answered",
    "interview_scheduled",
    "interviewed",
)

VACANCY_ROLES: tuple[str, ...] = (
    "candidate",
    "career_coach",
    "pipeline_admin",
)

VACANCY_PRIORITIES: tuple[str, ...] = (
    "standard",
    "high_fit",
    "urgent",
)

VacancyPriority = Literal["standard", "high_fit", "urgent"]
RemotePolicy = Literal["remote", "hybrid", "onsite"]


class VacancyStateSpec(BaseModel):
    """Frozen workflow state definition for the vacancy pipeline."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str = Field(min_length=1, max_length=64)
    label: str = Field(min_length=1, max_length=128)
    is_terminal: bool = False


class VacancyRoleSpec(BaseModel):
    """Frozen RBAC role definition for vacancy pipeline transitions."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str = Field(min_length=1, max_length=64)
    label: str = Field(min_length=1, max_length=128)
    description: str = Field(default="", max_length=256)


class VacancyTransitionSpec(BaseModel):
    """Frozen state transition edge with RBAC and CV polish guard metadata."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str = Field(min_length=1, max_length=64)
    source: str = Field(min_length=1, max_length=64)
    target: str = Field(min_length=1, max_length=64)
    action: str = Field(min_length=1, max_length=64)
    allowed_roles: list[str] = Field(min_length=1)
    requires_cv_polish: bool = False


class VacancyRecord(BaseModel):
    """Frozen vacancy master record with bounded fit score and skills."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    vacancy_id: str = Field(min_length=1, max_length=64)
    title: str = Field(min_length=1, max_length=128)
    company: str = Field(min_length=1, max_length=128)
    location: str = Field(min_length=1, max_length=128)
    remote_policy: RemotePolicy
    priority: VacancyPriority
    fit_score: float = Field(ge=0.0, le=1.0)
    urgent_flag: bool = False
    required_skills: list[str] = Field(min_length=1)
    status: str = Field(min_length=1, max_length=64)


class SearchFilterSpec(BaseModel):
    """Frozen read-only search filter preset for vacancy discovery."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str = Field(min_length=1, max_length=64)
    name: str = Field(min_length=1, max_length=128)
    min_fit_score: float = Field(default=0.0, ge=0.0, le=1.0)
    urgent_only: bool = False
    required_skill: str | None = None


class UmbrellaCvProfile(BaseModel):
    """Frozen umbrella CV profile holding verified candidate skills."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    candidate_id: str = Field(min_length=1, max_length=64)
    verified_skills: list[str] = Field(min_length=1)
    target_roles: list[str] = Field(default_factory=list)


class MasterDataEntry(BaseModel):
    """Frozen read-only reference catalog entry for the vacancy UI."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str = Field(min_length=1, max_length=64)
    category: str = Field(min_length=1, max_length=64)
    label: str = Field(min_length=1, max_length=128)
    value: str = Field(min_length=1, max_length=256)


class VacancyWorkflowSpec(BaseModel):
    """Frozen workflow specification for the 6-state vacancy pipeline."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    workflow_id: str = Field(
        default="interview-vacancy-pipeline",
        min_length=1,
        max_length=64,
    )
    initial_state: str = Field(
        default="screened",
        min_length=1,
        max_length=64,
    )
    terminal_states: list[str] = Field(min_length=1)
    states: list[VacancyStateSpec] = Field(min_length=1)
    roles: list[VacancyRoleSpec] = Field(min_length=1)
    transitions: list[VacancyTransitionSpec] = Field(min_length=1)
    vacancies: list[VacancyRecord] = Field(min_length=1)
    search_filters: list[SearchFilterSpec] = Field(min_length=1)
    umbrella_cv: UmbrellaCvProfile
    master_data: list[MasterDataEntry] = Field(min_length=1)

    @model_validator(mode="after")
    def _validate_integrity(self) -> Self:
        """Enforce unique IDs and valid state/role cross-references."""
        _assert_unique_ids([s.id for s in self.states], "states")
        _assert_unique_ids([r.id for r in self.roles], "roles")
        _assert_unique_ids([t.id for t in self.transitions], "transitions")
        _assert_unique_ids(
            [v.vacancy_id for v in self.vacancies], "vacancies"
        )
        _assert_unique_ids(
            [f.id for f in self.search_filters], "search_filters"
        )
        _assert_unique_ids([m.id for m in self.master_data], "master_data")

        state_ids = {s.id for s in self.states}
        role_ids = {r.id for r in self.roles}

        if self.initial_state not in state_ids:
            msg = f"Unknown initial_state: {self.initial_state}"
            raise ValueError(msg)
        for term in self.terminal_states:
            if term not in state_ids:
                msg = f"Unknown terminal state: {term}"
                raise ValueError(msg)
        for trans in self.transitions:
            if trans.source not in state_ids or trans.target not in state_ids:
                msg = f"Transition {trans.id} references unknown state."
                raise ValueError(msg)
            for role in trans.allowed_roles:
                if role not in role_ids:
                    msg = f"Transition {trans.id} references unknown role."
                    raise ValueError(msg)
        return self


class CvPolishDraft(BaseModel):
    """Deterministic tailored CV polish draft for a target vacancy."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    vacancy_id: str = Field(min_length=1, max_length=64)
    claimed_skills: list[str] = Field(default_factory=list)
    matched_skills: list[str] = Field(default_factory=list)
    missing_skills: list[str] = Field(default_factory=list)
    summary_bullets: list[str] = Field(default_factory=list)


class PipelineVerificationResult(BaseModel):
    """Z3 verification verdict for vacancy workflow invariants."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    sat: bool
    unsat_cores: list[str] = Field(default_factory=list)
    violations: list[str] = Field(default_factory=list)
    checked_invariants: list[str] = Field(default_factory=list)


class SkillGapPolishResult(BaseModel):
    """Z3 verification verdict for CV polish grounding and gap honesty."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    sat: bool
    unverified_claims: list[str] = Field(default_factory=list)
    undisclosed_gaps: list[str] = Field(default_factory=list)
    unsat_cores: list[str] = Field(default_factory=list)
    violations: list[str] = Field(default_factory=list)


def _assert_unique_ids(ids: list[str], field_name: str) -> None:
    """Raise ValueError when a collection contains duplicate identifiers."""
    seen: set[str] = set()
    for item in ids:
        if item in seen:
            msg = f"Duplicate ID '{item}' in {field_name}."
            raise ValueError(msg)
        seen.add(item)


def build_default_vacancy_spec() -> VacancyWorkflowSpec:
    """Construct the canonical 6-state interview vacancy pipeline spec."""
    states = [
        VacancyStateSpec(id="screened", label="Screened"),
        VacancyStateSpec(id="proposed", label="Proposed"),
        VacancyStateSpec(id="applied", label="Applied"),
        VacancyStateSpec(id="answered", label="Employer Answered"),
        VacancyStateSpec(
            id="interview_scheduled", label="Interview Scheduled"
        ),
        VacancyStateSpec(
            id="interviewed", label="Interviewed", is_terminal=True
        ),
    ]
    roles = [
        VacancyRoleSpec(
            id="candidate",
            label="Candidate",
            description="Submits grounded CV applications and interviews.",
        ),
        VacancyRoleSpec(
            id="career_coach",
            label="Career Coach",
            description="Curates proposed vacancies and tracks replies.",
        ),
        VacancyRoleSpec(
            id="pipeline_admin",
            label="Pipeline Admin",
            description="Promotes screened vacancies and oversees intake.",
        ),
    ]
    transitions = [
        VacancyTransitionSpec(
            id="t_screened_to_proposed",
            source="screened",
            target="proposed",
            action="propose_vacancy",
            allowed_roles=["pipeline_admin", "career_coach"],
            requires_cv_polish=False,
        ),
        VacancyTransitionSpec(
            id="t_proposed_to_applied",
            source="proposed",
            target="applied",
            action="submit_application",
            allowed_roles=["candidate"],
            requires_cv_polish=True,
        ),
        VacancyTransitionSpec(
            id="t_applied_to_answered",
            source="applied",
            target="answered",
            action="record_reply",
            allowed_roles=["career_coach", "pipeline_admin"],
            requires_cv_polish=False,
        ),
        VacancyTransitionSpec(
            id="t_answered_to_interview_scheduled",
            source="answered",
            target="interview_scheduled",
            action="schedule_interview",
            allowed_roles=["candidate", "career_coach"],
            requires_cv_polish=False,
        ),
        VacancyTransitionSpec(
            id="t_interview_scheduled_to_interviewed",
            source="interview_scheduled",
            target="interviewed",
            action="complete_interview",
            allowed_roles=["candidate"],
            requires_cv_polish=False,
        ),
    ]
    vacancies = [
        VacancyRecord(
            vacancy_id="VAC-1001",
            title="Staff QA Automation Architect",
            company="Nordic Systems",
            location="Berlin",
            remote_policy="remote",
            priority="urgent",
            fit_score=0.94,
            urgent_flag=True,
            required_skills=["Python", "Z3", "PyTest", "Kubernetes"],
            status="screened",
        ),
        VacancyRecord(
            vacancy_id="VAC-1002",
            title="Lead Verification Engineer",
            company="Alpine Labs",
            location="Munich",
            remote_policy="hybrid",
            priority="high_fit",
            fit_score=0.88,
            urgent_flag=False,
            required_skills=["Python", "Docker", "Kubernetes", "Rust"],
            status="proposed",
        ),
        VacancyRecord(
            vacancy_id="VAC-1003",
            title="Principal Reliability Engineer",
            company="Baltic Cloud",
            location="Hamburg",
            remote_policy="remote",
            priority="standard",
            fit_score=0.81,
            urgent_flag=False,
            required_skills=["Python", "DuckDB"],
            status="applied",
        ),
    ]
    search_filters = [
        SearchFilterSpec(
            id="flt-urgent-high-fit",
            name="Urgent High Fit",
            min_fit_score=0.90,
            urgent_only=True,
            required_skill=None,
        ),
        SearchFilterSpec(
            id="flt-python-core",
            name="Python Verification Core",
            min_fit_score=0.80,
            urgent_only=False,
            required_skill="Python",
        ),
    ]
    umbrella_cv = UmbrellaCvProfile(
        candidate_id="cand-default-01",
        verified_skills=["Python", "Z3", "PyTest", "Docker", "DuckDB"],
        target_roles=[
            "Staff QA Automation Architect",
            "Lead Verification Engineer",
        ],
    )
    master_data = [
        MasterDataEntry(
            id="md-remote-policies",
            category="policy",
            label="Remote Policies",
            value="remote,hybrid,onsite",
        ),
        MasterDataEntry(
            id="md-priority-tiers",
            category="priority",
            label="Priority Tiers",
            value="standard,high_fit,urgent",
        ),
        MasterDataEntry(
            id="md-umbrella-ssot",
            category="grounding",
            label="Umbrella CV SSOT",
            value="cand-default-01",
        ),
    ]
    return VacancyWorkflowSpec(
        workflow_id="interview-vacancy-pipeline",
        initial_state="screened",
        terminal_states=["interviewed"],
        states=states,
        roles=roles,
        transitions=transitions,
        vacancies=vacancies,
        search_filters=search_filters,
        umbrella_cv=umbrella_cv,
        master_data=master_data,
    )


def _clamp_line(text: str, limit: int = 85) -> str:
    """Truncate a Mermaid line deterministically to stay within limit."""
    if len(text) <= limit:
        return text
    return text[: limit - 3] + "..."


def compile_vacancy_mermaid(spec: VacancyWorkflowSpec) -> str:
    """Compile a deterministic <= 85-char Mermaid stateDiagram-v2 with hash."""
    body_lines: list[str] = [
        "stateDiagram-v2",
        _clamp_line(f"    [*] --> {spec.initial_state}"),
    ]
    for state in spec.states:
        body_lines.append(_clamp_line(f"    {state.id}: {state.label}"))
    for trans in spec.transitions:
        edge = f"    {trans.source} --> {trans.target}: {trans.action}"
        body_lines.append(_clamp_line(edge))
    for term in spec.terminal_states:
        body_lines.append(_clamp_line(f"    {term} --> [*]"))
    body = "\n".join(body_lines)
    digest = hashlib.sha256(body.encode("utf-8")).hexdigest()
    return f"%% sha256: {digest}\n{body}"


def _check_reachability_z3(
    spec: VacancyWorkflowSpec,
    max_depth: int,
) -> tuple[list[str], list[str]]:
    """Verify INT-INV-01 bounded reachability of all states via Z3."""
    solver = z3.Solver()
    solver.set("unsat_core", True)

    state_ids = [s.id for s in spec.states]
    reach: dict[tuple[str, int], z3.BoolRef] = {}
    for step in range(max_depth + 1):
        for sid in state_ids:
            reach[(sid, step)] = z3.Bool(f"reach_{sid}_{step}")

    for sid in state_ids:
        is_init = z3.BoolVal(sid == spec.initial_state)
        solver.add(reach[(sid, 0)] == is_init)

    incoming: dict[str, list[str]] = {sid: [] for sid in state_ids}
    for trans in spec.transitions:
        incoming[trans.target].append(trans.source)

    for step in range(1, max_depth + 1):
        for sid in state_ids:
            preds = [reach[(sid, step - 1)]]
            for src in incoming[sid]:
                preds.append(reach[(src, step - 1)])
            solver.add(reach[(sid, step)] == z3.Or(*preds))

    for sid in state_ids:
        label = f"INT-INV-01:unreachable:{sid}:depth_{max_depth}"
        solver.assert_and_track(reach[(sid, max_depth)], label)

    if solver.check() == z3.sat:
        return [], []

    cores = [str(atom) for atom in solver.unsat_core()]
    violations = [
        f"INT-INV-01 bounded reachability failed (max_depth={max_depth}): "
        f"{', '.join(cores)}"
    ]
    return cores, violations


def _check_terminal_lock_z3(
    spec: VacancyWorkflowSpec,
) -> tuple[list[str], list[str]]:
    """Verify INT-INV-03 zero outgoing edges from terminal states via Z3."""
    solver = z3.Solver()
    solver.set("unsat_core", True)

    terminal_set = set(spec.terminal_states) | {
        s.id for s in spec.states if s.is_terminal
    }
    term_vars = {
        s.id: z3.Bool(f"term_{s.id}") for s in spec.states
    }
    for sid, var in term_vars.items():
        solver.add(var == z3.BoolVal(sid in terminal_set))

    for trans in spec.transitions:
        has_edge = z3.Bool(f"edge_{trans.id}")
        solver.add(has_edge == z3.BoolVal(True))
        label = f"INT-INV-03:terminal_lock:{trans.id}:{trans.source}"
        solver.assert_and_track(
            z3.Implies(term_vars[trans.source], z3.Not(has_edge)),
            label,
        )

    if solver.check() == z3.sat:
        return [], []

    cores = [str(atom) for atom in solver.unsat_core()]
    violations = [
        f"INT-INV-03 terminal state lock failed: {', '.join(cores)}"
    ]
    return cores, violations


def _check_rbac_z3(
    spec: VacancyWorkflowSpec,
    *,
    role: str | None,
    transition_id: str | None,
) -> tuple[list[str], list[str]]:
    """Verify INT-INV-02 fail-closed RBAC authorization via Z3."""
    if role is None and transition_id is None:
        return [], []

    solver = z3.Solver()
    solver.set("unsat_core", True)

    role_set = {r.id for r in spec.roles}
    trans_map = {t.id: t for t in spec.transitions}
    trans = trans_map.get(transition_id or "")

    role_known = z3.Bool("rbac_role_known")
    trans_known = z3.Bool("rbac_trans_known")
    role_allowed = z3.Bool("rbac_role_allowed")

    is_role_ok = role is not None and role in role_set
    is_trans_ok = trans is not None
    is_allowed = is_trans_ok and is_role_ok and (
        role in (trans.allowed_roles if trans is not None else [])
    )

    solver.add(role_known == z3.BoolVal(is_role_ok))
    solver.add(trans_known == z3.BoolVal(is_trans_ok))
    solver.add(role_allowed == z3.BoolVal(is_allowed))

    label = f"INT-INV-02:rbac_denied:{role}:{transition_id}"
    solver.assert_and_track(
        z3.And(role_known, trans_known, role_allowed),
        label,
    )

    if solver.check() == z3.sat:
        return [], []

    cores = [str(atom) for atom in solver.unsat_core()]
    violations = [
        f"INT-INV-02 RBAC denied role='{role}' on '{transition_id}'."
    ]
    return cores, violations


def verify_vacancy_workflow_z3(
    spec: VacancyWorkflowSpec,
    *,
    max_depth: int = 8,
    role: str | None = None,
    transition_id: str | None = None,
) -> PipelineVerificationResult:
    """Verify INT-INV-01..03 on a vacancy workflow using Z3 unsat cores."""
    checked = ["INT-INV-01", "INT-INV-02", "INT-INV-03"]
    cores: list[str] = []
    violations: list[str] = []

    reach_cores, reach_viol = _check_reachability_z3(spec, max_depth)
    cores.extend(reach_cores)
    violations.extend(reach_viol)

    term_cores, term_viol = _check_terminal_lock_z3(spec)
    cores.extend(term_cores)
    violations.extend(term_viol)

    rbac_cores, rbac_viol = _check_rbac_z3(
        spec, role=role, transition_id=transition_id
    )
    cores.extend(rbac_cores)
    violations.extend(rbac_viol)

    return PipelineVerificationResult(
        sat=len(cores) == 0,
        unsat_cores=cores,
        violations=violations,
        checked_invariants=checked,
    )


def build_cv_polish_draft(
    vacancy: VacancyRecord,
    umbrella_cv: UmbrellaCvProfile,
) -> CvPolishDraft:
    """Build a deterministic grounded CV polish draft with zero LLM calls."""
    verified_set = set(umbrella_cv.verified_skills)
    required_set = set(vacancy.required_skills)

    matched = sorted(required_set & verified_set)
    missing = sorted(required_set - verified_set)
    if matched:
        claimed = list(matched)
    else:
        claimed = [sorted(verified_set)[0]]

    bullets: list[str] = []
    if matched:
        bullets.append(
            f"Grounded {vacancy.title} skills: {', '.join(matched)}."
        )
    else:
        bullets.append(
            f"Transferable {vacancy.title} skills: {', '.join(claimed)}."
        )
    if missing:
        bullets.append(
            f"Disclosed skill gaps for {vacancy.company}: "
            f"{', '.join(missing)}."
        )
    else:
        bullets.append(
            f"Full umbrella CV coverage for {vacancy.company}."
        )

    return CvPolishDraft(
        vacancy_id=vacancy.vacancy_id,
        claimed_skills=claimed,
        matched_skills=matched,
        missing_skills=missing,
        summary_bullets=bullets,
    )


def verify_cv_polish_draft_z3(
    draft: CvPolishDraft,
    vacancy: VacancyRecord,
    umbrella_cv: UmbrellaCvProfile,
) -> SkillGapPolishResult:
    """Prove INT-INV-04 CV claim grounding and skill-gap honesty via Z3."""
    solver = z3.Solver()
    solver.set("unsat_core", True)

    verified_set = set(umbrella_cv.verified_skills)
    required_set = set(vacancy.required_skills)
    missing_set = set(draft.missing_skills)

    unverified_claims: list[str] = []
    undisclosed_gaps: list[str] = []
    violations: list[str] = []

    vac_match = z3.Bool("cv_vacancy_id_match")
    solver.add(vac_match == z3.BoolVal(draft.vacancy_id == vacancy.vacancy_id))
    solver.assert_and_track(
        vac_match,
        f"INT-INV-04:vacancy_mismatch:{draft.vacancy_id}",
    )
    if draft.vacancy_id != vacancy.vacancy_id:
        violations.append(
            f"Draft vacancy_id '{draft.vacancy_id}' != '{vacancy.vacancy_id}'."
        )

    for idx, skill in enumerate(draft.claimed_skills):
        is_ver = skill in verified_set
        var = z3.Bool(f"claim_verified_{idx}")
        solver.add(var == z3.BoolVal(is_ver))
        solver.assert_and_track(
            var, f"INT-INV-04:unverified_claim:{skill}"
        )
        if not is_ver:
            unverified_claims.append(skill)
            violations.append(f"Unverified claimed skill: {skill}")

    for idx, skill in enumerate(draft.matched_skills):
        is_ok = skill in verified_set and skill in required_set
        var = z3.Bool(f"matched_valid_{idx}")
        solver.add(var == z3.BoolVal(is_ok))
        solver.assert_and_track(
            var, f"INT-INV-04:invalid_matched_skill:{skill}"
        )
        if not is_ok:
            violations.append(f"Invalid matched skill: {skill}")

    true_gaps = sorted(required_set - verified_set)
    for idx, gap in enumerate(true_gaps):
        disclosed = gap in missing_set
        var = z3.Bool(f"gap_disclosed_{idx}")
        solver.add(var == z3.BoolVal(disclosed))
        solver.assert_and_track(
            var, f"INT-INV-04:undisclosed_gap:{gap}"
        )
        if not disclosed:
            undisclosed_gaps.append(gap)
            violations.append(f"Undisclosed required skill gap: {gap}")

    if solver.check() == z3.sat:
        return SkillGapPolishResult(
            sat=True,
            unverified_claims=[],
            undisclosed_gaps=[],
            unsat_cores=[],
            violations=[],
        )

    cores = [str(atom) for atom in solver.unsat_core()]
    return SkillGapPolishResult(
        sat=False,
        unverified_claims=unverified_claims,
        undisclosed_gaps=undisclosed_gaps,
        unsat_cores=cores,
        violations=violations,
    )
