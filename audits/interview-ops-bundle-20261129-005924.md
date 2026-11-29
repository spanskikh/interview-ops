# Repository Bundle: interview-ops (20261129-005924)

## Directory Tree
```text
.
./CHANGELOG.md
./docker-compose.yml
./Dockerfile
./.dockerignore
./docs
./docs/ARCHITECTURE.md
./docs/dev-log
./docs/dev-log/20261122-130500_cr-009_install-run-logged.sh
./docs/dev-log/20261122-130800_cr-009_enforce-release-retrospectives.py
./docs/dev-log/20261122-134200_v0.5.0_retro-refine-releases-gate.py
./docs/dev-log/20261122-142000_cr-013_devprocess-and-capa002.py
./docs/dev-log/20261122-152350_cr-010_mcp-stdio-contracts.py
./docs/dev-log/20261122-155247_cr-011_benchmark.py
./docs/dev-log/20261122-155247_cr-011_rag-store.py
./docs/dev-log/20261122-155247_cr-011_test-rrf-benchmark.py
./docs/dev-log/20261122-170306_cr-014_ci.yml
./docs/dev-log/20261122-170306_cr-014_publish-to-github.sh
./docs/dev-log/20261122-170306_cr-014_test-release-hygiene.py
./docs/dev-log/20261122-171633_cr-015_ARCHITECTURE.md
./docs/dev-log/20261122-171633_cr-015_README.md
./docs/dev-log/20261122-192500_v0.6.0_retro-refine-closure.md
./docs/ENGINEERING_PROFILE.md
./.env
./.hypothesis
./.hypothesis/constants
./.hypothesis/constants/0d871763bbf47ea9
./.hypothesis/constants/21d1fe5c96a9fae1
./.hypothesis/constants/39cc1d94e946efcb
./.hypothesis/constants/4d8792edaa71427d
./.hypothesis/constants/6495e70afec801a3
./.hypothesis/constants/6bdec903c67bf000
./.hypothesis/constants/826d5e628f93ab34
./.hypothesis/constants/9f1fe1a46030d14c
./.hypothesis/constants/a5abaf81aca9fd46
./.hypothesis/constants/af4bd3972d9355a8
./.hypothesis/constants/b99c4b361bf4d560
./.hypothesis/constants/bf61f7261e4ba42e
./.hypothesis/constants/c34c5f27e6423d59
./.hypothesis/constants/d361c60c4e91960c
./.hypothesis/constants/da39a3ee5e6b4b0d
./.hypothesis/constants/e288500c168ae474
./.hypothesis/constants/fad4620e88df64a8
./.hypothesis/examples
./.hypothesis/.gitignore
./.hypothesis/unicode_data
./.hypothesis/unicode_data/16.0.0
./.hypothesis/unicode_data/16.0.0/charmap.json.gz
./.mypy_cache
./.mypy_cache/3.12
./.mypy_cache/3.12/cache.0.db
./.mypy_cache/3.12/cache.10.db
./.mypy_cache/3.12/cache.11.db
./.mypy_cache/3.12/cache.12.db
./.mypy_cache/3.12/cache.13.db
./.mypy_cache/3.12/cache.14.db
./.mypy_cache/3.12/cache.15.db
./.mypy_cache/3.12/cache.1.db
./.mypy_cache/3.12/cache.2.db
./.mypy_cache/3.12/cache.3.db
./.mypy_cache/3.12/cache.4.db
./.mypy_cache/3.12/cache.5.db
./.mypy_cache/3.12/cache.6.db
./.mypy_cache/3.12/cache.7.db
./.mypy_cache/3.12/cache.8.db
./.mypy_cache/3.12/cache.9.db
./.mypy_cache/CACHEDIR.TAG
./.mypy_cache/.gitignore
./pyproject.toml
./.pytest_cache
./.pytest_cache/CACHEDIR.TAG
./.pytest_cache/.gitignore
./.pytest_cache/README.md
./.pytest_cache/v
./.pytest_cache/v/cache
./.pytest_cache/v/cache/lastfailed
./.pytest_cache/v/cache/nodeids
./README.md
./.ruff_cache
./.ruff_cache/0.17.6
./.ruff_cache/0.17.6/10284577149411769749
./.ruff_cache/0.17.6/391844744349429446
./.ruff_cache/0.17.6/9574856911138757328
./.ruff_cache/CACHEDIR.TAG
./.ruff_cache/.gitignore
./scripts
./scripts/publish_to_github.sh
./scripts/run_logged.sh
./src
./src/interview_ops
./src/interview_ops/benchmark.py
./src/interview_ops/cegis.py
./src/interview_ops/contracts.py
./src/interview_ops/__init__.py
./src/interview_ops/__pycache__
./src/interview_ops/__pycache__/benchmark.cpython-314.pyc
./src/interview_ops/__pycache__/cegis.cpython-314.pyc
./src/interview_ops/__pycache__/contracts.cpython-314.pyc
./src/interview_ops/__pycache__/__init__.cpython-314.pyc
./src/interview_ops/__pycache__/rag_store.cpython-314.pyc
./src/interview_ops/__pycache__/server.cpython-314.pyc
./src/interview_ops/__pycache__/verifier.cpython-314.pyc
./src/interview_ops/rag_store.py
./src/interview_ops/server.py
./src/interview_ops/verifier.py
./tests
./tests/__pycache__
./tests/__pycache__/test_bug007_anti_hallucination.cpython-314-pytest-9.2.0.pyc
./tests/__pycache__/test_bullet_entity_guard.cpython-314-pytest-9.2.0.pyc
./tests/__pycache__/test_docs_quality.cpython-314-pytest-9.2.0.pyc
./tests/__pycache__/test_fact_checker.cpython-314-pytest-9.2.0.pyc
./tests/__pycache__/test_mcp_contracts.cpython-314-pytest-9.2.0.pyc
./tests/__pycache__/test_release_hygiene.cpython-314-pytest-9.2.0.pyc
./tests/__pycache__/test_rrf_benchmark.cpython-314-pytest-9.2.0.pyc
./tests/__pycache__/test_run_logged.cpython-314-pytest-9.2.0.pyc
./tests/__pycache__/test_sbom_and_contracts.cpython-314-pytest-9.2.0.pyc
./tests/test_bug007_anti_hallucination.py
./tests/test_bullet_entity_guard.py
./tests/test_docs_quality.py
./tests/test_fact_checker.py
./tests/test_mcp_contracts.py
./tests/test_release_hygiene.py
./tests/test_rrf_benchmark.py
./tests/test_run_logged.py
./tests/test_sbom_and_contracts.py
./uv.lock
```

## Files

---
### File: `CHANGELOG.md`
```md
# Changelog

All notable changes and formal Change Requests (CRs) for `interview-ops` are documented in this file.

## [0.10.1] - 2026-11-28 — BUG-007, CAPA-014 & FEAT-011: Anti-Hallucination Hardening, Z3 `unsat_core()`, Hygiene & Standalone Onboarding
### Objective & Risk Mitigated
- **Closed Residual Risk (`BUG-007`):** Eliminated the free-text anti-hallucination bypass where unverified skills from `job_description` or canonical technical domains sneaked into `bullet_text` (or appeared before sentence-ending punctuation) passed `verify_against_ssot` as `SAT`, and enforced `start_year <= end_year` at the `Pydantic v2` contract boundary.
- **Closed Residual Risk (`CAPA-014` & `FEAT-011`):** Translated all remaining Russian docstrings in `src/interview_ops/{contracts,server}.py` to English, extended `tests/test_docs_quality.py` to scan all `*.py` files for Cyrillic (`[\u0400-\u04FF]`) and reject duplicate `CHANGELOG.md` release headers, deduplicated repeated `[0.6.0]` entries, exposed genuine Z3 `unsat_core()` diagnostics, and decoupled `Dockerfile` / `docker-compose.yml` / `README.md` for standalone zero-knowledge onboarding with an offline `--offline-demo` runner.
- **Traceability:** `BUG-007`, `CAPA-014`, `FEAT-011`, and `CAPA-011` (`pyproject.toml` version sync to `0.10.1`).

### Added & Changed
- `src/interview_ops/contracts.py`: Added `@model_validator(mode="after")` enforcing `start_year <= end_year` on `ExperienceRecord` and `ResumeClaim`, added `unsat_core: list[str]` to `FactAuditVerdict`, and translated docstrings to English.
- `src/interview_ops/verifier.py`: Added `CANONICAL_TECH_LEXICON`, `extract_job_description_tokens()`, `job_description` and `canonical_lexicon` parameters on `verify_against_ssot()`, longest-match span suppression for multi-word SSOT skills, sentence-punctuation-safe boundary matching, and real Z3 `assert_and_track` + `unsat_core()` diagnostics.
- `src/interview_ops/cegis.py` & `src/interview_ops/server.py`: Wired `job_description` into `verify_against_ssot()`, added standalone `--offline-demo` (`InMemoryHybridEngine` + `httpx.MockTransport`) vs. `--live` CLI modes, and translated MCP tool docstrings to English.
- `tests/test_bug007_anti_hallucination.py`: Added regression tests, `Hypothesis` property tests, multi-word skill and MCP forwarding checks, and CEGIS failure-path/repair tests for `BUG-007`.
- `Dockerfile`, `docker-compose.yml`, `README.md`, `CHANGELOG.md`, `pyproject.toml`, `tests/test_docs_quality.py`, `tests/test_sbom_and_contracts.py`: Standalone `python:3.12-slim` non-root `appuser` build, self-contained offline Compose defaults, business-first `README.md` with env table and mock-vs-live distinction, deduplicated `[0.6.0]` changelog headers, `*.py` Cyrillic & duplicate-header quality gates, and `0.10.1` version sync.

### Verification Evidence
- `./scripts/run_logged.sh v0101_ruff -- .venv/bin/ruff check src tests`: `All checks passed!` (exit code `0`).
- `./scripts/run_logged.sh v0101_mypy_src -- .venv/bin/mypy --strict src`: `Success: no issues found in 7 source files` (exit code `0`).
- `./scripts/run_logged.sh v0101_mypy_all -- .venv/bin/mypy src tests --strict`: `Success: no issues found in 16 source files` (exit code `0`).
- `./scripts/run_logged.sh v0101_pytest -- .venv/bin/pytest -m "not integration"`: `44 passed, 2 deselected` (exit code `0`), including `10` new `BUG-007` unit, `Hypothesis` property, MCP forwarding, and CEGIS failure/repair tests plus `*.py` Cyrillic and duplicate-header doc-quality checks.
- `PYTHONPATH=src .venv/bin/python -m interview_ops.cegis --offline-demo`: Converged in `2` iterations (`Iter 1: UNSAT | Z3 unsat_core=['claim_0_bullet_skill_kubernetes']` -> `Final: SAT`, `Honest Skill Gaps: ['Kubernetes']`).

## [0.10.0] - 2026-11-23 — CR-029..CR-031: Cross-Agent Traceability, Red-Teaming, Business UAT & Version Sync
### Objective & Risk Mitigated
- **Closed Residual Risk:** Synchronized `interview-ops` package metadata and cross-cluster contract assertions to `v0.10.0` (`CAPA-011`) while verifying Hop-3 `FastMCP` `stdio` worker compatibility with W3C `trace_id` propagation (`CR-029` / `FEAT-003`), `PyRIT` free-text skill/year sneak-in red-teaming (`CR-030` / `FEAT-004`), and Business UAT workflow `UAT-3` (`CR-031` / `FEAT-005`).
- **Traceability:** Change Requests `CR-029`, `CR-030`, and `CR-031` (`pyproject.toml`, `tests/test_sbom_and_contracts.py`).

### Added & Changed
- `pyproject.toml` & `tests/test_sbom_and_contracts.py` (`CAPA-011`): Updated `[project].version` and cluster contract version assertion to `"0.10.0"`.

### Verification Evidence
- `./scripts/run_logged.sh v0100_verify -- bash -c '.venv/bin/ruff check src tests && .venv/bin/mypy src tests --strict && .venv/bin/pytest -v -m "not integration"'`: `All checks passed!`, `Success: no issues found in 15 source files`, `31 passed, 2 deselected`.

## [0.9.0] - 2026-11-23 — CR-026: Shared `CycloneDX` PEP 610 `file://` Sanitizer CLI Integration
### Objective & Risk Mitigated
- **Closed Residual Risk:** Replaced local inline PEP 610 `file://` SBOM sanitization in `tests/test_sbom_and_contracts.py` with delegation to the shared `sandbox_init.sbom` sanitizer CLI (`CAPA-007`) while retaining an isolated single-repo CI fallback.
- **Traceability:** Change Request `CR-026` (`tests/test_sbom_and_contracts.py`).

### Added & Changed
- `tests/test_sbom_and_contracts.py` (`CR-026` / `CAPA-007`): Invokes `python -m sandbox_init.sbom --input ... --output ... --verify --format summary` from sibling `sandbox-init/src` during two-run `CycloneDX` SBOM reproducibility and host-path hygiene verification.

### Verification Evidence
- `./scripts/run_logged.sh cr026_ruff -- .venv/bin/ruff check src tests`: `All checks passed!` (`0` errors).
- `./scripts/run_logged.sh cr026_mypy -- .venv/bin/mypy src tests --strict`: `Success: no issues found in 15 source files`.
- `./scripts/run_logged.sh cr026_pytest -- .venv/bin/pytest -v -m "not integration"`: `31 passed, 2 deselected`.

## [0.8.0] - 2026-11-23 — CR-022 & CR-023: Cross-Cluster Z3 Contract, SBOM Gate & Rubric Sign-Off
### Objective & Risk Mitigated
- **Closed Residual Risk:** Enforced cross-cluster Z3 RAM budget invariants (`hippo` 24 GiB / `rhino` 16 GiB), 12-tool FastMCP namespace disjointness, deterministic `CycloneDX` SBOM reproducibility, and grammar-constrained live Ollama documentation rubric evaluation (`>= 4/5`).
- **Traceability:** Change Requests `CR-022` and `CR-023` (`BUG-003` / `CAPA-006`) merged via `--no-ff`; release `v0.8.0`.

### Added & Changed
- `pyproject.toml` & `.github/workflows/ci.yml` (`CR-022`): Bump version to `0.8.0`, add `cyclonedx-bom>=7.2.0`, and verify two-run `CycloneDX` SBOM determinism and path hygiene in CI.
- `tests/test_sbom_and_contracts.py` (`CR-022`): Cross-cluster Z3 SAT/UNSAT budget solver, 12-tool FastMCP namespace disjointness check, and `CycloneDX` SBOM reproducibility gate.
- `tests/test_docs_quality.py` (`CR-023` / `BUG-003` / `CAPA-006`): Upgraded `_judge_doc_with_ollama` to JSON Schema grammar-constrained decoding (`DocRubricScore.model_json_schema()`, `temperature=0.0`, `timeout=180.0`).

### Verification Evidence
- `ruff check src tests` & `mypy src tests --strict`: `0` issues across all source and test modules.
- `pytest -m "not integration"`: `31 passed` (including `CR-022` Z3 cluster and `CycloneDX` SBOM gates).
- `pytest -v -m integration`: `2 passed` against live `hippo` Ollama (`qwen2.5-coder:7b`) and `rhino` PostgreSQL.

## [0.7.0] - 2026-11-23 — CR-017..CR-021: Engineering Profiles, SSoT Governance & Auditor Fix
### Objective & Risk Mitigated
- **Closed Residual Risk:** Eliminated cross-repository inconsistency in how theoretical foundations, library versions, workstation environment, SDLC/QA processes, and empirical benchmark metrics are presented to technical reviewers; enforced structural compliance via automated AST/regex quality gates.
- **Traceability:** Change Request `CR-017` implemented across `interview-ops` (`docs/ENGINEERING_PROFILE.md`, `README.md`, `tests/test_docs_quality.py`, `RELEASES.md`).

### Added
- `docs/ENGINEERING_PROFILE.md`: Standardized 5-section engineering dossier (`1. Concepts and Theories`, `2. Frameworks and Libraries`, `3. Dev Tools and Environment`, `4. Processes and Procedures`, `5. Test Approach, Tools, Environment & Metrics`).
- `README.md`: Added direct navigation link to `docs/ENGINEERING_PROFILE.md`.
- `tests/test_docs_quality.py`: Added mandatory file, 5-heading structural assertions, signal density checks, and `2` new seeded defect counterexamples (`missing_engineering_profile`, `missing_profile_section`).

- `DEVPROCESS.md` & `tests/test_docs_quality.py` (`CR-019` / `CAPA-003`): Enforced `<= 1.5 KiB` PTY paste cap and `logs/` summary cap.

- `README.md` & SSoT Migration (`CR-020` / `CAPA-004`): Consolidated shared governance docs (`DEVPROCESS.md`, `RELEASES.md`, `docs/DEFECTS_AND_CAPA.md`, `docs/releases/*`) into `spanskikh/spanskikh` and linked canonical URLs.
- `tests/test_docs_quality.py` (`CR-021` / `BUG-002` / `CAPA-005`): Fixed Markdown auditor to scan all tracked `*.md` files recursively for Cyrillic/placeholders and enforce `CLUSTER_DOC_DUPLICATE`.

### Verification Evidence
- `ruff check .` & `mypy --strict`: `0` issues across all source and test modules.
- `pytest -m "not integration"`: All unit, contract, hygiene, and documentation quality tests green (`+2` new counterexample cases).

## [0.6.0] - 2026-11-22 — CR-014, CR-015 & CR-016: Pre-Public Hygiene Gate, Portfolio Sync & Public CI / CycloneDX Activation
### Objective & Risk Mitigated
- **Closed Residual Risk:** Enforced automated pre-public secret/PII hygiene checks, synchronized `README.md` and `docs/ARCHITECTURE.md` with live hybrid RRF IR metrics (`Recall@3 = 0.9375`, `MRR = 1.0000`, `p95 = 72.217 ms`), and activated GitHub Actions CI + `CycloneDX` SBOM generation.
- **Traceability:** Branches `feat/cr-014-release-hygiene-gate` (`e75e059`), `feat/cr-015-portfolio-landing-sync` (`4d3c433`), and `CR-016` CI promotion merged via `--no-ff`; releases `v0.6.0`.

### Added
- `tests/test_release_hygiene.py`: Pre-public tracked-file secret/PII scanner and CI readiness assertions.
- `docs/ci/ci.yml` -> `.github/workflows/ci.yml` & `scripts/publish_to_github.sh`: Automated CI verification and `CycloneDX` SBOM artifact generation.
- `README.md` & `docs/ARCHITECTURE.md`: Added empirical hybrid RRF retrieval benchmark table.

### Verification Evidence
- `./scripts/run_logged.sh cr015_ruff`: `All checks passed!`
- `./scripts/run_logged.sh cr015_mypy`: `Success: no issues found in 14 source files`
- `./scripts/run_logged.sh cr015_pytest`: `27 passed, 2 deselected`

## [0.5.0] - 2026-11-22 — CR-010, CR-011 & CR-013: FastMCP `stdio` Contract Harness & Hybrid RRF Recall@3 / MRR Benchmark Gate
### Objective & Risk Mitigated
- **Closed Residual Risk:** Quantified hybrid retrieval precision (`pgvector` cosine + `tsvector` BM25 fused via `RRF k=60`) against a curated 16-query Golden Dataset over live `hippo <-> rhino` infrastructure, preventing silent context degradation prior to Z3-grounded CV synthesis.
- **Traceability:** Branches `feat/cr-010-mcp-stdio-contracts` and `feat/cr-011-hybrid-rrf-benchmark` (`4cc9675`) merged via `--no-ff`; releases `v0.5.0`.

### Added
- `tests/test_mcp_contracts.py`: Real `mcp.client.stdio` discovery, JSON schema checks, `SAT`/`UNSAT` Z3 CV claim auditing, and Pydantic validation error rejection across `hybrid_search_ssot`, `generate_verified_cv_claims`, and `audit_cv_proposal`.
- `src/interview_ops/rag_store.py`, `src/interview_ops/benchmark.py` & `tests/test_rrf_benchmark.py`: Added `dense_search()` and `lexical_search()` baselines alongside `hybrid_search()`, 12-record SSOT Golden Corpus, 16 curated Golden Queries, `Recall@3`/`MRR`/`p95` evaluator, and `DuckDB` `rag_benchmarks` persistence.
- `DEVPROCESS.md` & `docs/DEFECTS_AND_CAPA.md` (`CAPA-002`): Codified normative SDLC and English-only Git governance.

### Verification Evidence
- `./scripts/run_logged.sh cr011_ruff` (`logs/20261122-155239_cr011_ruff.log`): `All checks passed!`
- `./scripts/run_logged.sh cr011_mypy` (`logs/20261122-155239_cr011_mypy.log`): `Success: no issues found in 13 source files`
- `./scripts/run_logged.sh cr011_pytest` (`logs/20261122-155240_cr011_pytest.log`): `19 passed, 2 deselected`
- `./scripts/run_logged.sh cr011_live_rrf` (`logs/20261122-155817_cr011_live_rrf.log`): `1 passed` against live `rhino` `PostgreSQL + pgvector` + `Ollama` (`nomic-embed-text`) — `Recall@3 = 0.9375` (`>= 0.90`), `MRR = 1.0000` (`>= 0.85`), `p95 = 72.217 ms` (`< 150 ms`).

## [0.4.0] - 2026-11-22 — CR-009: Dev-Process Auditability, Execution Logging & Release Retrospectives
### Objective & Risk Mitigated
- **Closed Residual Risk:** Eliminated loss of iterative engineering history, unlogged local execution runs, and missing post-release retrospectives across `interview-ops` by introducing deterministic `.stdout`/`.stderr`/`.log` capture, versioned `docs/dev-log/` artifacts, and mandatory release retrospectives enforced by automated mutation tests.
- **Traceability:** Branch `feat/cr-009-dev-process-auditability` merged via `--no-ff`; releases `v0.4.0`.

### Added
- `scripts/run_logged.sh` & `tests/test_run_logged.py`: POSIX execution wrapper capturing ISO-8601 start/end timestamps, duration, exit codes, and split `.stdout`, `.stderr`, and `.log` artifacts in gitignored `logs/`.
- `docs/dev-log/`: Versioned raw patch/script artifact history (`20261122-130500_cr-009_install-run-logged.sh`, `20261122-130800_cr-009_enforce-release-retrospectives.py`).
- `docs/releases/v0.3.0-retrospective.md` & `tests/test_docs_quality.py`: Post-release retrospective capturing Lessons Learned, Rejected Ideas, Unlucky Probe-Runs, and Release Chat Digest, enforced by an 8th seeded mutation counterexample (`missing_retrospective_section`).

### Verification Evidence
- `./scripts/run_logged.sh cr009_final_gate`: `ruff check src tests` (`All checks passed!`), `mypy src tests --strict` (`Success: no issues found`), `pytest -v -m "not integration"` (`14 passed, 1 deselected`).

## [0.3.0] - 2026-11-22 — CR-008: Documentation Quality Gates, Mutation Counterexamples & Live Rubric Evaluation
### Objective & Risk Mitigated
- **Closed Residual Risk:** Eliminated documentation drift, broken relative links, unclosed Mermaid diagrams, unresolved placeholders, and hollow marketing claims across `interview-ops` through deterministic structural/style/market-value checks, 7 seeded negative mutation counterexamples, and live `Ollama` rubric grading.
- **Traceability:** Branch `feat/cr-008-docs-quality-tests` merged via `--no-ff`; releases `v0.3.0`.

### Added
- `docs/ARCHITECTURE.md`: Added Level-2 domain architecture with Mermaid topology, ADRs, and trade-off/risk control matrix.
- `tests/test_docs_quality.py`: `DocQualityAuditor` (`Pydantic v2`), 7 parametrized negative mutation counterexamples (`MISSING_REQUIRED_FILE`, `LANGUAGE_DRIFT_CYRILLIC`, `MISSING_REQUIRED_SECTION`, `PLACEHOLDER_LEAK`, `BROKEN_MERMAID_BLOCK`, `BROKEN_RELATIVE_LINK`, `LOW_MARKET_SIGNAL_OR_HYPE`), and `@pytest.mark.integration` live `Ollama` rubric test (`num_ctx=2048`, `num_predict=160`, `timeout=180.0` tuned for CPU inference on `hippo`).
- `pyproject.toml`: Standardized version `0.3.0`, `[project.optional-dependencies] dev`, `pythonpath = ["src"]`, and `@pytest.mark.integration` marker.

### Verification Evidence
- `ruff check src tests`: `All checks passed!`
- `mypy src tests --strict`: `Success: no issues found`
- `pytest -v -m "not integration"`: `12 passed, 1 deselected` (including all 7 seeded mutation counterexamples)
- `pytest -v -m "integration"`: `1 passed, 12 deselected` (live `Ollama` rubric >= 4/5 on real docs and <= 2/5 on weak counterexample)

## [0.3.0-cr006] - 2026-11-22 — CR-006: Offline GitHub Actions CI & CycloneDX SBOM Blueprints
### Objective & Risk Mitigated
- **Closed Residual Risk:** Standardized pre-release verification (`ruff`, `mypy --strict`, `pytest -m "not integration"`) and supply-chain `CycloneDX` SBOM generation across `interview-ops` without triggering premature CI runs while the repository remains private.
- **Traceability:** Branch `feat/cr-006-ci-blueprints` merged via `--no-ff`.

### Added
- `docs/ci/ci.yml`: Staged GitHub Actions workflow (`uv`, `ruff`, `mypy --strict`, `pytest`, `cyclonedx-py` SBOM artifact upload).
- `scripts/publish_to_github.sh`: Deterministic pre-flight and promotion script (`git mv docs/ci/ci.yml .github/workflows/ci.yml` + `gh repo edit --visibility public`).

### Verification Evidence
- `docs/ci/ci.yml` YAML indentation validated and staged cleanly; `.github/workflows/` kept absent until public release.

## [0.2.0] - 2026-11-21 — CR-003: Free-Text Bullet Entity & Year Guard
### Objective & Risk Mitigated
* **Closed Residual Risk:** Closed the "skill sneak-in" hallucination vector where an LLM omits an unverified skill from structured `claimed_skills` but embeds it (or an out-of-range calendar year) inside free-text `bullet_text`.
* **Traceability:** Branch `feat/cr-003-bullet-entity-guard` merged via `--no-ff` (`240fa9a`).

### Added
* `src/interview_ops/verifier.py`: Deterministic boundary-aware lexical skill extractor (`extract_mentioned_skills`) and 4-digit year extractor (`extract_mentioned_years`) wired directly into Z3 SSOT subset and `[start_year, end_year]` constraints.
* `tests/test_bullet_entity_guard.py`: Regression tests blocking unverified skills and out-of-range years inside `bullet_text`.

### Verification Evidence
* `ruff check src tests`: `All checks passed!`
* `mypy src tests` (`--strict`): `0` issues across `8` source files.
* `pytest -v`: `4 passed`.

## [0.1.0] - 2026-11-21 — Grounded Hybrid RAG & Z3 Fact-Checker Baseline
* Initial `pgvector` + `tsvector` Reciprocal Rank Fusion (RRF) retrieval on `rhino`, Z3 SSOT fact-checker on `hippo`, and CEGIS self-correction loop.

```

---
### File: `docker-compose.yml`
```yml
services:
  rag-qa:
    build: .
    image: interview-ops-rag:latest
    environment:
      INTERVIEW_OPS_MODE: ${INTERVIEW_OPS_MODE:-offline}
      OLLAMA_URL: ${OLLAMA_URL:-http://host.docker.internal:11434}
      CHAT_MODEL: ${CHAT_MODEL:-qwen2.5-coder:7b}
      EMBED_MODEL: ${EMBED_MODEL:-nomic-embed-text}
      POSTGRES_DSN: ${POSTGRES_DSN:-postgresql://dev:dev@postgres:5432/interview_ops}
      AUDIT_DB_PATH: ${AUDIT_DB_PATH:-/app/data/rag_telemetry.duckdb}
    extra_hosts:
      - "host.docker.internal:host-gateway"
    volumes:
      - ./data:/app/data
    mem_limit: 1g

  postgres:
    image: pgvector/pgvector:pg16
    profiles: ["live"]
    environment:
      POSTGRES_USER: ${POSTGRES_USER:-dev}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:-dev}
      POSTGRES_DB: ${POSTGRES_DB:-interview_ops}
    ports:
      - "15432:5432"
    mem_limit: 1g

```

---
### File: `Dockerfile`
```/Dockerfile
FROM python:3.12-slim

WORKDIR /app

RUN useradd --create-home --shell /bin/bash appuser

COPY pyproject.toml README.md ./
COPY src/ ./src/
COPY tests/ ./tests/

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir ".[dev]" \
    && mkdir -p /app/data /app/logs \
    && chown -R appuser:appuser /app

ENV PYTHONPATH=/app/src \
    PYTHONUNBUFFERED=1 \
    INTERVIEW_OPS_MODE=offline \
    AUDIT_DB_PATH=/app/data/rag_telemetry.duckdb

USER appuser

CMD ["python", "-m", "interview_ops.cegis", "--offline-demo"]

```

---
### File: `docs/ARCHITECTURE.md`
```md
# Architecture & Formal Verification Design — `interview-ops`

Domain-level architecture for grounded hybrid RAG (`pgvector` + `tsvector` RRF on `rhino`) coupled with symbolic Z3 Single Source of Truth (SSOT) verification on `hippo`. Part of the [`sandbox-init`](https://github.com/spanskikh/sandbox-init) cluster.

## 1. Cross-Node Hybrid Retrieval & Verification Flow
```mermaid
flowchart LR
    JD[Target Job Description] --> EMB[Ollama: nomic-embed-text 768-d]
    EMB -->|SSH Tunnel 15432 -> 5432| PG[(rhino: PostgreSQL + pgvector)]
    PG -->|Reciprocal Rank Fusion k=60| LLM[Ollama: qwen2.5-coder:7b]
    LLM -->|TailoredAnswerProposal| LEX[Lexical Skill & Year Extractor CR-003]
    LEX --> Z3{Z3 SSOT Fact-Checker}
    Z3 -->|SAT: Grounded Claims + Honest Gaps| OUT[Verified Output]
    Z3 -->|UNSAT: Skill/Year/Entity Drift| LLM
```

## 2. Architecture Decision Records (ADR)
- **ADR-INT-001 (Hybrid RRF over Dense-Only Vector Search):** Combines cosine similarity (`pgvector`) with lexical `ts_rank_cd` (`GIN tsvector`) via Reciprocal Rank Fusion (`k=60`) so exact tool names (`Z3`, `DuckDB`, `FastMCP`) are never lost to semantic smoothing.
- **ADR-INT-002 (Free-Text Lexical Extraction Guard — CR-003):** Deterministic boundary-aware extraction scans `bullet_text` for unverified skills and 4-digit years, feeding them directly into Z3 SSOT subset constraints to block skill sneak-in hallucinations.
- **ADR-INT-003 (Explicit Skill-Gap Separation):** Missing job requirements must be emitted in `missing_required_skills` rather than fabricated inside experience bullets.

## 3. Trade-offs & Risk Control Matrix
- **PII & Career History Privacy:** 100% local inference on `hippo` and loopback-bound PostgreSQL on `rhino` over encrypted SSH tunnel (`pg-tunnel-rhino`); GDPR/BDSG compliant.
- **Free-Text Paraphrase Drift:** Deterministic lexical skill/year extractor closes exact token sneak-in (`CR-003`); expand canonical skill alias dictionary as SSOT grows.

```

---
### File: `docs/dev-log/20261122-130500_cr-009_install-run-logged.sh`
```sh
#!/usr/bin/env bash
# Target: scripts/run_logged.sh, .gitignore, tests/test_run_logged.py
# CR-009 Artifact 01: Install deterministic execution logger with ISO-8601 timestamps
# and split .stdout / .stderr / .log streams.
chmod +x scripts/run_logged.sh

```

---
### File: `docs/dev-log/20261122-130800_cr-009_enforce-release-retrospectives.py`
```py
# Target: tests/test_docs_quality.py, docs/releases/v0.3.0-retrospective.md
# CR-009 Artifact 02: Enforce presence and 4 mandatory sections of release retrospectives
# and add seeded negative counterexample (missing_retrospective_section).

```

---
### File: `docs/dev-log/20261122-134200_v0.5.0_retro-refine-releases-gate.py`
```py
# Target: RELEASES.md, docs/releases/v0.4.0-retrospective.md, docs/releases/v0.5.0-refine.md, tests/test_docs_quality.py
# v0.5.0 Opening Gate: Enforce RELEASES.md Business Goal traceability and add 9th mutation counterexample.

```

---
### File: `docs/dev-log/20261122-142000_cr-013_devprocess-and-capa002.py`
```py
# Target: DEVPROCESS.md, docs/DEFECTS_AND_CAPA.md, RELEASES.md, docs/releases/v0.5.0-refine.md
# CR-013 & CAPA-002: Codify engineering process, traceability rules, and English-only Git policy.

```

---
### File: `docs/dev-log/20261122-152350_cr-010_mcp-stdio-contracts.py`
```py
# Target: tests/test_mcp_contracts.py
from __future__ import annotations

import json
import os
import sys
import textwrap
from pathlib import Path
from typing import Any

import pytest
from mcp.client.session import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client
from mcp.types import CallToolResult, TextContent

REPO_ROOT = Path(__file__).resolve().parents[1]

EXPECTED_TOOLS: dict[str, set[str]] = {
    "hybrid_search_ssot": {"query"},
    "generate_verified_cv_claims": {"job_description"},
    "audit_cv_proposal": {"proposal_json", "ssot_json"},
}

HARNESS_ENTRYPOINT = textwrap.dedent(
    """
    from types import SimpleNamespace
    from unittest.mock import AsyncMock, patch
    from interview_ops import server
    from interview_ops.contracts import (
        ExperienceRecord,
        FactAuditVerdict,
        ResumeClaim,
        TailoredAnswerProposal,
    )

    _SSOT_REC = ExperienceRecord(
        record_id="exp_infineon_2023",
        company="Infineon Technologies",
        role="Systems & Automation QA Engineer",
        start_year=2023,
        end_year=2024,
        skills=["Python", "Docker", "PyTest", "Z3"],
        summary="Engineered post-merger test harnesses and schema validation pipelines.",
    )

    class _StubPgStore:
        def hybrid_search(
            self,
            query: str,
            q_vec: list[float],
            top_k: int = 3,
        ) -> list[tuple[ExperienceRecord, float]]:
            return [(_SSOT_REC, 0.91)]

    async def _fake_embed(client: object, text: str, ollama_url: str = "") -> list[float]:
        return [0.1, 0.2, 0.3]

    async def _fake_cv_cegis(
        job_description: str,
        ssot: list[ExperienceRecord],
        max_iters: int = 4,
    ) -> SimpleNamespace:
        claim = ResumeClaim(
            source_record_id="exp_infineon_2023",
            company="Infineon Technologies",
            start_year=2023,
            end_year=2024,
            claimed_skills=["Python", "PyTest"],
            bullet_text=(
                "Built Python and PyTest schema validation harnesses "
                "at Infineon Technologies (2023-2024)."
            ),
        )
        proposal = TailoredAnswerProposal(
            target_role="AI QA Architect",
            claims=[claim],
            missing_required_skills=[],
        )
        verdict = FactAuditVerdict(status="SAT", verified_claims=1, violations=[])
        return SimpleNamespace(
            converged=True,
            iterations=1,
            final_verdict=verdict,
            final_proposal=proposal,
        )

    with (
        patch.object(server, "PgHybridStore", _StubPgStore),
        patch.object(server, "embed_text", new=AsyncMock(side_effect=_fake_embed)),
        patch.object(server, "run_grounded_cv_cegis", new=AsyncMock(side_effect=_fake_cv_cegis)),
    ):
        server.mcp.run(transport="stdio")
    """
).strip()


def _extract_dict(result: CallToolResult) -> dict[str, Any]:
    assert not result.is_error, f"Unexpected MCP tool error: {result.content}"
    if isinstance(result.structured_content, dict):
        return result.structured_content
    first = result.content[0]
    assert isinstance(first, TextContent)
    parsed = json.loads(first.text)
    assert isinstance(parsed, dict)
    return parsed


def _extract_list(result: CallToolResult) -> list[dict[str, Any]]:
    assert not result.is_error, f"Unexpected MCP tool error: {result.content}"
    if isinstance(result.structured_content, dict) and "result" in result.structured_content:
        val = result.structured_content["result"]
        assert isinstance(val, list)
        return val
    items: list[dict[str, Any]] = []
    for block in result.content:
        assert isinstance(block, TextContent)
        parsed = json.loads(block.text)
        if isinstance(parsed, list):
            items.extend(parsed)
        elif isinstance(parsed, dict):
            items.append(parsed)
    return items


def _server_params() -> StdioServerParameters:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    return StdioServerParameters(
        command=sys.executable,
        args=["-c", HARNESS_ENTRYPOINT],
        env=env,
    )


@pytest.mark.asyncio
async def test_stdio_tool_discovery_and_schemas() -> None:
    async with stdio_client(_server_params()) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            listed = await session.list_tools()

    tools_by_name = {tool.name: tool for tool in listed.tools}
    assert set(tools_by_name) == set(EXPECTED_TOOLS)

    for name, expected_required in EXPECTED_TOOLS.items():
        schema = tools_by_name[name].input_schema
        assert schema.get("type") == "object"
        required = set(schema.get("required", []))
        assert expected_required.issubset(required)


@pytest.mark.asyncio
async def test_stdio_z3_sat_and_unsat_cv_audits() -> None:
    ssot_json = [
        {
            "record_id": "exp_infineon_2023",
            "company": "Infineon Technologies",
            "role": "Systems & Automation QA Engineer",
            "start_year": 2023,
            "end_year": 2024,
            "skills": ["Python", "Docker", "PyTest"],
            "summary": "Engineered post-merger test harnesses and schema validation pipelines.",
        }
    ]

    sat_proposal = {
        "target_role": "AI QA Architect",
        "claims": [
            {
                "source_record_id": "exp_infineon_2023",
                "company": "Infineon Technologies",
                "start_year": 2023,
                "end_year": 2024,
                "claimed_skills": ["Python", "PyTest"],
                "bullet_text": (
                    "Built Python and PyTest automation harnesses "
                    "at Infineon Technologies."
                ),
            }
        ],
        "missing_required_skills": [],
    }

    unsat_hallucinated_proposal = {
        "target_role": "AI QA Architect",
        "claims": [
            {
                "source_record_id": "exp_infineon_2023",
                "company": "Infineon Technologies",
                "start_year": 2020,
                "end_year": 2024,
                "claimed_skills": ["Kubernetes", "Rust"],
                "bullet_text": (
                    "Led Rust and Kubernetes migration at Infineon Technologies "
                    "from 2020 to 2024."
                ),
            }
        ],
        "missing_required_skills": [],
    }

    async with stdio_client(_server_params()) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            sat_res = await session.call_tool(
                "audit_cv_proposal",
                {"proposal_json": sat_proposal, "ssot_json": ssot_json},
            )
            sat_data = _extract_dict(sat_res)
            assert sat_data["status"] == "SAT"
            assert sat_data["verified_claims"] == 1
            assert sat_data["violations"] == []

            unsat_res = await session.call_tool(
                "audit_cv_proposal",
                {"proposal_json": unsat_hallucinated_proposal, "ssot_json": ssot_json},
            )
            unsat_data = _extract_dict(unsat_res)
            assert unsat_data["status"] == "UNSAT"
            assert len(unsat_data["violations"]) >= 1

            search_res = await session.call_tool(
                "hybrid_search_ssot",
                {"query": "Python PyTest schema validation", "top_k": 1},
            )
            hits = _extract_list(search_res)
            assert len(hits) == 1
            assert hits[0]["record_id"] == "exp_infineon_2023"

            gen_res = await session.call_tool(
                "generate_verified_cv_claims",
                {"job_description": "Senior AI QA Engineer", "top_k": 1, "max_iters": 2},
            )
            gen_data = _extract_dict(gen_res)
            assert gen_data["converged"] is True
            assert gen_data["verdict"]["status"] == "SAT"


@pytest.mark.asyncio
async def test_stdio_pydantic_validation_rejection() -> None:
    malformed_proposal = {
        "target_role": "AI QA Architect",
        "claims": [
            {
                "source_record_id": "exp_infineon_2023",
                "company": "Infineon Technologies",
                "start_year": 1750,
                "end_year": 2024,
                "claimed_skills": ["Python"],
                "bullet_text": "Invalid year below ge=1980 constraint.",
            }
        ],
    }

    async with stdio_client(_server_params()) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            bad_year = await session.call_tool(
                "audit_cv_proposal",
                {"proposal_json": malformed_proposal, "ssot_json": []},
            )
            assert bad_year.is_error is True

            missing_args = await session.call_tool("audit_cv_proposal", {})
            assert missing_args.is_error is True

```

---
### File: `docs/dev-log/20261122-155247_cr-011_benchmark.py`
```py
# Target: src/interview_ops/benchmark.py
from __future__ import annotations

import math
import re
import time
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

import duckdb

from interview_ops.contracts import ExperienceRecord

RetrievalMode = Literal["dense", "lexical", "hybrid_rrf"]


@dataclass(frozen=True)
class GoldenQuery:
    """Curated IR benchmark query with ground-truth SSOT record IDs."""

    query_id: str
    query_text: str
    relevant_ids: tuple[str, ...]
    category: Literal["semantic", "exact_token", "hybrid"]


@dataclass(frozen=True)
class BenchmarkReport:
    """Aggregated IR quality and latency metrics for a retrieval mode."""

    suite_name: str
    mode: RetrievalMode
    query_count: int
    recall_at_k: float
    mrr: float
    p95_latency_ms: float
    passed_gate: bool


GOLDEN_SSOT_CORPUS: list[ExperienceRecord] = [
    ExperienceRecord(
        record_id="exp_infineon_2023",
        company="Infineon Technologies",
        role="Systems and Automation QA Engineer",
        start_year=2023,
        end_year=2024,
        skills=["Python", "Docker", "Selenium Grid", "JMeter", "Locust"],
        summary=(
            "Led post-merger test management in semiconductor manufacturing; built Docker, "
            "Selenium Grid, JMeter, and Locust schema and load validation harnesses."
        ),
    ),
    ExperienceRecord(
        record_id="exp_nordic_2022",
        company="Nordic Cloud GmbH",
        role="Test Manager and Automation Architect",
        start_year=2022,
        end_year=2023,
        skills=["Python", "Robot Framework", "Selenium", "Docker", "Django", "REST"],
        summary=(
            "Defined risk-based E2E and UAT test strategies using Python, Robot Framework, "
            "and Docker BDD suites across Django REST and SQL microservices."
        ),
    ),
    ExperienceRecord(
        record_id="exp_helios_2017",
        company="Helios Systems AG",
        role="Senior Test Automation Developer and System Analyst",
        start_year=2017,
        end_year=2022,
        skills=["Python", "Java", "JavaScript", "Selenium", "REST", "BPMN", "RBAC"],
        summary=(
            "Engineered enterprise ECM and BPMN workflow automation frameworks, custom "
            "Tomcat JAR test extensions, RBAC security checks, and synthetic data generators."
        ),
    ),
    ExperienceRecord(
        record_id="exp_hl7_2016",
        company="Bonn Healthcare Telemetry Lab",
        role="Freelance Data Engineer and SDET",
        start_year=2016,
        end_year=2017,
        skills=["Python", "PostgreSQL", "JSONB", "HL7", "RDF", "SPARQL"],
        summary=(
            "Built fault-tolerant Python daemons, soft real-time HL7 clinical telemetry ETL "
            "pipelines into PostgreSQL JSONB, message-queue simulators, and RDF/SPARQL ontologies."
        ),
    ),
    ExperienceRecord(
        record_id="exp_rhein_2013",
        company="RheinLogix GmbH",
        role="Senior IT Security Architect and Compliance Engineer",
        start_year=2013,
        end_year=2016,
        skills=["DevSecOps", "GDPR", "BDSG", "ISO/IEC 27001", "Palamida", "EDI"],
        summary=(
            "Architected DevSecOps security gates, GDPR and BDSG compliance controls, "
            "ISO/IEC 27001 readiness, open-source license auditing, and EDI/UN/CEFACT checks."
        ),
    ),
    ExperienceRecord(
        record_id="exp_baltic_2009",
        company="Baltic Freight JV",
        role="Head of Software Development",
        start_year=2009,
        end_year=2013,
        skills=["ETL", "Message Queues", "B2B Logistics", "ISO 27000"],
        summary=(
            "Directed B2B e-commerce logistics platform architecture, high-volume parcel "
            "tracking ETL pipelines, mobile barcode scanner integrations, and ISO 27000 audits."
        ),
    ),
    ExperienceRecord(
        record_id="exp_apex_2004",
        company="Apex Consulting",
        role="QA, Project Management, and Process Consultant",
        start_year=2004,
        end_year=2009,
        skills=["CMMI", "RUP", "Agile", "Oracle", "PostgreSQL"],
        summary=(
            "Led CMMI and Agile process transformations, IT security audits, and Oracle/"
            "PostgreSQL data architectures for Vektor FinTech and credit bureau aggregators."
        ),
    ),
    ExperienceRecord(
        record_id="exp_king_2001",
        company="King Products",
        role="Test Architect",
        start_year=2001,
        end_year=2004,
        skills=["CMMI", "ETL", "Telemetry", "Distributed Appliances"],
        summary=(
            "Architected automated test harnesses, context-aware ETL daemons, and remote "
            "diagnostic telemetry pipelines for distributed unattended kiosk appliances."
        ),
    ),
    ExperienceRecord(
        record_id="exp_sectorbase_1999",
        company="Sectorbase",
        role="Head of Software Development",
        start_year=1999,
        end_year=2001,
        skills=["kdb", "Tick Databases", "NLP", "DSL", "ETL"],
        summary=(
            "Led engineering for high-frequency tick databases, near real-time custom "
            "financial index calculation, semantic NLP news-mining engines, and DSL compilers."
        ),
    ),
    ExperienceRecord(
        record_id="exp_att_1997",
        company="AT&T Bell Labs",
        role="QA Data Architect",
        start_year=1997,
        end_year=1999,
        skills=["C++", "RBAC", "DLP", "Federal IT Security 822"],
        summary=(
            "Developed C++ controller software, RBAC access verification, Data Loss Prevention "
            "(DLP) compliance suites, and statistical test-data generation."
        ),
    ),
    ExperienceRecord(
        record_id="exp_aerospace_1989",
        company="Institute of Space Technologies",
        role="Senior Software Engineer — Satellite Diagnostics",
        start_year=1989,
        end_year=1997,
        skills=["Fortran", "C", "Prolog", "Predicate Logic", "Telemetry"],
        summary=(
            "Engineered satellite electromechanical telemetry diagnostics, 14-dimensional "
            "variational optimization in Fortran/C, and predicate logic inference in Prolog."
        ),
    ),
    ExperienceRecord(
        record_id="exp_aiqa_2026",
        company="Independent AI QA Lab",
        role="Principal AI QA and Neuro-Symbolic Architect",
        start_year=2026,
        end_year=2026,
        skills=["Z3", "FastMCP", "Pydantic", "DuckDB", "pgvector", "CEGIS"],
        summary=(
            "Designed neuro-symbolic verification harnesses combining Z3 SMT solvers, "
            "FastMCP stdio contracts, CEGIS repair loops, and hybrid pgvector RRF retrieval."
        ),
    ),
]


GOLDEN_QUERIES: list[GoldenQuery] = [
    GoldenQuery(
        query_id="q01_z3_cegis",
        query_text="Z3 SMT solver CEGIS verification loops and FastMCP",
        relevant_ids=("exp_aiqa_2026",),
        category="hybrid",
    ),
    GoldenQuery(
        query_id="q02_semiconductor_load",
        query_text="semiconductor post-merger Locust JMeter Selenium Grid load testing",
        relevant_ids=("exp_infineon_2023",),
        category="hybrid",
    ),
    GoldenQuery(
        query_id="q03_hl7_jsonb",
        query_text="HL7 healthcare telemetry ETL into PostgreSQL JSONB and SPARQL",
        relevant_ids=("exp_hl7_2016",),
        category="exact_token",
    ),
    GoldenQuery(
        query_id="q04_gdpr_iso27001",
        query_text="GDPR BDSG data protection compliance and ISO/IEC 27001 DevSecOps",
        relevant_ids=("exp_rhein_2013",),
        category="exact_token",
    ),
    GoldenQuery(
        query_id="q05_robot_bdd",
        query_text="Robot Framework BDD UAT test strategy for Django REST APIs",
        relevant_ids=("exp_nordic_2022",),
        category="hybrid",
    ),
    GoldenQuery(
        query_id="q06_bpmn_ecm",
        query_text="enterprise ECM BPMN workflow automation and Tomcat JAR extensions",
        relevant_ids=("exp_helios_2017",),
        category="exact_token",
    ),
    GoldenQuery(
        query_id="q07_parcel_logistics",
        query_text="B2B e-commerce parcel tracking ETL and barcode scanner logistics",
        relevant_ids=("exp_baltic_2009",),
        category="semantic",
    ),
    GoldenQuery(
        query_id="q08_cmmi_banking",
        query_text="CMMI process improvement and Oracle PostgreSQL architecture for banking",
        relevant_ids=("exp_apex_2004",),
        category="hybrid",
    ),
    GoldenQuery(
        query_id="q09_kiosk_telemetry",
        query_text="remote diagnostic telemetry for unattended distributed kiosk appliances",
        relevant_ids=("exp_king_2001",),
        category="semantic",
    ),
    GoldenQuery(
        query_id="q10_tick_nlp",
        query_text="high-frequency financial tick databases and NLP news-mining DSL",
        relevant_ids=("exp_sectorbase_1999",),
        category="hybrid",
    ),
    GoldenQuery(
        query_id="q11_dlp_cpp",
        query_text="C++ controller software Data Loss Prevention DLP and RBAC security",
        relevant_ids=("exp_att_1997",),
        category="exact_token",
    ),
    GoldenQuery(
        query_id="q12_satellite_prolog",
        query_text="satellite telemetry diagnostics variational optimization Fortran and Prolog",
        relevant_ids=("exp_aerospace_1989",),
        category="hybrid",
    ),
    GoldenQuery(
        query_id="q13_formal_logic_reasoning",
        query_text="formal predicate logic and SMT constraint verification systems",
        relevant_ids=("exp_aiqa_2026", "exp_aerospace_1989"),
        category="semantic",
    ),
    GoldenQuery(
        query_id="q14_security_rbac_audits",
        query_text="RBAC access control verification and enterprise IT security audits",
        relevant_ids=("exp_helios_2017", "exp_att_1997", "exp_rhein_2013"),
        category="semantic",
    ),
    GoldenQuery(
        query_id="q15_realtime_etl_pipelines",
        query_text="real-time event ingestion ETL pipelines and message queue telemetry",
        relevant_ids=("exp_hl7_2016", "exp_baltic_2009", "exp_sectorbase_1999"),
        category="semantic",
    ),
    GoldenQuery(
        query_id="q16_python_test_automation",
        query_text="Python automated test frameworks and schema validation pipelines",
        relevant_ids=("exp_infineon_2023", "exp_nordic_2022", "exp_helios_2017"),
        category="semantic",
    ),
]


_TOKEN_RE = re.compile(r"[a-z0-9_/+.-]+")

_CONCEPT_CLUSTERS: dict[str, tuple[str, ...]] = {
    "formal_verification": ("z3", "smt", "cegis", "prolog", "predicate", "logic", "constraint"),
    "security_compliance": ("gdpr", "bdsg", "iso", "27001", "rbac", "dlp", "devsecops", "security"),
    "test_automation": ("qa", "test", "selenium", "pytest", "robot", "jmeter", "locust", "bdd"),
    "data_etl": ("etl", "telemetry", "pipeline", "postgresql", "jsonb", "tick", "kdb", "hl7"),
    "logistics_enterprise": ("logistics", "parcel", "bpmn", "ecm", "kiosk", "banking", "oracle"),
}


def _tokenize(text: str) -> list[str]:
    return [tok for tok in _TOKEN_RE.findall(text.lower()) if len(tok) > 1]


def deterministic_concept_vector(text: str, dims: int = 32) -> list[float]:
    """Deterministic semantic-bucket + hashed n-gram embedding for offline IR tests."""
    tokens = _tokenize(text)
    vec = [0.0] * dims
    for idx, (_, keywords) in enumerate(_CONCEPT_CLUSTERS.items()):
        hits = sum(1 for tok in tokens if any(kw in tok for kw in keywords))
        if hits > 0:
            vec[idx] = 2.0 + math.log1p(hits)
    offset = len(_CONCEPT_CLUSTERS)
    span = dims - offset
    for tok in tokens:
        bucket = offset + (sum(ord(ch) for ch in tok) % span)
        vec[bucket] += 0.35
    norm = math.sqrt(sum(v * v for v in vec)) or 1.0
    return [v / norm for v in vec]


def _cosine_similarity(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b, strict=True))


class InMemoryHybridEngine:
    """Offline reference implementation mirroring PgHybridStore RRF (k=60) semantics."""

    def __init__(self, records: list[ExperienceRecord]) -> None:
        self._records = list(records)
        self._vectors: dict[str, list[float]] = {
            rec.record_id: deterministic_concept_vector(
                f"{rec.role} {rec.company} {' '.join(rec.skills)} {rec.summary}"
            )
            for rec in self._records
        }
        self._doc_tokens: dict[str, list[str]] = {
            rec.record_id: _tokenize(f"{rec.role} {' '.join(rec.skills)} {rec.summary}")
            for rec in self._records
        }

    def dense_search(
        self, query_text: str, top_k: int = 3
    ) -> list[tuple[ExperienceRecord, float]]:
        q_vec = deterministic_concept_vector(query_text)
        scored = [
            (rec, _cosine_similarity(q_vec, self._vectors[rec.record_id]))
            for rec in self._records
        ]
        scored.sort(key=lambda item: item[1], reverse=True)
        return scored[:top_k]

    def lexical_search(
        self, query_text: str, top_k: int = 3
    ) -> list[tuple[ExperienceRecord, float]]:
        q_tokens = set(_tokenize(query_text))
        scored: list[tuple[ExperienceRecord, float]] = []
        for rec in self._records:
            d_tokens = self._doc_tokens[rec.record_id]
            if not d_tokens:
                continue
            tf_hits = sum(1 for tok in d_tokens if tok in q_tokens)
            if tf_hits > 0:
                score = tf_hits / math.sqrt(len(d_tokens))
                scored.append((rec, score))
        scored.sort(key=lambda item: item[1], reverse=True)
        return scored[:top_k]

    def hybrid_search(
        self, query_text: str, top_k: int = 3, rrf_k: float = 60.0
    ) -> list[tuple[ExperienceRecord, float]]:
        vec_ranked = self.dense_search(query_text, top_k=20)
        fts_ranked = self.lexical_search(query_text, top_k=20)
        vec_pos = {rec.record_id: idx + 1 for idx, (rec, _) in enumerate(vec_ranked)}
        fts_pos = {rec.record_id: idx + 1 for idx, (rec, _) in enumerate(fts_ranked)}
        fused: list[tuple[ExperienceRecord, float]] = []
        for rec in self._records:
            rid = rec.record_id
            r_vec = vec_pos.get(rid)
            r_fts = fts_pos.get(rid)
            score = (1.0 / (rrf_k + r_vec) if r_vec is not None else 0.0) + (
                1.0 / (rrf_k + r_fts) if r_fts is not None else 0.0
            )
            fused.append((rec, score))
        fused.sort(key=lambda item: item[1], reverse=True)
        return fused[:top_k]


def compute_recall_at_k(
        retrieved_ids: list[str], relevant_ids: tuple[str, ...], k: int = 3
) -> float:
    if not relevant_ids:
        return 1.0
    top_set = set(retrieved_ids[:k])
    rel_set = set(relevant_ids)
    # Standard IR Recall@K capped by min(K, |relevant|) so K=3 cannot penalize |relevant| > 3
    denom = min(k, len(rel_set))
    return len(top_set & rel_set) / float(denom)


def compute_reciprocal_rank(retrieved_ids: list[str], relevant_ids: tuple[str, ...]) -> float:
    rel_set = set(relevant_ids)
    for rank_idx, rid in enumerate(retrieved_ids, start=1):
        if rid in rel_set:
            return 1.0 / float(rank_idx)
    return 0.0


def compute_p95_ms(latencies_ms: list[float]) -> float:
    if not latencies_ms:
        return 0.0
    ordered = sorted(latencies_ms)
    idx = min(len(ordered) - 1, math.ceil(0.95 * len(ordered)) - 1)
    return ordered[idx]


def evaluate_retrieval_mode(
    search_fn: Callable[[str, int], list[tuple[ExperienceRecord, float]]],
    queries: list[GoldenQuery],
    mode: RetrievalMode,
    suite_name: str = "cr011_golden_v1",
    top_k: int = 3,
    min_recall: float = 0.90,
    min_mrr: float = 0.85,
    max_p95_ms: float = 150.0,
) -> BenchmarkReport:
    recalls: list[float] = []
    rrs: list[float] = []
    latencies_ms: list[float] = []

    for q in queries:
        t0 = time.perf_counter()
        hits = search_fn(q.query_text, top_k)
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        latencies_ms.append(elapsed_ms)

        hit_ids = [rec.record_id for rec, _ in hits]
        recalls.append(compute_recall_at_k(hit_ids, q.relevant_ids, k=top_k))
        rrs.append(compute_reciprocal_rank(hit_ids, q.relevant_ids))

    mean_recall = sum(recalls) / float(len(recalls))
    mean_mrr = sum(rrs) / float(len(rrs))
    p95_ms = compute_p95_ms(latencies_ms)
    passed = (mean_recall >= min_recall) and (mean_mrr >= min_mrr) and (p95_ms < max_p95_ms)

    return BenchmarkReport(
        suite_name=suite_name,
        mode=mode,
        query_count=len(queries),
        recall_at_k=round(mean_recall, 4),
        mrr=round(mean_mrr, 4),
        p95_latency_ms=round(p95_ms, 3),
        passed_gate=passed,
    )


def persist_benchmark_report(db_path: str | Path, report: BenchmarkReport) -> None:
    """Persist IR benchmark report to DuckDB (compatible with sandbox-init telemetry schema)."""
    conn = duckdb.connect(str(db_path))
    try:
        conn.execute("SET memory_limit='512MB'; SET threads=2;")
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS rag_benchmarks (
                ts TIMESTAMP DEFAULT current_timestamp,
                suite_name VARCHAR NOT NULL,
                mode VARCHAR NOT NULL,
                query_count INTEGER NOT NULL,
                recall_at_k DOUBLE NOT NULL,
                mrr DOUBLE NOT NULL,
                p95_latency_ms DOUBLE NOT NULL,
                passed_gate BOOLEAN NOT NULL
            )
            """
        )
        conn.execute(
            """
            INSERT INTO rag_benchmarks (
                suite_name, mode, query_count, recall_at_k, mrr, p95_latency_ms, passed_gate
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            [
                report.suite_name,
                report.mode,
                report.query_count,
                report.recall_at_k,
                report.mrr,
                report.p95_latency_ms,
                report.passed_gate,
            ],
        )
    finally:
        conn.close()

```

---
### File: `docs/dev-log/20261122-155247_cr-011_rag-store.py`
```py
# Target: src/interview_ops/rag_store.py
from __future__ import annotations

import json
import os
from typing import Any

import httpx
import psycopg
from pgvector.psycopg import register_vector

from interview_ops.contracts import ExperienceRecord

DEFAULT_DSN = os.getenv(
    "POSTGRES_DSN", "postgresql://dev:dev@host.docker.internal:15432/interview_ops"
)
DEFAULT_OLLAMA_URL = os.getenv("OLLAMA_URL", "http://ollama:11434")
DEFAULT_EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")


async def embed_text(
    client: httpx.AsyncClient,
    text: str,
    ollama_url: str = DEFAULT_OLLAMA_URL,
    model: str = DEFAULT_EMBED_MODEL,
) -> list[float]:
    resp = await client.post(
        f"{ollama_url}/api/embed",
        json={"model": model, "input": text},
        timeout=60.0,
    )
    resp.raise_for_status()
    data = resp.json()
    return [float(x) for x in data["embeddings"][0]]


def _row_to_record(row: tuple[Any, ...]) -> tuple[ExperienceRecord, float]:
    skills_raw: Any = row[5]
    skills = json.loads(skills_raw) if isinstance(skills_raw, str) else list(skills_raw)
    rec = ExperienceRecord(
        record_id=str(row[0]),
        company=str(row[1]),
        role=str(row[2]),
        start_year=int(row[3]),
        end_year=int(row[4]),
        skills=skills,
        summary=str(row[6]),
    )
    return rec, float(row[7])


class PgHybridStore:
    """SSOT store in pgvector (rhino) with hybrid RRF search (Vector + BM25/tsvector)."""

    def __init__(self, dsn: str = DEFAULT_DSN) -> None:
        self._dsn = dsn

    def init_schema(self) -> None:
        with psycopg.connect(self._dsn, autocommit=True) as conn:
            conn.execute("CREATE EXTENSION IF NOT EXISTS vector;")
            register_vector(conn)
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS ssot_records (
                    record_id VARCHAR(64) PRIMARY KEY,
                    company VARCHAR(128) NOT NULL,
                    role VARCHAR(128) NOT NULL,
                    start_year INTEGER NOT NULL,
                    end_year INTEGER NOT NULL,
                    skills_json JSONB NOT NULL,
                    summary TEXT NOT NULL,
                    fts tsvector GENERATED ALWAYS AS (
                        to_tsvector('english', coalesce(role, '') || ' ' || coalesce(summary, ''))
                    ) STORED,
                    embedding VECTOR(768) NOT NULL
                );
                """
            )
            conn.execute(
                "CREATE INDEX IF NOT EXISTS idx_ssot_fts ON ssot_records USING GIN (fts);"
            )

    def upsert_record(self, rec: ExperienceRecord, embedding: list[float]) -> None:
        with psycopg.connect(self._dsn, autocommit=True) as conn:
            register_vector(conn)
            conn.execute(
                """
                INSERT INTO ssot_records (
                    record_id, company, role, start_year, end_year, skills_json, summary, embedding
                )
                VALUES (%s, %s, %s, %s, %s, %s::jsonb, %s, %s)
                ON CONFLICT (record_id) DO UPDATE SET
                    company = EXCLUDED.company,
                    role = EXCLUDED.role,
                    start_year = EXCLUDED.start_year,
                    end_year = EXCLUDED.end_year,
                    skills_json = EXCLUDED.skills_json,
                    summary = EXCLUDED.summary,
                    embedding = EXCLUDED.embedding;
                """,
                (
                    rec.record_id,
                    rec.company,
                    rec.role,
                    rec.start_year,
                    rec.end_year,
                    json.dumps(rec.skills),
                    rec.summary,
                    embedding,
                ),
            )

    def dense_search(
        self, query_embedding: list[float], top_k: int = 3
    ) -> list[tuple[ExperienceRecord, float]]:
        """Pure dense cosine similarity retrieval over pgvector."""
        sql = """
        SELECT record_id, company, role, start_year, end_year,
               skills_json, summary, 1.0 - (embedding <=> %s::vector) AS cosine_sim
        FROM ssot_records
        ORDER BY embedding <=> %s::vector
        LIMIT %s;
        """
        with psycopg.connect(self._dsn) as conn:
            register_vector(conn)
            rows = conn.execute(sql, (query_embedding, query_embedding, top_k)).fetchall()
            return [_row_to_record(row) for row in rows]

    def lexical_search(
        self, query_text: str, top_k: int = 3
    ) -> list[tuple[ExperienceRecord, float]]:
        """Pure lexical full-text retrieval using PostgreSQL tsvector/ts_rank_cd."""
        sql = """
        SELECT record_id, company, role, start_year, end_year,
               skills_json, summary,
               ts_rank_cd(fts, plainto_tsquery('english', %s)) AS fts_score
        FROM ssot_records
        WHERE fts @@ plainto_tsquery('english', %s)
        ORDER BY fts_score DESC
        LIMIT %s;
        """
        with psycopg.connect(self._dsn) as conn:
            rows = conn.execute(sql, (query_text, query_text, top_k)).fetchall()
            return [_row_to_record(row) for row in rows]

    def hybrid_search(
        self, query_text: str, query_embedding: list[float], top_k: int = 3
    ) -> list[tuple[ExperienceRecord, float]]:
        """Reciprocal Rank Fusion (RRF, k=60) over cosine distance and ts_rank_cd."""
        sql = """
        WITH vec_ranked AS (
            SELECT record_id,
                   ROW_NUMBER() OVER (ORDER BY embedding <=> %s::vector) AS r_vec
            FROM ssot_records
            LIMIT 20
        ),
        fts_ranked AS (
            SELECT record_id,
                   ROW_NUMBER() OVER (
                       ORDER BY ts_rank_cd(fts, plainto_tsquery('english', %s)) DESC
                   ) AS r_fts
            FROM ssot_records
            WHERE fts @@ plainto_tsquery('english', %s)
            LIMIT 20
        ),
        fused AS (
            SELECT COALESCE(v.record_id, f.record_id) AS record_id,
                   COALESCE(1.0 / (60.0 + v.r_vec), 0.0)
                   + COALESCE(1.0 / (60.0 + f.r_fts), 0.0) AS rrf_score
            FROM vec_ranked v
            FULL OUTER JOIN fts_ranked f ON v.record_id = f.record_id
        )
        SELECT s.record_id, s.company, s.role, s.start_year, s.end_year,
               s.skills_json, s.summary, f.rrf_score
        FROM fused f
        JOIN ssot_records s ON s.record_id = f.record_id
        ORDER BY f.rrf_score DESC
        LIMIT %s;
        """
        with psycopg.connect(self._dsn) as conn:
            register_vector(conn)
            rows = conn.execute(sql, (query_embedding, query_text, query_text, top_k)).fetchall()
            return [_row_to_record(row) for row in rows]

```

---
### File: `docs/dev-log/20261122-155247_cr-011_test-rrf-benchmark.py`
```py
# Target: tests/test_rrf_benchmark.py
from __future__ import annotations

import os
from pathlib import Path

import duckdb
import httpx
import pytest

from interview_ops.benchmark import (
    GOLDEN_QUERIES,
    GOLDEN_SSOT_CORPUS,
    InMemoryHybridEngine,
    evaluate_retrieval_mode,
    persist_benchmark_report,
)
from interview_ops.rag_store import PgHybridStore, embed_text


def test_offline_hybrid_rrf_meets_recall_mrr_and_latency_gates(tmp_path: Path) -> None:
    engine = InMemoryHybridEngine(GOLDEN_SSOT_CORPUS)
    db_file = tmp_path / "rag_telemetry.duckdb"

    dense_report = evaluate_retrieval_mode(
        engine.dense_search,
        GOLDEN_QUERIES,
        mode="dense",
        suite_name="cr011_offline_golden",
    )
    lexical_report = evaluate_retrieval_mode(
        engine.lexical_search,
        GOLDEN_QUERIES,
        mode="lexical",
        suite_name="cr011_offline_golden",
    )
    hybrid_report = evaluate_retrieval_mode(
        engine.hybrid_search,
        GOLDEN_QUERIES,
        mode="hybrid_rrf",
        suite_name="cr011_offline_golden",
    )

    for rep in (dense_report, lexical_report, hybrid_report):
        persist_benchmark_report(db_file, rep)

    assert hybrid_report.recall_at_k >= 0.90
    assert hybrid_report.mrr >= 0.85
    assert hybrid_report.p95_latency_ms < 150.0
    assert hybrid_report.passed_gate is True

    # Hybrid RRF (k=60) must outperform or match standalone dense and lexical modes
    assert hybrid_report.recall_at_k >= dense_report.recall_at_k
    assert hybrid_report.recall_at_k >= lexical_report.recall_at_k
    assert hybrid_report.mrr >= dense_report.mrr
    assert hybrid_report.mrr >= lexical_report.mrr

    conn = duckdb.connect(str(db_file))
    try:
        rows = conn.execute(
            "SELECT mode, passed_gate FROM rag_benchmarks ORDER BY mode"
        ).fetchall()
    finally:
        conn.close()

    assert len(rows) == 3
    by_mode = {str(mode): bool(passed) for mode, passed in rows}
    assert by_mode["hybrid_rrf"] is True


@pytest.mark.integration
@pytest.mark.asyncio
async def test_live_pgvector_hybrid_rrf_benchmark(tmp_path: Path) -> None:
    dsn = os.getenv(
        "POSTGRES_DSN", "postgresql://dev:dev@host.docker.internal:15432/interview_ops"
    )
    ollama_url = os.getenv("OLLAMA_URL", "http://ollama:11434")
    telemetry_db = Path(
        os.getenv("AUDIT_DB_PATH", str(tmp_path / "live_rag_telemetry.duckdb"))
    )

    store = PgHybridStore(dsn=dsn)
    store.init_schema()

    query_vecs: dict[str, list[float]] = {}
    async with httpx.AsyncClient() as client:
        for rec in GOLDEN_SSOT_CORPUS:
            doc_text = f"{rec.role} at {rec.company}: {', '.join(rec.skills)}. {rec.summary}"
            vec = await embed_text(client, doc_text, ollama_url=ollama_url)
            store.upsert_record(rec, vec)

        for q in GOLDEN_QUERIES:
            query_vecs[q.query_id] = await embed_text(
                client, q.query_text, ollama_url=ollama_url
            )

    q_by_text = {q.query_text: q.query_id for q in GOLDEN_QUERIES}

    hybrid_report = evaluate_retrieval_mode(
        lambda text, k: store.hybrid_search(text, query_vecs[q_by_text[text]], top_k=k),
        GOLDEN_QUERIES,
        mode="hybrid_rrf",
        suite_name="cr011_live_rhino_pgvector",
    )
    persist_benchmark_report(telemetry_db, hybrid_report)

    assert hybrid_report.recall_at_k >= 0.90
    assert hybrid_report.mrr >= 0.85
    assert hybrid_report.p95_latency_ms < 150.0
    assert hybrid_report.passed_gate is True

```

---
### File: `docs/dev-log/20261122-170306_cr-014_ci.yml`
```yml
# Target: docs/ci/ci.yml
name: Deterministic Verification & CycloneDX SBOM

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

permissions:
  contents: read

jobs:
  verify-and-sbom:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python 3.12
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip

      - name: Install package, dev tools, and CycloneDX
        run: |
          python -m pip install --upgrade pip
          pip install -e ".[dev]" cyclonedx-bom

      - name: Ruff lint
        run: ruff check src tests

      - name: Mypy strict typecheck
        run: mypy src tests --strict

      - name: Pytest unit, property, MCP contract, and hygiene suites
        run: pytest -v -m "not integration"

      - name: Generate CycloneDX SBOM
        run: cyclonedx-py environment -o sbom.cdx.json

      - name: Upload CycloneDX SBOM artifact
        uses: actions/upload-artifact@v4
        with:
          name: cyclonedx-sbom
          path: sbom.cdx.json
          retention-days: 30

```

---
### File: `docs/dev-log/20261122-170306_cr-014_publish-to-github.sh`
```sh
# Target: scripts/publish_to_github.sh
#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

if [[ ! -f docs/ci/ci.yml ]]; then
  echo "ERROR: docs/ci/ci.yml not found" >&2
  exit 1
fi

if [[ -n "$(git status --porcelain)" ]]; then
  echo "ERROR: Working tree is dirty. Commit or stash changes before publishing." >&2
  exit 1
fi

.venv/bin/ruff check src tests
.venv/bin/mypy src tests --strict
.venv/bin/pytest -v -m "not integration"

mkdir -p .github/workflows
git mv docs/ci/ci.yml .github/workflows/ci.yml
rmdir docs/ci 2>/dev/null || true

git add .github/workflows/ci.yml
git commit -m "ci: activate GitHub Actions verification and CycloneDX SBOM pipeline"

echo "Ready to publish. Run:"
echo "  gh repo edit --visibility public --accept-visibility-change-consequences && git push origin main --tags"

```

---
### File: `docs/dev-log/20261122-170306_cr-014_test-release-hygiene.py`
```py
# Target: tests/test_release_hygiene.py
from __future__ import annotations

import re
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]

# Forbidden patterns in tracked repository files prior to public release
FORBIDDEN_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("WORKSTATION_HOME_PATH", re.compile(r"/home/" r"serg(?:/|\b)")),
    ("PRIVATE_KEY_HEADER", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("OPENAI_OR_SK_TOKEN", re.compile(r"\bsk-[A-Za-z0-9]{20,}\b")),
    ("GITHUB_PAT_TOKEN", re.compile(r"\b(?:ghp|gho|github_pat)_[A-Za-z0-9_]{20,}\b")),
    ("AWS_ACCESS_KEY", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("REAL_PHONE_NUMBER", re.compile(r"\+49\s?1[567]\d[\s-]?\d{6,8}")),
)

FORBIDDEN_TRACKED_SUFFIXES: tuple[str, ...] = (
    ".duckdb",
    ".duckdb.wal",
    ".log",
    ".stdout",
    ".stderr",
    ".env",
)


def _git_tracked_files() -> list[Path]:
    proc = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=REPO_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    rel_paths = [p for p in proc.stdout.split("\x00") if p]
    return [REPO_ROOT / p for p in rel_paths]


def test_no_secrets_pii_or_forbidden_artifacts_in_tracked_files() -> None:
    tracked = _git_tracked_files()
    assert len(tracked) >= 10, "Expected tracked repository files from git ls-files"

    violations: list[str] = []
    for path in tracked:
        rel = path.relative_to(REPO_ROOT).as_posix()
        if rel.endswith(FORBIDDEN_TRACKED_SUFFIXES) or rel == ".env":
            violations.append(f"FORBIDDEN_TRACKED_FILE: {rel}")
            continue
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for code, pattern in FORBIDDEN_PATTERNS:
            if pattern.search(text):
                violations.append(f"{code} in {rel}")

    assert not violations, "Release hygiene gate failed:\n" + "\n".join(violations)


def test_staged_ci_and_publish_script_ready_for_public_promotion() -> None:
    staged_ci = REPO_ROOT / "docs" / "ci" / "ci.yml"
    active_ci = REPO_ROOT / ".github" / "workflows" / "ci.yml"
    publish_script = REPO_ROOT / "scripts" / "publish_to_github.sh"

    assert publish_script.is_file(), "Missing scripts/publish_to_github.sh"
    script_text = publish_script.read_text(encoding="utf-8")
    assert ".venv/bin/ruff check src tests" in script_text
    assert ".venv/bin/mypy src tests --strict" in script_text
    assert '.venv/bin/pytest -v -m "not integration"' in script_text
    assert "git mv docs/ci/ci.yml .github/workflows/ci.yml" in script_text

    # Before public promotion, CI stays staged in docs/ci/ci.yml
    if not active_ci.exists():
        assert staged_ci.is_file(), "Missing staged CI blueprint docs/ci/ci.yml"
        ci_text = staged_ci.read_text(encoding="utf-8")
    else:
        ci_text = active_ci.read_text(encoding="utf-8")

    for expected_step in (
        "ruff check src tests",
        "mypy src tests --strict",
        'pytest -v -m "not integration"',
        "cyclonedx-py environment -o sbom.cdx.json",
    ):
        assert expected_step in ci_text, f"Missing '{expected_step}' in CI workflow"


@pytest.mark.parametrize(
    ("code", "sample"),
    [
        ("WORKSTATION_HOME_PATH", "ARTIFACT: /home/" + "serg/projects/sandbox-init/logs/run.log"),
        ("PRIVATE_KEY_HEADER", "-----BEGIN OPENSSH " + "PRIVATE KEY-----"),
        ("OPENAI_OR_SK_TOKEN", "api_key = 'sk-" + "proj1234567890abcdefghij'"),
        ("GITHUB_PAT_TOKEN", "token = 'ghp_" + "1234567890abcdefghijklmnop'"),
        ("AWS_ACCESS_KEY", "aws_id = 'AKIA" + "IOSFODNN7EXAMPLE'"),
        ("REAL_PHONE_NUMBER", "contact: +49" + "15100000000"),
    ],
)
def test_hygiene_patterns_catch_seeded_leaks(code: str, sample: str) -> None:
    matched = [name for name, pat in FORBIDDEN_PATTERNS if pat.search(sample)]
    assert code in matched

```

---
### File: `docs/dev-log/20261122-171633_cr-015_ARCHITECTURE.md`
```md
# Target: docs/ARCHITECTURE.md
# Architecture & Formal Verification Design — `interview-ops`

Domain-level architecture for grounded hybrid RAG (`pgvector` + `tsvector` RRF on `rhino`) coupled with symbolic Z3 Single Source of Truth (SSOT) verification on `hippo`. Part of the [`sandbox-init`](https://github.com/spanskikh/sandbox-init) cluster.

## 1. Cross-Node Hybrid Retrieval & Verification Flow
```mermaid
flowchart LR
    JD[Target Job Description] --> EMB[Ollama: nomic-embed-text 768-d]
    EMB -->|SSH Tunnel 15432 -> 5432| PG[(rhino: PostgreSQL + pgvector)]
    PG -->|Reciprocal Rank Fusion k=60| LLM[Ollama: qwen2.5-coder:7b]
    LLM -->|TailoredAnswerProposal| LEX[Lexical Skill & Year Extractor CR-003]
    LEX --> Z3{Z3 SSOT Fact-Checker}
    Z3 -->|SAT: Grounded Claims + Honest Gaps} OUT[Verified Output]
    Z3 -->|UNSAT: Skill/Year/Entity Drift| LLM
```

## 2. Architecture Decision Records (ADR)
- **ADR-INT-001 (Hybrid RRF over Dense-Only Vector Search):** Combines cosine similarity (`pgvector`) with lexical `ts_rank_cd` (`GIN tsvector`) via Reciprocal Rank Fusion (`k=60`) so exact tool names (`Z3`, `DuckDB`, `FastMCP`i) are never lost to semantic smoothing.
- **ADR-INT-002 (Free-Text Lexical Extraction Guard — CR-003):** Deterministic boundary-aware extraction scans `bullet_text` for unverified skills and 4-digit years, feeding them directly into Z3 SSOT subset constraints to block skill sneak-in hallucinations.
- **ADR-INT-003 (Explicit Skill-Gap Separation):** Missing job requirements must be emitted in `missing_required_skills` rather than fabricated inside experience bullets.

## 3. Trade-offs & Risk Control Matrix
- **PII & Career History Privacy:** 100% local inference on `hippo` and loopback-bound PostgreSQL on `rhino` over encrypted SSH tunnel (`pg-tunnel-rhino`); GDPR/BDSG compliant.
- **Free-Text Paraphrase Drift:** Deterministic lexical skill/year extractor closes exact token sneak-in (`CR-003`); expand canonical skill alias dictionary as SSOT grows.

```

---
### File: `docs/dev-log/20261122-171633_cr-015_README.md`
```md
# Target: README.md
# interview-ops — Grounded Hybrid RAG & Z3 Fact-Checker


> **Change Management:** See [`CHANGELOG.md`](CHANGELOG.md) for formal Change Requests (`CR`), mitigated risks, and QA verification evidence.
Distributed pipeline for tailored CV generation with formal anti-hallucination guarantees. Combines hybrid retrieval (`pgvector` cosine distance + PostgreSQL `tsvector` Reciprocal Rank Fusion on `rhino`) with symbolic Z3 verification against a Single Source of Truth (SSOT) on `hippo`.

> Part of the [`sandbox-init`](https://github.com/spanskikh/sandbox-init) neuro-symbolic cluster. See [`docs/ARCHITECTURE.md`](https://github.com/spanskikh/sandbox-init/blob/main/docs/ARCHITECTURE.md) for system design and ADRs.

## Distributed Architecture (`hippo` <-> `rhino`)
```mermaid
flowchart LR
    subgraph hippo [Node: hippo - Compute & Verification]
        EMB[Ollama: nomic-embed-text]
        LLM[Ollama: qwen2.5-coder:7b]
        Z3[Z3 SSOT Fact-Checker]
    end
    subgraph rhino [Node: rhino - Persistence]
        PG[(PostgreSQL + pgvector)]
    end
    EMB -->|768-d Vector + Query| PG
    PG -->|Hybrid RRF Top-K SSOT| LLM
    LLM -->|TailoredAnswerProposal| Z3
    Z3 -->|UNSAT: Hallucinated Skill / Year Drift| LLM
    Z3 -->|SAT: Grounded Claims + Honest Gaps| OUT[Verified Output]
```

## Factuality Invariants (Z3)
* **Referential Grounding:** Every generated `claim` must reference a valid `source_record_id` in the retrieved SSOT.
* **Chronological & Entity Lock:** Company name, `start_year`, and `end_year` must match the SSOT record identically.
* **Skill Subset Invariant:** Claimed skills must form a subset of that role's verified stack (`claimed_skills <= ssot.skills`); unverified requirements are separated into `missing_required_skills`.

## Sample CEGIS Execution
```text
Hybrid RRF Top-2 from rhino pgvector:
  - exp_vektor_2025 (Vektor FinTech (Berlin)) RRF=0.0164
  - exp_infineon_2024 (Infineon Technologies (Munich)) RRF=0.0161
CEGIS Converged: True in 2 iter(s)
  Verified Claims: ['exp_vektor_2025', 'exp_infineon_2024']
  Honest Skill Gaps: ['Kubernetes']
```

## MCP Tools (`FastMCP` / `stdio`)
* `hybrid_search_ssot` — Hybrid RRF search (`pgvector` cosine + `ts_rank_cd`) over SSOT experience records.
* `generate_verified_cv_claims` — Retrieves relevant experience and synthesizes Z3-verified CV claims.
* `audit_cv_proposal` — Standalone Z3 audit of generated resume claims against SSOT records.

## Quickstart & QA Gate
```bash
docker compose build rag-qa
docker compose run --rm rag-qa sh -c "ruff check src tests && mypy src tests && pytest -v"
docker compose run --rm rag-qa python -m interview_ops.cegis
```

```

---
### File: `docs/dev-log/20261122-192500_v0.6.0_retro-refine-closure.md`
```md
# Dev-Log: v0.6.0 Closure Artifacts for interview-ops

- Created `docs/releases/v0.6.0-retrospective.md`
- Created `docs/releases/v0.7.0-refine.md`

```

---
### File: `docs/ENGINEERING_PROFILE.md`
```md
# Engineering Profile — `interview-ops`

> **Architectural Role:** Grounded Hybrid RAG & `Z3` Factuality Guard (`C1` Maturity Tier)

## 1. Concepts and Theories
- **Hybrid Lexical & Semantic Information Retrieval:** Combines sparse exact-term scoring (`BM25` / lexical overlap) with dense semantic embeddings fused via **Reciprocal Rank Fusion (`RRF`)** (`score = sum(1 / (k + rank_i))`) to eliminate single-retriever blind spots.
- **Neuro-Symbolic Factuality & Temporal Gating:** Extracts structured claims (entities, roles, organizations, employment/project date intervals) from candidate RAG answers and verifies them in `Z3` against grounded corpus facts—blocking anachronisms, hallucinated employers, and unsupported claims.
- **CEGIS Answer Repair Loop:** When `Z3` flags an `UNSAT` claim (e.g., year mismatch or ungrounded entity), the counterexample feeds back into constrained regeneration until all assertions hold or the system fails closed.
- **Deterministic IR Evaluation:** Benchmarks retrieval quality using standard Information Retrieval metrics (`Recall@k`, `MRR`, tail latency `p95`) over a curated Golden Dataset.

## 2. Frameworks and Libraries
| Layer | Technology | Version / Spec | Role in `interview-ops` |
| :--- | :--- | :--- | :--- |
| **Hybrid Retrieval & Store** | `duckdb` | `>=1.1.0` | Stores chunked corpus, lexical/vector indices, and executes deterministic `RRF` ranking queries. |
| **Formal Factuality Guard** | `z3-solver` | `>=4.13.0` | Proves entity membership and temporal interval consistency (`start_year <= end_year`, corpus grounding). |
| **Relational Persistence** | `psycopg[binary]` | `>=3.2.0` | PostgreSQL v3 driver for multi-node shared session/audit persistence across cluster nodes. |
| **Contracts & Protocol** | `pydantic`, `fastmcp` | `>=2.9.0`, `>=2.0.0` | Structured claim extraction models and `FastMCP` `stdio` tools (`search_evidence`, `verify_claim`). |
| **HTTP & QA Tooling** | `httpx`, `pytest`, `hypothesis`, `mypy` | Python `>=3.12` | Local `Ollama` embedding/generation transport, Golden IR benchmark suite, `--strict` typing (`14` files). |

## 3. Dev Tools and Environment
- **Distributed Local Cluster:** Calculate Linux Desktop (KDE, Kernel `6.18+`) across two Intel Core i5-9500 workstation nodes (`24 GiB` primary compute/storage node + `16 GiB` secondary node) connected via Gigabit Ethernet.
- **Local Embedding & Inference:** Offline `Ollama` (`127.0.0.1:11434`) serving local embedding and generative models with deterministic `seed=42` and `temperature=0.0`.
- **CI/CD & Artifact Verification:** GitHub Actions executing `ruff`, `mypy --strict`, offline `pytest` IR/Z3 regression suites, and `CycloneDX` SBOM generation.

## 4. Processes and Procedures
- **Golden Dataset IR Regression Gate:** Every change to chunking, `RRF` weighting, or `Z3` claim constraints is benchmarked against deterministic query-relevance pairs before merge.
- **Strict Grounding & Anti-Hallucination Policy:** Generated career/technical assertions cannot bypass `Z3` entity/temporal verification; ungrounded claims trigger `UNSAT` rejection rather than silent fallback.
- **Hygiene & Release Traceability:** Automated PII/secret scanning (`tests/test_release_hygiene.py`), `CR-XXX` changelog linking, and retrospective documentation (`docs/releases/`).

## 5. Test Approach, Tools, Environment & Metrics
- **Verification Pyramid:**
  1. *Retrieval Quality Benchmarks:* Automated `Recall@3` and Mean Reciprocal Rank (`MRR`) assertions over the Golden Dataset + `p95` query latency profiling.
  2. *Symbolic Fact-Checker Tests:* Adversarial claim injection (swapped dates, fabricated organizations, boundary years) verified against `Z3` `UNSAT` counterexamples + `Hypothesis` fuzzing.
  3. *MCP `stdio` & Hygiene Gates:* JSON-RPC contract tests for all exposed tools + documentation quality auditor.
- **Empirical Baseline Metrics (`v0.6.0` -> `v0.7.0`):**
  - **Retrieval Precision:** `Recall@3 = 0.9375`, `MRR = 1.0000` on the Golden evaluation benchmark.
  - **Tail Latency:** `p95 = 72.217 ms` end-to-end hybrid `RRF` retrieval + `Z3` claim verification on local CPU.
  - **Offline Fast Suite:** `27 passed`, `0` `mypy --strict` errors across `14` source files.

```

---
### File: `pyproject.toml`
```toml
[project]
name = "interview-ops"
version = "0.10.1"
requires-python = ">=3.12"
dependencies = [
    "fastmcp>=2.0.0",
    "pydantic>=2.9.0",
    "duckdb>=1.1.0",
    "z3-solver>=4.13.0",
    "httpx>=0.28.0",
    "psycopg[binary]>=3.2.0",
    "pgvector>=0.3.5",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.3.0",
    "pytest-asyncio>=0.24.0",
    "mypy>=1.11.0",
    "ruff>=0.6.0",
    "hypothesis>=6.112.0",
    "cyclonedx-bom>=4.0.0",
]

[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]

[tool.mypy]
python_version = "3.12"
strict = true
ignore_missing_imports = true

[tool.pytest.ini_options]
pythonpath = ["src"]
testpaths = ["tests"]
asyncio_mode = "auto"
asyncio_default_fixture_loop_scope = "function"

markers = [
    "integration: live cluster tests requiring Ollama and/or PostgreSQL",
]

```

---
### File: `.pytest_cache/README.md`
```md
# pytest cache directory #

This directory contains data from the pytest's cache plugin,
which provides the `--lf` and `--ff` options, as well as the `cache` fixture.

**Do not** commit this to version control.

See [the docs](https://docs.pytest.org/en/stable/how-to/cache.html) for more information.

```

---
### File: `README.md`
```md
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

```

---
### File: `scripts/publish_to_github.sh`
```sh
#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

if [[ ! -f docs/ci/ci.yml ]]; then
  echo "ERROR: docs/ci/ci.yml not found" >&2
  exit 1
fi

if [[ -n "$(git status --porcelain)" ]]; then
  echo "ERROR: Working tree is dirty. Commit or stash changes before publishing." >&2
  exit 1
fi

.venv/bin/ruff check src tests
.venv/bin/mypy src tests --strict
.venv/bin/pytest -v -m "not integration"

mkdir -p .github/workflows
git mv docs/ci/ci.yml .github/workflows/ci.yml
rmdir docs/ci 2>/dev/null || true

git add .github/workflows/ci.yml
git commit -m "ci: activate GitHub Actions verification and CycloneDX SBOM pipeline"

echo "Ready to publish. Run:"
echo "  gh repo edit --visibility public --accept-visibility-change-consequences && git push origin main --tags"

```

---
### File: `scripts/run_logged.sh`
```sh
#!/usr/bin/env bash
set -uo pipefail

if [ $# -lt 3 ] || [ "$2" != "--" ]; then
  echo "Usage: $0 <task_name> -- <command...>" >&2
  exit 2
fi

TASK_NAME="$1"
shift 2

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOG_DIR="${ROOT_DIR}/logs"
mkdir -p "${LOG_DIR}"

STAMP="$(date +%Y%m%d-%H%M%S)"
PREFIX="${LOG_DIR}/${STAMP}_${TASK_NAME}"
OUT_FILE="${PREFIX}.stdout"
ERR_FILE="${PREFIX}.stderr"
ALL_FILE="${PREFIX}.log"

START_ISO="$(date -Iseconds)"
START_EPOCH="$(date +%s)"

{
  echo "=== RUN START: ${START_ISO} | TASK: ${TASK_NAME} ==="
  echo "CMD: $*"
} | tee -a "${ALL_FILE}"

set +e
"$@" \
  > >(tee -a "${OUT_FILE}" "${ALL_FILE}") \
  2> >(tee -a "${ERR_FILE}" "${ALL_FILE}" >&2)
EXIT_CODE=$?
set -e

# Allow process substitution tee buffers to flush cleanly
sleep 0.05

END_ISO="$(date -Iseconds)"
END_EPOCH="$(date +%s)"
DURATION="$((END_EPOCH - START_EPOCH))"

{
  echo "=== RUN END: ${END_ISO} | DURATION: ${DURATION}s | EXIT_CODE: ${EXIT_CODE} ==="
  echo "ARTIFACTS: ${OUT_FILE} | ${ERR_FILE} | ${ALL_FILE}"
} | tee -a "${ALL_FILE}"

exit "${EXIT_CODE}"

```

---
### File: `src/interview_ops/benchmark.py`
```py
from __future__ import annotations

import math
import re
import time
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

import duckdb

from interview_ops.contracts import ExperienceRecord

RetrievalMode = Literal["dense", "lexical", "hybrid_rrf"]


@dataclass(frozen=True)
class GoldenQuery:
    """Curated IR benchmark query with ground-truth SSOT record IDs."""

    query_id: str
    query_text: str
    relevant_ids: tuple[str, ...]
    category: Literal["semantic", "exact_token", "hybrid"]


@dataclass(frozen=True)
class BenchmarkReport:
    """Aggregated IR quality and latency metrics for a retrieval mode."""

    suite_name: str
    mode: RetrievalMode
    query_count: int
    recall_at_k: float
    mrr: float
    p95_latency_ms: float
    passed_gate: bool


GOLDEN_SSOT_CORPUS: list[ExperienceRecord] = [
    ExperienceRecord(
        record_id="exp_infineon_2023",
        company="Infineon Technologies",
        role="Systems and Automation QA Engineer",
        start_year=2023,
        end_year=2024,
        skills=["Python", "Docker", "Selenium Grid", "JMeter", "Locust"],
        summary=(
            "Led post-merger test management in semiconductor manufacturing; built Docker, "
            "Selenium Grid, JMeter, and Locust schema and load validation harnesses."
        ),
    ),
    ExperienceRecord(
        record_id="exp_nordic_2022",
        company="Nordic Cloud GmbH",
        role="Test Manager and Automation Architect",
        start_year=2022,
        end_year=2023,
        skills=["Python", "Robot Framework", "Selenium", "Docker", "Django", "REST"],
        summary=(
            "Defined risk-based E2E and UAT test strategies using Python, Robot Framework, "
            "and Docker BDD suites across Django REST and SQL microservices."
        ),
    ),
    ExperienceRecord(
        record_id="exp_helios_2017",
        company="Helios Systems AG",
        role="Senior Test Automation Developer and System Analyst",
        start_year=2017,
        end_year=2022,
        skills=["Python", "Java", "JavaScript", "Selenium", "REST", "BPMN", "RBAC"],
        summary=(
            "Engineered enterprise ECM and BPMN workflow automation frameworks, custom "
            "Tomcat JAR test extensions, RBAC security checks, and synthetic data generators."
        ),
    ),
    ExperienceRecord(
        record_id="exp_hl7_2016",
        company="Bonn Healthcare Telemetry Lab",
        role="Freelance Data Engineer and SDET",
        start_year=2016,
        end_year=2017,
        skills=["Python", "PostgreSQL", "JSONB", "HL7", "RDF", "SPARQL"],
        summary=(
            "Built fault-tolerant Python daemons, soft real-time HL7 clinical telemetry ETL "
            "pipelines into PostgreSQL JSONB, message-queue simulators, and RDF/SPARQL ontologies."
        ),
    ),
    ExperienceRecord(
        record_id="exp_rhein_2013",
        company="RheinLogix GmbH",
        role="Senior IT Security Architect and Compliance Engineer",
        start_year=2013,
        end_year=2016,
        skills=["DevSecOps", "GDPR", "BDSG", "ISO/IEC 27001", "Palamida", "EDI"],
        summary=(
            "Architected DevSecOps security gates, GDPR and BDSG compliance controls, "
            "ISO/IEC 27001 readiness, open-source license auditing, and EDI/UN/CEFACT checks."
        ),
    ),
    ExperienceRecord(
        record_id="exp_baltic_2009",
        company="Baltic Freight JV",
        role="Head of Software Development",
        start_year=2009,
        end_year=2013,
        skills=["ETL", "Message Queues", "B2B Logistics", "ISO 27000"],
        summary=(
            "Directed B2B e-commerce logistics platform architecture, high-volume parcel "
            "tracking ETL pipelines, mobile barcode scanner integrations, and ISO 27000 audits."
        ),
    ),
    ExperienceRecord(
        record_id="exp_apex_2004",
        company="Apex Consulting",
        role="QA, Project Management, and Process Consultant",
        start_year=2004,
        end_year=2009,
        skills=["CMMI", "RUP", "Agile", "Oracle", "PostgreSQL"],
        summary=(
            "Led CMMI and Agile process transformations, IT security audits, and Oracle/"
            "PostgreSQL data architectures for Vektor FinTech and credit bureau aggregators."
        ),
    ),
    ExperienceRecord(
        record_id="exp_king_2001",
        company="King Products",
        role="Test Architect",
        start_year=2001,
        end_year=2004,
        skills=["CMMI", "ETL", "Telemetry", "Distributed Appliances"],
        summary=(
            "Architected automated test harnesses, context-aware ETL daemons, and remote "
            "diagnostic telemetry pipelines for distributed unattended kiosk appliances."
        ),
    ),
    ExperienceRecord(
        record_id="exp_sectorbase_1999",
        company="Sectorbase",
        role="Head of Software Development",
        start_year=1999,
        end_year=2001,
        skills=["kdb", "Tick Databases", "NLP", "DSL", "ETL"],
        summary=(
            "Led engineering for high-frequency tick databases, near real-time custom "
            "financial index calculation, semantic NLP news-mining engines, and DSL compilers."
        ),
    ),
    ExperienceRecord(
        record_id="exp_att_1997",
        company="AT&T Bell Labs",
        role="QA Data Architect",
        start_year=1997,
        end_year=1999,
        skills=["C++", "RBAC", "DLP", "Federal IT Security 822"],
        summary=(
            "Developed C++ controller software, RBAC access verification, Data Loss Prevention "
            "(DLP) compliance suites, and statistical test-data generation."
        ),
    ),
    ExperienceRecord(
        record_id="exp_aerospace_1989",
        company="Institute of Space Technologies",
        role="Senior Software Engineer — Satellite Diagnostics",
        start_year=1989,
        end_year=1997,
        skills=["Fortran", "C", "Prolog", "Predicate Logic", "Telemetry"],
        summary=(
            "Engineered satellite electromechanical telemetry diagnostics, 14-dimensional "
            "variational optimization in Fortran/C, and predicate logic inference in Prolog."
        ),
    ),
    ExperienceRecord(
        record_id="exp_aiqa_2026",
        company="Independent AI QA Lab",
        role="Principal AI QA and Neuro-Symbolic Architect",
        start_year=2026,
        end_year=2026,
        skills=["Z3", "FastMCP", "Pydantic", "DuckDB", "pgvector", "CEGIS"],
        summary=(
            "Designed neuro-symbolic verification harnesses combining Z3 SMT solvers, "
            "FastMCP stdio contracts, CEGIS repair loops, and hybrid pgvector RRF retrieval."
        ),
    ),
]


GOLDEN_QUERIES: list[GoldenQuery] = [
    GoldenQuery(
        query_id="q01_z3_cegis",
        query_text="Z3 SMT solver CEGIS verification loops and FastMCP",
        relevant_ids=("exp_aiqa_2026",),
        category="hybrid",
    ),
    GoldenQuery(
        query_id="q02_semiconductor_load",
        query_text="semiconductor post-merger Locust JMeter Selenium Grid load testing",
        relevant_ids=("exp_infineon_2023",),
        category="hybrid",
    ),
    GoldenQuery(
        query_id="q03_hl7_jsonb",
        query_text="HL7 healthcare telemetry ETL into PostgreSQL JSONB and SPARQL",
        relevant_ids=("exp_hl7_2016",),
        category="exact_token",
    ),
    GoldenQuery(
        query_id="q04_gdpr_iso27001",
        query_text="GDPR BDSG data protection compliance and ISO/IEC 27001 DevSecOps",
        relevant_ids=("exp_rhein_2013",),
        category="exact_token",
    ),
    GoldenQuery(
        query_id="q05_robot_bdd",
        query_text="Robot Framework BDD UAT test strategy for Django REST APIs",
        relevant_ids=("exp_nordic_2022",),
        category="hybrid",
    ),
    GoldenQuery(
        query_id="q06_bpmn_ecm",
        query_text="enterprise ECM BPMN workflow automation and Tomcat JAR extensions",
        relevant_ids=("exp_helios_2017",),
        category="exact_token",
    ),
    GoldenQuery(
        query_id="q07_parcel_logistics",
        query_text="B2B e-commerce parcel tracking ETL and barcode scanner logistics",
        relevant_ids=("exp_baltic_2009",),
        category="semantic",
    ),
    GoldenQuery(
        query_id="q08_cmmi_banking",
        query_text="CMMI process improvement and Oracle PostgreSQL architecture for banking",
        relevant_ids=("exp_apex_2004",),
        category="hybrid",
    ),
    GoldenQuery(
        query_id="q09_kiosk_telemetry",
        query_text="remote diagnostic telemetry for unattended distributed kiosk appliances",
        relevant_ids=("exp_king_2001",),
        category="semantic",
    ),
    GoldenQuery(
        query_id="q10_tick_nlp",
        query_text="high-frequency financial tick databases and NLP news-mining DSL",
        relevant_ids=("exp_sectorbase_1999",),
        category="hybrid",
    ),
    GoldenQuery(
        query_id="q11_dlp_cpp",
        query_text="C++ controller software Data Loss Prevention DLP and RBAC security",
        relevant_ids=("exp_att_1997",),
        category="exact_token",
    ),
    GoldenQuery(
        query_id="q12_satellite_prolog",
        query_text="satellite telemetry diagnostics variational optimization Fortran and Prolog",
        relevant_ids=("exp_aerospace_1989",),
        category="hybrid",
    ),
    GoldenQuery(
        query_id="q13_formal_logic_reasoning",
        query_text="formal predicate logic and SMT constraint verification systems",
        relevant_ids=("exp_aiqa_2026", "exp_aerospace_1989"),
        category="semantic",
    ),
    GoldenQuery(
        query_id="q14_security_rbac_audits",
        query_text="RBAC access control verification and enterprise IT security audits",
        relevant_ids=("exp_helios_2017", "exp_att_1997", "exp_rhein_2013"),
        category="semantic",
    ),
    GoldenQuery(
        query_id="q15_realtime_etl_pipelines",
        query_text="real-time event ingestion ETL pipelines and message queue telemetry",
        relevant_ids=("exp_hl7_2016", "exp_baltic_2009", "exp_sectorbase_1999"),
        category="semantic",
    ),
    GoldenQuery(
        query_id="q16_python_test_automation",
        query_text="Python automated test frameworks and schema validation pipelines",
        relevant_ids=("exp_infineon_2023", "exp_nordic_2022", "exp_helios_2017"),
        category="semantic",
    ),
]


_TOKEN_RE = re.compile(r"[a-z0-9_/+.-]+")

_CONCEPT_CLUSTERS: dict[str, tuple[str, ...]] = {
    "formal_verification": ("z3", "smt", "cegis", "prolog", "predicate", "logic", "constraint"),
    "security_compliance": ("gdpr", "bdsg", "iso", "27001", "rbac", "dlp", "devsecops", "security"),
    "test_automation": ("qa", "test", "selenium", "pytest", "robot", "jmeter", "locust", "bdd"),
    "data_etl": ("etl", "telemetry", "pipeline", "postgresql", "jsonb", "tick", "kdb", "hl7"),
    "logistics_enterprise": ("logistics", "parcel", "bpmn", "ecm", "kiosk", "banking", "oracle"),
}


def _tokenize(text: str) -> list[str]:
    return [tok for tok in _TOKEN_RE.findall(text.lower()) if len(tok) > 1]


def deterministic_concept_vector(text: str, dims: int = 32) -> list[float]:
    """Deterministic semantic-bucket + hashed n-gram embedding for offline IR tests."""
    tokens = _tokenize(text)
    vec = [0.0] * dims
    for idx, (_, keywords) in enumerate(_CONCEPT_CLUSTERS.items()):
        hits = sum(1 for tok in tokens if any(kw in tok for kw in keywords))
        if hits > 0:
            vec[idx] = 2.0 + math.log1p(hits)
    offset = len(_CONCEPT_CLUSTERS)
    span = dims - offset
    for tok in tokens:
        bucket = offset + (sum(ord(ch) for ch in tok) % span)
        vec[bucket] += 0.35
    norm = math.sqrt(sum(v * v for v in vec)) or 1.0
    return [v / norm for v in vec]


def _cosine_similarity(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b, strict=True))


class InMemoryHybridEngine:
    """Offline reference implementation mirroring PgHybridStore RRF (k=60) semantics."""

    def __init__(self, records: list[ExperienceRecord]) -> None:
        self._records = list(records)
        self._vectors: dict[str, list[float]] = {
            rec.record_id: deterministic_concept_vector(
                f"{rec.role} {rec.company} {' '.join(rec.skills)} {rec.summary}"
            )
            for rec in self._records
        }
        self._doc_tokens: dict[str, list[str]] = {
            rec.record_id: _tokenize(f"{rec.role} {' '.join(rec.skills)} {rec.summary}")
            for rec in self._records
        }

    def dense_search(self, query_text: str, top_k: int = 3) -> list[tuple[ExperienceRecord, float]]:
        q_vec = deterministic_concept_vector(query_text)
        scored = [
            (rec, _cosine_similarity(q_vec, self._vectors[rec.record_id])) for rec in self._records
        ]
        scored.sort(key=lambda item: item[1], reverse=True)
        return scored[:top_k]

    def lexical_search(
        self, query_text: str, top_k: int = 3
    ) -> list[tuple[ExperienceRecord, float]]:
        q_tokens = set(_tokenize(query_text))
        scored: list[tuple[ExperienceRecord, float]] = []
        for rec in self._records:
            d_tokens = self._doc_tokens[rec.record_id]
            if not d_tokens:
                continue
            tf_hits = sum(1 for tok in d_tokens if tok in q_tokens)
            if tf_hits > 0:
                score = tf_hits / math.sqrt(len(d_tokens))
                scored.append((rec, score))
        scored.sort(key=lambda item: item[1], reverse=True)
        return scored[:top_k]

    def hybrid_search(
        self, query_text: str, top_k: int = 3, rrf_k: float = 60.0
    ) -> list[tuple[ExperienceRecord, float]]:
        vec_ranked = self.dense_search(query_text, top_k=20)
        fts_ranked = self.lexical_search(query_text, top_k=20)
        vec_pos = {rec.record_id: idx + 1 for idx, (rec, _) in enumerate(vec_ranked)}
        fts_pos = {rec.record_id: idx + 1 for idx, (rec, _) in enumerate(fts_ranked)}
        fused: list[tuple[ExperienceRecord, float]] = []
        for rec in self._records:
            rid = rec.record_id
            r_vec = vec_pos.get(rid)
            r_fts = fts_pos.get(rid)
            score = (1.0 / (rrf_k + r_vec) if r_vec is not None else 0.0) + (
                1.0 / (rrf_k + r_fts) if r_fts is not None else 0.0
            )
            fused.append((rec, score))
        fused.sort(key=lambda item: item[1], reverse=True)
        return fused[:top_k]


def compute_recall_at_k(
    retrieved_ids: list[str], relevant_ids: tuple[str, ...], k: int = 3
) -> float:
    if not relevant_ids:
        return 1.0
    top_set = set(retrieved_ids[:k])
    rel_set = set(relevant_ids)
    # Standard IR Recall@K capped by min(K, |relevant|) so K=3 cannot penalize |relevant| > 3
    denom = min(k, len(rel_set))
    return len(top_set & rel_set) / float(denom)


def compute_reciprocal_rank(retrieved_ids: list[str], relevant_ids: tuple[str, ...]) -> float:
    rel_set = set(relevant_ids)
    for rank_idx, rid in enumerate(retrieved_ids, start=1):
        if rid in rel_set:
            return 1.0 / float(rank_idx)
    return 0.0


def compute_p95_ms(latencies_ms: list[float]) -> float:
    if not latencies_ms:
        return 0.0
    ordered = sorted(latencies_ms)
    idx = min(len(ordered) - 1, math.ceil(0.95 * len(ordered)) - 1)
    return ordered[idx]


def evaluate_retrieval_mode(
    search_fn: Callable[[str, int], list[tuple[ExperienceRecord, float]]],
    queries: list[GoldenQuery],
    mode: RetrievalMode,
    suite_name: str = "cr011_golden_v1",
    top_k: int = 3,
    min_recall: float = 0.90,
    min_mrr: float = 0.85,
    max_p95_ms: float = 150.0,
) -> BenchmarkReport:
    recalls: list[float] = []
    rrs: list[float] = []
    latencies_ms: list[float] = []

    for q in queries:
        t0 = time.perf_counter()
        hits = search_fn(q.query_text, top_k)
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        latencies_ms.append(elapsed_ms)

        hit_ids = [rec.record_id for rec, _ in hits]
        recalls.append(compute_recall_at_k(hit_ids, q.relevant_ids, k=top_k))
        rrs.append(compute_reciprocal_rank(hit_ids, q.relevant_ids))

    mean_recall = sum(recalls) / float(len(recalls))
    mean_mrr = sum(rrs) / float(len(rrs))
    p95_ms = compute_p95_ms(latencies_ms)
    passed = (mean_recall >= min_recall) and (mean_mrr >= min_mrr) and (p95_ms < max_p95_ms)

    return BenchmarkReport(
        suite_name=suite_name,
        mode=mode,
        query_count=len(queries),
        recall_at_k=round(mean_recall, 4),
        mrr=round(mean_mrr, 4),
        p95_latency_ms=round(p95_ms, 3),
        passed_gate=passed,
    )


def persist_benchmark_report(db_path: str | Path, report: BenchmarkReport) -> None:
    """Persist IR benchmark report to DuckDB (compatible with sandbox-init telemetry schema)."""
    conn = duckdb.connect(str(db_path))
    try:
        conn.execute("SET memory_limit='512MB'; SET threads=2;")
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS rag_benchmarks (
                ts TIMESTAMP DEFAULT current_timestamp,
                suite_name VARCHAR NOT NULL,
                mode VARCHAR NOT NULL,
                query_count INTEGER NOT NULL,
                recall_at_k DOUBLE NOT NULL,
                mrr DOUBLE NOT NULL,
                p95_latency_ms DOUBLE NOT NULL,
                passed_gate BOOLEAN NOT NULL
            )
            """
        )
        conn.execute(
            """
            INSERT INTO rag_benchmarks (
                suite_name, mode, query_count, recall_at_k, mrr, p95_latency_ms, passed_gate
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            [
                report.suite_name,
                report.mode,
                report.query_count,
                report.recall_at_k,
                report.mrr,
                report.p95_latency_ms,
                report.passed_gate,
            ],
        )
    finally:
        conn.close()

```

---
### File: `src/interview_ops/cegis.py`
```py
from __future__ import annotations

import argparse
import asyncio
import json
import os
from dataclasses import dataclass
from typing import Any

import httpx
from pydantic import ValidationError

from interview_ops.benchmark import GOLDEN_SSOT_CORPUS, InMemoryHybridEngine
from interview_ops.contracts import (
    ExperienceRecord,
    FactAuditVerdict,
    TailoredAnswerProposal,
)
from interview_ops.rag_store import PgHybridStore, embed_text
from interview_ops.verifier import CANONICAL_TECH_LEXICON, verify_against_ssot

DEFAULT_OLLAMA_URL = os.getenv("OLLAMA_URL", "http://ollama:11434")
DEFAULT_CHAT_MODEL = os.getenv("CHAT_MODEL", "qwen2.5-coder:7b")


@dataclass(frozen=True)
class RagCegisResult:
    converged: bool
    iterations: int
    final_verdict: FactAuditVerdict | None
    final_proposal: TailoredAnswerProposal | None
    history: list[FactAuditVerdict]


async def _generate_tailored_claims(
    client: httpx.AsyncClient,
    ollama_url: str,
    model: str,
    job_description: str,
    retrieved_ssot: list[ExperienceRecord],
    feedback: list[str],
    seed: int = 42,
) -> TailoredAnswerProposal:
    ssot_dump = json.dumps(
        [r.model_dump() for r in retrieved_ssot],
        ensure_ascii=False,
        indent=2,
    )
    system_prompt = (
        "You are a strict technical CV compiler. Return ONLY JSON matching "
        "TailoredAnswerProposal. CRITICAL INVARIANTS: Every claim MUST cite an "
        "exact source_record_id from the SSOT below, use the EXACT company name, "
        "start_year, end_year, and ONLY claimed_skills from that record's skills "
        "list. Put missing job skills into missing_required_skills."
    )
    user_prompt = f"Job Description:\n{job_description}\n\nVerified SSOT Records:\n{ssot_dump}\n"
    if feedback:
        joined = "\n".join(f"- Iteration {i + 1}: {msg}" for i, msg in enumerate(feedback))
        user_prompt += f"\nZ3 Fact-Checker Counterexamples (fix these hallucinations):\n{joined}\n"

    payload: dict[str, Any] = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "stream": False,
        "format": TailoredAnswerProposal.model_json_schema(),
        "options": {"temperature": 0.0, "seed": seed, "num_ctx": 4096},
    }
    resp = await client.post(f"{ollama_url}/api/chat", json=payload, timeout=120.0)
    resp.raise_for_status()
    return TailoredAnswerProposal.model_validate_json(resp.json()["message"]["content"])


async def run_grounded_cv_cegis(
    job_description: str,
    ssot_records: list[ExperienceRecord],
    max_iters: int = 4,
    ollama_url: str = DEFAULT_OLLAMA_URL,
    model: str = DEFAULT_CHAT_MODEL,
    transport: httpx.AsyncBaseTransport | None = None,
    canonical_lexicon: frozenset[str] = CANONICAL_TECH_LEXICON,
) -> RagCegisResult:
    feedback: list[str] = []
    history: list[FactAuditVerdict] = []
    last_proposal: TailoredAnswerProposal | None = None

    async with httpx.AsyncClient(transport=transport) as client:
        for step in range(max_iters):
            try:
                proposal = await _generate_tailored_claims(
                    client=client,
                    ollama_url=ollama_url,
                    model=model,
                    job_description=job_description,
                    retrieved_ssot=ssot_records,
                    feedback=feedback,
                    seed=42 + step,
                )
            except (ValidationError, json.JSONDecodeError, KeyError) as exc:
                feedback.append(f"Schema/JSON error: {exc}")
                continue

            last_proposal = proposal
            verdict = verify_against_ssot(
                proposal,
                ssot_records,
                job_description=job_description,
                canonical_lexicon=canonical_lexicon,
            )
            history.append(verdict)

            if verdict.status == "SAT":
                return RagCegisResult(
                    converged=True,
                    iterations=step + 1,
                    final_verdict=verdict,
                    final_proposal=proposal,
                    history=history,
                )

            feedback.append("; ".join(verdict.violations))

    return RagCegisResult(
        converged=False,
        iterations=max_iters,
        final_verdict=history[-1] if history else None,
        final_proposal=last_proposal,
        history=history,
    )


async def _offline_demo() -> None:
    """Standalone zero-dependency demo using InMemoryHybridEngine + MockTransport."""
    job = "Senior AI QA Engineer: requires Python, Docker, Z3, FastMCP, and Kubernetes."
    engine = InMemoryHybridEngine(GOLDEN_SSOT_CORPUS)
    retrieved = engine.hybrid_search(job, top_k=2)
    ssot_records = [rec for rec, _ in retrieved]

    print("[OFFLINE DEMO] Mode: MockTransport + InMemoryHybridEngine (no live LLM)")
    print("Offline Hybrid RRF Top-2 from GOLDEN_SSOT_CORPUS:")
    for rec, score in retrieved:
        print(f"  - {rec.record_id} ({rec.company}) RRF={score:.4f}")

    primary = ssot_records[0]
    step = 0

    def mock_handler(_request: httpx.Request) -> httpx.Response:
        nonlocal step
        step += 1
        if step == 1:
            hallucinated = {
                "target_role": "Senior AI QA Engineer",
                "claims": [
                    {
                        "source_record_id": primary.record_id,
                        "company": primary.company,
                        "start_year": primary.start_year,
                        "end_year": primary.end_year,
                        "claimed_skills": list(primary.skills[:2]),
                        "bullet_text": (
                            f"Built {primary.skills[0]} verification harnesses "
                            "and deployed Kubernetes clusters."
                        ),
                    }
                ],
                "missing_required_skills": [],
            }
            return httpx.Response(
                200,
                json={"message": {"content": json.dumps(hallucinated)}},
            )

        repaired = {
            "target_role": "Senior AI QA Engineer",
            "claims": [
                {
                    "source_record_id": primary.record_id,
                    "company": primary.company,
                    "start_year": primary.start_year,
                    "end_year": primary.end_year,
                    "claimed_skills": list(primary.skills[:2]),
                    "bullet_text": (
                        f"Built {primary.skills[0]} and {primary.skills[1]} verification harnesses."
                    ),
                }
            ],
            "missing_required_skills": ["Kubernetes"],
        }
        return httpx.Response(
            200,
            json={"message": {"content": json.dumps(repaired)}},
        )

    res = await run_grounded_cv_cegis(
        job_description=job,
        ssot_records=ssot_records,
        max_iters=3,
        transport=httpx.MockTransport(mock_handler),
    )
    print(f"CEGIS Converged: {res.converged} in {res.iterations} iter(s)")
    if res.history:
        first = res.history[0]
        print(f"  Iter 1 Verdict: {first.status} | Z3 unsat_core={first.unsat_core}")
    if res.final_verdict:
        print(f"  Final Verdict:  {res.final_verdict.status}")
    if res.final_proposal:
        claims = [c.source_record_id for c in res.final_proposal.claims]
        print(f"  Verified Claims: {claims}")
        print(f"  Honest Skill Gaps: {res.final_proposal.missing_required_skills}")


async def _live_smoke_demo() -> None:
    seed_records = [
        ExperienceRecord(
            record_id="exp_vektor_2025",
            company="Vektor FinTech (Berlin)",
            role="Lead Data & Backend QA Engineer",
            start_year=2023,
            end_year=2025,
            skills=["Python", "DuckDB", "kdb", "FIX", "Protobuf", "Ollama", "Ragas"],
            summary="Tested FIX/protobuf stock feeds, DuckDB pipelines, and RAG QA.",
        ),
        ExperienceRecord(
            record_id="exp_infineon_2024",
            company="Infineon Technologies (Munich)",
            role="Systems & Automation QA Engineer",
            start_year=2023,
            end_year=2024,
            skills=["Python", "Docker", "Selenium Grid", "PyTest", "Linux"],
            summary=("Led post-merger test automation and Docker performance harnesses in Munich."),
        ),
        ExperienceRecord(
            record_id="exp_helios_2022",
            company="Helios Systems AG (Bonn)",
            role="Senior Test Automation Developer",
            start_year=2017,
            end_year=2022,
            skills=["Python", "Java", "JavaScript", "Tomcat", "DSL"],
            summary="Built multi-language test frameworks and data generators.",
        ),
    ]

    store = PgHybridStore()
    store.init_schema()

    async with httpx.AsyncClient() as client:
        for rec in seed_records:
            doc = f"{rec.role} at {rec.company}: {rec.summary} {rec.skills}"
            vec = await embed_text(client, doc)
            store.upsert_record(rec, vec)

        job = (
            "Senior AI QA & Data Intelligence Engineer in Munich: requires "
            "Python, DuckDB, RAG evaluation (Ragas), Docker, and Kubernetes."
        )
        q_vec = await embed_text(client, job)

    retrieved = store.hybrid_search(job, q_vec, top_k=2)
    print("Hybrid RRF Top-2 from pgvector:")
    for rec, score in retrieved:
        print(f"  - {rec.record_id} ({rec.company}) RRF={score:.4f}")

    res = await run_grounded_cv_cegis(job, [r for r, _ in retrieved], max_iters=3)
    print(f"CEGIS Converged: {res.converged} in {res.iterations} iter(s)")
    if res.final_proposal:
        claims = [c.source_record_id for c in res.final_proposal.claims]
        print("  Verified Claims:", claims)
        print("  Honest Skill Gaps:", res.final_proposal.missing_required_skills)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run grounded CV CEGIS loop in offline demo or live mode."
    )
    parser.add_argument(
        "--offline-demo",
        action="store_true",
        help="Run standalone demo with InMemoryHybridEngine and MockTransport.",
    )
    parser.add_argument(
        "--live",
        action="store_true",
        help="Run live demo against PostgreSQL/pgvector and Ollama.",
    )
    args = parser.parse_args()

    mode_env = os.getenv("INTERVIEW_OPS_MODE", "offline").strip().lower()
    if args.live or (not args.offline_demo and mode_env == "live"):
        asyncio.run(_live_smoke_demo())
    else:
        asyncio.run(_offline_demo())


if __name__ == "__main__":
    main()

```

---
### File: `src/interview_ops/contracts.py`
```py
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

```

---
### File: `src/interview_ops/__init__.py`
```py

```

---
### File: `src/interview_ops/rag_store.py`
```py
from __future__ import annotations

import json
import os
from typing import Any

import httpx
import psycopg
from pgvector.psycopg import register_vector

from interview_ops.contracts import ExperienceRecord

DEFAULT_DSN = os.getenv(
    "POSTGRES_DSN", "postgresql://dev:dev@host.docker.internal:15432/interview_ops"
)
DEFAULT_OLLAMA_URL = os.getenv("OLLAMA_URL", "http://ollama:11434")
DEFAULT_EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")


async def embed_text(
    client: httpx.AsyncClient,
    text: str,
    ollama_url: str = DEFAULT_OLLAMA_URL,
    model: str = DEFAULT_EMBED_MODEL,
) -> list[float]:
    resp = await client.post(
        f"{ollama_url}/api/embed",
        json={"model": model, "input": text},
        timeout=60.0,
    )
    resp.raise_for_status()
    data = resp.json()
    return [float(x) for x in data["embeddings"][0]]


def _row_to_record(row: tuple[Any, ...]) -> tuple[ExperienceRecord, float]:
    skills_raw: Any = row[5]
    skills = json.loads(skills_raw) if isinstance(skills_raw, str) else list(skills_raw)
    rec = ExperienceRecord(
        record_id=str(row[0]),
        company=str(row[1]),
        role=str(row[2]),
        start_year=int(row[3]),
        end_year=int(row[4]),
        skills=skills,
        summary=str(row[6]),
    )
    return rec, float(row[7])


class PgHybridStore:
    """SSOT store in pgvector (rhino) with hybrid RRF search (Vector + BM25/tsvector)."""

    def __init__(self, dsn: str = DEFAULT_DSN) -> None:
        self._dsn = dsn

    def init_schema(self) -> None:
        with psycopg.connect(self._dsn, autocommit=True) as conn:
            conn.execute("CREATE EXTENSION IF NOT EXISTS vector;")
            register_vector(conn)
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS ssot_records (
                    record_id VARCHAR(64) PRIMARY KEY,
                    company VARCHAR(128) NOT NULL,
                    role VARCHAR(128) NOT NULL,
                    start_year INTEGER NOT NULL,
                    end_year INTEGER NOT NULL,
                    skills_json JSONB NOT NULL,
                    summary TEXT NOT NULL,
                    fts tsvector GENERATED ALWAYS AS (
                        to_tsvector('english', coalesce(role, '') || ' ' || coalesce(summary, ''))
                    ) STORED,
                    embedding VECTOR(768) NOT NULL
                );
                """
            )
            conn.execute("CREATE INDEX IF NOT EXISTS idx_ssot_fts ON ssot_records USING GIN (fts);")

    def upsert_record(self, rec: ExperienceRecord, embedding: list[float]) -> None:
        with psycopg.connect(self._dsn, autocommit=True) as conn:
            register_vector(conn)
            conn.execute(
                """
                INSERT INTO ssot_records (
                    record_id, company, role, start_year, end_year, skills_json, summary, embedding
                )
                VALUES (%s, %s, %s, %s, %s, %s::jsonb, %s, %s)
                ON CONFLICT (record_id) DO UPDATE SET
                    company = EXCLUDED.company,
                    role = EXCLUDED.role,
                    start_year = EXCLUDED.start_year,
                    end_year = EXCLUDED.end_year,
                    skills_json = EXCLUDED.skills_json,
                    summary = EXCLUDED.summary,
                    embedding = EXCLUDED.embedding;
                """,
                (
                    rec.record_id,
                    rec.company,
                    rec.role,
                    rec.start_year,
                    rec.end_year,
                    json.dumps(rec.skills),
                    rec.summary,
                    embedding,
                ),
            )

    def dense_search(
        self, query_embedding: list[float], top_k: int = 3
    ) -> list[tuple[ExperienceRecord, float]]:
        """Pure dense cosine similarity retrieval over pgvector."""
        sql = """
        SELECT record_id, company, role, start_year, end_year,
               skills_json, summary, 1.0 - (embedding <=> %s::vector) AS cosine_sim
        FROM ssot_records
        ORDER BY embedding <=> %s::vector
        LIMIT %s;
        """
        with psycopg.connect(self._dsn) as conn:
            register_vector(conn)
            rows = conn.execute(sql, (query_embedding, query_embedding, top_k)).fetchall()
            return [_row_to_record(row) for row in rows]

    def lexical_search(
        self, query_text: str, top_k: int = 3
    ) -> list[tuple[ExperienceRecord, float]]:
        """Pure lexical full-text retrieval using PostgreSQL tsvector/ts_rank_cd."""
        sql = """
        SELECT record_id, company, role, start_year, end_year,
               skills_json, summary,
               ts_rank_cd(fts, plainto_tsquery('english', %s)) AS fts_score
        FROM ssot_records
        WHERE fts @@ plainto_tsquery('english', %s)
        ORDER BY fts_score DESC
        LIMIT %s;
        """
        with psycopg.connect(self._dsn) as conn:
            rows = conn.execute(sql, (query_text, query_text, top_k)).fetchall()
            return [_row_to_record(row) for row in rows]

    def hybrid_search(
        self, query_text: str, query_embedding: list[float], top_k: int = 3
    ) -> list[tuple[ExperienceRecord, float]]:
        """Reciprocal Rank Fusion (RRF, k=60) over cosine distance and ts_rank_cd."""
        sql = """
        WITH vec_ranked AS (
            SELECT record_id,
                   ROW_NUMBER() OVER (ORDER BY embedding <=> %s::vector) AS r_vec
            FROM ssot_records
            LIMIT 20
        ),
        fts_ranked AS (
            SELECT record_id,
                   ROW_NUMBER() OVER (
                       ORDER BY ts_rank_cd(fts, plainto_tsquery('english', %s)) DESC
                   ) AS r_fts
            FROM ssot_records
            WHERE fts @@ plainto_tsquery('english', %s)
            LIMIT 20
        ),
        fused AS (
            SELECT COALESCE(v.record_id, f.record_id) AS record_id,
                   COALESCE(1.0 / (60.0 + v.r_vec), 0.0)
                   + COALESCE(1.0 / (60.0 + f.r_fts), 0.0) AS rrf_score
            FROM vec_ranked v
            FULL OUTER JOIN fts_ranked f ON v.record_id = f.record_id
        )
        SELECT s.record_id, s.company, s.role, s.start_year, s.end_year,
               s.skills_json, s.summary, f.rrf_score
        FROM fused f
        JOIN ssot_records s ON s.record_id = f.record_id
        ORDER BY f.rrf_score DESC
        LIMIT %s;
        """
        with psycopg.connect(self._dsn) as conn:
            register_vector(conn)
            rows = conn.execute(sql, (query_embedding, query_text, query_text, top_k)).fetchall()
            return [_row_to_record(row) for row in rows]

```

---
### File: `src/interview_ops/server.py`
```py
from __future__ import annotations

import os
from typing import Any

import httpx
from fastmcp import FastMCP

from interview_ops.cegis import run_grounded_cv_cegis
from interview_ops.contracts import ExperienceRecord, TailoredAnswerProposal
from interview_ops.rag_store import PgHybridStore, embed_text
from interview_ops.verifier import verify_against_ssot

mcp = FastMCP("interview-ops-rag-qa")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://ollama:11434")


@mcp.tool()
async def hybrid_search_ssot(query: str, top_k: int = 3) -> list[dict[str, Any]]:
    """Hybrid search (pgvector cosine + BM25 RRF) over the SSOT experience store."""
    store = PgHybridStore()
    async with httpx.AsyncClient() as client:
        q_vec = await embed_text(client, query, ollama_url=OLLAMA_URL)
    hits = store.hybrid_search(query, q_vec, top_k=top_k)
    return [{"rrf_score": score, **rec.model_dump()} for rec, score in hits]


@mcp.tool()
async def generate_verified_cv_claims(
    job_description: str,
    top_k: int = 3,
    max_iters: int = 4,
) -> dict[str, Any]:
    """Retrieve relevant SSOT experience and synthesize Z3-verified CV claims."""
    store = PgHybridStore()
    async with httpx.AsyncClient() as client:
        q_vec = await embed_text(client, job_description, ollama_url=OLLAMA_URL)
    hits = store.hybrid_search(job_description, q_vec, top_k=top_k)
    ssot: list[ExperienceRecord] = [rec for rec, _ in hits]
    res = await run_grounded_cv_cegis(job_description, ssot, max_iters=max_iters)
    return {
        "converged": res.converged,
        "iterations": res.iterations,
        "verdict": res.final_verdict.model_dump() if res.final_verdict else None,
        "proposal": res.final_proposal.model_dump() if res.final_proposal else None,
    }


@mcp.tool()
def audit_cv_proposal(
    proposal_json: dict[str, Any],
    ssot_json: list[dict[str, Any]],
    job_description: str = "",
) -> dict[str, Any]:
    """Deterministic Z3 audit of generated resume claims against SSOT records."""
    prop = TailoredAnswerProposal.model_validate(proposal_json)
    ssot = [ExperienceRecord.model_validate(item) for item in ssot_json]
    return verify_against_ssot(
        prop,
        ssot,
        job_description=job_description,
    ).model_dump()


if __name__ == "__main__":
    mcp.run(transport="stdio")

```

---
### File: `src/interview_ops/verifier.py`
```py
from __future__ import annotations

import re

import z3

from interview_ops.contracts import (
    ExperienceRecord,
    FactAuditVerdict,
    TailoredAnswerProposal,
)

_YEAR_RE = re.compile(r"\b(19[89]\d|20[0-3]\d)\b")
_TOKEN_RE = re.compile(r"[a-z0-9][a-z0-9_+#.-]*")
_SLUG_RE = re.compile(r"[^a-z0-9_]+")

CANONICAL_TECH_LEXICON: frozenset[str] = frozenset(
    {
        "airflow",
        "angular",
        "ansible",
        "aws",
        "azure",
        "bazel",
        "bigquery",
        "bpmn",
        "c#",
        "c++",
        "cassandra",
        "celery",
        "clickhouse",
        "clojure",
        "cuda",
        "cypress",
        "dagster",
        "databricks",
        "datadog",
        "dbt",
        "devsecops",
        "django",
        "docker",
        "dspy",
        "duckdb",
        "dynamodb",
        "ebpf",
        "elasticsearch",
        "elixir",
        "fastapi",
        "fastmcp",
        "flask",
        "flink",
        "fortran",
        "gcp",
        "gdpr",
        "github actions",
        "gitlab ci",
        "golang",
        "grafana",
        "graphql",
        "grpc",
        "hadoop",
        "haskell",
        "helm",
        "hl7",
        "huggingface",
        "iso 27001",
        "iso/iec 27001",
        "istio",
        "java",
        "javascript",
        "jenkins",
        "jmeter",
        "jsonb",
        "k8s",
        "kafka",
        "kdb",
        "kotlin",
        "kubeflow",
        "kubernetes",
        "langchain",
        "langgraph",
        "linux",
        "llamaindex",
        "locust",
        "milvus",
        "mlflow",
        "mongodb",
        "mysql",
        "neo4j",
        "nextjs",
        "nginx",
        "nodejs",
        "nosql",
        "numpy",
        "oauth2",
        "oidc",
        "ollama",
        "opentelemetry",
        "oracle",
        "pandas",
        "perl",
        "pgvector",
        "php",
        "pinecone",
        "playwright",
        "polars",
        "postgres",
        "postgresql",
        "power bi",
        "prefect",
        "prolog",
        "prometheus",
        "protobuf",
        "pulumi",
        "pydantic",
        "pytest",
        "python",
        "pytorch",
        "qdrant",
        "rabbitmq",
        "ragas",
        "rbac",
        "rdf",
        "react",
        "redis",
        "redshift",
        "robot framework",
        "ruby",
        "rust",
        "scala",
        "scikit-learn",
        "selenium",
        "selenium grid",
        "snowflake",
        "solidity",
        "sonarqube",
        "spark",
        "sparql",
        "splunk",
        "spring boot",
        "sql",
        "sqlalchemy",
        "sqlite",
        "tableau",
        "tensorflow",
        "terraform",
        "tomcat",
        "typescript",
        "vllm",
        "vue",
        "wasm",
        "weaviate",
        "webassembly",
        "xgboost",
        "z3",
    }
)

_JD_STOPWORDS: frozenset[str] = frozenset(
    {
        "able",
        "about",
        "across",
        "all",
        "also",
        "and",
        "any",
        "application",
        "applications",
        "architect",
        "architecture",
        "are",
        "automated",
        "automation",
        "backend",
        "based",
        "berlin",
        "best",
        "bonus",
        "build",
        "building",
        "built",
        "can",
        "candidate",
        "candidates",
        "checks",
        "cloud",
        "code",
        "company",
        "core",
        "data",
        "deliver",
        "delivered",
        "delivery",
        "description",
        "design",
        "designed",
        "develop",
        "developer",
        "developing",
        "development",
        "distributed",
        "driven",
        "end",
        "engineer",
        "engineered",
        "engineering",
        "enterprise",
        "environment",
        "evaluation",
        "excellent",
        "experience",
        "experienced",
        "expertise",
        "focus",
        "focused",
        "for",
        "framework",
        "frameworks",
        "from",
        "frontend",
        "full",
        "fullstack",
        "good",
        "great",
        "hands-on",
        "harness",
        "harnesses",
        "has",
        "have",
        "high",
        "hybrid",
        "implement",
        "implemented",
        "including",
        "infrastructure",
        "intelligence",
        "into",
        "job",
        "junior",
        "knowledge",
        "large",
        "lead",
        "leading",
        "led",
        "level",
        "london",
        "looking",
        "maintain",
        "manager",
        "microservices",
        "modern",
        "munich",
        "must",
        "need",
        "needed",
        "needs",
        "new",
        "nice",
        "not",
        "onsite",
        "our",
        "out",
        "over",
        "part",
        "pipeline",
        "pipelines",
        "platform",
        "platforms",
        "plus",
        "position",
        "preferred",
        "principal",
        "production",
        "proficiency",
        "proficient",
        "project",
        "projects",
        "qualifications",
        "quality",
        "real-time",
        "remote",
        "require",
        "required",
        "requirements",
        "requires",
        "requiring",
        "responsibilities",
        "role",
        "scalable",
        "scale",
        "schema",
        "security",
        "seeking",
        "senior",
        "service",
        "services",
        "should",
        "skill",
        "skilled",
        "skills",
        "software",
        "solid",
        "solution",
        "solutions",
        "specialist",
        "stack",
        "staff",
        "strong",
        "such",
        "system",
        "systems",
        "team",
        "teams",
        "technical",
        "technologies",
        "technology",
        "test",
        "tested",
        "testing",
        "tests",
        "that",
        "the",
        "their",
        "these",
        "they",
        "this",
        "those",
        "through",
        "time",
        "tool",
        "tools",
        "under",
        "use",
        "used",
        "using",
        "validation",
        "verification",
        "will",
        "with",
        "work",
        "worked",
        "working",
        "year",
        "years",
        "york",
        "you",
        "your",
    }
)


def _norm(val: str) -> str:
    return val.strip().lower()


def _slug(val: str) -> str:
    cleaned = _SLUG_RE.sub("_", _norm(val)).strip("_")
    return cleaned or "token"


def _extract_raw_tokens(text: str) -> set[str]:
    tokens: set[str] = set()
    for match in _TOKEN_RE.finditer(text.lower()):
        tok = match.group(0).strip(".-")
        if len(tok) < 3 or tok.isdigit():
            continue
        tokens.add(tok)
    return tokens


def extract_job_description_tokens(job_description: str) -> set[str]:
    """Extract non-stopword candidate skill/entity tokens from a job description."""
    if not job_description.strip():
        return set()
    return {tok for tok in _extract_raw_tokens(job_description) if tok not in _JD_STOPWORDS}


def extract_mentioned_skills(text: str, vocabulary: set[str]) -> set[str]:
    """Deterministically extract known skill tokens mentioned in free-text bullet."""
    found: set[str] = set()
    lowered = text.lower()
    matched_spans: list[tuple[int, int]] = []
    ordered_vocab = sorted((s for s in vocabulary if s), key=len, reverse=True)

    for skill in ordered_vocab:
        pattern = (
            rf"(?<![a-z0-9_+#.-]){re.escape(skill)}"
            rf"(?![a-z0-9_+#-]|\.[a-z0-9])"
        )
        for match in re.finditer(pattern, lowered):
            start, end = match.span()
            if any(m_start <= start and end <= m_end for m_start, m_end in matched_spans):
                continue
            matched_spans.append((start, end))
            found.add(skill)
    return found


def extract_mentioned_years(text: str) -> list[int]:
    """Extract 4-digit calendar years mentioned in bullet text."""
    return [int(m.group(1)) for m in _YEAR_RE.finditer(text)]


def _record_fact_tokens(rec: ExperienceRecord) -> set[str]:
    fact_text = f"{rec.company} {rec.role} {rec.summary}"
    return {_norm(s) for s in rec.skills} | _extract_raw_tokens(fact_text)


def verify_against_ssot(
    proposal: TailoredAnswerProposal,
    ssot: list[ExperienceRecord],
    job_description: str = "",
    canonical_lexicon: frozenset[str] = CANONICAL_TECH_LEXICON,
) -> FactAuditVerdict:
    """Formal Z3 verification of companies, dates, skills, and bullet entities."""
    by_id: dict[str, ExperienceRecord] = {r.record_id: r for r in ssot}
    strict_skill_vocab: set[str] = (
        {_norm(s) for r in ssot for s in r.skills}
        | {_norm(s) for s in proposal.missing_required_skills}
        | {_norm(s) for s in canonical_lexicon}
    )
    jd_vocab: set[str] = extract_job_description_tokens(job_description)
    global_vocab: set[str] = strict_skill_vocab | jd_vocab

    violations: list[str] = []
    unsat_core_labels: list[str] = []

    for idx, claim in enumerate(proposal.claims):
        rec = by_id.get(claim.source_record_id)
        if rec is None:
            missing_solver = z3.Solver()
            missing_solver.set(unsat_core=True)
            missing_solver.assert_and_track(
                z3.BoolVal(False),
                f"claim_{idx}_unknown_source_record",
            )
            missing_solver.check()
            unsat_core_labels.extend(sorted(str(atom) for atom in missing_solver.unsat_core()))
            violations.append(
                f"Claim[{idx}]: unknown source_record_id '{claim.source_record_id}' (not in SSOT)"
            )
            continue

        solver = z3.Solver()
        solver.set(unsat_core=True)
        c_start, c_end = z3.Ints("c_start c_end")
        s_start, s_end = z3.Ints("s_start s_end")
        company_match = z3.Bool("company_match")

        solver.add(
            c_start == claim.start_year,
            c_end == claim.end_year,
            s_start == rec.start_year,
            s_end == rec.end_year,
            company_match == z3.BoolVal(_norm(claim.company) == _norm(rec.company)),
        )
        solver.assert_and_track(company_match, f"claim_{idx}_company_match")
        solver.assert_and_track(c_start <= c_end, f"claim_{idx}_date_order")
        solver.assert_and_track(c_start == s_start, f"claim_{idx}_start_year_match")
        solver.assert_and_track(c_end == s_end, f"claim_{idx}_end_year_match")

        allowed_skills = {_norm(s) for s in rec.skills}
        allowed_fact_tokens = _record_fact_tokens(rec)
        claimed_norm = sorted({_norm(s) for s in claim.claimed_skills})
        text_skills = extract_mentioned_skills(claim.bullet_text, global_vocab)

        for s_idx, norm_skill in enumerate(claimed_norm):
            v = z3.Bool(f"claimed_skill_{idx}_{s_idx}")
            solver.add(v == z3.BoolVal(norm_skill in allowed_skills))
            solver.assert_and_track(
                v,
                f"claim_{idx}_claimed_skill_{_slug(norm_skill)}",
            )

        sneaked_skills: list[str] = []
        for t_idx, norm_skill in enumerate(sorted(text_skills)):
            if norm_skill in strict_skill_vocab:
                is_grounded = norm_skill in allowed_skills
            else:
                is_grounded = norm_skill in allowed_fact_tokens
            if not is_grounded:
                sneaked_skills.append(norm_skill)
            v_txt = z3.Bool(f"bullet_skill_{idx}_{t_idx}")
            solver.add(v_txt == z3.BoolVal(is_grounded))
            solver.assert_and_track(
                v_txt,
                f"claim_{idx}_bullet_skill_{_slug(norm_skill)}",
            )

        text_years = extract_mentioned_years(claim.bullet_text)
        for y_idx, yr in enumerate(text_years):
            y_var = z3.Int(f"bullet_year_{idx}_{y_idx}")
            solver.add(y_var == yr)
            solver.assert_and_track(
                z3.And(y_var >= s_start, y_var <= s_end),
                f"claim_{idx}_bullet_year_{yr}_{y_idx}",
            )

        if solver.check() != z3.sat:
            core_labels = sorted(str(atom) for atom in solver.unsat_core())
            unsat_core_labels.extend(core_labels)

            if _norm(claim.company) != _norm(rec.company):
                violations.append(
                    f"Claim[{idx}] ({rec.record_id}): company mismatch "
                    f"'{claim.company}' != '{rec.company}'"
                )
            if claim.start_year > claim.end_year:
                violations.append(
                    f"Claim[{idx}] ({rec.record_id}): invalid date order "
                    f"{claim.start_year} > {claim.end_year}"
                )
            if (claim.start_year, claim.end_year) != (rec.start_year, rec.end_year):
                violations.append(
                    f"Claim[{idx}] ({rec.record_id}): year mismatch "
                    f"{claim.start_year}-{claim.end_year} != "
                    f"{rec.start_year}-{rec.end_year}"
                )
            hallucinated_struct = [
                s for s in claim.claimed_skills if _norm(s) not in allowed_skills
            ]
            if hallucinated_struct:
                violations.append(
                    f"Claim[{idx}] ({rec.record_id}): hallucinated skills "
                    f"{hallucinated_struct} not in SSOT {rec.skills}"
                )
            if sneaked_skills:
                violations.append(
                    f"Claim[{idx}] ({rec.record_id}): unverified skill(s) "
                    f"{sneaked_skills} sneaked into bullet_text "
                    f"(allowed: {rec.skills})"
                )
            out_of_range_years = [y for y in text_years if y < rec.start_year or y > rec.end_year]
            if out_of_range_years:
                violations.append(
                    f"Claim[{idx}] ({rec.record_id}): bullet_text mentions "
                    f"out-of-range year(s) {out_of_range_years} outside "
                    f"{rec.start_year}-{rec.end_year}"
                )

    if violations:
        return FactAuditVerdict(
            status="UNSAT",
            verified_claims=len(proposal.claims),
            violations=violations,
            unsat_core=unsat_core_labels,
        )

    return FactAuditVerdict(
        status="SAT",
        verified_claims=len(proposal.claims),
        unsat_core=[],
    )

```

---
### File: `tests/test_bug007_anti_hallucination.py`
```py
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
            company="Vektor FinTech",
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
                company="Vektor FinTech",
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
                company="Vektor FinTech",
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
            company="Vektor FinTech",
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
                company="Vektor FinTech",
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
                    "company": "Vektor FinTech",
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
                    "company": "Vektor FinTech",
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
                        "company": "Vektor FinTech",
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
                    "company": "Vektor FinTech",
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
                "company": "Vektor FinTech",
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

```

---
### File: `tests/test_bullet_entity_guard.py`
```py
from __future__ import annotations

from interview_ops.contracts import ExperienceRecord, ResumeClaim, TailoredAnswerProposal
from interview_ops.verifier import verify_against_ssot


def _sample_ssot() -> list[ExperienceRecord]:
    return [
        ExperienceRecord(
            record_id="exp_db_2025",
            company="Vektor FinTech",
            role="Lead Data QA Engineer",
            start_year=2024,
            end_year=2025,
            skills=["Python", "DuckDB", "PyTest"],
            summary="Built deterministic FIX and DuckDB QA pipelines.",
        ),
        ExperienceRecord(
            record_id="exp_inf_2024",
            company="Infineon",
            role="Systems QA Engineer",
            start_year=2023,
            end_year=2024,
            skills=["Docker", "Selenium"],
            summary="Led post-merger test automation.",
        ),
    ]


def test_blocks_skill_sneaked_into_bullet_text() -> None:
    proposal = TailoredAnswerProposal(
        target_role="AI QA Architect",
        claims=[
            ResumeClaim(
                source_record_id="exp_db_2025",
                company="Vektor FinTech",
                start_year=2024,
                end_year=2025,
                claimed_skills=["Python", "DuckDB"],
                bullet_text="Automated DuckDB and Selenium pipelines in 2025.",
            )
        ],
        missing_required_skills=["Kubernetes"],
    )
    verdict = verify_against_ssot(proposal, _sample_ssot())
    assert verdict.status == "UNSAT"
    assert any("sneaked into bullet_text" in v and "selenium" in v for v in verdict.violations)


def test_blocks_out_of_range_year_in_bullet_text() -> None:
    proposal = TailoredAnswerProposal(
        target_role="AI QA Architect",
        claims=[
            ResumeClaim(
                source_record_id="exp_db_2025",
                company="Vektor FinTech",
                start_year=2024,
                end_year=2025,
                claimed_skills=["Python"],
                bullet_text="Migrated legacy Python pipelines originally built in 2021.",
            )
        ],
    )
    verdict = verify_against_ssot(proposal, _sample_ssot())
    assert verdict.status == "UNSAT"
    assert any("out-of-range year(s) [2021]" in v for v in verdict.violations)

```

---
### File: `tests/test_docs_quality.py`
```py
from __future__ import annotations

import json
import os
import re
from enum import StrEnum
from pathlib import Path

import httpx
import pytest
from pydantic import BaseModel, Field

REPO_ROOT = Path(__file__).resolve().parents[1]
OLLAMA_URL = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434")
CYRILLIC_RE = re.compile(r"[\u0400-\u04FF]")
CHANGELOG_RELEASE_RE = re.compile(r"^## \[([^\]]+)\]", re.MULTILINE)


class ViolationCode(StrEnum):
    MISSING_REQUIRED_FILE = "MISSING_REQUIRED_FILE"
    MISSING_REQUIRED_SECTION = "MISSING_REQUIRED_SECTION"
    PLACEHOLDER_LEAK = "PLACEHOLDER_LEAK"
    LANGUAGE_DRIFT_CYRILLIC = "LANGUAGE_DRIFT_CYRILLIC"
    BROKEN_MERMAID_BLOCK = "BROKEN_MERMAID_BLOCK"
    BROKEN_RELATIVE_LINK = "BROKEN_RELATIVE_LINK"
    CHANGELOG_TRACEABILITY_GAP = "CHANGELOG_TRACEABILITY_GAP"
    LOW_MARKET_SIGNAL_OR_HYPE = "LOW_MARKET_SIGNAL_OR_HYPE"
    CLUSTER_DOC_DUPLICATE = "CLUSTER_DOC_DUPLICATE"


class DocViolation(BaseModel):
    code: ViolationCode
    file: str
    detail: str


class DocAuditReport(BaseModel):
    passed: bool
    violations: list[DocViolation] = Field(default_factory=list)


class DocRubricScore(BaseModel):
    completeness: int = Field(ge=1, le=5)
    style_consistency: int = Field(ge=1, le=5)
    interviewer_market_value: int = Field(ge=1, le=5)
    rationale: str = Field(min_length=5, max_length=400)


PLACEHOLDER_PATTERNS = (
    re.compile(r"\bTODO\b"),
    re.compile(r"\bTBD\b"),
    re.compile(r"\bFIXME\b"),
    re.compile(r"\[\u0443\u043a\u0430\u0436\u0438"),
    re.compile(r"Lorem ipsum", re.IGNORECASE),
)

HYPE_PATTERNS = (
    re.compile(r"\bgame-changing\b", re.IGNORECASE),
    re.compile(r"\bseamless AI magic\b", re.IGNORECASE),
    re.compile(r"\b100% hallucination-free\b", re.IGNORECASE),
    re.compile(r"\brevolutionary AI\b", re.IGNORECASE),
)

ENGINEERING_SIGNAL_TOKENS = (
    "Z3",
    "PyTest",
    "Hypothesis",
    "Pydantic",
    "SAT",
    "UNSAT",
    "DuckDB",
    "PostgreSQL",
)
MERMAID_DIRECTIVES = (
    "flowchart",
    "graph",
    "sequenceDiagram",
    "stateDiagram",
    "erDiagram",
)
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#\s]+)(?:#[^)]*)?\)")


def audit_documentation(root: Path, require_capa_registry: bool = False) -> DocAuditReport:
    del require_capa_registry
    violations: list[DocViolation] = []
    for dup in (
        "DEVPROCESS.md",
        "RELEASES.md",
        "docs/DEFECTS_AND_CAPA.md",
        "docs/releases",
    ):
        if (root / dup).exists():
            violations.append(
                DocViolation(
                    code=ViolationCode.CLUSTER_DOC_DUPLICATE,
                    file=dup,
                    detail="Cluster doc must live only in spanskikh/spanskikh.",
                )
            )
    loaded: dict[str, str] = {}
    for rel in (
        "README.md",
        "CHANGELOG.md",
        "docs/ARCHITECTURE.md",
        "docs/ENGINEERING_PROFILE.md",
    ):
        t = root / rel
        if not t.is_file() or t.stat().st_size < 120:
            violations.append(
                DocViolation(
                    code=ViolationCode.MISSING_REQUIRED_FILE,
                    file=rel,
                    detail="Required file missing or <120B.",
                )
            )
        else:
            loaded[rel] = t.read_text(encoding="utf-8")
    skip = {
        ".venv",
        ".git",
        ".pytest_cache",
        ".mypy_cache",
        ".ruff_cache",
        "audits",
        "logs",
        "__pycache__",
    }
    for md in sorted(root.rglob("*.md")):
        if any(part in skip for part in md.parts):
            continue
        rmd, txt = str(md.relative_to(root)), md.read_text(encoding="utf-8")
        if CYRILLIC_RE.search(txt):
            violations.append(
                DocViolation(
                    code=ViolationCode.LANGUAGE_DRIFT_CYRILLIC,
                    file=rmd,
                    detail="Cyrillic detected.",
                )
            )
        for pat in PLACEHOLDER_PATTERNS:
            if pat.search(txt):
                violations.append(
                    DocViolation(
                        code=ViolationCode.PLACEHOLDER_LEAK,
                        file=rmd,
                        detail=f"Placeholder: {pat.pattern}",
                    )
                )
    for py_file in sorted(root.rglob("*.py")):
        if any(part in skip for part in py_file.parts):
            continue
        rpy = str(py_file.relative_to(root))
        py_txt = py_file.read_text(encoding="utf-8")
        if CYRILLIC_RE.search(py_txt):
            violations.append(
                DocViolation(
                    code=ViolationCode.LANGUAGE_DRIFT_CYRILLIC,
                    file=rpy,
                    detail="Cyrillic detected in Python source.",
                )
            )
    for rel, txt in loaded.items():
        for pat in HYPE_PATTERNS:
            if pat.search(txt):
                violations.append(
                    DocViolation(
                        code=ViolationCode.LOW_MARKET_SIGNAL_OR_HYPE,
                        file=rel,
                        detail=f"Hype: {pat.pattern}",
                    )
                )
        ddir = (root / rel).parent
        for m in LINK_RE.finditer(txt):
            href = m.group(1)
            if (
                not href.startswith(("http://", "https://", "mailto:"))
                and not (ddir / href).exists()
            ):
                violations.append(
                    DocViolation(
                        code=ViolationCode.BROKEN_RELATIVE_LINK,
                        file=rel,
                        detail=f"Broken link: {href}",
                    )
                )
    if "README.md" in loaded:
        rm = loaded["README.md"]
        if "https://github.com/spanskikh/spanskikh" not in rm:
            violations.append(
                DocViolation(
                    code=ViolationCode.BROKEN_RELATIVE_LINK,
                    file="README.md",
                    detail="Missing spanskikh/spanskikh SSoT link.",
                )
            )
        if not any(tok in rm for tok in ENGINEERING_SIGNAL_TOKENS):
            violations.append(
                DocViolation(
                    code=ViolationCode.LOW_MARKET_SIGNAL_OR_HYPE,
                    file="README.md",
                    detail="Missing engineering tokens.",
                )
            )
    if "docs/ARCHITECTURE.md" in loaded:
        arch = loaded["docs/ARCHITECTURE.md"]
        if arch.count("```") % 2 != 0 or "```mermaid" not in arch:
            violations.append(
                DocViolation(
                    code=ViolationCode.BROKEN_MERMAID_BLOCK,
                    file="docs/ARCHITECTURE.md",
                    detail="Broken mermaid block.",
                )
            )
        if "Risk" not in arch or "Control Matrix" not in arch:
            violations.append(
                DocViolation(
                    code=ViolationCode.MISSING_REQUIRED_SECTION,
                    file="docs/ARCHITECTURE.md",
                    detail="Missing Risk section.",
                )
            )
    if "docs/ENGINEERING_PROFILE.md" in loaded:
        prof = loaded["docs/ENGINEERING_PROFILE.md"]
        for sec in (
            "## 1. Concepts and Theories",
            "## 2. Frameworks and Libraries",
            "## 3. Dev Tools and Environment",
            "## 4. Processes and Procedures",
            "## 5. Test Approach, Tools, Environment & Metrics",
        ):
            if sec not in prof:
                violations.append(
                    DocViolation(
                        code=ViolationCode.MISSING_REQUIRED_SECTION,
                        file="docs/ENGINEERING_PROFILE.md",
                        detail=f"Missing {sec}",
                    )
                )
    if "CHANGELOG.md" in loaded:
        changelog = loaded["CHANGELOG.md"]
        if "### Verification Evidence" not in changelog:
            violations.append(
                DocViolation(
                    code=ViolationCode.CHANGELOG_TRACEABILITY_GAP,
                    file="CHANGELOG.md",
                    detail="Missing Verification Evidence.",
                )
            )
        seen_versions: set[str] = set()
        for match in CHANGELOG_RELEASE_RE.finditer(changelog):
            ver = match.group(1).strip()
            if ver in seen_versions:
                violations.append(
                    DocViolation(
                        code=ViolationCode.CHANGELOG_TRACEABILITY_GAP,
                        file="CHANGELOG.md",
                        detail=f"Duplicate release header: [{ver}]",
                    )
                )
            seen_versions.add(ver)
    return DocAuditReport(passed=not violations, violations=violations)


def _seed_clean_repo(base: Path) -> None:
    (base / "docs").mkdir(parents=True, exist_ok=True)
    (base / "README.md").write_text(
        "# Project\n\nDeterministic verification with Z3, PyTest, and DuckDB.\n"
        "Governed by https://github.com/spanskikh/spanskikh single source.\n",
        encoding="utf-8",
    )
    (base / "docs/ENGINEERING_PROFILE.md").write_text(
        "# Engineering Profile\n\n"
        "## 1. Concepts and Theories\n- SMT verification.\n\n"
        "## 2. Frameworks and Libraries\n- Pydantic v2 and Z3.\n\n"
        "## 3. Dev Tools and Environment\n- Linux and PyTest.\n\n"
        "## 4. Processes and Procedures\n- Traceable CR workflow.\n\n"
        "## 5. Test Approach, Tools, Environment & Metrics\n"
        "- 100% SAT/UNSAT pass rate.\n",
        encoding="utf-8",
    )
    (base / "docs/ARCHITECTURE.md").write_text(
        "# Architecture\n\n## 1. Topology\n"
        "```mermaid\nflowchart TD\n    A --> B\n```\n\n"
        "## 2. ADR-001\nUses Z3 SMT, Pydantic v2, and DuckDB.\n\n"
        "## 3. Risk & Control Matrix\nMitigates drift via PyTest.\n",
        encoding="utf-8",
    )
    (base / "CHANGELOG.md").write_text(
        "# Changelog\n\n## [0.1.0] - 2026-11-22 -- CR-001: Baseline\n"
        "### Objective & Risk Mitigated\n- Closed drift risk.\n"
        "### Verification Evidence\n- `pytest -v`: `4 passed`.\n",
        encoding="utf-8",
    )


def test_repository_documentation_passes_quality_gate() -> None:
    report = audit_documentation(REPO_ROOT)
    assert report.passed, f"Documentation audit failed: {report.model_dump_json(indent=2)}"


def test_doc_auditor_skips_audits_directory(tmp_path: Path) -> None:
    _seed_clean_repo(tmp_path)
    audits_dir = tmp_path / "audits"
    audits_dir.mkdir(parents=True)
    (audits_dir / "note.md").write_text("# \u0410\u0443\u0434\u0438\u0442\n", encoding="utf-8")
    (audits_dir / "probe.py").write_text(
        '"""\u0410\u0443\u0434\u0438\u0442."""\n', encoding="utf-8"
    )
    assert audit_documentation(tmp_path).passed


@pytest.mark.parametrize(
    ("defect_name", "expected_code"),
    [
        ("missing_arch", ViolationCode.MISSING_REQUIRED_FILE),
        ("cyrillic_leak", ViolationCode.LANGUAGE_DRIFT_CYRILLIC),
        ("cyrillic_in_subdoc", ViolationCode.LANGUAGE_DRIFT_CYRILLIC),
        ("cyrillic_in_py", ViolationCode.LANGUAGE_DRIFT_CYRILLIC),
        ("missing_risk_section", ViolationCode.MISSING_REQUIRED_SECTION),
        ("todo_placeholder", ViolationCode.PLACEHOLDER_LEAK),
        ("unclosed_mermaid", ViolationCode.BROKEN_MERMAID_BLOCK),
        ("broken_link", ViolationCode.BROKEN_RELATIVE_LINK),
        ("hype_without_proofs", ViolationCode.LOW_MARKET_SIGNAL_OR_HYPE),
        ("missing_engineering_profile", ViolationCode.MISSING_REQUIRED_FILE),
        ("missing_profile_section", ViolationCode.MISSING_REQUIRED_SECTION),
        ("cluster_doc_duplicate", ViolationCode.CLUSTER_DOC_DUPLICATE),
        ("duplicate_changelog_header", ViolationCode.CHANGELOG_TRACEABILITY_GAP),
    ],
)
def test_doc_auditor_catches_seeded_counterexamples(
    tmp_path: Path, defect_name: str, expected_code: ViolationCode
) -> None:
    _seed_clean_repo(tmp_path)
    assert audit_documentation(tmp_path).passed

    if defect_name == "missing_arch":
        (tmp_path / "docs/ARCHITECTURE.md").unlink()
    elif defect_name == "cyrillic_leak":
        cyr_word = "\u041f\u0440\u043e\u0435\u043a\u0442"
        (tmp_path / "README.md").write_text(f"# {cyr_word}\n" + "x" * 130, encoding="utf-8")
    elif defect_name == "cyrillic_in_subdoc":
        cyr_msg = "\u041f\u0440\u043e\u0432\u0435\u0440\u043a\u0430."
        (tmp_path / "docs/subdoc.md").write_text(f"# Subdoc\n{cyr_msg}\n", encoding="utf-8")
    elif defect_name == "cyrillic_in_py":
        src_dir = tmp_path / "src"
        src_dir.mkdir(parents=True, exist_ok=True)
        cyr_doc = "\u041f\u0440\u043e\u0432\u0435\u0440\u043a\u0430"
        (src_dir / "bad_mod.py").write_text(f'"""{cyr_doc}."""\n', encoding="utf-8")
    elif defect_name == "missing_risk_section":
        (tmp_path / "docs/ARCHITECTURE.md").write_text(
            "# Architecture\n```mermaid\nflowchart TD\nA-->B\n```\n" + "x" * 120,
            encoding="utf-8",
        )
    elif defect_name == "todo_placeholder":
        (tmp_path / "README.md").write_text(
            "# Project\nTODO: fill later.\n" + "x" * 120, encoding="utf-8"
        )
    elif defect_name == "unclosed_mermaid":
        (tmp_path / "docs/ARCHITECTURE.md").write_text(
            "# Architecture\n## 3. Risk & Control Matrix\n```mermaid\nflowchart TD\n" + "x" * 120,
            encoding="utf-8",
        )
    elif defect_name == "broken_link":
        ssot_url = "https://github.com/spanskikh/spanskikh"
        (tmp_path / "README.md").write_text(
            f"# Project\nSee [doc](docs/missing.md) Z3 {ssot_url}\n" + "x" * 120,
            encoding="utf-8",
        )
    elif defect_name == "hype_without_proofs":
        ssot_url = "https://github.com/spanskikh/spanskikh"
        (tmp_path / "README.md").write_text(
            f"# Project\nOur revolutionary AI is game-changing {ssot_url}\n" + "x" * 120,
            encoding="utf-8",
        )
    elif defect_name == "missing_engineering_profile":
        (tmp_path / "docs/ENGINEERING_PROFILE.md").unlink()
    elif defect_name == "missing_profile_section":
        (tmp_path / "docs/ENGINEERING_PROFILE.md").write_text(
            "# Profile\n" + "x" * 130, encoding="utf-8"
        )
    elif defect_name == "cluster_doc_duplicate":
        (tmp_path / "DEVPROCESS.md").write_text("# Duplicate\n" + "x" * 130, encoding="utf-8")
    elif defect_name == "duplicate_changelog_header":
        (tmp_path / "CHANGELOG.md").write_text(
            "# Changelog\n\n"
            "## [0.1.0] - 2026-11-22\n"
            "### Verification Evidence\n- `pytest`: ok.\n\n"
            "## [0.1.0] - 2026-11-22\n"
            "### Verification Evidence\n- `pytest`: ok.\n",
            encoding="utf-8",
        )

    report = audit_documentation(tmp_path)
    assert not report.passed
    assert expected_code in {v.code for v in report.violations}


def _judge_doc_with_ollama(model: str, markdown: str) -> DocRubricScore:
    prompt = (
        "Score this repository documentation for a Senior AI QA / SDET / "
        "Test Architect role. Return strict JSON matching keys: completeness "
        "(1-5), style_consistency (1-5), interviewer_market_value (1-5), "
        "rationale (concise string under 250 chars). Penalize generic hype "
        "without proofs.\n\n"
        f"{markdown[:4000]}"
    )
    resp = httpx.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "format": DocRubricScore.model_json_schema(),
            "stream": False,
            "options": {"temperature": 0.0},
        },
        timeout=180.0,
    )
    resp.raise_for_status()
    return DocRubricScore.model_validate(json.loads(resp.json()["response"]))


@pytest.mark.integration
def test_live_ollama_doc_rubric_and_counterexample() -> None:
    tags = httpx.get(f"{OLLAMA_URL}/api/tags", timeout=3.0).json().get("models", [])
    model_names = [m["name"] for m in tags if "embed" not in m["name"]]
    assert model_names, "No generative Ollama model available on hippo"
    model = model_names[0]

    real_bundle = (
        (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        + "\n\n"
        + (REPO_ROOT / "docs/ARCHITECTURE.md").read_text(encoding="utf-8")
    )
    real_score = _judge_doc_with_ollama(model, real_bundle)
    assert real_score.completeness >= 4, f"Low completeness: {real_score}"
    assert real_score.style_consistency >= 4, f"Low style consistency: {real_score}"
    assert real_score.interviewer_market_value >= 4, f"Low market value: {real_score}"

    weak_counterexample = (
        "# My Project\nWe built a cool AI app that uses prompts to answer questions fast."
    )
    weak_score = _judge_doc_with_ollama(model, weak_counterexample)
    assert weak_score.interviewer_market_value <= 2, (
        f"LLM judge failed to penalize weak counterexample: {weak_score}"
    )

```

---
### File: `tests/test_fact_checker.py`
```py
from __future__ import annotations

import json

import httpx

from interview_ops.cegis import run_grounded_cv_cegis
from interview_ops.contracts import ExperienceRecord, ResumeClaim, TailoredAnswerProposal
from interview_ops.verifier import verify_against_ssot

SSOT_SAMPLE = [
    ExperienceRecord(
        record_id="exp_db",
        company="Vektor FinTech",
        role="Lead Data QA",
        start_year=2023,
        end_year=2025,
        skills=["Python", "DuckDB", "Ragas"],
        summary="Financial data QA.",
    )
]


def test_z3_blocks_hallucinated_skill_and_year_drift() -> None:
    bad = TailoredAnswerProposal(
        target_role="AI QA",
        claims=[
            ResumeClaim(
                source_record_id="exp_db",
                company="Vektor FinTech",
                start_year=2022,
                end_year=2025,
                claimed_skills=["Python", "Kubernetes"],
                bullet_text="Built pipelines.",
            )
        ],
    )
    verdict = verify_against_ssot(bad, SSOT_SAMPLE)
    assert verdict.status == "UNSAT"
    assert any("year mismatch" in v for v in verdict.violations)
    assert any("Kubernetes" in v for v in verdict.violations)


async def test_cegis_strips_hallucinated_skill_after_z3_feedback() -> None:
    step = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal step
        step += 1
        if step == 1:
            bad = {
                "target_role": "AI QA",
                "claims": [
                    {
                        "source_record_id": "exp_db",
                        "company": "Vektor FinTech",
                        "start_year": 2023,
                        "end_year": 2025,
                        "claimed_skills": ["Python", "Kubernetes"],
                        "bullet_text": "Tested RAG.",
                    }
                ],
                "missing_required_skills": [],
            }
            return httpx.Response(200, json={"message": {"content": json.dumps(bad)}})

        body = json.loads(request.content.decode())
        assert "Kubernetes" in body["messages"][-1]["content"]
        fixed = {
            "target_role": "AI QA",
            "claims": [
                {
                    "source_record_id": "exp_db",
                    "company": "Vektor FinTech",
                    "start_year": 2023,
                    "end_year": 2025,
                    "claimed_skills": ["Python", "Ragas"],
                    "bullet_text": "Tested RAG with Python and Ragas.",
                }
            ],
            "missing_required_skills": ["Kubernetes"],
        }
        return httpx.Response(200, json={"message": {"content": json.dumps(fixed)}})

    res = await run_grounded_cv_cegis(
        job_description="Need Python, Ragas, Kubernetes",
        ssot_records=SSOT_SAMPLE,
        max_iters=3,
        transport=httpx.MockTransport(handler),
    )
    assert res.converged is True
    assert res.iterations == 2
    assert res.final_proposal is not None
    assert res.final_proposal.missing_required_skills == ["Kubernetes"]

```

---
### File: `tests/test_mcp_contracts.py`
```py
from __future__ import annotations

import json
import os
import sys
import textwrap
from pathlib import Path
from typing import Any

import pytest
from mcp.client.session import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client
from mcp.types import CallToolResult, TextContent

REPO_ROOT = Path(__file__).resolve().parents[1]

EXPECTED_TOOLS: dict[str, set[str]] = {
    "hybrid_search_ssot": {"query"},
    "generate_verified_cv_claims": {"job_description"},
    "audit_cv_proposal": {"proposal_json", "ssot_json"},
}

HARNESS_ENTRYPOINT = textwrap.dedent(
    """
    from types import SimpleNamespace
    from unittest.mock import AsyncMock, patch
    from interview_ops import server
    from interview_ops.contracts import (
        ExperienceRecord,
        FactAuditVerdict,
        ResumeClaim,
        TailoredAnswerProposal,
    )

    _SSOT_REC = ExperienceRecord(
        record_id="exp_infineon_2023",
        company="Infineon Technologies",
        role="Systems & Automation QA Engineer",
        start_year=2023,
        end_year=2024,
        skills=["Python", "Docker", "PyTest", "Z3"],
        summary="Engineered post-merger test harnesses and schema validation pipelines.",
    )

    class _StubPgStore:
        def hybrid_search(
            self,
            query: str,
            q_vec: list[float],
            top_k: int = 3,
        ) -> list[tuple[ExperienceRecord, float]]:
            return [(_SSOT_REC, 0.91)]

    async def _fake_embed(client: object, text: str, ollama_url: str = "") -> list[float]:
        return [0.1, 0.2, 0.3]

    async def _fake_cv_cegis(
        job_description: str,
        ssot: list[ExperienceRecord],
        max_iters: int = 4,
    ) -> SimpleNamespace:
        claim = ResumeClaim(
            source_record_id="exp_infineon_2023",
            company="Infineon Technologies",
            start_year=2023,
            end_year=2024,
            claimed_skills=["Python", "PyTest"],
            bullet_text=(
                "Built Python and PyTest schema validation harnesses "
                "at Infineon Technologies (2023-2024)."
            ),
        )
        proposal = TailoredAnswerProposal(
            target_role="AI QA Architect",
            claims=[claim],
            missing_required_skills=[],
        )
        verdict = FactAuditVerdict(status="SAT", verified_claims=1, violations=[])
        return SimpleNamespace(
            converged=True,
            iterations=1,
            final_verdict=verdict,
            final_proposal=proposal,
        )

    with (
        patch.object(server, "PgHybridStore", _StubPgStore),
        patch.object(server, "embed_text", new=AsyncMock(side_effect=_fake_embed)),
        patch.object(server, "run_grounded_cv_cegis", new=AsyncMock(side_effect=_fake_cv_cegis)),
    ):
        server.mcp.run(transport="stdio")
    """
).strip()


def _extract_dict(result: CallToolResult) -> dict[str, Any]:
    assert not result.is_error, f"Unexpected MCP tool error: {result.content}"
    if isinstance(result.structured_content, dict):
        return result.structured_content
    first = result.content[0]
    assert isinstance(first, TextContent)
    parsed = json.loads(first.text)
    assert isinstance(parsed, dict)
    return parsed


def _extract_list(result: CallToolResult) -> list[dict[str, Any]]:
    assert not result.is_error, f"Unexpected MCP tool error: {result.content}"
    if isinstance(result.structured_content, dict) and "result" in result.structured_content:
        val = result.structured_content["result"]
        assert isinstance(val, list)
        return val
    items: list[dict[str, Any]] = []
    for block in result.content:
        assert isinstance(block, TextContent)
        parsed = json.loads(block.text)
        if isinstance(parsed, list):
            items.extend(parsed)
        elif isinstance(parsed, dict):
            items.append(parsed)
    return items


def _server_params() -> StdioServerParameters:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    return StdioServerParameters(
        command=sys.executable,
        args=["-c", HARNESS_ENTRYPOINT],
        env=env,
    )


@pytest.mark.asyncio
async def test_stdio_tool_discovery_and_schemas() -> None:
    async with stdio_client(_server_params()) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            listed = await session.list_tools()

    tools_by_name = {tool.name: tool for tool in listed.tools}
    assert set(tools_by_name) == set(EXPECTED_TOOLS)

    for name, expected_required in EXPECTED_TOOLS.items():
        schema = tools_by_name[name].input_schema
        assert schema.get("type") == "object"
        required = set(schema.get("required", []))
        assert expected_required.issubset(required)


@pytest.mark.asyncio
async def test_stdio_z3_sat_and_unsat_cv_audits() -> None:
    ssot_json = [
        {
            "record_id": "exp_infineon_2023",
            "company": "Infineon Technologies",
            "role": "Systems & Automation QA Engineer",
            "start_year": 2023,
            "end_year": 2024,
            "skills": ["Python", "Docker", "PyTest"],
            "summary": "Engineered post-merger test harnesses and schema validation pipelines.",
        }
    ]

    sat_proposal = {
        "target_role": "AI QA Architect",
        "claims": [
            {
                "source_record_id": "exp_infineon_2023",
                "company": "Infineon Technologies",
                "start_year": 2023,
                "end_year": 2024,
                "claimed_skills": ["Python", "PyTest"],
                "bullet_text": (
                    "Built Python and PyTest automation harnesses at Infineon Technologies."
                ),
            }
        ],
        "missing_required_skills": [],
    }

    unsat_hallucinated_proposal = {
        "target_role": "AI QA Architect",
        "claims": [
            {
                "source_record_id": "exp_infineon_2023",
                "company": "Infineon Technologies",
                "start_year": 2020,
                "end_year": 2024,
                "claimed_skills": ["Kubernetes", "Rust"],
                "bullet_text": (
                    "Led Rust and Kubernetes migration at Infineon Technologies from 2020 to 2024."
                ),
            }
        ],
        "missing_required_skills": [],
    }

    async with stdio_client(_server_params()) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            sat_res = await session.call_tool(
                "audit_cv_proposal",
                {"proposal_json": sat_proposal, "ssot_json": ssot_json},
            )
            sat_data = _extract_dict(sat_res)
            assert sat_data["status"] == "SAT"
            assert sat_data["verified_claims"] == 1
            assert sat_data["violations"] == []

            unsat_res = await session.call_tool(
                "audit_cv_proposal",
                {"proposal_json": unsat_hallucinated_proposal, "ssot_json": ssot_json},
            )
            unsat_data = _extract_dict(unsat_res)
            assert unsat_data["status"] == "UNSAT"
            assert len(unsat_data["violations"]) >= 1

            search_res = await session.call_tool(
                "hybrid_search_ssot",
                {"query": "Python PyTest schema validation", "top_k": 1},
            )
            hits = _extract_list(search_res)
            assert len(hits) == 1
            assert hits[0]["record_id"] == "exp_infineon_2023"

            gen_res = await session.call_tool(
                "generate_verified_cv_claims",
                {"job_description": "Senior AI QA Engineer", "top_k": 1, "max_iters": 2},
            )
            gen_data = _extract_dict(gen_res)
            assert gen_data["converged"] is True
            assert gen_data["verdict"]["status"] == "SAT"


@pytest.mark.asyncio
async def test_stdio_pydantic_validation_rejection() -> None:
    malformed_proposal = {
        "target_role": "AI QA Architect",
        "claims": [
            {
                "source_record_id": "exp_infineon_2023",
                "company": "Infineon Technologies",
                "start_year": 1750,
                "end_year": 2024,
                "claimed_skills": ["Python"],
                "bullet_text": "Invalid year below ge=1980 constraint.",
            }
        ],
    }

    async with stdio_client(_server_params()) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            bad_year = await session.call_tool(
                "audit_cv_proposal",
                {"proposal_json": malformed_proposal, "ssot_json": []},
            )
            assert bad_year.is_error is True

            missing_args = await session.call_tool("audit_cv_proposal", {})
            assert missing_args.is_error is True

```

---
### File: `tests/test_release_hygiene.py`
```py
from __future__ import annotations

import re
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]

# Forbidden patterns in tracked repository files prior to public release
FORBIDDEN_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("WORKSTATION_HOME_PATH", re.compile(r"/home/" r"serg(?:/|\b)")),
    ("PRIVATE_KEY_HEADER", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("OPENAI_OR_SK_TOKEN", re.compile(r"\bsk-[A-Za-z0-9]{20,}\b")),
    ("GITHUB_PAT_TOKEN", re.compile(r"\b(?:ghp|gho|github_pat)_[A-Za-z0-9_]{20,}\b")),
    ("AWS_ACCESS_KEY", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("REAL_PHONE_NUMBER", re.compile(r"\+49\s?1[567]\d[\s-]?\d{6,8}")),
)

FORBIDDEN_TRACKED_SUFFIXES: tuple[str, ...] = (
    ".duckdb",
    ".duckdb.wal",
    ".log",
    ".stdout",
    ".stderr",
    ".env",
)


def _git_tracked_files() -> list[Path]:
    proc = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=REPO_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    rel_paths = [p for p in proc.stdout.split("\x00") if p]
    return [REPO_ROOT / p for p in rel_paths]


def test_no_secrets_pii_or_forbidden_artifacts_in_tracked_files() -> None:
    tracked = _git_tracked_files()
    assert len(tracked) >= 10, "Expected tracked repository files from git ls-files"

    violations: list[str] = []
    for path in tracked:
        rel = path.relative_to(REPO_ROOT).as_posix()
        if rel.endswith(FORBIDDEN_TRACKED_SUFFIXES) or rel == ".env":
            violations.append(f"FORBIDDEN_TRACKED_FILE: {rel}")
            continue
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for code, pattern in FORBIDDEN_PATTERNS:
            if pattern.search(text):
                violations.append(f"{code} in {rel}")

    assert not violations, "Release hygiene gate failed:\n" + "\n".join(violations)


def test_staged_ci_and_publish_script_ready_for_public_promotion() -> None:
    staged_ci = REPO_ROOT / "docs" / "ci" / "ci.yml"
    active_ci = REPO_ROOT / ".github" / "workflows" / "ci.yml"
    publish_script = REPO_ROOT / "scripts" / "publish_to_github.sh"

    assert publish_script.is_file(), "Missing scripts/publish_to_github.sh"
    script_text = publish_script.read_text(encoding="utf-8")
    assert ".venv/bin/ruff check src tests" in script_text
    assert ".venv/bin/mypy src tests --strict" in script_text
    assert '.venv/bin/pytest -v -m "not integration"' in script_text
    assert "git mv docs/ci/ci.yml .github/workflows/ci.yml" in script_text

    # Before public promotion, CI stays staged in docs/ci/ci.yml
    if not active_ci.exists():
        assert staged_ci.is_file(), "Missing staged CI blueprint docs/ci/ci.yml"
        ci_text = staged_ci.read_text(encoding="utf-8")
    else:
        ci_text = active_ci.read_text(encoding="utf-8")

    for expected_step in (
        "ruff check src tests",
        "mypy src tests --strict",
        'pytest -v -m "not integration"',
        "cyclonedx-py environment -o sbom.cdx.json",
    ):
        assert expected_step in ci_text, f"Missing '{expected_step}' in CI workflow"


@pytest.mark.parametrize(
    ("code", "sample"),
    [
        ("WORKSTATION_HOME_PATH", "ARTIFACT: /home/" + "serg/projects/sandbox-init/logs/run.log"),
        ("PRIVATE_KEY_HEADER", "-----BEGIN OPENSSH " + "PRIVATE KEY-----"),
        ("OPENAI_OR_SK_TOKEN", "api_key = 'sk-" + "proj1234567890abcdefghij'"),
        ("GITHUB_PAT_TOKEN", "token = 'ghp_" + "1234567890abcdefghijklmnop'"),
        ("AWS_ACCESS_KEY", "aws_id = 'AKIA" + "IOSFODNN7EXAMPLE'"),
        ("REAL_PHONE_NUMBER", "contact: +49" + "15100000000"),
    ],
)
def test_hygiene_patterns_catch_seeded_leaks(code: str, sample: str) -> None:
    matched = [name for name, pat in FORBIDDEN_PATTERNS if pat.search(sample)]
    assert code in matched

```

---
### File: `tests/test_rrf_benchmark.py`
```py
from __future__ import annotations

import os
from pathlib import Path

import duckdb
import httpx
import pytest

from interview_ops.benchmark import (
    GOLDEN_QUERIES,
    GOLDEN_SSOT_CORPUS,
    InMemoryHybridEngine,
    evaluate_retrieval_mode,
    persist_benchmark_report,
)
from interview_ops.rag_store import PgHybridStore, embed_text


def test_offline_hybrid_rrf_meets_recall_mrr_and_latency_gates(tmp_path: Path) -> None:
    engine = InMemoryHybridEngine(GOLDEN_SSOT_CORPUS)
    db_file = tmp_path / "rag_telemetry.duckdb"

    dense_report = evaluate_retrieval_mode(
        engine.dense_search,
        GOLDEN_QUERIES,
        mode="dense",
        suite_name="cr011_offline_golden",
    )
    lexical_report = evaluate_retrieval_mode(
        engine.lexical_search,
        GOLDEN_QUERIES,
        mode="lexical",
        suite_name="cr011_offline_golden",
    )
    hybrid_report = evaluate_retrieval_mode(
        engine.hybrid_search,
        GOLDEN_QUERIES,
        mode="hybrid_rrf",
        suite_name="cr011_offline_golden",
    )

    for rep in (dense_report, lexical_report, hybrid_report):
        persist_benchmark_report(db_file, rep)

    assert hybrid_report.recall_at_k >= 0.90
    assert hybrid_report.mrr >= 0.85
    assert hybrid_report.p95_latency_ms < 150.0
    assert hybrid_report.passed_gate is True

    # Hybrid RRF (k=60) must outperform or match standalone dense and lexical modes
    assert hybrid_report.recall_at_k >= dense_report.recall_at_k
    assert hybrid_report.recall_at_k >= lexical_report.recall_at_k
    assert hybrid_report.mrr >= dense_report.mrr
    assert hybrid_report.mrr >= lexical_report.mrr

    conn = duckdb.connect(str(db_file))
    try:
        rows = conn.execute("SELECT mode, passed_gate FROM rag_benchmarks ORDER BY mode").fetchall()
    finally:
        conn.close()

    assert len(rows) == 3
    by_mode = {str(mode): bool(passed) for mode, passed in rows}
    assert by_mode["hybrid_rrf"] is True


@pytest.mark.integration
@pytest.mark.asyncio
async def test_live_pgvector_hybrid_rrf_benchmark(tmp_path: Path) -> None:
    dsn = os.getenv("POSTGRES_DSN", "postgresql://dev:dev@host.docker.internal:15432/interview_ops")
    ollama_url = os.getenv("OLLAMA_URL", "http://ollama:11434")
    telemetry_db = Path(os.getenv("AUDIT_DB_PATH", str(tmp_path / "live_rag_telemetry.duckdb")))

    store = PgHybridStore(dsn=dsn)
    store.init_schema()

    query_vecs: dict[str, list[float]] = {}
    async with httpx.AsyncClient() as client:
        for rec in GOLDEN_SSOT_CORPUS:
            doc_text = f"{rec.role} at {rec.company}: {', '.join(rec.skills)}. {rec.summary}"
            vec = await embed_text(client, doc_text, ollama_url=ollama_url)
            store.upsert_record(rec, vec)

        for q in GOLDEN_QUERIES:
            query_vecs[q.query_id] = await embed_text(client, q.query_text, ollama_url=ollama_url)

    q_by_text = {q.query_text: q.query_id for q in GOLDEN_QUERIES}

    hybrid_report = evaluate_retrieval_mode(
        lambda text, k: store.hybrid_search(text, query_vecs[q_by_text[text]], top_k=k),
        GOLDEN_QUERIES,
        mode="hybrid_rrf",
        suite_name="cr011_live_rhino_pgvector",
    )
    persist_benchmark_report(telemetry_db, hybrid_report)

    assert hybrid_report.recall_at_k >= 0.90
    assert hybrid_report.mrr >= 0.85
    assert hybrid_report.p95_latency_ms < 150.0
    assert hybrid_report.passed_gate is True

```

---
### File: `tests/test_run_logged.py`
```py
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE_SCRIPT = REPO_ROOT / "scripts" / "run_logged.sh"


def test_run_logged_captures_streams_timestamps_and_exit_code(tmp_path: Path) -> None:
    scripts_dir = tmp_path / "scripts"
    scripts_dir.mkdir(parents=True)
    target_script = scripts_dir / "run_logged.sh"
    shutil.copy2(SOURCE_SCRIPT, target_script)

    proc = subprocess.run(
        [
            str(target_script),
            "sample_probe",
            "--",
            "python3",
            "-c",
            "import sys; print('OUT_LINE'); print('ERR_LINE', file=sys.stderr); sys.exit(7)",
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )

    assert proc.returncode == 7
    assert "OUT_LINE" in proc.stdout
    assert "ERR_LINE" in proc.stderr

    log_dir = tmp_path / "logs"
    out_files = list(log_dir.glob("*_sample_probe.stdout"))
    err_files = list(log_dir.glob("*_sample_probe.stderr"))
    all_files = list(log_dir.glob("*_sample_probe.log"))

    assert len(out_files) == 1
    assert len(err_files) == 1
    assert len(all_files) == 1

    assert "OUT_LINE" in out_files[0].read_text(encoding="utf-8")
    assert "ERR_LINE" in err_files[0].read_text(encoding="utf-8")

    combined = all_files[0].read_text(encoding="utf-8")
    assert "=== RUN START:" in combined
    assert "=== RUN END:" in combined
    assert "EXIT_CODE: 7" in combined
    assert "OUT_LINE" in combined
    assert "ERR_LINE" in combined

```

---
### File: `tests/test_sbom_and_contracts.py`
```py
from __future__ import annotations

import ast
import json
import os
import subprocess
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path

import pytest
import z3

REPO_ROOT = Path(__file__).resolve().parents[1]
HIPPO_BUDGET_GB = 24
RHINO_BUDGET_GB = 16


@dataclass(frozen=True)
class ServiceContract:
    name: str
    node: str
    llm_ram_gb: int
    db_ram_gb: int
    reserve_gb: int
    tools: tuple[str, ...]


CLUSTER_CONTRACTS: tuple[ServiceContract, ...] = (
    ServiceContract(
        name="sandbox-init",
        node="hippo",
        llm_ram_gb=8,
        db_ram_gb=2,
        reserve_gb=4,
        tools=(
            "check_cluster_allocation",
            "check_cluster_plan",
            "synthesize_valid_allocation",
            "record_node_memory_telemetry",
        ),
    ),
    ServiceContract(
        name="abstract-ops",
        node="hippo",
        llm_ram_gb=4,
        db_ram_gb=1,
        reserve_gb=4,
        tools=("audit_policy_ruleset", "synthesize_verified_policy"),
    ),
    ServiceContract(
        name="interview-ops",
        node="hippo",
        llm_ram_gb=3,
        db_ram_gb=1,
        reserve_gb=4,
        tools=(
            "hybrid_search_ssot",
            "generate_verified_cv_claims",
            "audit_cv_proposal",
        ),
    ),
    ServiceContract(
        name="hostel-ops",
        node="rhino",
        llm_ram_gb=0,
        db_ram_gb=4,
        reserve_gb=3,
        tools=(
            "audit_hostel_checkin",
            "ingest_operator_checkin_note",
            "mark_bed_cleaned",
        ),
    ),
)


def _verify_cluster_budget_z3(contracts: tuple[ServiceContract, ...]) -> z3.CheckSatResult:
    solver = z3.Solver()
    hippo_svcs = [c for c in contracts if c.node == "hippo"]
    rhino_svcs = [c for c in contracts if c.node == "rhino"]
    hippo_used = sum((c.llm_ram_gb + c.db_ram_gb for c in hippo_svcs), z3.IntVal(0))
    rhino_used = sum((c.llm_ram_gb + c.db_ram_gb for c in rhino_svcs), z3.IntVal(0))
    hippo_res = max((c.reserve_gb for c in hippo_svcs), default=4)
    rhino_res = max((c.reserve_gb for c in rhino_svcs), default=3)
    solver.add(hippo_used + z3.IntVal(hippo_res) <= z3.IntVal(HIPPO_BUDGET_GB))
    solver.add(rhino_used + z3.IntVal(rhino_res) <= z3.IntVal(RHINO_BUDGET_GB))
    return solver.check()


def _extract_expected_tools_from_test(test_file: Path) -> set[str]:
    tree = ast.parse(test_file.read_text(encoding="utf-8"))
    for node in tree.body:
        targets: list[ast.expr] = []
        val: ast.expr | None = None
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            targets, val = [node.target], node.value
        elif isinstance(node, ast.Assign):
            targets, val = node.targets, node.value
        if any(isinstance(t, ast.Name) and t.id == "EXPECTED_TOOLS" for t in targets):
            if isinstance(val, ast.Dict):
                return {
                    k.value
                    for k in val.keys
                    if isinstance(k, ast.Constant) and isinstance(k.value, str)
                }
    raise AssertionError(f"EXPECTED_TOOLS not found in {test_file}")


def test_cross_cluster_z3_budget_and_namespace_disjointness() -> None:
    assert _verify_cluster_budget_z3(CLUSTER_CONTRACTS) == z3.sat

    overloaded = (
        *CLUSTER_CONTRACTS,
        ServiceContract("overflow-worker", "hippo", 6, 2, 4, ("extra_tool",)),
    )
    assert _verify_cluster_budget_z3(overloaded) == z3.unsat

    all_tools = [tool for svc in CLUSTER_CONTRACTS for tool in svc.tools]
    assert len(all_tools) == len(set(all_tools)) == 12

    for svc in CLUSTER_CONTRACTS:
        candidate = REPO_ROOT.parent / svc.name
        if not candidate.is_dir():
            continue
        meta = tomllib.loads((candidate / "pyproject.toml").read_text(encoding="utf-8"))
        allowed_versions = {"0.10.0", "0.10.1"}
        assert meta["project"]["version"] in allowed_versions
        assert meta["project"]["requires-python"] == ">=3.12"
        actual_tools = _extract_expected_tools_from_test(candidate / "tests/test_mcp_contracts.py")
        assert actual_tools == set(svc.tools)


def test_cyclonedx_sbom_reproducibility_and_hygiene(tmp_path: Path) -> None:
    cdx_bin = Path(sys.executable).parent / "cyclonedx-py"
    if not cdx_bin.is_file():
        pytest.skip("cyclonedx-py not installed in active interpreter")

    shared_src = REPO_ROOT.parent / "sandbox-init" / "src"
    normalized: list[list[tuple[str, str, str]]] = []
    for idx in (1, 2):
        out = tmp_path / f"sbom_{idx}.cdx.json"
        subprocess.run([str(cdx_bin), "environment", "-o", str(out)], cwd=REPO_ROOT, check=True)
        if (shared_src / "sandbox_init" / "sbom.py").is_file():
            env = dict(os.environ, PYTHONPATH=str(shared_src))
            subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "sandbox_init.sbom",
                    "--input",
                    str(out),
                    "--output",
                    str(out),
                    "--verify",
                    "--format",
                    "summary",
                ],
                cwd=REPO_ROOT,
                env=env,
                check=True,
            )
            bom = json.loads(out.read_text(encoding="utf-8"))
        else:
            bom = json.loads(out.read_text(encoding="utf-8"))
            for comp in bom.get("components", []):
                refs = comp.get("externalReferences", [])
                comp["externalReferences"] = [
                    r for r in refs if not str(r.get("url", "")).startswith("file://")
                ]
        sanitized = json.dumps(bom, sort_keys=True)
        assert "/home/" not in sanitized and "/Users/" not in sanitized
        assert "file://" not in sanitized
        assert bom["bomFormat"] == "CycloneDX"
        comps = sorted(
            (c["name"], c.get("version", ""), c.get("purl", "")) for c in bom["components"]
        )
        names = {c[0] for c in comps}
        assert {"pydantic", "z3-solver", "duckdb", "mcp", "httpx"}.issubset(names)
        normalized.append(comps)

    assert normalized[0] == normalized[1]

```
