# Engineering Profile — `interview-ops`

> **Architectural Role:** Grounded Hybrid RAG & `Z3` Factuality Guard (`C1` Maturity Tier, `v1.0.0`)

## 1. Concepts and Theories
- **Hybrid Lexical & Semantic Information Retrieval:** Combines sparse exact-term scoring (`GIN tsvector` / `ts_rank_cd` in PostgreSQL; token-overlap TF scoring in `InMemoryHybridEngine`) with dense semantic embeddings fused via **Reciprocal Rank Fusion (`RRF`)** (`score = sum(1 / (k + rank_i))`, `k=60`) to eliminate single-retriever blind spots.
- **Neuro-Symbolic Factuality & Temporal Gating:** Extracts structured claims (entities, roles, organizations, employment/project date intervals, skills, and free-text tokens including hyphenated compounds and `1900-2099` years) from candidate RAG answers and proves them in `Z3` with `unsat_core()` diagnostics against grounded SSOT records—blocking anachronisms, hallucinated employers, and unverified skill sneak-in (`BUG-007`, `BUG-012`).
- **CEGIS Answer Repair Loop (Fail-Closed):** When `Z3` flags an `UNSAT` claim (e.g., year mismatch, hyphenated skill sneak-in, or ungrounded entity), the tracked `unsat_core()` diagnostics and counterexamples feed back into constrained regeneration until all assertions hold or the MCP boundary fails closed (`"proposal": null`).
- **Deterministic IR Evaluation:** Benchmarks retrieval quality using standard Information Retrieval metrics (`Recall@3`, `MRR`, tail latency `p95`) over the curated 12-record / 16-query Golden Dataset (`GOLDEN_SSOT_CORPUS` / `GOLDEN_QUERIES`).

## 2. Frameworks and Libraries
| Layer | Technology | Version / Spec | Role in `interview-ops` |
| :--- | :--- | :--- | :--- |
| **Live Hybrid Retrieval Store** | `PostgreSQL` + `pgvector`, `psycopg[binary]` | `pg16`, `pgvector>=0.3.5`, `psycopg>=3.2.0` | Live SSOT storage (`PgHybridStore`), 768-d cosine similarity, `GIN tsvector` full-text index, and SQL `RRF` (`k=60`) ranking queries. |
| **Offline Retrieval & Telemetry** | `InMemoryHybridEngine`, `duckdb` | `duckdb>=1.1.0` | `InMemoryHybridEngine` mirrors RRF (`k=60`) offline for CI/`--offline-demo`; `duckdb` persists IR benchmark telemetry rows into `rag_benchmarks` (`persist_benchmark_report`). |
| **Formal Factuality Guard** | `z3-solver` | `>=4.13.0` | Proves company equality, `start_year <= end_year` and exact SSOT year bounds, structured/free-text skill grounding, and indexed `unsat_core()` diagnostics. |
| **Contracts & MCP Protocol** | `pydantic`, `fastmcp` | `>=2.9.0`, `>=2.0.0` | Strict `Pydantic v2` schemas (`ExperienceRecord`, `ResumeClaim`, `TailoredAnswerProposal`, `FactAuditVerdict`) and `FastMCP` `stdio` tools (`hybrid_search_ssot`, `generate_verified_cv_claims`, `audit_cv_proposal`). |
| **HTTP & QA Tooling** | `httpx`, `pytest`, `hypothesis`, `mypy`, `ruff` | Python `>=3.12` | Local `Ollama` / `httpx.MockTransport` transport, Golden IR benchmark suite, `Hypothesis` property tests, `--strict` typing (`16` files: `7` in `src/`, `9` in `tests/`). |

## 3. Dev Tools and Environment
- **Standalone Container & Local Dev:** Public `python:3.12-slim` Docker image running as non-root `appuser` with PEP 517 `setuptools` packaging, named Docker volumes (`rag_data`, `rag_pg_data`), and optional `pgvector/pgvector:pg16` (`profiles: ["live"]`, `pg_isready` healthcheck).
- **Distributed Local Cluster (Live Mode):** Calculate Linux Desktop (KDE, Kernel `6.18+`) across two Intel Core i5-9500 workstation nodes (`24 GiB` compute node + `16 GiB` storage node) with local `Ollama` (`qwen2.5-coder:7b` + `nomic-embed-text`, `seed=42`, `temperature=0.0`).
- **CI/CD & Artifact Verification:** GitHub Actions (`.github/workflows/ci.yml`) executing `ruff check src tests`, `mypy src tests --strict`, offline `pytest -v -m "not integration"`, and PEP 610-sanitized `CycloneDX` SBOM generation.

## 4. Processes and Procedures
- **Explicit Goals, Implicit Constraints & Non-Claims (`CAPA-018` / `FEAT-012`):** Eliminates ungrounded CV and technical-answer skill/date hallucinations via Hybrid RRF retrieval (`k=60`) + `Z3` `unsat_core()` SSOT verification under 100% local-first execution (zero paid cloud LLM APIs; loopback-bound `PostgreSQL` + `Ollama` in live mode). Explicit non-claims: offline `MockTransport` proves verifier soundness rather than live LLM reasoning accuracy, and GDPR operational duties (retention, erasure, DPIA) remain deploying-operator responsibilities.
- **Success Criteria, Risks & Mitigations:** Exit gates enforce `Recall@3 >= 0.90`, `MRR >= 0.85`, `p95 < 150 ms`, `0` false `SAT` on hyphenated/forged claims, and fail-closed `"proposal": null` on non-convergence. Key risks (hyphenated skill sneak-in, Z3 slug collisions on `C++`/`C#`, inverted/forged years, unconverged MCP leaks) are mitigated deterministically via hyphen-safe lexical span suppression, indexed Z3 tracking labels, Pydantic date validators, and fail-closed MCP gating (dual-audience demos in [`README.md`](../README.md)).
- **Golden Dataset IR Regression Gate:** Every change to retrieval scoring, `RRF` weighting, or `Z3` claim constraints is verified against deterministic query-relevance pairs (`Recall@3 >= 0.90`, `MRR >= 0.85`, `p95 < 150 ms`) before merge.
- **Strict Grounding & Fail-Closed Anti-Hallucination Policy:** Generated career/technical assertions cannot bypass `Z3` entity/skill/temporal verification; ungrounded claims (including hyphenated compounds like `Kubernetes-based`) trigger `UNSAT` rejection, and unconverged CEGIS runs emit `"proposal": null` at the MCP boundary.
- **Hygiene & Release Traceability:** Automated generic host-path and secret scanning (`tests/test_release_hygiene.py`, with non-git container fallback), full-tree `*.md` and `*.py` Cyrillic/placeholder checks (`tests/test_docs_quality.py`), and `CR-XXX`/`BUG-XXX`/`CAPA-XXX` changelog traceability linked to [`spanskikh/spanskikh`](https://github.com/spanskikh/spanskikh).

## 5. Test Approach, Tools, Environment & Metrics
- **Tests & Metrics — Verification Pyramid:**
  1. *Offline Retrieval Quality Benchmarks:* `InMemoryHybridEngine` `Recall@3`, `MRR`, and `p95` latency assertions over `GOLDEN_QUERIES` with `DuckDB` `rag_benchmarks` persistence (`tests/test_rrf_benchmark.py`).
  2. *Symbolic Fact-Checker & Property Tests:* Adversarial claim injection (swapped/inverted dates, forged `1975`/`2045` years, hyphenated compounds `Kubernetes-based`/`Terraform-managed`, simultaneous `C++` + `C#` claims, fail-closed MCP output) verified via Z3 `unsat_core()` + `Hypothesis` fuzzing (`tests/test_bug007_anti_hallucination.py`, `tests/test_bullet_entity_guard.py`, `tests/test_fact_checker.py`).
  3. *MCP `stdio`, SBOM & Hygiene Gates:* Real `mcp.client.stdio` JSON-RPC contract tests for `hybrid_search_ssot`, `generate_verified_cv_claims`, and `audit_cv_proposal` (`tests/test_mcp_contracts.py`), two-run `CycloneDX` SBOM reproducibility (`tests/test_sbom_and_contracts.py`), release hygiene, and documentation quality gates.
- **Empirical Verified Metrics (`v1.0.0`):**
  - **Live `pgvector` Hybrid RRF Benchmark (`@pytest.mark.integration`, `test_live_pgvector_hybrid_rrf_benchmark`):** `Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 75.41 ms` (`v0.10.2` live run; prior run `72.217 ms`, gate `< 150 ms`) — measured strictly on `PgHybridStore.hybrid_search()` query latency over pre-computed `nomic-embed-text` embeddings (excluding Ollama embedding generation and Z3 verification).
  - **Offline Fast Suite (`pytest -v -m "not integration"`):** `51 passed, 2 deselected` (using `InMemoryHybridEngine` and `httpx.MockTransport` — verifying solver/contract soundness, not live LLM reasoning quality).
  - **Static Analysis & Typing:** `ruff check src tests` (`0` errors), `mypy src tests --strict` (`Success: no issues found in 16 source files`, `7` in `src/`).
