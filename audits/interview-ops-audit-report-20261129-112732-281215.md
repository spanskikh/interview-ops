# Audit Report: interview-ops (interview-ops-audit-report-20261129-112732-281215.md)

## Perspective 1: Prospective End-User / Integrator (Zero-Knowledge Onboarding)

### 1. The 30-Second Value Test

- **[Severity: Major]**
- **Location:** `README.md` (`## Business Overview`, `## Standalone Quickstart & Offline Demo (FEAT-011)`, `## Cluster Governance & Release Process`)
- **Finding:** While the opening two paragraphs identify the problem (LLM resume hallucination) and high-level solution, clarity breaks down immediately due to opaque internal ticket IDs, solver internals, and uncontextualized external-cluster references aimed at the author's portfolio rather than an end-user. Exact breakdown quotes:
  - `> **Change Management:** See [CHANGELOG.md](CHANGELOG.md) for formal Change Requests (CR), defect fixes (BUG-007, BUG-012), and QA verification evidence.`
  - `- **Anti-Hallucination Skill Guard (BUG-007, BUG-012):** Z3 verifies both structured claimed_skills and free-text bullet_text entities—including hyphenated compounds such as Kubernetes-based, Terraform-managed, and multi-Kubernetes while preserving explicitly hyphenated lexicon entries (scikit-learn) via longest-match span suppression...`
  - `- **Real Z3 unsat_core() Diagnostics & Fail-Closed MCP Output:** Every UNSAT verdict extracts unique indexed Z3 unsat_core() assertion labels (preventing _slug collisions such as C++ vs C#) to drive deterministic CEGIS feedback.`
  - `> Part of the [spanskikh/spanskikh](https://github.com/spanskikh/spanskikh) neuro-symbolic cluster.`
  - `## Standalone Quickstart & Offline Demo (FEAT-011)`
- **Minimal Fix:** Remove internal tracking IDs (`BUG-007`, `BUG-012`, `FEAT-011`, `CAPA-004`, `CR-020`), implementation internals (`_slug`, `unsat_core()`), and external portfolio links from the top-of-file overview; replace them with a plain-language target persona (e.g., recruiting platform engineer / resume-assistant integrator) and a concrete 3-step `Input (SSOT JSON + JD) -> Action (CLI/MCP call) -> Output (verified claims JSON)` summary.

- **[Severity: Critical]**
- **Location:** `README.md` (`## MCP Tools (FastMCP / stdio)`, `### Custom SSOT Example`), `src/interview_ops/server.py`, `src/interview_ops/cegis.py`
- **Finding:** `README.md` never explains how a real user loads their own candidate SSOT data into the system or invokes the pipeline on custom inputs end-to-end. `server.py` exposes only read/audit/generate tools (`audit_cv_proposal`, `hybrid_search_ssot`, `generate_verified_cv_claims`) with no ingestion tool; `cegis.py` has no CLI arguments for custom SSOT or job-description files; and the `audit_cv_proposal` section shows raw JSON request/response payloads without any runnable invocation command (no Python call, MCP client snippet, or MCP JSON config).
- **Minimal Fix:** Add a CLI subcommand or MCP tool (e.g., `upsert_ssot_records` / `python -m interview_ops.cli ingest --ssot ssot.json`) and include copy-pasteable invocation examples in `README.md` for both direct Python usage and an MCP `stdio` client configuration.

---

### 2. Clean-Slate Reproducibility

- **[Severity: Critical]**
- **Location:** `README.md` (`### Option C: Live Local Stack`), `docker-compose.yml` (`services.rag-qa`, `services.postgres`), `src/interview_ops/rag_store.py` (`embed_text`), `src/interview_ops/cegis.py` (`_generate_tailored_claims`)
- **Finding:** Option C (`docker compose --profile live up -d postgres` followed by `INTERVIEW_OPS_MODE=live docker compose run --rm rag-qa python -m interview_ops.cegis --live`) omits mandatory external runtime prerequisites:
  1. `Ollama` is not defined in `docker-compose.yml` and no installation instructions are provided.
  2. Required models (`nomic-embed-text` and `qwen2.5-coder:7b`) are never pulled; hitting `/api/embed` or `/api/chat` without them returns HTTP 404.
  3. `docker-compose.yml` sets `OLLAMA_URL: http://host.docker.internal:11434`, which fails with `Connection refused` on default Linux Ollama installations that bind only to `127.0.0.1:11434` (requiring `OLLAMA_HOST=0.0.0.0` or an `ollama` container on the Compose network).
- **Minimal Fix:** Either add an optional `ollama` service under `profiles: ["live"]` in `docker-compose.yml` or document explicit host prerequisites (`ollama serve` with `OLLAMA_HOST=0.0.0.0`, `ollama pull nomic-embed-text`, `ollama pull qwen2.5-coder:7b`) directly above the Option C commands.

- **[Severity: Major]**
- **Location:** `README.md` (`### Option C: Live Local Stack`), `docker-compose.yml` (`services.rag-qa`, `services.postgres`)
- **Finding:** Although `postgres` defines a `pg_isready` healthcheck, `rag-qa` has no `depends_on` condition and `README.md` runs `docker compose --profile live up -d postgres` without `--wait`. Running `docker compose run --rm rag-qa ... --live` immediately after `up -d` races against fresh PostgreSQL volume initialization and fails with `psycopg.OperationalError`.
- **Minimal Fix:** Change the Option C startup command in `README.md` to `docker compose --profile live up -d --wait postgres` (and/or wait for `pg_isready` before invoking `cegis --live`).

- **[Severity: Major]**
- **Location:** `src/interview_ops/rag_store.py` (`DEFAULT_DSN`), `tests/test_rrf_benchmark.py` (`test_live_pgvector_hybrid_rrf_benchmark`), `README.md` (`## Environment Variables`)
- **Finding:** Code-level `DEFAULT_DSN` defaults to `postgresql://dev:dev@host.docker.internal:15432/interview_ops`, whereas `DEFAULT_OLLAMA_URL` defaults to `http://127.0.0.1:11434`. On a standard Linux host running Option B (local `.venv`) against Compose's `127.0.0.1:15432:5432` Postgres port, `host.docker.internal` does not resolve, causing immediate DNS failure (`could not translate host name "host.docker.internal"`) when running `.venv/bin/python -m interview_ops.cegis --live`, `.venv/bin/python -m interview_ops.server`, or `./scripts/run_integration.sh`.
- **Minimal Fix:** Change code-level `DEFAULT_DSN` in `src/interview_ops/rag_store.py` and `tests/test_rrf_benchmark.py` to `postgresql://dev:dev@127.0.0.1:15432/interview_ops` (Docker Compose already overrides `POSTGRES_DSN` to `@postgres:5432`).

- **[Severity: Critical]**
- **Location:** `src/interview_ops/server.py` (`hybrid_search_ssot`, `generate_verified_cv_claims`)
- **Finding:** Neither live MCP tool calls `store.init_schema()`, and no migration or seed command is documented for the MCP server. Starting `postgres` and running `python -m interview_ops.server` then calling `hybrid_search_ssot` or `generate_verified_cv_claims` immediately fails with `psycopg.errors.UndefinedTable: relation "ssot_records" does not exist` unless the user previously ran `cegis --live` as an undocumented side effect. Furthermore, if the table is empty (`ssot = []`), `generate_verified_cv_claims` still invokes `run_grounded_cv_cegis` for `max_iters` futile LLM calls instead of failing fast.
- **Minimal Fix:** Call `store.init_schema()` (or provide an explicit bootstrap command) and return an immediate structured error/empty result in `generate_verified_cv_claims` when `ssot` is empty.

- **[Severity: Major]**
- **Location:** `README.md` (`## Execution Modes`, `## Environment Variables`), `Dockerfile` (`ENV AUDIT_DB_PATH`), `docker-compose.yml` (`AUDIT_DB_PATH`, `volumes`), `src/interview_ops/`
- **Finding:** `AUDIT_DB_PATH` is documented as an application environment variable, baked into `Dockerfile` and `docker-compose.yml`, and backed by named volume `rag_data:/app/data`, while the Execution Modes table states that `--offline-demo` uses `DuckDB telemetry`. In reality, **no module under `src/` ever reads `AUDIT_DB_PATH` or writes to DuckDB during `--offline-demo`, `--live`, or MCP execution**—`AUDIT_DB_PATH` is read solely inside `tests/test_rrf_benchmark.py::test_live_pgvector_hybrid_rrf_benchmark`.
- **Minimal Fix:** Either wire `AUDIT_DB_PATH` / `persist_benchmark_report` into an actual CLI benchmark command in `src/`, or accurately scope `AUDIT_DB_PATH` and `rag_data` in `README.md` as integration-test-only telemetry settings.

- **[Severity: Minor]**
- **Location:** `docker-compose.yml` (`services.postgres.environment`), `README.md` (`## Environment Variables`)
- **Finding:** `POSTGRES_USER`, `POSTGRES_PASSWORD`, and `POSTGRES_DB` are parameterized in `docker-compose.yml` but omitted from the `README.md` Environment Variables table; changing `POSTGRES_DSN` without matching those variables breaks the `postgres` container healthcheck and credentials.
- **Minimal Fix:** Document `POSTGRES_USER`, `POSTGRES_PASSWORD`, and `POSTGRES_DB` in the `README.md` Environment Variables table.

---

### 3. Time-to-First-Demo

- **[Severity: Major]**
- **Location:** `README.md` (`## Standalone Quickstart & Offline Demo`), `src/interview_ops/cegis.py` (`_offline_demo`)
- **Finding:** The canned offline demo (`docker compose run --rm rag-qa` or `.venv/bin/python -m interview_ops.cegis --offline-demo`) runs out of the box, but it is a hardcoded playback: `mock_handler` ignores the HTTP request (`_request` unused) and returns two static JSON payloads against a hardcoded personal resume corpus (`GOLDEN_SSOT_CORPUS`). The **very first commands that fail for a newcomer** trying to run anything non-mocked are:
  1. **Live Demo (Option C, `README.md` lines 458–459):** `INTERVIEW_OPS_MODE=live docker compose run --rm rag-qa python -m interview_ops.cegis --live` fails immediately on `embed_text()` with `httpx.ConnectError` (no Ollama running/reachable on `host.docker.internal:11434`), HTTP `404` (models not pulled), or `psycopg.OperationalError` (Postgres not ready yet).
  2. **Local Live Run (Option B + Postgres):** `.venv/bin/python -m interview_ops.cegis --live` fails on Linux at `PgHybridStore.init_schema()` with `could not translate host name "host.docker.internal"`.
  3. **Live MCP Server (`README.md` line 478):** `.venv/bin/python -m interview_ops.server` blocks silently on `stdio` with no client example; any client calling `hybrid_search_ssot` or `generate_verified_cv_claims` on a fresh Postgres DB crashes with `relation "ssot_records" does not exist`.
- **Minimal Fix:** Add a runnable CLI command accepting `--ssot <file.json> --proposal <file.json> --jd <text>` for immediate zero-dependency auditing of user data, fix `DEFAULT_DSN` to `127.0.0.1`, add `--wait` to Postgres startup, and document Ollama setup/model pulls explicitly.

---

## Perspective 2: Senior Hiring Manager / Staff AI QA Architect (Technical Due Diligence)

### 1. Marketing-to-Code Drift

- **[Severity: Critical]**
- **Location:** `src/interview_ops/verifier.py` (`verify_against_ssot`), `src/interview_ops/cegis.py` (`run_grounded_cv_cegis`), `README.md` (`## Business Overview`), `docs/ARCHITECTURE.md` (`## 1`, `ADR-INT-003`), `docs/ENGINEERING_PROFILE.md` (`## 1`, `## 2`)
- **Finding:** **Z3 SMT verification is largely "Z3 theater," and the documented `unsat_core()` CEGIS feedback loop does not exist in code:**
  1. Every semantic check in `verify_against_ssot` is pre-evaluated in plain Python before Z3 is called: `company_match == z3.BoolVal(_norm(claim.company) == _norm(rec.company))`, `v == z3.BoolVal(norm_skill in allowed_skills)`, `v_txt == z3.BoolVal(is_grounded)`, and `missing_solver.assert_and_track(z3.BoolVal(False), ...)`. All integer variables (`c_start`, `c_end`, `s_start`, `s_end`, `y_var`) are pinned to concrete constants with zero symbolic search, zero cross-claim constraints, and zero theory solving.
  2. The final `SAT`/`UNSAT` verdict is gated on Python `if violations:` (re-evaluating every condition in Python lines 3929–3967), not on Z3 alone.
  3. `README.md` ("extracts unique indexed Z3 `unsat_core()` assertion labels ... to drive deterministic CEGIS feedback"), `docs/ARCHITECTURE.md` (`Z3 -->|UNSAT: Indexed unsat_core Feedback| GEN`), and `docs/ENGINEERING_PROFILE.md` ("the tracked `unsat_core()` diagnostics and counterexamples feed back into constrained regeneration") are **factually false**: `src/interview_ops/cegis.py` line 2916 passes only `feedback.append("; ".join(verdict.violations))` and **never reads or forwards `verdict.unsat_core`**.
  4. Because Z3's `unsat_core()` returns *an* unsatisfiable core (often a single arbitrary false assumption when multiple assertions are `BoolVal(False)`), `verdict.unsat_core` does not even guarantee completeness across simultaneous claim violations.
- **Minimal Fix:** Either (a) drop Z3 in favor of transparent deterministic Python constraint checks (updating docs honestly), or (b) formulate genuine symbolic/cross-claim invariants in Z3 (e.g., timeline overlap/gap consistency, aggregate experience bounds, skill-coverage allocation), pass `verdict.unsat_core` into CEGIS prompts if claimed, and stop claiming SMT proofs for pre-computed Python booleans.

- **[Severity: Critical]**
- **Location:** `src/interview_ops/verifier.py` (`extract_mentioned_skills`, `extract_job_description_tokens`, `verify_against_ssot`, `CANONICAL_TECH_LEXICON`), `README.md` (`## Business Overview`)
- **Finding:** The "Anti-Hallucination Skill Guard" has major soundness and precision defects that contradict claims of formal anti-hallucination guarantees:
  1. **Bypass via underscores/dots:** `extract_mentioned_skills` uses lookarounds `(?<![a-z0-9_+#.])` and `(?![a-z0-9_+#]|\.[a-z0-9])`. Because `_` and `.` are excluded, snake_case or dotted references like `"kubernetes_cluster"`, `"terraform_module"`, `"kubernetes.io"`, or `"aws.lambda"` completely bypass extraction and return `SAT`.
  2. **Bypass via 2-letter / unlisted / dotted tech names:** `_extract_raw_tokens` drops all tokens with `len(tok) < 3`, silently ignoring `Go`, `R`, `C`, `S3`, `JS`, `TS`, `CI`, `CD`, `AI`, `ML` in `job_description`; `CANONICAL_TECH_LEXICON` omits `go`, `c`, `r`, `s3`, `node.js`, `next.js`, `keras`, `jax`, `argocd`, `vault`, `eks`, `lambda`, etc.
  3. **Severe false positives on realistic job descriptions:** `extract_job_description_tokens` adds *every* non-stopword word `>= 3` chars from `job_description` into `global_vocab` and rejects bullets containing those words unless they appear verbatim in the SSOT record. Ordinary JD prose words absent from `_JD_STOPWORDS` (e.g., `"reliability"`, `"latency"`, `"observability"`, `"mentoring"`, `"frankfurt"`, `"monitoring"`) trigger false `UNSAT` ("unverified skill(s) sneaked into bullet_text") on truthful bullets.
  4. **Unenforced `missing_required_skills` invariant:** `README.md` and `docs/ARCHITECTURE.md` state that *"Unverified job requirements must be reported honestly in `missing_required_skills`"*, yet `verify_against_ssot` never checks whether required JD skills absent from SSOT are actually listed in `missing_required_skills` (`missing_required_skills: []` still passes as `SAT`).
  5. **Unchecked cross-record company/role/metric fabrication:** `strict_skill_vocab` does not include SSOT company names or roles; claiming `"Built Python pipelines at Infineon"` under a `Vektor FinTech` record passes as `SAT`, as do fabricated job titles or quantitative metrics.
  6. **Misleading `verified_claims` counter:** On `UNSAT`, `verify_against_ssot` sets `verified_claims=len(proposal.claims)` even when zero claims passed verification.
- **Minimal Fix:** Treat `_` as a token boundary (or normalize separators), replace the brittle global JD-token blocklist with curated/extensible skill-taxonomy + NER/alias matching (including 2-char and dotted skills like `Go`, `Node.js`, `S3`), enforce `missing_required_skills` coverage against detected JD skills, scan for cross-record company mentions, and set `verified_claims` to the count of claims that actually passed `SAT`.

- **[Severity: Critical]**
- **Location:** `src/interview_ops/rag_store.py` (`PgHybridStore.init_schema`, `PgHybridStore.lexical_search`, `PgHybridStore.hybrid_search`), `docs/ARCHITECTURE.md` (`ADR-INT-001`), `README.md` (`## Business Overview`, `## MCP Tools`)
- **Finding:** Multiple severe mismatches exist between the documented Hybrid RRF retrieval design and the actual PostgreSQL implementation:
  1. **`plainto_tsquery` silently kills lexical search on real job descriptions:** `lexical_search` and `hybrid_search` use `WHERE fts @@ plainto_tsquery('english', %s)`, which ANDs **every** non-stopword token in the query. Passing a real job description (as `server.py::generate_verified_cv_claims` does) requires a single SSOT row to contain every word in the JD (including missing skills like `"Kubernetes"`), causing `fts_ranked` to return `0` rows and silently degrading `hybrid_search` to pure dense search.
  2. **`skills_json` and `company` are omitted from the PostgreSQL `fts` index:** `init_schema` defines `fts` as `to_tsvector('english', coalesce(role, '') || ' ' || coalesce(summary, ''))`, excluding `skills_json` and `company`. This contradicts both `ADR-INT-001` ("so exact tool names (`Z3`, `DuckDB`, `FastMCP`) are never lost to semantic smoothing") and `InMemoryHybridEngine` (`benchmark.py`), which *does* index `rec.skills`.
  3. **No BM25 implementation:** Docs and docstrings repeatedly claim `BM25`/`tsvector`, but PostgreSQL `ts_rank_cd` is cover-density ranking (no IDF or BM25 length saturation) and `InMemoryHybridEngine.lexical_search` is unnormalized `tf / sqrt(len)`.
- **Minimal Fix:** Replace `plainto_tsquery` with `websearch_to_tsquery` or an OR-joined `to_tsquery` built from sanitized query tokens; include `company` and flattened `skills_json` text in the `fts` column; and accurately describe lexical scoring as PostgreSQL `tsvector`/`ts_rank_cd` (not BM25).

- **[Severity: Major]**
- **Location:** `src/interview_ops/benchmark.py` (`_CONCEPT_CLUSTERS`, `deterministic_concept_vector`, `GOLDEN_SSOT_CORPUS`, `GOLDEN_QUERIES`), `docs/ENGINEERING_PROFILE.md` (`## 5`)
- **Finding:** The offline IR benchmark overstates retrieval rigor: `deterministic_concept_vector` uses 5 hardcoded keyword buckets (`"z3"`, `"gdpr"`, `"selenium"`, `"hl7"`, `"parcel"`, etc.) tailored directly to the 12 records in `GOLDEN_SSOT_CORPUS`, and `GOLDEN_QUERIES` copy verbatim phrasing from those 12 records' summaries. Measuring `Recall@3 >= 0.90` and `MRR >= 0.85` on a 12-document corpus with leaked keyword buckets proves arithmetic plumbing only, not generalizable hybrid retrieval quality.
- **Minimal Fix:** Document `InMemoryHybridEngine` explicitly as a deterministic unit-test stub (not an IR quality benchmark) and evaluate live retrieval against paraphrased/negated queries where dense and lexical baselines demonstrably differ.

- **[Severity: Major]**
- **Location:** `CHANGELOG.md` (`## [1.0.0]`, `## [0.8.0]`), `docs/ARCHITECTURE.md` (title), `pyproject.toml` (`dev` dependencies), `scripts/publish_to_github.sh`
- **Finding:** Multiple release/compliance claims and repository artifacts have drifted out of sync at `v1.0.0`:
  1. `CHANGELOG.md` `[1.0.0]` references an *"EU AI Act / ISO/IEC 42001 SHA-256 Release Evidence Bundle freeze (`CR-034` / `FEAT-008`)"*, but zero compliance evidence bundles, SHA-256 manifests, or EU AI Act / ISO 42001 artifacts or generators exist in the repository.
  2. `docs/ARCHITECTURE.md` header still says `v0.10.2` instead of `v1.0.0`.
  3. `CHANGELOG.md` `[0.8.0]` states `cyclonedx-bom>=7.2.0`, while `pyproject.toml` specifies `cyclonedx-bom>=4.0.0`.
  4. `scripts/publish_to_github.sh` is dead/broken code: it aborts with `ERROR: docs/ci/ci.yml not found` because `docs/ci/ci.yml` was already moved to `.github/workflows/ci.yml` in `v0.6.0`.
  5. `docs/dev-log/` retains 14 stale snapshot/draft files (~1,400 lines), including broken Mermaid syntax (`Z3 -->|SAT: Grounded Claims + Honest Gaps} OUT[Verified Output]`) in `docs/dev-log/20261122-171633_cr-015_ARCHITECTURE.md`.
- **Minimal Fix:** Remove or substantiate the EU AI Act / ISO 42001 release-bundle claims, sync `docs/ARCHITECTURE.md` to `v1.0.0`, align `cyclonedx-bom` version specs, delete or update `scripts/publish_to_github.sh` (and its stale assertion in `tests/test_release_hygiene.py`), and remove redundant `docs/dev-log/` code snapshots that belong in Git history.

---

### 2. Test Suite Rigor

- **[Severity: Critical]**
- **Location:** `tests/test_docs_quality.py`, `tests/test_release_hygiene.py`, `tests/test_sbom_and_contracts.py`, `tests/test_run_logged.py`
- **Finding:** The reported `51 passed` offline suite is heavily padded with meta-process and portfolio-coupling tests: **28 of 51 offline tests (~55%)** test documentation linters (`15`), release regexes (`10`), hardcoded personal-cluster RAM constants (`2`), or a bash log wrapper (`1`), leaving only 23 tests for actual application logic. Worse:
  - `tests/test_sbom_and_contracts.py::test_cross_cluster_z3_budget_and_namespace_disjointness` runs Z3 on hardcoded integer constants for four personal repos (`hippo` 24 GiB / `rhino` 16 GiB) completely disconnected from `docker-compose.yml` (`mem_limit: 1g`), and silently skips cross-repo checks (`continue`) in standalone checkouts.
  - `tests/test_docs_quality.py` hard-fails if `README.md` lacks `"https://github.com/spanskikh/spanskikh"` and contains dead code (`MERMAID_DIRECTIVES` unused; `require_capa_registry` immediately deleted).
- **Minimal Fix:** Move portfolio/meta-governance tests out of the core unit test suite (or isolate behind a dedicated marker), remove dead symbols, and invest test weight in real behavioral, integration, and failure-mode tests.

- **[Severity: Major]**
- **Location:** `tests/test_mcp_contracts.py` (`HARNESS_ENTRYPOINT`), `tests/test_bug007_anti_hallucination.py` (`test_bug012_mcp_generate_verified_cv_claims_fails_closed`)
- **Finding:** MCP contract and fail-closed tests stub out the core CEGIS and verification logic: `test_mcp_contracts.py` patches `PgHybridStore`, `embed_text`, **and** `run_grounded_cv_cegis` (returning a hardcoded `SAT` `SimpleNamespace`), so `generate_verified_cv_claims` over `stdio` never exercises `cegis.py` or `verifier.py`, and never tests `converged=False` over the wire. Likewise, `test_bug012_mcp_generate_verified_cv_claims_fails_closed` injects a pre-constructed `RagCegisResult` instead of driving an unconverged CEGIS loop.
- **Minimal Fix:** In `test_mcp_contracts.py` and `test_bug007_anti_hallucination.py`, mock only the HTTP/DB boundary (`httpx.MockTransport` + stub store) so the real `server.py -> cegis.py -> verifier.py` pipeline executes end-to-end for both `SAT` and fail-closed `UNSAT` paths over `stdio`.

- **[Severity: Major]**
- **Location:** `src/interview_ops/rag_store.py`, `src/interview_ops/cegis.py`, `src/interview_ops/verifier.py`, `tests/`
- **Finding:** Major production code paths, negative paths, and operational failure modes have **zero test coverage**:
  1. `PgHybridStore` has zero offline tests, and its `dense_search()` and `lexical_search()` methods are never invoked in any unit or integration test.
  2. `verify_against_ssot` has zero tests covering `unknown source_record_id` (`rec is None` branch), `company` mismatch (`_norm(claim.company) != _norm(rec.company)`), multi-claim proposals (mixed valid/invalid claims), or empty `ssot=[]`.
  3. `cegis.py` has zero tests for `httpx.HTTPError` / timeouts / HTTP 4xx–5xx / malformed Ollama JSON payloads (missing `"message"`/`"content"`), zero tests for `main()` CLI flag/env-var precedence, and no exception handling for transient HTTP errors inside `run_grounded_cv_cegis`.
  4. Zero concurrency tests exist for concurrent `audit_cv_proposal` / `run_grounded_cv_cegis` execution or concurrent `DuckDB` writes in `persist_benchmark_report`.
  5. `Hypothesis` tests in `tests/test_bug007_anti_hallucination.py` only generate trivial integer pairs and artificial `zxtool<alnum>` strings (`30–40` examples), missing separator/punctuation/Unicode/prose edge cases.
- **Minimal Fix:** Add unit tests for every `verify_against_ssot` branch (`unknown source_record_id`, `company` mismatch, multi-claim mixed verdicts), HTTP/timeout error handling and tests in `cegis.py`, `PgHybridStore` SQL behavior tests (including multi-sentence JD lexical matching), and realistic Hypothesis strategies covering separators (`_`, `.`, `-`, `/`) and multi-word JD prose.

- **[Severity: Major]**
- **Location:** `tests/test_docs_quality.py` (`_judge_doc_with_ollama`, `test_live_ollama_doc_rubric_and_counterexample`)
- **Finding:** `test_live_ollama_doc_rubric_and_counterexample` concatenates `README.md` and `docs/ARCHITECTURE.md` into `real_bundle`, then `_judge_doc_with_ollama` truncates the input with `markdown[:4000]`. Because `README.md` alone exceeds 7,500 characters, `docs/ARCHITECTURE.md` is silently truncated away and never evaluated by the live LLM judge. Additionally, the test ignores `CHAT_MODEL` and arbitrarily selects `model_names[0]` from `/api/tags`.
- **Minimal Fix:** Evaluate `README.md` and `docs/ARCHITECTURE.md` separately (or raise the slice limit to cover both documents) and respect `CHAT_MODEL` with fallback to `/api/tags`.

- **[Severity: Minor]**
- **Location:** `tests/test_rrf_benchmark.py` (`test_live_pgvector_hybrid_rrf_benchmark`)
- **Finding:** The live `pgvector` benchmark only runs `store.hybrid_search` and never compares it against `store.dense_search` or `store.lexical_search`, nor asserts that `fts_ranked` returned any hits—masking the `plainto_tsquery` AND-conjunction collapse.
- **Minimal Fix:** Evaluate `dense_search`, `lexical_search`, and `hybrid_search` live, assert non-zero lexical hits on exact-token queries, and verify hybrid RRF outperforms or matches standalone modes.

---

### 3. Top-3 Blockers

- **[Severity: Critical]**
- **Location:** `src/interview_ops/verifier.py` (`verify_against_ssot`, `extract_mentioned_skills`, `extract_job_description_tokens`) & `src/interview_ops/cegis.py` (`run_grounded_cv_cegis`)
- **Finding:** **Blocker #1 — Formal-Verification Misrepresentation & Broken Anti-Hallucination Semantics:** Wrapping pre-computed Python booleans in `z3.BoolVal(...)`, gating `SAT`/`UNSAT` on Python `if violations:`, and never passing `verdict.unsat_core` into CEGIS feedback contradicts core architectural claims across `README.md`, `docs/ARCHITECTURE.md`, and `docs/ENGINEERING_PROFILE.md`. Simultaneously, the lexical guard allows trivial skill bypasses (`kubernetes_cluster`, `node.js`, `go`, cross-record company bleed, omitted `missing_required_skills`) while causing severe false positives on normal English words from job descriptions.
- **Minimal Fix:** Either remove Z3 and frame verification honestly as deterministic rule-based checking, or encode genuine symbolic/cross-claim invariants in Z3 with real `unsat_core()` feedback; fix separator/alias/taxonomy extraction, enforce `missing_required_skills`, and decouple non-skill JD prose from the hallucination blocklist.

- **[Severity: Critical]**
- **Location:** `src/interview_ops/rag_store.py` (`PgHybridStore.init_schema`, `hybrid_search`, `DEFAULT_DSN`), `src/interview_ops/server.py`, `docker-compose.yml`, `README.md` (`### Option C`)
- **Finding:** **Blocker #2 — Broken Live Retrieval & Non-Reproducible Production Path:** `PgHybridStore.hybrid_search` uses `plainto_tsquery` (logical AND across all query tokens) and excludes `skills_json`/`company` from the `fts` column, silently neutralizing lexical search on real job descriptions; `server.py` never initializes the schema and provides no SSOT ingestion path; `docker-compose.yml` `--profile live` omits Ollama setup/model pulls and Postgres readiness waiting; and local live execution fails on Linux due to `host.docker.internal` in `DEFAULT_DSN`.
- **Minimal Fix:** Fix PostgreSQL FTS indexing (`skills_json` + `company`) and OR-based `tsquery` matching, add schema initialization and an SSOT ingestion CLI/MCP tool, default local `POSTGRES_DSN` to `127.0.0.1`, add `--wait` to Postgres startup, and provide a complete reproducible live Ollama setup.

- **[Severity: Critical]**
- **Location:** `tests/test_docs_quality.py`, `tests/test_release_hygiene.py`, `tests/test_sbom_and_contracts.py`, `tests/test_mcp_contracts.py`, `tests/test_rrf_benchmark.py`
- **Finding:** **Blocker #3 — Inflated Meta-Test Coverage Masking Untested Core & Failure Paths:** Roughly 55% of the `51` offline tests verify documentation regexes, personal-cluster constants, or stale publish scripts (`scripts/publish_to_github.sh`), while core production code lacks tests for `PgHybridStore` (`dense_search`/`lexical_search` never called), `unknown source_record_id`, `company` mismatch, multi-claim proposals, HTTP/timeout resilience in `cegis.py`, unmocked CEGIS over MCP `stdio`, and concurrent DuckDB access—and the live doc-rubric test silently truncates `docs/ARCHITECTURE.md` via `[:4000]`.
- **Minimal Fix:** Replace stubbed MCP/CEGIS mocks with HTTP-transport-level tests covering the full `server -> cegis -> verifier` stack, add negative/failure/concurrency tests for `verifier.py`, `cegis.py`, and `rag_store.py`, fix the `[:4000]` doc-judge truncation, and strip stale/portfolio-coupled meta-tests from the core QA gate before any `v1.0.0` sign-off.
