FROM python:3.12-slim

WORKDIR /app

RUN useradd --create-home --shell /bin/bash appuser

COPY pyproject.toml README.md CHANGELOG.md ./
COPY src/ ./src/
COPY tests/ ./tests/
COPY docs/ ./docs/
COPY scripts/ ./scripts/
COPY .github/ ./.github/

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir ".[dev]" \
    && mkdir -p /app/data /app/logs \
    && chown -R appuser:appuser /app

ENV PYTHONUNBUFFERED=1 \
    INTERVIEW_OPS_MODE=offline \
    AUDIT_DB_PATH=/app/data/rag_telemetry.duckdb

USER appuser

CMD ["python", "-m", "interview_ops.cegis", "--offline-demo"]
