#!/usr/bin/env bash
set -euo pipefail

export PAGER=cat
export GIT_PAGER=cat
export GH_PAGER=cat

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
REPO_SLUG="$(basename "${REPO_ROOT}" | tr '-' '_')"

cd "${REPO_ROOT}"

PYTEST_CMD=()
if [[ -n "${PYTHON_BIN:-}" ]]; then
  PYTEST_CMD=("${PYTHON_BIN}" -m pytest)
elif [[ -x "${REPO_ROOT}/.venv/bin/python" ]]; then
  PYTEST_CMD=("${REPO_ROOT}/.venv/bin/python" -m pytest)
elif command -v python3 >/dev/null 2>&1; then
  PYTEST_CMD=("$(command -v python3)" -m pytest)
elif command -v pytest >/dev/null 2>&1; then
  PYTEST_CMD=("$(command -v pytest)")
else
  echo "[run_integration] Error: no Python/pytest executable found in ${REPO_ROOT} or PATH" >&2
  exit 1
fi

if [[ -f ".env" ]]; then
  set -a
  # shellcheck disable=SC1091
  source ".env"
  set +a
fi

exec "${SCRIPT_DIR}/run_logged.sh" "integration_${REPO_SLUG}" -- \
  "${PYTEST_CMD[@]}" -v -m integration "$@"
