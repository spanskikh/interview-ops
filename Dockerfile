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
