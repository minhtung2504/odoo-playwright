#!/usr/bin/env bash
# macOS/Linux counterpart of scripts/setup.ps1: build the test venv that
# odoo_playwright/testing/launcher.py looks for, and create .env from .env.example.
set -euo pipefail
cd "$(dirname "$0")/.."

if [ ! -f .env ]; then
    cp .env.example .env
    echo "Đã tạo .env từ .env.example: điền ODOO_URL, ODOO_USER, ODOO_PASSWORD, ODOO_DB."
fi
FROM_ENV="$(sed -n 's/^ODOO_TEST_VENV=//p' .env | tail -1)"
TMP="${TMPDIR:-/tmp}"
VENV="${ODOO_TEST_VENV:-${FROM_ENV:-${TMP%/}/xboss-odoo-playwright-py312}}"

PY=""
for candidate in python3.12 python3.13 python3.11 python3.10 python3; do
    if command -v "$candidate" >/dev/null 2>&1; then PY="$candidate"; break; fi
done
[ -n "$PY" ] || { echo "Không tìm thấy python3. Cài Python 3.12 từ https://www.python.org/downloads/macos/"; exit 1; }
if ! "$PY" -c 'import sys; sys.exit(sys.version_info < (3, 10))'; then
    echo "Cảnh báo: $PY là $("$PY" --version 2>&1); nên dùng Python 3.12 (python.org hoặc brew install python@3.12)."
fi

echo "Tạo môi trường test ở $VENV bằng $("$PY" --version 2>&1)"
"$PY" -m venv "$VENV"
"$VENV/bin/python" -m pip install --upgrade pip
"$VENV/bin/python" -m pip install -e ".[dev,testing]"
"$VENV/bin/python" -m playwright install chromium

echo "Xong. Chạy: python3 tests/sale_order/test_sale_order.py"
