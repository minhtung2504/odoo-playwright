"""Look at the real screen before planning: open the suite's app, then a new form, and read the DOM.

The probe is a tiny pytest file run with the project's own login fixture (`async_odoo_ui`), so it
signs in exactly like the tests will. It only reads: it opens the list view, clicks New, records
the visible fields and buttons (with their `name=`), then discards the empty form. Nothing is saved.
The result is cached per suite for a day in ai_runs/<suite>/probe/screen.json.
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path

from . import runner
from .snapshot import PAGE_JS, describe_state

MAX_AGE = 24 * 3600

PROBE_TEST = '''"""Read-only probe written by odoo_playwright.ai_testgen: open the app and a new form, read the DOM."""
import json
import os

import pytest

from odoo_playwright.testing.support import open_menu

pytestmark = pytest.mark.integration
PAGE_JS = __PAGE_JS__


async def test_ai_probe(async_odoo_ui):
    ui = async_odoo_ui
    out = {}
    await open_menu(ui, os.environ["AI_PROBE_MENU"])
    await ui.wait.for_all()
    out["list"] = await ui.page.evaluate(PAGE_JS)
    await ui.click_create()
    await ui.wait.for_all()
    await ui.page.wait_for_selector(".o_form_view", timeout=15000)
    out["form"] = await ui.page.evaluate(PAGE_JS)
    with open(os.environ["AI_PROBE_OUT"], "w", encoding="utf-8") as handle:
        json.dump(out, handle, ensure_ascii=False, indent=1)
    await ui.click_discard()
    assert out["form"]["fields"], "The new form shows no fields"
'''


def probe_screen(repo: Path, suite: str, menu: str, *, python: str, refresh: bool = False,
                 timeout: int = 300) -> dict:
    """The app's list and new-form DOM ({'list': state, 'form': state}), or {'error': ...}."""
    folder = repo / "ai_runs" / suite / "probe"
    out = folder / "screen.json"
    if out.is_file() and not refresh and time.time() - out.stat().st_mtime < MAX_AGE:
        try:
            return json.loads(out.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            pass
    folder.mkdir(parents=True, exist_ok=True)
    test_file = folder / "test_ai_probe.py"
    test_file.write_text(PROBE_TEST.replace("__PAGE_JS__", repr(PAGE_JS)), encoding="utf-8")
    if out.exists():
        out.unlink()
    os.environ["AI_PROBE_MENU"], os.environ["AI_PROBE_OUT"] = menu, str(out)
    try:
        result = runner.run_pytest(repo, test_file, ["test_ai_probe"], folder, python=python, timeout=timeout)
    finally:
        os.environ.pop("AI_PROBE_MENU", None)
        os.environ.pop("AI_PROBE_OUT", None)
    if out.is_file():
        return json.loads(out.read_text(encoding="utf-8"))
    outcome = result.outcomes.get("test_ai_probe")
    return {"error": (outcome.message if outcome else "") or result.output[-600:]}


def describe_screen(screen: dict, limit: int = 5000) -> str:
    if not screen or screen.get("error"):
        return ""
    parts = []
    if screen.get("list"):
        parts.append("## List view after opening the app\n" + describe_state(screen["list"], 1200))
    if screen.get("form"):
        parts.append("## New form after clicking New (nothing saved)\n" + describe_state(screen["form"], limit))
    return "\n\n".join(parts)


def form_names(screen: dict) -> tuple[set, set]:
    """(field names, button names) seen on the real new form and list."""
    fields, buttons = set(), set()
    for key in ("list", "form"):
        state = screen.get(key) or {}
        fields |= {f.get("name") for f in state.get("fields", []) if f.get("name")}
        for line in state.get("lines", []):
            fields.add(line.split(":", 1)[0])
            fields |= {c.strip() for c in line.split(":", 1)[-1].split(",") if c.strip()}
        buttons |= {b.get("name") for b in state.get("buttons", []) if isinstance(b, dict) and b.get("name")}
    return fields, buttons
