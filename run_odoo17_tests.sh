#!/bin/bash
# Run one group of tests. Settings come from .env (template: .env.example) - nothing to export.
#   ./run_odoo17_tests.sh [unit|sale|scm|live|all] [extra pytest args]
# Results are written to tests/<flow>/results/.
set -e
cd "$(dirname "$0")"

if [ ! -f "${ODOO_ENV_FILE:-.env}" ]; then
    echo "Missing ${ODOO_ENV_FILE:-.env}. Run: cp .env.example .env  and fill in the connection block."
    exit 1
fi

PYTHON="${PYTHON:-python}"
group="${1:-unit}"
shift || true

case "$group" in
    unit)       exec "$PYTHON" -m pytest tests/unit tests/mcp_server "$@" ;;
    sale)       exec "$PYTHON" -m pytest tests/sale_order --odoo-live "$@" ;;
    scm)        exec "$PYTHON" -m pytest tests/scm_e2e --odoo-live "$@" ;;
    live)       exec "$PYTHON" -m pytest tests --odoo-live "$@" ;;
    all)        exec "$PYTHON" -m pytest tests "$@" ;;
    *)
        echo "Unknown group '$group'. Use: unit | sale | scm | live | all"
        exit 2 ;;
esac
