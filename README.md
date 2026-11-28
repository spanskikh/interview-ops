# interview-ops — Grounded Hybrid RAG & Z3 Fact-Checker

> **Change Management:** See [`CHANGELOG.md`](CHANGELOG.md) for formal Change Requests (`CR`), defect fixes (`BUG-007`), and QA verification evidence.

## Business Overview

**Problem:** Generative AI resume and interview assistants routinely fabricate unverified skills from job descriptions, inflate employment timelines, or blend competencies across unrelated roles. In regulated engineering and enterprise recruiting workflows, a single ungrounded technical claim creates reputational, audit, and compliance liability.

**Solution:** `interview-ops` is a neuro-symbolic CV and technical-answer verification pipeline that grounds every generated claim against a structured Single Source of Truth (SSOT) experience store. It pairs **Hybrid Information Retrieval** (dense embeddings + lexical `BM25`/`tsvector` fused via Reciprocal Rank Fusion `k=60`) with a deterministic **Z3 SMT Fact-Checker** (`z3-solver` + `Pydantic v2`) and a bounded **CEGIS** self-correction loop.

Every candidate claim is formally checked against SSOT facts before emission:
- **Referential Grounding:** Every `ResumeClaim` must reference an existing `source_record_id` in the retrieved SSOT.
- **Chronological & Entity Lock:** `start_year <= end_year` is enforced by `Pydantic v2` model validators, and Z3 proves exact `company`, `start_year`, `end_year`, and free-text calendar year bounds.
- **Anti-Hallucination Skill Guard (`BUG-007`):** Z3 verifies both structured `claimed_skills` and free-text `bullet_text` entities against candidate SSOT skills, a canonical technical lexicon, and tokens extracted from `job_description`. Unverified job requirements must be reported honestly in `missing_required_skills` rather than sneaked into experience bullets.
- **Real Z3 `unsat_core()` Diagnostics:** Every `UNSAT` verdict extracts tracked Z3 `unsat_core()` assertion labels to drive deterministic CEGIS feedback and auditable rejection records.

> Part of the [`spanskikh/spanskikh`](https://github.com/spanskikh/spanskikh) neuro-symbolic cluster. See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) for system design and ADRs, and [`docs/ENGINEERING_PROFILE.md`](docs/ENGINEERING_PROFILE.md) for the standardized 5-section engineering dossier.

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
| **Offline Demo & Unit/Property CI** (`--offline-demo`, `pytest -m "not integration"`) | `InMemoryHybridEngine` (`GOLDEN_SSOT_CORPUS`, `DuckDB` telemetry) | `httpx.MockTransport` (scripted deterministic responses) | **None** (zero API keys, zero DB, zero Ollama) | Reproducible CI verification, Z3 `SAT`/`UNSAT` + `unsat_core()` proof checks, `Hypothesis` property tests, standalone zero-knowledge onboarding (`FEAT-011`). |
| **Live LLM & `pgvector` Cluster** (`--live`, `pytest -m integration`) | `PostgreSQL` + `pgvector` (`PgHybridStore`, cosine + `GIN tsvector` RRF) | Local `Ollama` (`qwen2.5-coder:7b` + `nomic-embed-text`) | Local `PostgreSQL` + `Ollama` | End-to-end live embedding retrieval (`Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 72.217 ms`) and live CEGIS generation. |

> **Benchmark Transparency:** Offline tests verify Z3 solver soundness, `Hypothesis` invariants, `FastMCP` `stdio` contracts, and `InMemoryHybridEngine` RRF logic using `httpx.MockTransport` — they do not measure live LLM reasoning quality. Live LLM and `pgvector` metrics require running the `@pytest.mark.integration` suite against a real `Ollama` + `PostgreSQL` environment.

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
PYTHONPATH=src .venv/bin/python -m interview_ops.cegis --offline-demo
```

Sample offline demo output (`MockTransport` + `InMemoryHybridEngine`, real Z3 `unsat_core()`):

```text
[OFFLINE DEMO] Mode: MockTransport + InMemoryHybridEngine (no live LLM)
Offline Hybrid RRF Top-2 from GOLDEN_SSOT_CORPUS:
  - exp_infineon_2023 (Infineon Technologies) RRF=0.0325
  - exp_aiqa_2026 (Independent AI QA Lab) RRF=0.0325
CEGIS Converged: True in 2 iter(s)
  Iter 1 Verdict: UNSAT | Z3 unsat_core=['claim_0_bullet_skill_kubernetes']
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
| `INTERVIEW_OPS_MODE` | `offline` | Selects default CLI mode (`offline` for standalone `MockTransport` demo; `live` for `Ollama` + `PostgreSQL`). |
| `OLLAMA_URL` | `http://host.docker.internal:11434` (compose) / `http://ollama:11434` (code) | Base URL of the local `Ollama` API used in live mode (`embed_text` and `/api/chat`). |
| `CHAT_MODEL` | `qwen2.5-coder:7b` | Local `Ollama` generative model used for live CEGIS claim synthesis. |
| `EMBED_MODEL` | `nomic-embed-text` | Local `Ollama` 768-d embedding model used for live `pgvector` indexing and search. |
| `POSTGRES_DSN` | `postgresql://dev:dev@host.docker.internal:15432/interview_ops` | PostgreSQL + `pgvector` connection string for `PgHybridStore`. |
| `AUDIT_DB_PATH` | `/app/data/rag_telemetry.duckdb` | Local `DuckDB` file path for persisting `rag_benchmarks` IR telemetry. |

## MCP Tools (`FastMCP` / `stdio`)

Start the MCP server over `stdio`:

```bash
PYTHONPATH=src .venv/bin/python -m interview_ops.server
```

Exposed tools:
- `hybrid_search_ssot(query, top_k=3)` — Hybrid RRF search (`pgvector` cosine + `ts_rank_cd`) over SSOT experience records.
- `generate_verified_cv_claims(job_description, top_k=3, max_iters=4)` — Retrieves relevant SSOT experience and synthesizes Z3-verified CV claims via bounded CEGIS.
- `audit_cv_proposal(proposal_json, ssot_json, job_description="")` — Standalone deterministic Z3 audit (with `unsat_core` diagnostics) of generated resume claims against SSOT records and job description vocabulary.

## Cluster Governance & Release Process (Single Source of Truth)

Cluster-wide engineering standards, release roadmaps, and CAPA records are maintained centrally in [`spanskikh/spanskikh`](https://github.com/spanskikh/spanskikh) (`CAPA-004` / `CR-020`):
- [Engineering & AI-Assisted Development Process (`DEVPROCESS.md`)](https://github.com/spanskikh/spanskikh/blob/main/DEVPROCESS.md)
- [Cluster Release Roadmap (`RELEASES.md`)](https://github.com/spanskikh/spanskikh/blob/main/RELEASES.md)
- [Defects & CAPA Registry (`docs/DEFECTS_AND_CAPA.md`)](https://github.com/spanskikh/spanskikh/blob/main/docs/DEFECTS_AND_CAPA.md)
- [Release Retrospectives & Refinements (`docs/releases/`)](https://github.com/spanskikh/spanskikh/tree/main/docs/releases)
