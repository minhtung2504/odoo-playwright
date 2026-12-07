# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Session persistence

`SESSION_STATE.md`, at the repo root (gitignored, personal working state), tracks the current goal, git branch, business/technical context, decisions, done/in-progress/pending work, files touched, test results and open blockers across sessions.

1. Read `SESSION_STATE.md` at the start of a session, if it exists.
2. Update it after each milestone or significant task.
3. On "Save session", write the full current state into it.
4. On "Resume session", read `SESSION_STATE.md`, check `git status`, and restore context from both.
5. Before continuing work from it, verify its saved state against the actual source code — it is a point-in-time snapshot, not live state.
6. Do not redo work it already marks done.
7. Never write passwords, tokens, API keys or other secrets into it; those stay in `.env` (gitignored).
8. Never overwrite or remove existing guidance elsewhere in this file when editing it.

## Commands

Install, then reinstall whenever `pyproject.toml` changes. The fixtures come from a pytest plugin registered at install time, so a stale install gives missing fixtures or `No module named 'dotenv'`:

```bash
pip install -e ".[dev]"        # add ",mcp" for the MCP server
playwright install chromium
```

On Windows, if `pytest` is not recognized, use `.\.venv\Scripts\python.exe -m pytest`.

Run tests:

```bash
pytest                                     # offline tests only; live tests are silently deselected
pytest tests/unit tests/mcp_server         # fast checks, no Odoo
pytest tests/sale_order --odoo-live        # one live flow
pytest tests/sale_order/test_sale_order.py::test_zero_tax_sale_order --odoo-live -vvs -x   # one live test
python tests/sale_order/test_sale_order.py # watch one file run, using the separate ODOO_TEST_VENV environment
./run_odoo17_tests.sh unit | smoke | functions | sale | purchase | po-invoice | live | all
```

Live tests create and delete data. Point `.env` at a test database, never production.

Invoice test options: `--invoice <pdf or folder>` (repeatable), `--stop-at-po`, `--pay`.

Check code:

```bash
python scripts/check_test.py tests/<flow>/test_<flow>.py   # check a test against the real API, without Odoo
ruff check .
mypy src
```

`ruff` and `mypy` already report many errors; check that a change adds no new ones. Ruff ignores `E501`. Mypy targets Python 3.9.

## Settings

All settings go through `Settings` in `configuration.py`; other modules should not read `os.environ`. Priority, highest first:

1. Shell variables
2. `.env` (private, gitignored; copy from `.env.example`)
3. `common.env` (shared test data, committed; no passwords)
4. Defaults in `Settings`

`--odoo-live` requires `ODOO_URL`, `ODOO_USER`, `ODOO_PASSWORD` and `ODOO_DB`. Put comments on their own line in these files.

App menus live in `menus/<name>.json`. To add an app, add a file.

## Architecture

**UI library.** `OdooUI(page, base_url, version)` is the root object. Views such as `FormView(ui, "res.partner")` call back into it. Sync and async are separate, hand-written copies (`ui.py` / `ui_async.py`, same for `views` and `page`; `wait.py` and `testcase.py` hold both). Make each fix in both copies.

**Selectors.** `selectors.py` has one dict per Odoo version, used through `self.selectors.get(...)`. Unknown versions fall back to 17. It also holds shared selectors and the rule for matching autocomplete options. Add selectors there instead of writing CSS in methods.

**Pytest plugin.** `testing/plugin.py` provides the fixtures, not `tests/conftest.py`, which only adds the invoice options.
- A test that uses `odoo_ui`, `async_odoo_ui` or `odoo_page` becomes an `integration` test automatically.
- `odoo_ui` and `async_odoo_ui` log in, then stop if the database or user differs from the settings.
- `odoo_data` (`OdooData` in `testing/support.py`) creates and reads records, and cleans up afterwards. Record names must include `odoo_data.token` (`PWTEST-...`) or they are not cleaned up.
- Results go to `results/` beside the test file.

**Business-flow tests.** Each flow is `tests/<flow>/test_<flow>.py`. Use `tests/sale_order/test_sale_order.py` as the model:
- The `KHAI BÁO DỮ LIỆU TEST` block at the top holds everything a tester may edit. Its rules are in `.claude/skills/odoo-test-case-writer/references/header-rules.md`.
- `GuideSpec` / `GuideBook` (`testing/guide.py`) show a progress panel and write the Word guide. Step titles in `FLOWS` must match the `guide.step(...)` calls.
- `testing/master_data.py` finds existing records over XML-RPC and is read-only.

Folders in `tests/` named `Sprint ...` and `INTEGRATION` hold manual Excel/Word test cases. The `excel-testcase-to-playwright` skill converts them into tests.

**AI test generator.** `ai_testgen/` uses a local Ollama model (details: `docs/ai-testgen.md`):

```bash
python -m odoo_playwright.ai_testgen draft --from <brief.md> --suite <name>   # writes testcases/<name>.md
python -m odoo_playwright.ai_testgen build testcases/<name>.md                # generate, run, fix, repeat
python -m odoo_playwright.ai_testgen serve                                    # web page on port 8790
```

- Only a tester may change a case from `nháp` (draft) to `duyệt` (approved). `build` ignores drafts.
- `checks.py` blocks fake passes such as swallowed errors, skips or missing asserts. Only `passed` counts.
- It never overwrites a hand-written test file.

**MCP server.** `mcp_server.py`, run as `odoo-playwright-mcp`. `write_test` may only write `tests/**/test_*.py`, and `run_tests` only accepts variables in `ALLOWED_ENV_KEYS`. `mcp` is imported lazily so the helpers can be tested without it.

## Business knowledge (docs/xb-knowledge/)

- Start with `SKILL.md` and `AUDIT.md`. Search `data/model-index.csv` for the model, then read only that file under `sources/docs/`. Never load the whole folder.
- `sources/docs/quy_trinh/` has end-to-end processes; `sources/docs/_tech/` has field names and constraints. If `sources/` is missing, the copy is incomplete: extract it again from the export ZIP.
- Most files are unapproved drafts. Cite the source path and section for each expected result. Keep contradictions marked; do not pick a side.
- What the app does today is an observation, not the expected result. Record the two separately.
- Supply chain for sales (BO → SO → PAKD → YCMH → PO → receipt → delivery → draft invoice): read `XBOSS_SCM_E2E_KNOWLEDGE.md` first. The test plan and verified evidence are in `docs/scm/ke-hoach-automation-scm-e2e.md`.

## Gotchas

- `ui.page` is the Playwright page and hides the `page(name)` method. Use `OdooPage(ui, "Sales")` or `AsyncOdooPage`.
- Do not use `click_delete`, `close_modal` or `go_to_tab` in Odoo 17 tests. `check_test.py` suggests replacements.
- `pytest.ini` overrides `pyproject.toml`. Declare new markers in `pytest.ini` and keep the two in sync.
- Keep `testing/launcher.py` standard-library only, and keep imports in `odoo_playwright/__init__.py` lazy. The launcher runs before dependencies are available.
- `legacy_tests/` is old code replaced by `tests/`. Do not edit it.
- Outdated: `scripts/test_runner.py`, `scripts/run_odoo17_tests.sh` and parts of `README.md` use old test paths, and README's `[pdf]` extra no longer exists (`pdfplumber` is in `dev`). Use the root `run_odoo17_tests.sh`.
- Mentioned but missing: `scripts/auth_setup.py`, `scripts/setup.ps1`, `ODOO17_FIXES_NEEDED.md`.
- `docs/ai-testgen.md` says `ai_runs/` is gitignored, but it is not. Do not commit it.
