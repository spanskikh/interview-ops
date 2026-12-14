# Architecture & Formal Verification Design — `interview-ops` (`v1.0.0`)

Domain-level architecture for grounded hybrid RAG (`InMemoryHybridEngine` offline / `PostgreSQL + pgvector` + `GIN tsvector` RRF live) coupled with symbolic Z3 Single Source of Truth (SSOT) verification, `unsat_core()` diagnostics, and fail-closed CEGIS synthesis. Part of the [`spanskikh/spanskikh`](https://github.com/spanskikh/spanskikh) neuro-symbolic cluster.

## 1. Hybrid Retrieval & Symbolic Verification Flow

```mermaid
flowchart LR
    JD[Target Job Description] --> RETR[Hybrid RRF k=60: InMemoryHybridEngine or PgHybridStore]
    RETR --> SSOT[(SSOT Experience Records)]
    SSOT -->|Top-K Grounded Records| GEN[Generator: MockTransport offline or Ollama live]
    GEN -->|TailoredAnswerProposal + Pydantic v2| LEX[Lexical Guard: SSOT + JD + CANONICAL_TECH_LEXICON]
    LEX -->|Skills + Hyphenated Compounds + 1900-2099 Years| Z3{Z3 Solver assert_and_track + unsat_core}
    Z3 -->|SAT: Grounded Claims + Honest Gaps| OUT[Verified Output]
    Z3 -->|UNSAT: Indexed unsat_core Feedback| GEN
    Z3 -->|UNSAT after max_iters| FAIL[Fail-Closed MCP: proposal = null]
```

## 2. Architecture Decision Records (ADR)

- **ADR-INT-001 (Hybrid RRF with Offline/Live Parity & DuckDB Telemetry):** Live retrieval (`PgHybridStore`) combines dense cosine similarity (`pgvector`, 768-d `nomic-embed-text`) with lexical `ts_rank_cd` (`GIN tsvector`) via Reciprocal Rank Fusion (`k=60`) so exact tool names (`Z3`, `DuckDB`, `FastMCP`) are never lost to semantic smoothing. `InMemoryHybridEngine` mirrors RRF (`k=60`) semantics offline for deterministic CI and `--offline-demo` (`FEAT-011`), while `DuckDB` (`persist_benchmark_report`) stores IR telemetry rows in `rag_benchmarks`.
- **ADR-INT-002 (Lexical Anti-Hallucination Guard — `CR-003`, `BUG-007`, `BUG-012`):** `extract_mentioned_skills` checks `bullet_text` against `strict_skill_vocab` (candidate SSOT skills + `missing_required_skills` + `CANONICAL_TECH_LEXICON`) unioned with non-stopword `job_description` tokens (`extract_job_description_tokens`). Removing `-` from the lookaround boundaries catches hyphenated compounds (`Kubernetes-based`, `Terraform-managed`, `multi-Kubernetes`), while longest-match span suppression protects multi-word and hyphenated lexicon skills (`Selenium Grid`, `scikit-learn`). `extract_mentioned_years` uses `\b(19\d\d|20\d\d)\b` to catch out-of-window forged years (`1975`, `2045`).
- **ADR-INT-003 (Genuine Z3 `unsat_core()` & Fail-Closed MCP Contract — `BUG-007`, `BUG-012`):** `Pydantic v2` enforces `start_year <= end_year` at the contract boundary (`ExperienceRecord`, `ResumeClaim`). `verify_against_ssot` runs `z3.Solver()` with `unsat_core=True` and loop-indexed tracking labels (`claim_{idx}_claimed_skill_{slug}_{s_idx}`, `claim_{idx}_bullet_skill_{slug}_{t_idx}`, `claim_{idx}_bullet_year_{yr}_{y_idx}`) so distinct skills sharing a slug (`C++` and `C#`) never collide in `assert_and_track()`. Missing job requirements must be reported in `missing_required_skills`, and `server.py::generate_verified_cv_claims` returns `"proposal": None` whenever `not res.converged`.
- **ADR-INT-004 (PEP 517 Packaging & Hardened Standalone Container — `FEAT-011`, `CAPA-015`):** `pyproject.toml` declares PEP 517 `setuptools` `src/` discovery; `Dockerfile` builds on public `python:3.12-slim` as non-root `appuser` with full QA assets (`CHANGELOG.md`, `docs/`, `scripts/`, `.github/`) so container-native `ruff`/`mypy`/`pytest` passes without `.git`; `docker-compose.yml` uses named volumes (`rag_data`, `rag_pg_data`) and a `pg_isready` healthcheck for the optional `live` `pgvector` profile.
- **ADR-INT-005 (Manifest-Driven Cross-Cluster MCP Contract Parity — `CR-048`, `CAPA-020`):** `tests/test_sbom_and_contracts.py` consumes canonical sibling tool registries (`28` disjoint tools across `6` product/orchestrator repos including `telemetry-ops` and `logistics-ops` `v2.0.0`) and exact versions from sibling `../spanskikh/cluster_manifest.json` via stdlib `json`, with an embedded `28`-tool fallback snapshot for isolated single-repo CI and Docker runs (`CAPA-015`).

## 3. Trade-offs & Risk & Control Matrix

| Risk | Mitigation / Control | Verification Gate |
| :--- | :--- | :--- |
| **Skill Sneak-In & Hyphenated Bypass (`BUG-007`, `BUG-012`)** | `CANONICAL_TECH_LEXICON` + JD token extraction + hyphen-safe lookarounds with longest-match span suppression wired into Z3 `assert_and_track()`. | `tests/test_bug007_anti_hallucination.py` (unit + `Hypothesis` property tests) |
| **Z3 Tracking Label Collision (`BUG-012`)** | Loop-indexed Z3 tracking labels (`_{s_idx}` / `_{t_idx}` / `_{y_idx}`) prevent `Z3Exception` on simultaneous `C++` + `C#` claims. | `test_bug012_simultaneous_cpp_and_csharp_avoid_z3_label_collision` |
| **Unverified Proposal Exposure on Non-Convergence (`BUG-012`)** | `server.py::generate_verified_cv_claims` gates `"proposal"` on `res.converged and res.final_proposal`, returning `None` on `UNSAT` exhaustion. | `test_bug012_mcp_generate_verified_cv_claims_fails_closed` |
| **Timeline Inflation & Out-of-Window Years** | `Pydantic v2` `start_year <= end_year` validator + Z3 exact year bounds + widened `\b(19\d\d|20\d\d)\b` free-text year extractor. | `test_bug007_rejects_inverted_years_in_contracts`, `test_bug012_blocks_forged_years_outside_1980_2039_window` |
| **PII & Career History Privacy** | 100% local execution (offline `MockTransport` or local `Ollama` + loopback-bound `PostgreSQL`); zero external cloud LLM calls; automated path/secret scanner. | `tests/test_release_hygiene.py`, `tests/test_sbom_and_contracts.py` |
| **Offline vs. Live Mode Ambiguity** | `INTERVIEW_OPS_MODE` explicitly scoped to `cegis` CLI; `audit_cv_proposal` runs fully offline while live tools require `PostgreSQL` + `Ollama`. | `tests/test_mcp_contracts.py`, `README.md` |
