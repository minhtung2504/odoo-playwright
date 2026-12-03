#!/bin/bash
# Run one group of tests. Settings come from .env (template: .env.example) - nothing to export.
#   ./run_odoo17_tests.sh [unit|smoke|functions|sale|purchase|po-invoice|live|all] [extra pytest args]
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
    smoke)      exec "$PYTHON" -m pytest tests/smoke --odoo-live "$@" ;;
    functions)  exec "$PYTHON" -m pytest tests/odoo17_functions --odoo-live "$@" ;;
    sale)       exec "$PYTHON" -m pytest tests/sale_order --odoo-live "$@" ;;
    purchase)   exec "$PYTHON" -m pytest tests/purchase_order --odoo-live "$@" ;;
    po-invoice) exec "$PYTHON" -m pytest tests/po_from_vendor_invoice --odoo-live "$@" ;;
    live)       exec "$PYTHON" -m pytest tests --odoo-live "$@" ;;
    all)        exec "$PYTHON" -m pytest tests "$@" ;;
    *)
        echo "Unknown group '$group'. Use: unit | smoke | functions | sale | purchase | po-invoice | live | all"
        exit 2 ;;
esac
