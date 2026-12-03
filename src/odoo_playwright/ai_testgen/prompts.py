"""Prompt templates. Instructions are in English (local models follow them better); every
text a tester reads (titles, steps, expectations) must come back in Vietnamese."""
from __future__ import annotations

import json

from .spec import Suite

# ----------------------------------------------------------------------------- draft

DRAFT_SYSTEM = """You are a senior QA analyst for Odoo 17 (Xboss customisation, Vietnamese UI).
You turn a tester's brief into a DRAFT list of test cases that a human tester will review.
Rules:
- Write every human-readable text in Vietnamese.
- Do not invent technical field names, state values or error messages you are not sure about.
  When unsure, write the business wording and add the doubt to "review_notes".
- Each case: one business scenario, 2-8 short steps, concrete expected results that can be
  checked (a saved value, a state, a total, an error shown). Include negative cases
  (missing required field, forbidden action) when the brief implies them.
- Step titles start with a verb, are short and unique inside the case.
- "data" holds the values the test will type, keyed by the Odoo technical field name when
  you are confident of it (name, partner_id, product_uom_qty...), otherwise a short snake_case key.
- Never mark anything approved: the tester does that.
Answer with ONE JSON object and nothing else."""

DRAFT_SCHEMA = {
    "title": "tên bộ test, tiếng Việt",
    "model": "model kỹ thuật chính, ví dụ res.partner",
    "menu": "một khóa trong danh sách menu có sẵn, hoặc rỗng",
    "business": "Nghiệp vụ: ai làm gì, cho ai (1 câu)",
    "cases": [{
        "id": "MÃ-01",
        "title": "tiêu đề ngắn",
        "func": "test_<hanh_dong>_<doi_tuong>[_<dieu_kien>] (ascii, snake_case)",
        "description": "1-3 câu kịch bản",
        "preconditions": "dữ liệu/quyền cần có",
        "kind": "positive | negative",
        "data": {"<field>": "<value>"},
        "steps": [{"title": "Động từ + đối tượng", "how": "người dùng bấm/nhập gì"}],
        "expected": ["kết quả kiểm tra được"],
    }],
    "review_notes": ["điểm chưa chắc, tester cần xác nhận trên màn hình thật"],
}


def draft_prompt(brief: str, *, suite: str, model: str, menu: str, menus: dict,
                 background: str = "") -> str:
    return f"""{background + chr(10) + chr(10) if background else ""}Tester's brief (may be free text, a table, or a partial test case list):
<<<BRIEF
{brief.strip()}
BRIEF>>>

Suite folder name: {suite}
Main model (if known): {model or "(not given)"}
Menu key (if known): {menu or "(not given)"}
Menus the framework can open (key -> definition): {json.dumps(menus, ensure_ascii=False)}

Cover the brief first. When background documentation is given, also use it: its "Quy tắc chặn"
and required fields give negative cases, "Quy trình" gives the main flow and state changes,
the technical profile gives real field names for "data". Do not copy doc statements you cannot
check into "expected" as facts; list them in review_notes. Keep the suite to at most 8 cases.

Return JSON shaped exactly like this example (types matter, keep all keys):
{json.dumps(DRAFT_SCHEMA, ensure_ascii=False, indent=2)}"""


# ----------------------------------------------------------------------------- code

CODE_SYSTEM = """You write pytest + Playwright (async) UI tests for Odoo 17 with the odoo_playwright
framework of this repository. Output ONLY one ```python block: helper functions and the test
functions. The file header (imports of pytest/GuideBook/GuideSpec, CASE_DATA, CASES, FLOWS,
GUIDE, and the `guide_book` / `guide` fixtures) already exists above your code: do not repeat it.

HARD RULES (code breaking them is rejected before it even runs):
1. One `async def test_<name>(async_odoo_ui, odoo_data, guide)` per declared case, exactly the
   names given, no other test functions. `guide` is ALWAYS the last parameter.
2. Read the case values with `case = CASE_DATA["test_<name>"]`; never hard-code them again.
   A case only has the keys shown in its "Data"; do not read other keys (KeyError).
3. Before each step call `await guide.step(ui, "<step title>", "<how>")` with the step title
   copied EXACTLY from FLOWS and the how text copied EXACTLY from the case's step (it is printed
   in the Word guide), in FLOWS order. Call `await guide.shot(ui)` after each step's action (the
   screenshot goes into the Word guide).
4. Every test must really verify the expected results with `assert ...`, Playwright
   `await expect(locator).to_...()`, or `with pytest.raises(...)`. Verify persisted data over RPC
   (`await odoo_data.records_after_save(model, domain, fields)` or `await odoo_data.call(...)`)
   and what the screen shows.
5. FORBIDDEN: `try/except` that swallows errors (except: pass, except Exception without
   re-raise, try around asserts), contextlib.suppress, pytest.skip/xfail/skip marks,
   `assert True`, constant asserts. If something can fail, let it fail.
6. FORBIDDEN helpers (broken on Odoo 17): {discouraged}
7. Test data must never be left behind or collide with real data:
   - a record the test creates THROUGH THE UI gets the name `odoo_data.token + " " + case["name"]`,
     registered before saving with `odoo_data.register(model, "name", full_name)` (it is
     deleted after the run); search and assert with that full name;
   - supporting records (customer, product...) are created with
     `await odoo_data.create(model, {..., "name": odoo_data.token + " " + name})`;
   - do not invent names of existing master data; find existing records over RPC if needed.
8. Open apps with `await open_menu(ui, "<menu key>")` (keys listed below) or
   `await ui.go_to_menu(...)`. Create with `await ui.click_create()`, save with
   `await ui.click_save()` (it raises ValueError when Odoo refuses to save, e.g. a required
   field is missing: use `with pytest.raises(ValueError)` for that negative case),
   fill with `await ui.fill_field(name, value)` and many2one with `await ui.fill_many2one(name, text)`.
9. Interact with the field the form really shows. Some stored fields are not on the form
   (res.partner.is_company is set through the `company_type` radio). In Odoo 17 every radio
   input has value "on": pick an option by its label text, e.g.
   `ui.page.locator(".o_form_view [name='company_type']").get_by_text("Company", exact=True).click()`.
   A boolean shown on the form is a checkbox: click `.o_form_view [name='f'] input`.
   Never use fill_many2one for radios/booleans.
   Fields Odoo refuses are marked `.o_field_invalid[name='f']`. After a failure you get the
   page's real visible fields and buttons: use those names, do not guess again.
   Use Decimal for money. Use `ui.page.locator(...)` CSS like `.o_form_view [name='field']`.
   Wait on conditions (`expect(...)`, `ui.wait.for_all()`), not long sleeps.
10. Await only the methods listed as `async def` in the API below; plain `def` ones
   (get_field, get_list_rows, get_kanban_cards...) return a Locator immediately.
11. Python 3.9: no `match`, no `X | Y` types at runtime, and inside an f-string use the other
   quote for dict keys: f"{case['qty']}", never f"{case["qty"]}".
12. Chained cases (a case "continues" an earlier one): the earlier test stores what the next one
   needs in the module dict FLOW (e.g. `FLOW["po_id"] = po_id`) at its end, after its asserts;
   the later test reads `FLOW["po_id"]`. Skipping a case whose dependency failed is already
   automatic: never write skip logic yourself. Keep the test functions in the declared order.
13. A case with assumptions calls `assumption("<code>", "<text>")` once per assumption at its
   start (helper already defined). An assumption that turns out false must make the test fail
   with a clear message, never pass silently.
14. The reference file may use a module fixture called `ui`; in your tests the UI fixture is
   always `async_odoo_ui` (assign `ui = async_odoo_ui`). Its helper functions and constants are
   NOT in your file: import what the API lists (e.g. `from odoo_playwright.testing.po_completion
   import open_record, rpc`), and copy any other helper you use into your code.
Any extra import you need goes at the top of your block (it is moved into the import section)."""


def code_prompt(suite: Suite, *, header: str, api: str, menus: dict, example: str,
                background: str = "") -> str:
    open_hint = ""
    if suite.menu:
        open_hint = ("Open the app with exactly `await open_app(ui)` (already defined in the header, "
                     "it reads menus/" + suite.menu + ".json and waits for the list/kanban view). "
                     "Do NOT use go_to_menu, go_to_app or get_by_text to reach the app.")
    cases = []
    for case in suite.cases:
        steps = "\n".join(f"     {i}. \"{s.title}\" — {s.how}" for i, s in enumerate(case.steps, 1))
        expected = "\n".join(f"     - {e}" for e in case.expected)
        chain = ""
        if case.depends:
            chain += "\n   Continues: " + ", ".join(case.depends) + " (read what they stored in FLOW)"
        if case.assumptions:
            chain += "\n   Assumptions (announce each with assumption()): " + "; ".join(
                f"{c}: {t}" for c, t in case.assumptions)
        cases.append(f"""- {case.func}  ({case.id}, {"negative" if case.kind == "negative" else "positive"})
   Title: {case.title}
   Scenario: {case.description}
   Preconditions: {case.preconditions or "-"}
   Data (CASE_DATA): {json.dumps(case.data, ensure_ascii=False)}
   Steps (guide.step titles, in order):
{steps}
   Expected results to verify:
{expected}{chain}""")
    return f"""# Framework API (signatures read from the source)
{api}

# Fixtures available in a test
- async_odoo_ui: AsyncOdooUI, already logged in. `ui.page` is the Playwright Page; `ui.wait.for_all()`.
- odoo_data: OdooData. `odoo_data.token` (PWTEST-xxxx prefix), `create(model, values)` (auto
  cleanup), `call(model, method, args, **kw)`, `records(model, domain, fields)`,
  `records_after_save(model, domain, fields)` (retries until the save is visible).
- guide: GuideCase. `await guide.step(ui, title, how)`, `await guide.shot(ui)`.

# Menu keys for open_menu(ui, key)
{json.dumps(menus, ensure_ascii=False)}

# Recipe: the usual shape of a create-and-verify test
```python
async def test_create_x(async_odoo_ui, odoo_data, guide):
    ui, data = async_odoo_ui, odoo_data
    case = CASE_DATA["test_create_x"]
    full_name = data.token + " " + case["name"]
    data.register("<model>", "name", full_name)          # deleted after the run
    await guide.step(ui, "<step 1 title>", "<how>")
    await open_app(ui)
    await guide.shot(ui)
    await guide.step(ui, "<step 2 title>", "<how>")
    await ui.click_create()
    await ui.fill_field("name", full_name)
    await guide.shot(ui)
    await guide.step(ui, "<step 3 title>", "<how>")
    await ui.click_save()
    await guide.shot(ui)
    rows = await data.records_after_save("<model>", [("name", "=", full_name)], ["id", "name"])
    assert len(rows) == 1, "record not saved"
    # an editable field is an <input>: check its value, not its text
    await expect(ui.page.locator(".o_form_view [name='name'] input").first).to_have_value(full_name)
```
Negative case: `with pytest.raises(ValueError): await ui.click_save()` then
`await expect(ui.page.locator(".o_field_invalid[name='name']")).to_be_visible()` and check over
RPC that nothing was created: `before = await data.call("<model>", "search_count", [[]])` before
saving, then `assert await data.call("<model>", "search_count", [[]]) == before`.

# Reference: code part of a working test in this repo (style to follow)
```python
{example}
```

# The header already generated above your code (read-only)
```python
{header}
```

{background}

# Suite: {suite.title} (model {suite.model or "?"}, menu key {suite.menu or "?"})
Business: {suite.business or "-"}
{open_hint}

# Cases to implement
{chr(10).join(cases)}

Write the helpers and the {len(suite.cases)} test function(s) now, in one ```python block."""


def fix_prompt(code: str, problems: str, attempt: int, history: list[str]) -> str:
    previous = "\n".join(f"- attempt {i + 1}: {h}" for i, h in enumerate(history)) or "- none"
    if len(history) >= 2 and history[-1] == history[-2]:
        problems += ("\n\nWARNING: this is the SAME failure as the previous attempt. Your last fix did "
                     "not work: change the approach (other helper, other selector taken from the page "
                     "state above), do not resend the same code.")
    return f"""Your code (attempt {attempt}) did not pass. Fix it.

# Problems found
{problems}

# Earlier attempts
{previous}

# Your current code
```python
{code}
```

Return the COMPLETE corrected code (all helpers and all test functions, including those that
already passed) in one ```python block. Fix the root cause shown in the traceback: wrong
selector, missing wait, wrong field name, wrong expected value. Do NOT hide the failure with
try/except, skip, or weaker asserts: that is rejected. If the traceback shows the expected
result itself is impossible, keep the assert and explain in a comment `# CẦN TESTER XEM: ...`."""


# ----------------------------------------------------------------------------- plan

PLAN_SYSTEM = """You plan one Odoo 17 UI test case before any code is written.
Turn each approved step into concrete UI actions on the REAL screen described below.
Use only field names and button names that appear in the real screen or in the technical
profile from the source code; never invent one. A button is clicked by its name= attribute
(e.g. button[name='button_confirm']); a field is filled by its name. The standard New, Save
and Discard buttons have no name: use the actions "create", "save" and "discard" with an empty
target (the framework knows them). When the screen or the
profile does not show what a step needs, say so in "doubts" instead of guessing.
Answer with ONE JSON object and nothing else."""

PLAN_SCHEMA = {
    "steps": [{"title": "<step title, copied exactly>", "actions": [
        {"do": "open_app | create | fill | fill_many2one | choose_radio | check | click | save | "
               "discard | confirm_dialog | expect_value | expect_state | expect_invalid | "
               "expect_error | rpc_check",
         "target": "field name, button name, or model for rpc_check",
         "value": "text/number to type, option label, expected value, or error text",
         "why": "short reason"}]}],
    "doubts": ["what the screen/profile does not confirm"],
}

PLAN_ACTIONS = {"open_app", "create", "fill", "fill_many2one", "choose_radio", "check", "click", "save",
                "discard", "confirm_dialog", "expect_value", "expect_state", "expect_invalid",
                "expect_error", "rpc_check"}


def plan_prompt(case, *, model: str, screen: str, buttons: str, issues: str = "") -> str:
    steps = "\n".join(f"  {i}. \"{s.title}\" — {s.how}" for i, s in enumerate(case.steps, 1))
    expected = "\n".join(f"  - {e}" for e in case.expected)
    return f"""# Real screen (read from the browser just now)
{screen or "(not available: plan from the technical profile only and list doubts)"}

# Buttons of {model or "the model"} in the source code (technical profile, XB-KNOWLEDGE)
{buttons or "(none known)"}

# Case {case.id}: {case.title} ({"negative" if case.kind == "negative" else "positive"})
Scenario: {case.description or "-"}
Data (CASE_DATA keys): {json.dumps(case.data, ensure_ascii=False)}
Steps:
{steps}
Expected:
{expected}
{("# Problems with your previous plan (fix them)" + chr(10) + issues) if issues else ""}
Return JSON shaped like:
{json.dumps(PLAN_SCHEMA, ensure_ascii=False, indent=1)}"""


def case_code_prompt(base: str, case, *, plan: str, existing: str) -> str:
    return f"""{base}

# Code already in the file (read-only: reuse its helpers, do not repeat or rename them)
```python
{existing.strip() or "# (nothing yet)"}
```

# Checked plan for {case.func} (field and button names verified against the real screen).
# Each action shows the call to use after "->": copy those calls, use CASE_DATA values for <value>.
{plan or "(no plan)"}

Write ONLY what is new: any helper this case needs that does not exist yet (new names), and the
function {case.func}. Do not write other test functions. One ```python block."""
