from __future__ import annotations

import re

import z3

from interview_ops.contracts import (
    ExperienceRecord,
    FactAuditVerdict,
    TailoredAnswerProposal,
)

_YEAR_RE = re.compile(r"\b(19\d\d|20\d\d)\b")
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
            rf"(?<![a-z0-9_+#.]){re.escape(skill)}"
            rf"(?![a-z0-9_+#]|\.[a-z0-9])"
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
                f"claim_{idx}_claimed_skill_{_slug(norm_skill)}_{s_idx}",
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
                f"claim_{idx}_bullet_skill_{_slug(norm_skill)}_{t_idx}",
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
