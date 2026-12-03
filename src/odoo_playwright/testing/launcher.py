"""Run one live test file straight from the command line, browser visible.

Standard library only, on purpose: a test file imports this before its own pytest and
Playwright imports, so `python tests/sale_order/test_sale_order.py` works from any interpreter
and re-launches itself inside the project's test environment. For the same reason it reads
`ODOO_TEST_VENV` from `.env` itself instead of through `Settings` (which needs python-dotenv).
"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

DEFAULT_VENV = "xboss-odoo-playwright-py312"


def project_root(start):
    """The nearest folder above `start` that holds pyproject.toml."""
    for folder in Path(start).resolve().parents:
        if (folder / "pyproject.toml").exists():
            return folder
    sys.exit("Không tìm thấy pyproject.toml phía trên " + str(start))


def env_file_value(root, key):
    """`key` from the shell, else from `<root>/.env` (simple KEY=value lines only)."""
    if os.environ.get(key, "").strip():
        return os.environ[key].strip()
    env_file = Path(root) / os.environ.get("ODOO_ENV_FILE", ".env")
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            name, sep, value = line.partition("=")
            if sep and name.strip().removeprefix("export ").strip() == key:
                return value.strip().strip("\"'")
    return ""


def test_environment_python(root=None):
    """The interpreter scripts/setup.sh builds, outside this Drive-synced folder."""
    configured = env_file_value(root or Path.cwd(), "ODOO_TEST_VENV")
    venv = Path(configured or Path(tempfile.gettempdir()) / DEFAULT_VENV)
    python = venv / "Scripts" / "python.exe"
    if not python.exists():
        python = venv / "bin" / "python"
    if not python.exists():
        setup = ".\\scripts\\setup.ps1" if os.name == "nt" else "./scripts/setup.sh"
        sys.exit("Chưa có môi trường test ở " + str(venv) + ". Chạy " + setup + " trước.")
    return python


def run_as_script(test_file, guide_dir=None):
    """Re-run `test_file` under pytest in the test environment, then name the guide it wrote."""
    sys.stdout.reconfigure(errors="replace")
    sys.stderr.reconfigure(errors="replace")
    path = Path(test_file).resolve()
    root = project_root(path)
    python = test_environment_python(root)
    env = dict(os.environ)
    # SLOW_MO spaces out every browser action (click, typing, selection) like a person would.
    defaults = [("HEADLESS", "false"), ("SLOW_MO", "700")]
    if os.name == "nt":  # Edge ships with Windows; elsewhere use Playwright's bundled Chromium
        defaults.append(("PLAYWRIGHT_CHANNEL", "msedge"))
    for key, value in defaults:
        env.setdefault(key, value)
    code = subprocess.call([str(python), "-X", "utf8", "-m", "pytest", str(path),
                            "--odoo-live", "-rA", "-p", "no:cacheprovider", *sys.argv[1:]],
                           cwd=root, env=env)
    if guide_dir is not None:
        guides = sorted(Path(guide_dir).glob("*.docx"), key=lambda item: item.stat().st_mtime)
        if guides:
            print("\nTài liệu hướng dẫn: " + str(guides[-1]))
    sys.exit(code)
