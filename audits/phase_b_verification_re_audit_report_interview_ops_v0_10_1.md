# Phase B Verification Re-Audit Report: `interview-ops` (`v0.10.1`, `7a7868b`)

## Executive Go / No-Go Verdict

| Dimension | Verdict | Critical | Major | Minor | Summary Basis |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Perspective 1: Prospective End-User / Integrator** | **CONDITIONAL GO** | 0 | 1 | 2 | Offline `--offline-demo` works cleanly with zero external services, but the documented Docker QA gate command fails due to missing files/git in `Dockerfile`, and custom SSOT ingestion is undocumented. |
| **Perspective 2: Staff AI QA Architect (`v1.0.0` Readiness)** | **NO-GO (Fix 3 Major)** | 0 | 2 | 3 | Genuine Z3 `unsat_core()`, strong `BUG-007` tests, zero Cyrillic/secret leaks, and honest `README.md` benchmarking; blocked from `v1.0.0` by hyphenated-skill bypass in `verifier.py` and factual drift in `docs/ENGINEERING_PROFILE.md`. |
| **Overall `v0.10.1` -> `v1.0.0` Gate** | **HOLD FOR 3 FIXES** | **0** | **3** | **5** | Zero Critical defects. Resolving the 3 Major blockers clears `v1.0.0` promotion. |

---

## Perspective 1: Prospective End-User / Integrator (Zero-Knowledge Onboarding)

### 1. The 30-Second Value Test (`README.md`)
- **Pass/Fail:** **Partial Pass.** `README.md` ("Business Overview") clearly defines the business problem (LLM resume hallucination, timeline inflation, skill blending) and the neuro-symbolic solution (Hybrid RRF + Z3 SMT + CEGIS).
- **Clarity Breakdown:**
  - `README.md` ("Standalone Quickstart & Offline Demo") shows only hardcoded demo commands (`--offline-demo` using `GOLDEN_SSOT_CORPUS`; `--live` using `seed_records` in `src/interview_ops/cegis.py`). It never shows how an integrator feeds their own SSOT experience JSON or custom job description into the pipeline.
  - `README.md` ("MCP Tools") lists `audit_cv_proposal(proposal_json, ssot_json, job_description="")` without a concrete input -> output JSON payload, and omits that `hybrid_search_ssot` and `generate_verified_cv_claims` require live `PostgreSQL` + `Ollama` regardless of `INTERVIEW_OPS_MODE`.

### 2. Clean-Slate Reproducibility & 3. Time-to-First-Demo
- **Verified Clean:** `Dockerfile` uses public `python:3.12-slim` with non-root `appuser`; `docker-compose.yml` uses public `pgvector/pgvector:pg16` under `profiles: ["live"]` with zero missing external networks.
- **Offline Demo (`--offline-demo`):** `docker compose build rag-qa && docker compose run --rm rag-qa` and local `PYTHONPATH=src .venv/bin/python -m interview_ops.cegis --offline-demo` execute cleanly without API keys, `Ollama`, or `PostgreSQL`.
- **Broken Command:** The documented Docker QA gate command in `README.md` (Option A) fails on a fresh machine (see Finding 1 below).

### Findings (Perspective 1)

- **[Severity: Major]**
- **Location:** `Dockerfile` (lines 7-10) and `README.md` (`Standalone Quickstart & Offline Demo -> Option A`)
- **Finding:** The documented container QA command (`docker compose run --rm rag-qa sh -c "ruff check src tests && mypy src tests --strict && pytest -v -m 'not integration'"`) fails inside the built image. `Dockerfile` only copies `pyproject.toml`, `README.md`, `src/`, and `tests/`, omitting `CHANGELOG.md`, `docs/`, `scripts/`, `.github/` (or `docs/ci/ci.yml`), and `.git/` (nor is `git` installed in `python:3.12-slim`). As a result, `tests/test_docs_quality.py::test_repository_documentation_passes_quality_gate` (`MISSING_REQUIRED_FILE`), `tests/test_release_hygiene.py` (`git ls-files` fails and `scripts/publish_to_github.sh` is missing), and `tests/test_run_logged.py` (`FileNotFoundError` on `scripts/run_logged.sh`) all fail.
- **Minimal Fix:** Copy `CHANGELOG.md`, `docs/`, and `scripts/` into `Dockerfile`, and skip or isolate `git ls-files` in `tests/test_release_hygiene.py` when `.git` is absent (or mount the repo directory for container QA runs and document that distinction in `README.md`).

- **[Severity: Minor]**
- **Location:** `README.md` (`Standalone Quickstart`, `Environment Variables`, `MCP Tools`) and `src/interview_ops/server.py` (`hybrid_search_ssot`, `generate_verified_cv_claims`)
- **Finding:** Three onboarding gaps degrade integrator clarity: (1) No concrete input/output JSON example shows how to pass custom SSOT records rather than hardcoded `GOLDEN_SSOT_CORPUS`; (2) `INTERVIEW_OPS_MODE=offline` only governs `interview_ops.cegis`, whereas `server.py` tools `hybrid_search_ssot` and `generate_verified_cv_claims` unconditionally call `PgHybridStore()` and `embed_text()` against live services; (3) the `POSTGRES_DSN` row in `README.md` omits the `docker-compose.yml` default (`postgres:5432`), unlike `OLLAMA_URL`.
- **Minimal Fix:** Add a minimal `audit_cv_proposal` JSON request/response snippet to `README.md`, state explicitly that `INTERVIEW_OPS_MODE` applies only to the `cegis` CLI (while `audit_cv_proposal` is the offline-capable MCP tool), and document both code and Compose defaults for `POSTGRES_DSN`.

- **[Severity: Minor]**
- **Location:** `pyproject.toml` (top-level metadata) and `docker-compose.yml` (`services.rag-qa.volumes`)
- **Finding:** `pyproject.toml` lacks an explicit `[build-system]` and `[tool.setuptools.packages.find]` (`where = ["src"]`) section, requiring `ENV PYTHONPATH=/app/src` in `Dockerfile` and `PYTHONPATH=src` in `README.md`. Additionally, mounting `- ./data:/app/data` in `docker-compose.yml` on Linux creates `./data` owned by `root:root` if absent, which prevents non-root `appuser` from writing `/app/data/rag_telemetry.duckdb` during live/benchmark persistence.
- **Minimal Fix:** Add `[build-system]` (`setuptools>=69`) and `[tool.setuptools.packages.find] where = ["src"]` to `pyproject.toml`, and switch `./data:/app/data` to a named Docker volume (or document `mkdir -p data` prior to live runs).

---

## Perspective 2: Senior Hiring Manager / Staff AI QA Architect (Technical Due Diligence)

### 1. Marketing-to-Code Drift & Honest Benchmarking
- **`README.md` & `CHANGELOG.md`:** Offline (`InMemoryHybridEngine` + `httpx.MockTransport`) vs. Live (`PgHybridStore` + `Ollama`) separation is explicit and transparent. `Z3` `unsat_core()` diagnostics in `src/interview_ops/verifier.py` use genuine `solver.set(unsat_core=True)` and `solver.assert_and_track(...)` with real Z3 Linear Integer Arithmetic for year bounds and tracked propositional atoms for company/skill invariants.
- **`docs/ENGINEERING_PROFILE.md`:** Contains concrete factual drift against `src/` and `tests/` (see Finding 3 below).

### 2. Anti-Hallucination & Contract Soundness
- **Verified Sound:**
  - Inverted dates (`start_year > end_year`) are rejected at the `Pydantic v2` boundary (`ExperienceRecord`, `ResumeClaim`) and in Z3 (`c_start <= c_end`).
  - Sentence-ending punctuation (`"Kubernetes."`, `"Terraform,"`) and multi-word SSOT skills (`"Selenium Grid"`) are handled correctly via negative lookahead `(?![a-z0-9_+#-]|\.[a-z0-9])` and longest-match span suppression.
  - Persistent `ValidationError` and persistent `UNSAT` in `cegis.py` return `converged=False`.
- **Broken / Weakened Paths:**
  - Hyphenated compound skill phrasing (`"Kubernetes-based"`, `"Terraform-managed"`, `"multi-Kubernetes"`) bypasses `extract_mentioned_skills` and passes as `SAT` (see Finding 2 below).
  - Duplicate Z3 tracking label collision on `_slug("c++")` == `_slug("c#")` == `"c"` (see Finding 4 below).
  - Unverified `last_proposal` is still returned inside `proposal` by `server.py::generate_verified_cv_claims` when `converged=False` (see Finding 5 below).

### 3. Test Suite Rigor & Repository Hygiene
- **Version Sync:** `pyproject.toml` (`0.10.1`) matches top `CHANGELOG.md` header (`## [0.10.1] - 2026-11-28`); zero duplicate release headers exist in `CHANGELOG.md`.
- **Cyrillic & Secrets Scan:** Zero literal Cyrillic characters across all `*.md` and `*.py` files (`tests/test_docs_quality.py` uses ASCII `\u04xx` escapes for negative counterexamples only). Zero secrets or real `/home/<user>/` paths leak in tracked files (minor regex username exposure noted in Finding 8).
- **Test Coverage:** `tests/test_bug007_anti_hallucination.py` exercises negative paths, `Hypothesis` fuzzing (40 date-order + 30 JD-skill examples), CEGIS fail-closed and repair paths, multi-word skills, and `audit_cv_proposal` JD forwarding. `tests/test_mcp_contracts.py` validates real `stdio` JSON-RPC discovery and contracts.

### Findings (Perspective 2)

- **[Severity: Major]**
- **Location:** `src/interview_ops/verifier.py` (`extract_mentioned_skills`)
- **Finding:** Unverified skills from `CANONICAL_TECH_LEXICON` or `job_description` can be sneaked into `bullet_text` by attaching a hyphenated modifier (e.g., `"Deployed Python apps on Kubernetes-based clusters using Terraform-managed infra"` or `"multi-Kubernetes"`). Because the boundary regex `(?<![a-z0-9_+#.-])` and `(?![a-z0-9_+#-]|\.[a-z0-9])` treats `-` as an internal word character, `"kubernetes"` and `"terraform"` fail to match and `verify_against_ssot()` returns `SAT`.
- **Minimal Fix:** Remove `-` from the lookbehind/lookahead boundary class (so hyphenated compounds like `Kubernetes-based` match `kubernetes`, while explicitly hyphenated lexicon entries such as `scikit-learn` remain protected by longest-match span suppression), and add regression tests for `"Kubernetes-based"` and `"Terraform-managed"` to `tests/test_bug007_anti_hallucination.py`.

- **[Severity: Major]**
- **Location:** `docs/ENGINEERING_PROFILE.md` (Sections 2 and 5)
- **Finding:** Multiple marketing-to-code inaccuracies contradict `src/` and `tests/`:
  1. Section 2 states `duckdb` "Stores chunked corpus, lexical/vector indices, and executes deterministic `RRF` ranking queries." In `src/interview_ops/benchmark.py`, `duckdb` only inserts telemetry rows into `rag_benchmarks`; RRF is implemented in `PgHybridStore` (`PostgreSQL + pgvector`, omitted from Section 2) and `InMemoryHybridEngine`.
  2. Section 2 names MCP tools `search_evidence` and `verify_claim`, which do not exist; `src/interview_ops/server.py` exposes `hybrid_search_ssot`, `generate_verified_cv_claims`, and `audit_cv_proposal`.
  3. Section 5 claims `p95 = 72.217 ms` measures "end-to-end hybrid `RRF` retrieval + `Z3` claim verification", whereas `tests/test_rrf_benchmark.py::test_live_pgvector_hybrid_rrf_benchmark` times only `store.hybrid_search()` using pre-computed embeddings and zero Z3 verification. Section 5 also cites stale `v0.6.0`/`v0.7.0` counts (`27 passed`, `14` files vs. `v0.10.1`'s `44 passed`, `16` files).
- **Minimal Fix:** Correct `docs/ENGINEERING_PROFILE.md` Section 2 (`duckdb` = telemetry persistence, add `pgvector` + `PgHybridStore`, fix MCP tool names) and Section 5 (scope `72.217 ms` accurately to `pgvector` hybrid RRF query latency with pre-computed embeddings, and update `v0.10.1` suite counts).

- **[Severity: Minor]**
- **Location:** `src/interview_ops/verifier.py` (`_slug`, `verify_against_ssot`)
- **Finding:** `_slug()` strips `+` and `#` (`_SLUG_RE = re.compile(r"[^a-z0-9_]+")`), causing distinct skills in `CANONICAL_TECH_LEXICON` such as `"c++"` and `"c#"` to map to the identical Z3 tracking label `claim_{idx}_bullet_skill_c` (or `claim_{idx}_claimed_skill_c`). If a single claim references both `"C++"` and `"C#"`, `solver.assert_and_track()` receives a duplicate tracking label. Additionally, `_YEAR_RE` (`19[89]\d|20[0-3]\d`) ignores out-of-window forged years such as `1975` or `2045` in `bullet_text`.
- **Minimal Fix:** Include the loop index in skill tracking labels (e.g., `f"claim_{idx}_bullet_skill_{_slug(norm_skill)}_{t_idx}"`, matching `claim_{idx}_bullet_year_{yr}_{y_idx}`), and widen `_YEAR_RE` to `\b(19\d\d|20\d\d)\b` to catch forged years outside `1980-2039`.

- **[Severity: Minor]**
- **Location:** `src/interview_ops/cegis.py` (`run_grounded_cv_cegis`) and `src/interview_ops/server.py` (`generate_verified_cv_claims`)
- **Finding:** When CEGIS exhausts `max_iters` on persistent `UNSAT`, `run_grounded_cv_cegis` still returns `final_proposal=last_proposal`, and `server.py::generate_verified_cv_claims` exposes that rejected proposal under `"proposal"`. A caller inspecting `"proposal"` without checking `"converged"` can consume hallucinated claims.
- **Minimal Fix:** Gate `"proposal"` in `server.py::generate_verified_cv_claims` on `res.converged` (`res.final_proposal.model_dump() if (res.converged and res.final_proposal) else None`) so non-converged runs strictly fail closed at the MCP boundary.

- **[Severity: Minor]**
- **Location:** `tests/test_release_hygiene.py` (`FORBIDDEN_PATTERNS`) and `docs/ARCHITECTURE.md` (Sections 1-3)
- **Finding:** `tests/test_release_hygiene.py` hardcodes the author's local username in `FORBIDDEN_PATTERNS` (`r"/home/" r"serg(?:/|\b)"`) instead of matching generic `/home/<user>/` paths. In addition, `docs/ARCHITECTURE.md` lags behind `v0.10.1` (still references only `CR-003` and `hippo`/`rhino` SSH-tunnel topology, omitting `BUG-007` canonical lexicon + JD token extraction, Z3 `unsat_core()`, and `FEAT-011` offline mode).
- **Minimal Fix:** Replace the username-specific regex with generic `r"/home/[a-zA-Z0-9._-]+/"` in `tests/test_release_hygiene.py` and update `docs/ARCHITECTURE.md` to reflect `v0.10.1`.

---

## Top-3 Blockers & `v1.0.0` Readiness Verdict

| Priority | Severity | Blocker | Resolution Required for `v1.0.0` |
| :---: | :---: | :--- | :--- |
| **1** | **Major** | **Hyphenated-skill anti-hallucination bypass** (`src/interview_ops/verifier.py::extract_mentioned_skills`) | Remove `-` from lookaround boundaries so `"Kubernetes-based"` / `"Terraform-managed"` trigger `UNSAT`, with regression tests. |
| **2** | **Major** | **Broken documented Docker QA gate** (`Dockerfile` + `README.md` Option A) | Include `CHANGELOG.md`, `docs/`, `scripts/` in Docker image and handle missing `.git` cleanly so `docker compose run --rm rag-qa sh -c "... pytest -v -m 'not integration'"` passes out-of-the-box. |
| **3** | **Major** | **Factual/benchmark drift in `docs/ENGINEERING_PROFILE.md`** (Sections 2 & 5) | Fix `duckdb` vs `pgvector` role, actual MCP tool names, and scope of the `72.217 ms` `p95` metric (RRF query latency only, excluding Z3/embeddings). |

**`v1.0.0` Readiness Verdict:** **NO-GO until the 3 Major blockers above are closed.** Core symbolic verification (`Z3` + `unsat_core()`), `Pydantic v2` date invariants, standalone `--offline-demo`, `Hypothesis` property coverage, and repository hygiene (`0` Cyrillic, `0` secrets, `0` duplicate changelog headers) are solid; fixing these 3 items will make `v1.0.0` clean for public release.