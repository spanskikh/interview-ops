# interview-ops — Grounded Hybrid RAG & Z3 Fact-Checker

> **Change Management:** See [`CHANGELOG.md`](CHANGELOG.md) for formal Change Requests (`CR`), defect fixes (`BUG-007`, `BUG-012`), and QA verification evidence.

## Business Overview

**Problem:** Generative AI resume and interview assistants routinely fabricate unverified skills from job descriptions, inflate employment timelines, or blend competencies across unrelated roles. In regulated engineering and enterprise recruiting workflows, a single ungrounded technical claim creates reputational, audit, and compliance liability.

**Solution:** `interview-ops` is a neuro-symbolic CV and technical-answer verification pipeline that grounds every generated claim against a structured Single Source of Truth (SSOT) experience store. It pairs **Hybrid Information Retrieval** (dense embeddings + lexical `BM25`/`tsvector` fused via Reciprocal Rank Fusion `k=60`) with a deterministic **Z3 SMT Fact-Checker** (`z3-solver` + `Pydantic v2`) and a bounded **CEGIS** self-correction loop.

Every candidate claim is formally checked against SSOT facts before emission:
- **Referential Grounding:** Every `ResumeClaim` must reference an existing `source_record_id` in the retrieved SSOT.
- **Chronological & Entity Lock:** `start_year <= end_year` is enforced by `Pydantic v2` model validators, and Z3 proves exact `company`, `start_year`, `end_year`, and free-text 4-digit calendar year bounds (`1900-2099`).
- **Anti-Hallucination Skill Guard (`BUG-007`, `BUG-012`):** Z3 verifies both structured `claimed_skills` and free-text `bullet_text` entities—including hyphenated compounds such as `Kubernetes-based`, `Terraform-managed`, and `multi-Kubernetes` while preserving explicitly hyphenated lexicon entries (`scikit-learn`) via longest-match span suppression—against candidate SSOT skills, a canonical technical lexicon, and tokens extracted from `job_description`. Unverified job requirements must be reported honestly in `missing_required_skills` rather than sneaked into experience bullets.
- **Real Z3 `unsat_core()` Diagnostics & Fail-Closed MCP Output:** Every `UNSAT` verdict extracts unique indexed Z3 `unsat_core()` assertion labels (preventing `_slug` collisions such as `C++` vs `C#`) to drive deterministic CEGIS feedback. When CEGIS does not converge (`converged=false`), `generate_verified_cv_claims` strictly fails closed with `"proposal": null`.

> Part of the [`spanskikh/spanskikh`](https://github.com/spanskikh/spanskikh) neuro-symbolic cluster. See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) for system design and ADRs, and [`docs/ENGINEERING_PROFILE.md`](docs/ENGINEERING_PROFILE.md) for the standardized 5-section engineering dossier.

## Goal-Traceability Matrix

| Explicit Business & Technical Goals | Implicit Constraints & Non-Claims | Success Criteria (Exit Gates) | Risks & Mitigations | Tests & Metrics |
| :--- | :--- | :--- | :--- | :--- |
| **Stop LLM resume/RFP skill & timeline hallucinations** for recruiting, compliance, and technical-screening teams by grounding every claim against SSOT experience records with Hybrid RRF (`k=60`) and `Z3` `unsat_core()` proofs. | **100% local-first execution** (offline `InMemoryHybridEngine` or local `PostgreSQL + pgvector` + `Ollama`, zero paid cloud APIs). **Non-Claims:** offline `MockTransport` proves Z3/contract soundness (not live LLM reasoning); live `p95` measures query latency on pre-computed embeddings; GDPR operational workflows (retention/erasure/DPIA) remain operator duties. | `Recall@3 >= 0.90` (verified `0.9375`), `MRR >= 0.85` (verified `1.0000`), `p95 < 150 ms` (verified `75.41 ms` on `v0.10.2` live `pgvector`), `0` false `SAT` on hyphenated/forged claims, fail-closed `"proposal": null` on non-convergence, `0` `ruff`/`mypy --strict` errors. | **Hyphenated skill sneak-in** -> hyphen-safe boundary guard + longest-match span suppression + Z3; **Z3 slug collisions (`C++`/`C#`)** -> loop-indexed tracking labels; **Timeline fabrication** -> Pydantic `start_year <= end_year` + `1900-2099` year bounds; **Unconverged output leak** -> fail-closed `proposal=None`. | `51` offline + `2/2` live tests (`tests/test_rrf_benchmark.py`, `test_bug007_anti_hallucination.py`, `test_bullet_entity_guard.py`, `test_fact_checker.py`, `test_mcp_contracts.py`), `Hypothesis` fuzzing, `16` `--strict` mypy files. |

## External Demo Scenarios

### Demo Track A: Business / Hiring Manager

**Goal (60 seconds, zero paid API keys or database setup):** See how the fact-checker catches a hallucinated resume skill hidden inside realistic marketing prose and forces an honest skill-gap disclosure instead of emitting fabricated credentials.

1. **What fails without this gate:** An AI resume or RFP tailoring assistant reads a job posting asking for Kubernetes and quietly inserts `"Kubernetes-based clusters"` into a candidate's experience bullet—creating compliance and audit liability during technical screening.
2. **Run one self-contained offline check:** Execute `docker compose run --rm rag-qa` (or `.venv/bin/python -m interview_ops.cegis --offline-demo`).
3. **Inspect deterministic business evidence:** Iteration 1 catches the unverified `"Kubernetes"` skill (`Verdict: UNSAT`, with exact solver diagnostic `claim_0_bullet_skill_kubernetes_0`). Iteration 2 strips the fabricated claim, approves the grounded career summary (`Final Verdict: SAT`), and moves `"Kubernetes"` into `Honest Skill Gaps`—delivering auditable anti-hallucination protection locally with zero API fees.

### Demo Track B: Technical / Systems Architect

Reproduce offline Hybrid RRF retrieval, Z3 `unsat_core()` anti-hallucination verification on custom SSOT JSON, and the full static/property/MCP verification suite:

```bash
# 1. Run standalone offline Hybrid RRF + Z3 CEGIS demo
.venv/bin/python -m interview_ops.cegis --offline-demo

# 2. Audit a custom hyphenated-skill sneak-in payload directly via Z3 verifier
PYTHONPATH=src .venv/bin/python -c '
from interview_ops.models import ExperienceRecord, ResumeClaim, TailoredAnswerProposal
from interview_ops.verifier import verify_against_ssot
ssot = [ExperienceRecord(record_id="exp_1", company="Acme", role="QA Lead",
    start_year=2023, end_year=2025, skills=["Python", "DuckDB"], summary="Data QA")]
prop = TailoredAnswerProposal(target_role="Senior QA", missing_required_skills=[],
    claims=[ResumeClaim(source_record_id="exp_1", company="Acme", start_year=2023,
        end_year=2025, claimed_skills=["Python"],
        bullet_text="Built Python pipelines on Kubernetes-based clusters.")])
print(verify_against_ssot(prop, ssot, job_description="Python and Kubernetes").model_dump_json(indent=2))
'

# 3. Run full offline lint, strict typing, IR benchmark, Hypothesis & MCP contract suite
.venv/bin/ruff check src tests && .venv/bin/mypy src tests --strict && .venv/bin/pytest -v -m "not integration"
```

## Architecture

```mermaid
flowchart LR
    JD[Target Job Description] --> EMB[Embeddings / Hybrid RRF]
    EMB --> STORE[(SSOT Store: In-Memory or PostgreSQL + pgvector)]
    STORE -->|Hybrid RRF Top-K SSOT| GEN[Proposal Generator: MockTransport or Ollama]
    GEN -->|TailoredAnswerProposal| LEX[Lexical Guard: SSOT + JD + Tech Lexicon]
    LEX --> Z3{Z3 SSOT Fact-Checker + unsat_core}
    Z3 -->|UNSAT: Skill / Year / Entity Drift| GEN
    Z3 -->|SAT: Grounded Claims + Honest Gaps| OUT[Verified Output]
```

## Execution Modes: Offline / Mock-Transport vs. Live LLM

`interview-ops` explicitly separates deterministic offline verification from live LLM/database integration runs:

| Mode | Retrieval Backend | LLM Transport | External Services Required | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **Offline Demo, `audit_cv_proposal` & CI** (`--offline-demo`, `pytest -m "not integration"`) | `InMemoryHybridEngine` (`GOLDEN_SSOT_CORPUS`, `DuckDB` telemetry) | `httpx.MockTransport` (scripted deterministic responses) | **None** (zero API keys, zero DB, zero Ollama) | Reproducible CI verification, Z3 `SAT`/`UNSAT` + `unsat_core()` proof checks, `Hypothesis` property tests, custom JSON auditing via `audit_cv_proposal`, standalone onboarding (`FEAT-011`). |
| **Live LLM & `pgvector` Cluster** (`--live`, `pytest -m integration`) | `PostgreSQL` + `pgvector` (`PgHybridStore`, cosine + `GIN tsvector` RRF) | Local `Ollama` (`qwen2.5-coder:7b` + `nomic-embed-text`) | Local `PostgreSQL` + `Ollama` | Live `pgvector` hybrid RRF query benchmark with pre-computed embeddings (`Recall@3 = 0.9375`, `MRR = 1.0000`, `v0.10.2` live `p95 = 75.41 ms`, prior `72.217 ms`, gate `< 150 ms`) and live CEGIS generation. |

> **Benchmark Transparency:** Offline tests verify Z3 solver soundness, `Hypothesis` invariants, `FastMCP` `stdio` contracts, and `InMemoryHybridEngine` RRF logic using `httpx.MockTransport` — they do not measure live LLM reasoning quality. The live `p95 = 75.41 ms` figure (`v0.10.2`, prior run `72.217 ms`) measures `PgHybridStore.hybrid_search()` query latency over pre-computed embeddings (`test_live_pgvector_hybrid_rrf_benchmark`), excluding Ollama embedding generation and Z3 verification.

## Standalone Quickstart & Offline Demo (`FEAT-011`)

No paid API keys, `.env` file, or external Docker network are required.

### Option A: Standalone Docker (recommended)

```bash
docker compose build rag-qa
docker compose run --rm rag-qa
```

Run the full offline QA gate inside the container:

```bash
docker compose run --rm rag-qa sh -c \
  "ruff check src tests && mypy src tests --strict && pytest -v -m 'not integration'"
```

### Option B: Local Python 3.12+ Virtual Environment

```bash
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"
.venv/bin/python -m interview_ops.cegis --offline-demo
```

Sample offline demo output (`MockTransport` + `InMemoryHybridEngine`, real Z3 `unsat_core()`):

```text
[OFFLINE DEMO] Mode: MockTransport + InMemoryHybridEngine (no live LLM)
Offline Hybrid RRF Top-2 from GOLDEN_SSOT_CORPUS:
  - exp_infineon_2023 (Infineon Technologies) RRF=0.0325
  - exp_aiqa_2026 (Independent AI QA Lab) RRF=0.0325
CEGIS Converged: True in 2 iter(s)
  Iter 1 Verdict: UNSAT | Z3 unsat_core=['claim_0_bullet_skill_kubernetes_0']
  Final Verdict:  SAT
  Verified Claims: ['exp_infineon_2023']
  Honest Skill Gaps: ['Kubernetes']
```

### Option C: Live Local Stack (`PostgreSQL + pgvector` + `Ollama`)

```bash
docker compose --profile live up -d postgres
INTERVIEW_OPS_MODE=live docker compose run --rm rag-qa python -m interview_ops.cegis --live
```

## Environment Variables

| Variable | Default | Description |
| :--- | :--- | :--- |
| `INTERVIEW_OPS_MODE` | `offline` | Applies **only** to the `interview_ops.cegis` CLI (`offline` for standalone `MockTransport` demo; `live` for `Ollama` + `PostgreSQL`). For MCP tools, `audit_cv_proposal` runs fully offline while `hybrid_search_ssot` and `generate_verified_cv_claims` always connect to live `PostgreSQL` + `Ollama`. |
| `OLLAMA_URL` (`OLLAMA_BASE_URL` fallback) | `http://host.docker.internal:11434` (compose) / `http://127.0.0.1:11434` (code) | Base URL of the local `Ollama` API used in live mode (`embed_text`, `/api/chat`, and doc judge). |
| `CHAT_MODEL` | `qwen2.5-coder:7b` | Local `Ollama` generative model used for live CEGIS claim synthesis. |
| `EMBED_MODEL` | `nomic-embed-text` | Local `Ollama` 768-d embedding model used for live `pgvector` indexing and search. |
| `POSTGRES_DSN` | `postgresql://dev:dev@postgres:5432/interview_ops` (compose) / `postgresql://dev:dev@host.docker.internal:15432/interview_ops` (code) | PostgreSQL + `pgvector` connection string for `PgHybridStore`. |
| `AUDIT_DB_PATH` | `/app/data/rag_telemetry.duckdb` | Local `DuckDB` file path for persisting `rag_benchmarks` IR telemetry (backed by the named Docker volume `rag_data` in Compose). |

## MCP Tools (`FastMCP` / `stdio`)

Start the MCP server over `stdio`:

```bash
.venv/bin/python -m interview_ops.server
```

Exposed tools:
- `audit_cv_proposal(proposal_json, ssot_json, job_description="")` — **Offline-capable** standalone deterministic Z3 audit (with `unsat_core` diagnostics) of custom resume claims against custom SSOT experience records and job description vocabulary. Requires zero external services.
- `hybrid_search_ssot(query, top_k=3)` — **Live service required** (`PostgreSQL + pgvector` + `Ollama`). Hybrid RRF search (`pgvector` cosine + `ts_rank_cd`) over SSOT experience records.
- `generate_verified_cv_claims(job_description, top_k=3, max_iters=4)` — **Live service required** (`PostgreSQL + pgvector` + `Ollama`). Retrieves relevant SSOT experience and synthesizes Z3-verified CV claims via bounded CEGIS; fails closed (`"proposal": null`) whenever `converged=false`.

### Custom SSOT Example (`audit_cv_proposal` JSON Request -> Response)

Integrators can audit arbitrary candidate SSOT records and generated CV proposals offline via `audit_cv_proposal`:

**Request payload:**

```json
{
  "job_description": "Senior Data QA Engineer: Python, DuckDB, and Kubernetes.",
  "ssot_json": [
    {
      "record_id": "exp_acme_2025",
      "company": "Acme Analytics",
      "role": "Lead Data QA Engineer",
      "start_year": 2023,
      "end_year": 2025,
      "skills": ["Python", "DuckDB", "PyTest"],
      "summary": "Built deterministic Python and DuckDB validation suites."
    }
  ],
  "proposal_json": {
    "target_role": "Senior Data QA Engineer",
    "claims": [
      {
        "source_record_id": "exp_acme_2025",
        "company": "Acme Analytics",
        "start_year": 2023,
        "end_year": 2025,
        "claimed_skills": ["Python", "DuckDB"],
        "bullet_text": "Built Python and DuckDB suites on Kubernetes-based clusters."
      }
    ],
    "missing_required_skills": []
  }
}
```

**Deterministic Z3 response (`UNSAT` with `unsat_core`):**

```json
{
  "status": "UNSAT",
  "verified_claims": 1,
  "violations": [
    "Claim[0] (exp_acme_2025): unverified skill(s) ['kubernetes'] sneaked into bullet_text (allowed: ['Python', 'DuckDB', 'PyTest'])"
  ],
  "unsat_core": [
    "claim_0_bullet_skill_kubernetes_1"
  ]
}
```

Removing the ungrounded `"Kubernetes-based"` phrase and moving `"Kubernetes"` into `"missing_required_skills": ["Kubernetes"]` yields `{"status": "SAT", "verified_claims": 1, "violations": [], "unsat_core": []}`.

## Cluster Governance & Release Process (Single Source of Truth)

Cluster-wide engineering standards, release roadmaps, and CAPA records are maintained centrally in [`spanskikh/spanskikh`](https://github.com/spanskikh/spanskikh) (`CAPA-004` / `CR-020`):
- [Engineering & AI-Assisted Development Process (`DEVPROCESS.md`)](https://github.com/spanskikh/spanskikh/blob/main/DEVPROCESS.md)
- [Cluster Release Roadmap (`RELEASES.md`)](https://github.com/spanskikh/spanskikh/blob/main/RELEASES.md)
- [Defects & CAPA Registry (`docs/DEFECTS_AND_CAPA.md`)](https://github.com/spanskikh/spanskikh/blob/main/docs/DEFECTS_AND_CAPA.md)
- [Release Retrospectives & Refinements (`docs/releases/`)](https://github.com/spanskikh/spanskikh/tree/main/docs/releases)
