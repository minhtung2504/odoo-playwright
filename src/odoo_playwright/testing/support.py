"""Authenticated ORM checks and cleanup of uniquely named test records."""
from __future__ import annotations

import re
from decimal import Decimal
from uuid import uuid4

import pytest
from playwright.async_api import expect

from odoo_playwright.configuration import Settings
from odoo_playwright.menus import get_menu


class OdooRPCError(RuntimeError):
    def __init__(self, error):
        detail = error.get("data", {})
        self.odoo_name = detail.get("name", "")
        super().__init__(detail.get("message", error.get("message", "Odoo RPC error")))


class OdooData:
    def __init__(self, ui):
        self.ui = ui
        self.token = "PWTEST-" + uuid4().hex[:12]
        self.cleanups = []
        self.created_ids = {}
        self.recorder = None
        self.rpc_context = None

    async def initialize_context(self):
        response = await self.ui.page.request.post(self.ui.url("/web/session/get_session_info"),
            data={"jsonrpc": "2.0", "method": "call", "params": {}})
        session = (await response.json()).get("result", {})
        if not session.get("uid"):
            raise RuntimeError("Odoo session expired; complete OTP in the maintained browser")
        context = dict(session.get("user_context", {}))
        cookies = await self.ui.page.context.cookies([self.ui.base_url])
        raw = next((c["value"] for c in cookies if c["name"] == "cids"), "")
        import re
        companies = [int(v) for v in re.findall(r"\d+", raw)]
        if not companies:
            fragments = await self.ui.get_url_fragments()
            companies = [int(v) for v in re.findall(r"\d+", fragments.get("cids", ""))]
        allowed = session.get("user_companies", {}).get("allowed_companies", {})
        if not companies:
            current = session.get("user_companies", {}).get("current_company")
            companies = [current] if current else []
        if any(str(company) not in {str(k) for k in allowed} for company in companies):
            raise ValueError("The UI company is not allowed for the authenticated test user")
        if companies:
            context["allowed_company_ids"] = companies
        self.rpc_context = context
        if self.recorder:
            self.recorder.add("context", "Công ty và ngôn ngữ dùng cho dữ liệu test", context=context)

    async def call(self, model, method, args=None, **kwargs):
        if self.rpc_context is None:
            await self.initialize_context()
        kwargs["context"] = {**self.rpc_context, **kwargs.get("context", {})}
        response = await self.ui.page.request.post(
            self.ui.url("/web/dataset/call_kw/" + model + "/" + method),
            data={"jsonrpc": "2.0", "method": "call",
                  "params": {"model": model, "method": method, "args": args or [], "kwargs": kwargs}},
        )
        if not response.ok:
            raise RuntimeError("Odoo RPC HTTP " + str(response.status))
        payload = await response.json()
        if "error" in payload:
            error = payload["error"]
            raise OdooRPCError(error)
        if "result" not in payload:
            raise RuntimeError("Odoo RPC response has no result")
        return payload["result"]

    def register(self, model, field, value):
        if not isinstance(value, str) or not value.startswith(self.token):
            raise ValueError("Cleanup can only register this test's unique token")
        self.cleanups.append((model, field, value))

    async def create(self, model, values, marker="name", context=None):
        self.register(model, marker, values[marker])
        record_id = await self.call(model, "create", [values], **({"context": context} if context else {}))
        self.created_ids.setdefault(model, set()).add(record_id)
        if self.recorder:
            self.recorder.add("seed", "Tạo dữ liệu test " + model, id=record_id, values=values)
        return record_id

    def register_sale_orders(self, partner_id):
        if partner_id not in self.created_ids.get("res.partner", set()):
            raise ValueError("Sales cleanup requires a customer created by this test")
        self.cleanups.append(("sale.order", "partner_id", partner_id))

    def register_purchase_orders(self, partner_id):
        if partner_id not in self.created_ids.get("res.partner", set()):
            raise ValueError("Purchase cleanup requires a vendor created by this test")
        self.cleanups.append(("purchase.order", "partner_id", partner_id))

    async def records(self, model, domain, fields):
        return await self.call(model, "search_read", [domain], fields=fields)

    async def records_after_save(self, model, domain, fields, attempts=20, delay_ms=500):
        """A saved record can take a second or two to become readable over RPC.

        The form's own save has already returned by then, and the breadcrumb can still read
        "New", so reading once treats that lag as "the record was never created".
        """
        rows = await self.records(model, domain, fields)
        for _ in range(attempts - 1):
            if rows:
                break
            await self.ui.page.wait_for_timeout(delay_ms)
            rows = await self.records(model, domain, fields)
        return rows

    async def order_states(self, ids):
        return {row["id"]: row["state"]
                for row in await self.call("sale.order", "read", [ids], fields=["state"])}

    async def restore_orders_to_draft(self, ids):
        """CC1 only deletes draft quotations, and a confirmed one cancels through a wizard."""
        states = await self.order_states(ids)
        active = [key for key, state in states.items() if state not in ("draft", "cancel")]
        if active:
            await self.call("sale.order", "action_cancel", [active])
            states = await self.order_states(ids)
            stuck = [key for key, state in states.items() if state not in ("draft", "cancel")]
            for order_id in stuck:
                wizard = await self.call("sale.order.cancel", "create", [{"order_id": order_id}])
                try:
                    await self.call("sale.order.cancel", "action_cancel", [[wizard]])
                except RuntimeError:
                    pass  # The wizard answers with a bare client action; the state below is the check.
            if stuck:
                states = await self.order_states(ids)
                still_open = [key for key, state in states.items() if state not in ("draft", "cancel")]
                if still_open:
                    raise RuntimeError("Could not cancel test orders " + repr(still_open))
        reopen = [key for key, state in states.items() if state != "draft"]
        if reopen:
            await self.call("sale.order", "action_draft", [reopen])

    async def cancel_purchase_orders(self, ids):
        """Park test purchase orders at 'cancel'; never attempt to unlink them.

        This install's purchase.order cannot be deleted in any state: native code only
        unlinks from 'cancel', but a Studio automation separately refuses to unlink anything
        that is not 'draft' -- the two conditions can never both hold. Cancelling is the only
        safe, terminal state; the row (and whatever it references) is left in place for good.
        button_cancel's own RPC response also comes back with no "result" key even on success,
        so that specific shape is tolerated here instead of treated as a failure.
        """
        rows = await self.call("purchase.order", "read", [ids], fields=["state"])
        locked = [row["id"] for row in rows if row["state"] == "done"]
        if locked:
            await self._call_tolerate_empty_result("purchase.order", "button_unlock", [locked])
        active = [row["id"] for row in rows if row["state"] not in ("draft", "cancel")]
        if active:
            await self._call_tolerate_empty_result("purchase.order", "button_cancel", [active])
        not_cancelled = [row["id"] for row in rows if row["state"] == "draft"]
        if not_cancelled:
            await self._call_tolerate_empty_result("purchase.order", "button_cancel", [not_cancelled])

    async def _call_tolerate_empty_result(self, model, method, args):
        try:
            await self.call(model, method, args)
        except RuntimeError as exc:
            if "no result" not in str(exc):
                raise

    async def archive_or_unlink(self, model, ids):
        """Delete if possible; if something else still references the row, archive instead.

        Mirrors the "If possible, archive it instead" Odoo itself suggests on that FK error.
        """
        try:
            await self.call(model, "unlink", [ids])
            return "deleted"
        except Exception:
            fields = await self.call(model, "fields_get", [["active"]], attributes=["type"])
            if "active" not in fields:
                raise
            await self.call(model, "write", [ids, {"active": False}])
            return "archived"

    async def cleanup(self):
        errors = []
        for model, field, value in reversed(self.cleanups):
            try:
                rows = await self.records(model, [(field, "=", value)], ["id", field])
                ids = [row["id"] for row in rows if (row[field][0] if isinstance(row[field], list) and row[field] else row[field]) == value]
                if model == "sale.order" and ids:
                    await self.restore_orders_to_draft(ids)
                if model == "purchase.order" and ids:
                    # This install can never unlink a purchase.order in any state (see
                    # cancel_purchase_orders); cancelling it is the whole cleanup.
                    await self.cancel_purchase_orders(ids)
                    if self.recorder:
                        self.recorder.add("cleanup", "Đã hủy (không xóa được) " + model, ids=ids)
                    continue
                if ids:
                    outcome = await self.archive_or_unlink(model, ids)
                    if outcome == "deleted":
                        remaining = await self.call(model, "search_count", [[("id", "in", ids)]])
                        if remaining:
                            raise RuntimeError("Records remain after cleanup")
                    if self.recorder:
                        self.recorder.add("cleanup", "Đã dọn dữ liệu " + model, ids=ids, outcome=outcome)
            except Exception as exc:
                errors.append(model + ": " + str(exc))
                if self.recorder:
                    self.recorder.add("cleanup_error", model, error=str(exc))
        if errors:
            raise RuntimeError("Cleanup failed for " + self.token + ": " + "; ".join(errors))


async def open_menu(ui, name, submenu=None):
    """Open the app declared in `menus/<name>.json`, then `submenu` from that file if given."""
    menu = get_menu(name, Settings.load().menus_dir)
    if menu.path:
        await ui.navigate(menu.path)
    else:
        await ui.go_to_app(menu.app)
    if submenu:
        await ui.go_to_menu(*menu.submenu(submenu))
    await expect(ui.page.locator(".o_list_view, .o_kanban_view").first).to_be_visible()
    return menu


async def open_contacts(ui):
    return await open_menu(ui, "contacts")


async def open_sales(ui):
    return await open_menu(ui, "sales")


async def open_purchase(ui):
    return await open_menu(ui, "purchase")


async def saved_partner(data, name):
    rows = await data.records("res.partner", [("name", "=", name)], ["id", "name", "email"])
    assert len(rows) == 1, "Expected exactly one persisted test contact"
    return rows[0]

async def unambiguous_record(data, model, *, label, wanted="", extra_domain=(), pool_domain=()):
    """Reuse existing master data, named so that exactly one autocomplete entry can match.

    These records are not created by the test: a project, for instance, drags in an
    analytic account that the test account is not allowed to delete afterwards.
    `wanted` (a name from common.env, e.g. `Settings.test_product`) pins the exact record.
    """
    companies = (data.rpc_context or {}).get("allowed_company_ids") or []
    scope = [("company_id", "in", [*companies, False])] if companies else []
    wanted = (wanted or "").strip()
    pool = await data.call(model, "search_read", [[*scope, *pool_domain]],
                           fields=["id", "name", "display_name"], order="id")
    candidates = await data.call(model, "search_read", [[*scope, *extra_domain]],
                                 fields=["id", "name"], order="id")
    for record in candidates:
        if wanted and record["name"] != wanted:
            continue
        # Odoo's autocomplete ignores case, so a lookalike in any case is ambiguous.
        folded = record["name"].casefold()
        if any(folded in (row["display_name"] or row["name"]).casefold()
               for row in pool if row["id"] != record["id"]):
            continue
        return record["id"], record["name"]
    pytest.skip("No unambiguously named " + model + " is available for the required " + label + " field")


async def mandatory_analytic_accounts(data, business_domain):
    """One account per analytic plan CC1 makes mandatory for this business domain."""
    companies = (data.rpc_context or {}).get("allowed_company_ids") or []
    scope = [("company_id", "in", [*companies, False])] if companies else []
    rows = await data.call("account.analytic.applicability", "search_read",
        [[("business_domain", "=", business_domain), ("applicability", "=", "mandatory"), *scope]],
        fields=["analytic_plan_id"])
    accounts = {}
    for row in rows:
        plan = row["analytic_plan_id"][0]
        accounts[f"x_plan{plan}_id"] = await unambiguous_record(
            data, "account.analytic.account", label=row["analytic_plan_id"][1],
            extra_domain=[("plan_id", "=", plan)], pool_domain=[("plan_id", "=", plan)])
    return accounts


def parse_amount(text):
    value = re.sub(r"[^0-9,.\-]", "", text)
    if not value or value == "-":
        raise ValueError("No monetary value in field")
    last = max(value.rfind("."), value.rfind(","))
    if last >= 0 and len(value) - last - 1 in (1, 2):
        value = value[:last].replace(".", "").replace(",", "") + "." + value[last + 1:]
    else:
        value = value.replace(".", "").replace(",", "")
    return Decimal(value)


async def displayed_amounts(ui):
    """Read the totals the form shows: plain fields, or CC1's tax_totals widget."""
    values = {}
    for field in ("amount_untaxed", "amount_tax", "amount_total"):
        element = ui.page.locator(".o_form_view [name='" + field + "']").first
        if await element.count():
            await expect(element).to_be_visible()
            values[field] = parse_amount(await element.inner_text())
    widget = ui.page.locator(".o_form_view [name='tax_totals']").first
    if await widget.count():
        await expect(widget).to_be_visible()
        if "amount_untaxed" not in values:
            # The widget's first row is the untaxed subtotal; its label is translated.
            values["amount_untaxed"] = parse_amount(
                await widget.locator("tr").first.locator(".o_list_monetary").first.inner_text())
        if "amount_tax" not in values:
            groups = await widget.locator(".o_tax_group_amount_value").all_inner_texts()
            values["amount_tax"] = sum((parse_amount(text) for text in groups), Decimal(0))
    return values


async def add_order_line(ui, timeout=30000):
    """Add a line and return it, once its editable product cell really exists."""
    await ui.page.locator("[name=order_line] .o_field_x2many_list_row_add a, [name=order_line] .o_list_record_add a").first.click()
    row = ui.page.locator("[name=order_line] .o_data_row").last
    await row.locator(
        ".o_field_widget[name=product_template_id] input, .o_field_widget[name=product_id] input"
    ).first.wait_for(state="visible", timeout=timeout)
    return row


# The panel keeps the id the screenshot code hides, so guide images stay free of it.
STEP_PANEL_JS = """payload => {
    const MARK = {done: '✓', skipped: '–', current: '▶', next: '→', later: '○', failed: '✗'};
    const COLOR = {done: '#7fb2dd', skipped: '#6f8398', current: '#ffffff',
                   next: '#ffd37a', later: '#9db2c6', failed: '#ff9a9a'};
    const TONE = {pass: '#1f7a4d', fail: '#a32b2b', skip: '#53687c'};
    let panel = document.getElementById('pw-test-step');
    if (!panel) {
        panel = document.createElement('div');
        panel.id = 'pw-test-step';
        document.body.appendChild(panel);
    }
    panel.textContent = '';
    const compact = !payload.steps.length;
    const onRight = payload.place === 'right';
    Object.assign(panel.style, {
        position: 'fixed', zIndex: '2147483647', pointerEvents: 'none', color: 'white',
        visibility: 'visible',
        background: 'rgba(16,45,73,0.96)', boxShadow: '0 6px 24px rgba(0,0,0,0.35)',
        borderRadius: compact ? '8px' : '10px',
        padding: compact ? '12px 18px' : '12px 14px',
        font: compact ? '600 16px sans-serif' : '500 13px/1.5 "Segoe UI", sans-serif',
        bottom: compact ? '12px' : '', top: compact ? '' : '12px',
        left: compact ? '255px' : (onRight ? '' : '12px'),
        right: compact || !onRight ? '' : '12px',
        width: compact ? '' : '304px',
        // A short desktop must not have the last steps hanging off the bottom of the screen.
        maxHeight: compact ? '' : 'calc(100vh - 24px)', overflow: 'hidden'
    });
    // Also in the tab title, so progress is readable from the taskbar and with the panel off.
    document.title = (payload.position ? payload.position + ' · ' : '') + payload.text;
    const line = (text, css) => {
        const el = document.createElement('div');
        el.textContent = text;
        Object.assign(el.style, css || {});
        panel.appendChild(el);
        return el;
    };
    if (compact) { line('AUTO TEST • ' + payload.text); return; }
    if (payload.result) {
        line(payload.result.label, {
            font: '700 13px/1.5 "Segoe UI", sans-serif', letterSpacing: '0.6px',
            background: TONE[payload.result.tone] || TONE.skip, color: '#ffffff',
            borderRadius: '6px', padding: '5px 10px', margin: '-2px -4px 8px', textAlign: 'center'});
    } else {
        line('AUTO TEST' + (payload.position ? '  •  ' + payload.position : ''),
             {font: '700 10px/1.4 sans-serif', letterSpacing: '1.4px', color: '#8fc0e8'});
    }
    line(payload.flow, {font: '700 15px/1.35 "Segoe UI", sans-serif', margin: '2px 0 1px'});
    if (payload.flowId) line(payload.flowId, {font: '400 10px/1.4 monospace', color: '#6f8398'});
    const rule = () => line('', {borderTop: '1px solid rgba(255,255,255,0.16)', margin: '9px 0'});
    rule();
    payload.steps.forEach((step, i) => {
        const label = step.state === 'next' ? '  (tiếp theo)' : '';
        const row = line(MARK[step.state] + '  ' + (i + 1) + '. ' + step.title + label, {
            color: COLOR[step.state], borderRadius: '5px', margin: '1px -6px',
            padding: '3px 6px 3px 22px', textIndent: '-16px',
            fontWeight: step.state === 'current' || step.state === 'next' ? '700' : '500',
            textDecoration: step.state === 'skipped' ? 'line-through' : 'none',
            background: step.state === 'current' ? 'rgba(90,170,245,0.30)' : 'transparent',
            boxShadow: step.state === 'current' ? 'inset 3px 0 0 #5aaaf5' : 'none'
        });
        if (step.state === 'next') row.style.background = 'rgba(255,211,122,0.12)';
    });
    if (payload.hint) {
        rule();
        line(payload.hint, {font: '400 11.5px/1.45 "Segoe UI", sans-serif', color: '#bcd3e8'});
    }
}"""

HIDE_PANEL_JS = """() => {
    const panel = document.getElementById('pw-test-step');
    if (panel) panel.style.visibility = 'hidden';
}"""

RESULT_TONES = {"Đạt": "pass", "Lỗi": "fail", "Bỏ qua": "skip", "Chưa chạy": "skip"}


def panel_placement():
    """Which corner the panel sits in, and whether it is drawn at all."""
    setting = Settings.load().step_panel
    if setting == "off":
        return None
    return "right" if setting == "right" else "left"


# Longest a step panel waits for reading, so a very long instruction cannot stall a run.
MAX_READING_MS = 12000


def step_pause_ms(kind="step", text=""):
    """How long a headed run waits so a person can follow it. Headless runs never wait.

    `step`: the panel stays up `TEST_STEP_PAUSE_MS`, longer when `text` (title + instruction)
    needs more reading time at `TEST_READING_MS_PER_CHAR`. `after`: the screen an action ended
    on is held `TEST_AFTER_STEP_PAUSE_MS` before the next step. `result`: the verdict stays up
    `TEST_RESULT_PAUSE_MS`.
    """
    settings = Settings.load()
    if settings.headless:
        return 0
    if kind == "result":
        return settings.result_pause_ms
    if kind == "after":
        return settings.after_step_pause_ms
    reading = len(" ".join(text.split())) * settings.reading_ms_per_char
    return max(settings.step_pause_ms, min(reading, MAX_READING_MS))


def _panel_payload(text, flow, flow_id, steps, hint, place, result):
    states = [step["state"] for step in steps]
    position = ""
    if "current" in states:
        position = f"Bước {states.index('current') + 1}/{len(steps)}"
    badge = None
    if result:
        label, _ = result
        badge = {"label": "KẾT QUẢ: " + label.upper(), "tone": RESULT_TONES.get(label, "skip")}
    return {"text": text, "flow": flow or text, "flowId": flow_id, "hint": hint,
            "position": position, "place": place, "result": badge,
            "steps": [dict(step) for step in steps]}


async def hide_step_panel(ui):
    """Take the panel off the screen so the automation works on an unobstructed page."""
    try:
        await ui.page.evaluate(HIDE_PANEL_JS)
    except Exception:
        pass  # the page navigated or closed; the panel went with it


async def show_step(ui, text, *, flow="", flow_id="", steps=(), hint="", result=None, hold=True):
    """Describe the current automated step in this test browser only.

    Pass `steps` -- `{"title": ..., "state": "done"|"skipped"|"current"|"next"|"later"|
    "failed"}` in order -- to draw the whole process as a checklist, so a watcher sees which
    test is running, where it has got to and what comes next. Without it the single-line
    banner the smoke test uses is unchanged.

    With `hold`, the panel announces the step, stays up for `TEST_STEP_PAUSE_MS` and then
    hides itself, so it only ever covers the screen between steps and never while Odoo is
    being driven; the next step brings it back. `result` -- the `("Đạt"|"Lỗi"|"Bỏ qua", note)`
    pair the guide records -- replaces the step counter with a verdict badge and leaves the
    panel up. `TEST_STEP_PANEL` picks the corner: `on`/`left` (default), `right`, or `off`.
    """
    place = panel_placement()
    steps = [] if place is None else list(steps)
    payload = _panel_payload(text, flow, flow_id, steps, hint, place or "left", result)
    nxt = next((step["title"] for step in steps if step["state"] == "next"), "")
    print("[STEP] " + (payload["position"] + " " if payload["position"] else "") + text
          + ("  -> tiếp: " + nxt if nxt else ""), flush=True)
    await ui.page.evaluate(STEP_PANEL_JS, payload)
    recorder = getattr(ui, "_flow_recorder", None)
    if recorder:
        await recorder.capture(ui, text)
    pause = step_pause_ms("step", text + " " + (hint or ""))
    if pause:
        await ui.page.wait_for_timeout(pause)
    if hold and steps:
        await hide_step_panel(ui)
