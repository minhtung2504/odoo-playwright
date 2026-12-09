"""Async version of Odoo UI class."""

import re
import urllib.parse
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from time import monotonic
from typing import Any, Optional

from playwright.async_api import Locator, Page
from playwright.async_api import TimeoutError as PlaywrightTimeout

from odoo_playwright.selectors import (
    ACTION_MENU,
    ANALYTIC_POPUP,
    AUTOCOMPLETE_MENU,
    CONFIRM_DELETE_LABEL,
    CREATE_EDIT_OPTION,
    DELETE_LABEL,
    FORM_DISCARD_BUTTON,
    RECORD_OPTIONS,
    SEARCH_MORE_OPTION,
    get_selectors,
    match_record_option,
)
from odoo_playwright.wait import AsyncWaitHelper


class AsyncOdooUI:
    """Async main class for interacting with Odoo UI using Playwright."""

    def __init__(
        self,
        page: Page,
        base_url: Optional[str] = None,
        version: Optional[int] = None,
    ):
        if base_url is None or version is None:
            from odoo_playwright.configuration import Settings

            settings = Settings.load()
            base_url = base_url or settings.odoo_url
            version = version or settings.odoo_version
        self.page = page
        self.base_url = base_url.rstrip("/")
        self.version = int(version)
        self.selectors = get_selectors(version)
        self.wait = AsyncWaitHelper(page)
        self._current_model: Optional[str] = None

    def url(self, path: str = "") -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    async def navigate(self, path: str = "") -> None:
        await self.page.goto(self.url(path))
        await self.wait.for_all()

    async def login(self, username: str, password: str, database=None) -> None:
        query = '?' + urllib.parse.urlencode({'db': database}) if database else ''
        await self.page.goto(self.url('/web/login') + query)
        await self.page.locator('.o_web_client, #login').first.wait_for(state='visible')
        if await self.page.locator('.o_web_client').is_visible():
            return
        await self.page.locator('#login').fill(username)
        await self.page.locator('#password').fill(password)
        await self.page.locator('form.oe_login_form button[type=submit]').click()
        await self.page.wait_for_function(
            "() => !!document.querySelector('.o_web_client')"
            " || location.pathname.includes('/totp')"
            " || !!document.querySelector('.oe_login_form .alert-danger')"
            " || !document.querySelector('.oe_login_form')")
        if '/totp' in self.page.url:
            await self._complete_totp_login()
        if await self.page.locator('.oe_login_form .alert-danger').count():
            raise ValueError('Odoo rejected these credentials')
        if not await self.page.locator('.o_web_client').count():
            # Some deployments send a freshly signed-in user to a portal page.
            await self.page.goto(self.url('/web'))
        await self.page.locator('.o_web_client').wait_for(state='visible')
        await self.wait.for_all()

    async def _complete_totp_login(self, max_attempts: int = 5, type_timeout: float = 120.0) -> None:
        """Wait for a human to type the 6-digit TOTP code (needs HEADLESS=false),
        then submit, retrying while the code is rejected."""
        code_input = self.page.locator(
            "input[name='totp_token'], input[autocomplete='one-time-code']").first
        submit_button = self.page.locator("form button[type=submit]").first
        for _ in range(max_attempts):
            await code_input.wait_for(state='visible')
            deadline = monotonic() + type_timeout
            while len(re.sub(r'\D', '', await code_input.input_value())) < 6:
                if monotonic() > deadline:
                    raise TimeoutError('Timed out waiting for a 6-digit TOTP code to be entered by hand')
                await self.page.wait_for_timeout(300)
            await submit_button.click()
            await self.page.wait_for_function(
                "() => !!document.querySelector('.o_web_client')"
                " || !!document.querySelector('.alert-danger')"
                " || !document.querySelector('form')")
            if '/totp' not in self.page.url:
                return
            if await self.page.locator('.alert-danger').count():
                await code_input.fill('')
                continue
        raise RuntimeError('Too many rejected TOTP codes')

    async def logout(self) -> None:
        await self.page.locator(".o_user_menu, .oe_topbar_name").first.click()
        await self.page.get_by_text(re.compile(r"^(Log out|Logout|Đăng xuất)$")).click()
        await self.page.locator("#login").wait_for(state="visible")

    async def get_url_fragments(self) -> dict[str, str]:
        url = self.page.url
        parsed = urllib.parse.urlparse(url)
        fragment = parsed.fragment or parsed.query

        result = {}
        if fragment:
            for part in fragment.split("&"):
                if "=" in part:
                    key, value = part.split("=", 1)
                    result[key] = urllib.parse.unquote(value)
        return result

    async def get_current_model(self) -> Optional[str]:
        fragments = await self.get_url_fragments()
        if "model" in fragments:
            return fragments["model"]

        model_input = self.page.locator("input[name='model'], [data-model]")
        if await model_input.count() > 0:
            return await model_input.first.get_attribute("value") or await model_input.first.get_attribute("data-model")

        return self._current_model

    async def open_action(self, action_xmlid: str, expected_model=None) -> None:
        """Resolve a stable Odoo action instead of fuzzy menu text."""
        response = await self.page.request.post(self.url("/web/action/load"),
            data={"jsonrpc": "2.0", "method": "call", "params": {"action_id": action_xmlid}})
        if not response.ok:
            raise RuntimeError("Unable to load Odoo action: HTTP " + str(response.status))
        payload = await response.json()
        if payload.get("error"):
            raise RuntimeError("Unable to load Odoo action " + action_xmlid)
        action = payload.get("result", {})
        model = action.get("res_model")
        if not action.get("id") or not model or (expected_model and model != expected_model):
            raise ValueError("Odoo action does not target the expected model: " + action_xmlid)
        view_type = action.get("view_mode", "list").split(",")[0].replace("tree", "list")
        fragment = urllib.parse.urlencode({"action": action["id"], "model": model, "view_type": view_type})
        await self.navigate("/web#" + fragment)

    async def go_to_app(self, app_name: str, timeout: int = 10000) -> None:
        known = {"Contacts": ("contacts.action_contacts", "res.partner"),
                 "Liên hệ": ("contacts.action_contacts", "res.partner"),
                 "Sales": ("sale.action_quotations_with_onboarding", "sale.order"),
                 "Bán hàng": ("sale.action_quotations_with_onboarding", "sale.order")}
        if app_name in known:
            await self.open_action(*known[app_name])
            return
        await self.wait.for_all()
        await self.page.keyboard.press("ControlOrMeta+k")  # Cmd+K trên Mac, Ctrl+K trên Windows/Linux
        palette_input = self.page.locator(".o_command_palette input")
        await palette_input.wait_for(state="visible", timeout=timeout)
        await palette_input.fill(f"/{app_name}")
        await self.page.keyboard.press("Enter")
        await self.wait.for_all()
        await self.page.wait_for_selector(".o_content, .o_action_manager", timeout=timeout)

    async def go_to_menu(self, *menu_path: str, timeout: int = 10000) -> None:
        if len(menu_path) == 0:
            return

        await self.wait.for_all()

        menu_items = list(menu_path)
        first_item = menu_items.pop(0)

        await self.page.get_by_text(first_item, exact=True).first.click()
        await self.wait.for_all()

        for item in menu_items:
            menu_locator = self.page.locator(
                ".o_submenu, .oe_secondary_menu, .o_menu_entry_lvl_2, .o_menu_entry_lvl_3"
            ).get_by_text(item, exact=True).first
            await menu_locator.click()
            await self.wait.for_all()

        await self.page.wait_for_selector(".o_content, .o_view_controller", timeout=timeout)

    async def switch_view(self, view_type: str) -> None:
        target = "list" if view_type == "tree" else view_type
        if not re.fullmatch(r"[a-z_]+", target):
            raise ValueError("Invalid Odoo view type")
        button = self.page.locator(
            f"button.o_switch_view.o_{target}, [data-view-type='{target}']"
        ).first
        await button.click()
        await self.page.locator(f".o_{target}_view").first.wait_for(state="visible")
        await self.wait.for_all()

    async def get_current_view_type(self):
        fragments = await self.get_url_fragments()
        if fragments.get("view_type"):
            return fragments["view_type"]
        return await self.page.evaluate("""() => {
            for (const [selector, kind] of [['.o_form_view','form'],['.o_list_view','list'],['.o_kanban_view','kanban']]) {
                if ([...document.querySelectorAll(selector)].some(el => el.getClientRects().length)) return kind;
            }
            return null;
        }""")

    async def click_create(self, timeout: int = 10000) -> None:
        button = self.page.locator(".o_control_panel").get_by_role(
            "button", name=re.compile(r"^(New|Create|Mới|Tạo)$"), exact=True
        ).first
        await button.click(timeout=timeout)
        await self.page.locator(".o_form_view").first.wait_for(state="visible", timeout=timeout)
        await self.wait.for_all()

    async def click_save(self, timeout: int = 10000) -> None:
        await self.page.locator(".o_control_panel").get_by_role("button", name=re.compile(r"^(Save|Lưu)$"), exact=True).or_(self.page.locator(self.selectors.get("button_save"))).first.click(timeout=timeout)
        await self.wait.for_all()
        invalid = self.page.locator(".o_field_invalid:visible")
        if await invalid.count():
            raise ValueError("Odoo rejected the form: invalid or missing required fields")
        errors = self.page.locator(".o_notification.bg-danger:visible, .o_notification.border-danger:visible, .o_error_dialog:visible")
        if await errors.count():
            raise RuntimeError(await errors.first.inner_text())

    async def click_edit(self, timeout: int = 10000) -> None:
        edit_btn = self.page.locator(self.selectors.get("button_edit"))
        await edit_btn.click()
        await self.wait.for_all()

    async def click_discard(self, timeout: int = 10000) -> None:
        discard_btn = self.page.locator(".o_control_panel").get_by_role("button", name=re.compile(r"^(Discard|Cancel|Hủy bỏ|Huỷ bỏ)$"), exact=True).or_(self.page.locator(self.selectors.get("button_discard"))).first
        await discard_btn.click()
        await self.wait.for_all()

    async def open_action_menu(self, timeout: int = 10000) -> Locator:
        """Open the cog menu; an Odoo re-render can swallow the first click."""
        await self.wait.for_all()
        button = self.page.locator(self.selectors.get("button_action")).first
        menu = self.page.locator(ACTION_MENU)
        for attempt in range(3):
            if not await menu.count():
                await button.click(timeout=timeout)
            try:
                await menu.first.wait_for(state="visible", timeout=3000)
                return menu
            except PlaywrightTimeout:
                if attempt == 2:
                    raise RuntimeError("The Odoo action menu did not open") from None
        raise RuntimeError("The Odoo action menu did not open")

    async def click_delete(self, confirm: bool = True, timeout: int = 10000) -> None:
        menu = await self.open_action_menu(timeout)
        item = menu.get_by_text(DELETE_LABEL, exact=True)
        await item.first.click(timeout=timeout)
        modal = self.page.locator(".modal-dialog:visible").last
        await modal.wait_for(state="visible", timeout=timeout)
        if confirm:
            await modal.get_by_role("button", name=CONFIRM_DELETE_LABEL).click(timeout=timeout)
            await modal.wait_for(state="hidden", timeout=timeout)
            await self.wait.for_all()

    async def click_action(self, action_name: str) -> None:
        menu = await self.open_action_menu()
        await menu.get_by_text(action_name, exact=True).first.click()
        await self.wait.for_all()

    async def click_button(self, button_name: str, by_aria_label: bool = False) -> None:
        if by_aria_label:
            await self.page.get_by_role("button", name=button_name).click()
        else:
            await self.page.get_by_role("button", name=button_name, exact=True).click()
        await self.wait.for_all()

    def get_field(self, field_name: str, within: Optional[Locator] = None) -> Locator:
        """Return the widget (or a bare control), including readonly fields."""
        return (within or self.page).locator(
            f"[name='{field_name}'], [data-field='{field_name}'], [data-field-name='{field_name}']"
        ).first

    async def get_field_value(self, field_name: str) -> str:
        field = self.get_field(field_name)
        await field.wait_for(state="visible")
        return await field.evaluate("""el => {
            const input = el.matches('input,textarea,select') ? el : el.querySelector('input,textarea,select');
            if (!input) return (el.innerText || '').trim();
            if (input.type === 'checkbox') return input.checked ? 'True' : 'False';
            if (input.tagName === 'SELECT') return input.selectedOptions[0]?.textContent || '';
            return input.value;
        }""")

    async def fill_field(self, field_name: str, value: Any, timeout: int = 30000,
                         within: Optional[Locator] = None) -> None:
        field = self.get_field(field_name, within)
        await field.wait_for(state="visible", timeout=timeout)
        many2one = await field.evaluate("el => !!el.closest('.o_field_many2one') || !!el.querySelector('.o_field_many2one')")
        if many2one:
            await self.fill_many2one(field_name, str(value), within=within)
            return
        control = field.locator("xpath=self::input | self::textarea | self::select | .//input | .//textarea | .//select").first
        tag = await control.evaluate("el => el.tagName.toLowerCase()")
        kind = await control.get_attribute("type")
        if tag == "select":
            await control.select_option(label=str(value))
        elif kind == "checkbox":
            if not isinstance(value, bool):
                raise ValueError("Checkbox values must be bool")
            await control.set_checked(value)
        else:
            await control.fill(str(value))
            await control.press("Tab")
        await self.wait.for_ajax()

    async def fill_many2one(self, field_name: str, value: str,
                      create_if_not_found: bool = False, search_more: bool = False,
                      within: Optional[Locator] = None) -> None:
        field = self.get_field(field_name, within)
        control = field.locator("xpath=self::input | .//input").first
        await control.fill(value)
        dropdown = self.page.locator(
            ".o-autocomplete--dropdown-menu:visible, .o_dropdown_menu:visible, .ui-autocomplete:visible"
        ).last
        await dropdown.wait_for(state="visible", timeout=10000)
        if search_more:
            await dropdown.locator(SEARCH_MORE_OPTION).first.click(timeout=10000)
            modal = self.page.locator(".modal-dialog:visible").last
            await modal.get_by_text(value, exact=True).first.click()
        elif create_if_not_found:
            await dropdown.locator(CREATE_EDIT_OPTION).first.click(timeout=10000)
        else:
            # Never press Enter on a missing match: it can create the wrong record.
            await self._pick_record_option(dropdown, field_name, value)
        await self.wait.for_all()

    async def _pick_record_option(self, dropdown: Locator, field_name: str, value: str,
                                  timeout: int = 10000) -> None:
        """Click the matching existing record, never a "Create ..." entry."""
        records = dropdown.locator(RECORD_OPTIONS)
        await records.first.wait_for(state="visible", timeout=timeout)
        deadline = monotonic() + timeout / 1000
        while True:
            # The menu opens on a "Loading..." row, so keep reading until the search lands.
            labels = [(text or "").strip() for text in await records.all_inner_texts()]
            index = match_record_option(labels, field_name, value)
            if index is not None:
                break
            if monotonic() >= deadline:
                raise ValueError("No existing " + field_name + " matches " + repr(value)
                                 + "; options: " + repr(labels))
            await self.page.wait_for_timeout(200)
        await records.nth(index).click(timeout=timeout)

    async def discard_changes(self) -> None:
        """Drop a half-filled form so the next test starts from a known state."""
        button = self.page.locator(FORM_DISCARD_BUTTON)
        if await button.count():
            await button.first.click()
            await self.wait.for_all()

    async def fill_analytic_distribution(self, field_name: str, accounts, percentage: int = 100,
                                     within: Optional[Locator] = None, timeout: int = 10000) -> None:
        """Fill the analytic distribution popup for one row.

        `accounts` is a single account name, or a mapping of plan column name
        ("x_plan4_id") to account name when several plans are mandatory.
        """
        entries = [(None, accounts)] if isinstance(accounts, str) else list(dict(accounts).items())
        await self.get_field(field_name, within).click(timeout=timeout)
        popup = self.page.locator(ANALYTIC_POPUP).last
        await popup.wait_for(state="visible", timeout=timeout)
        row = popup.locator("tbody tr").first
        for column, account in entries:
            cell = row.locator("[name='" + column + "']") if column else None
            if cell is None or not await cell.count():
                cell = row.locator(".o_field_many2one").first
            input_ = cell.locator("input").first
            # Odoo có thể đã tự điền sẵn 1 plan (vd suy ra từ kho/sản phẩm) đúng bằng giá trị
            # cần chọn — gõ lại y hệt giá trị đang chọn có thể không mở lại dropdown (widget
            # coi là không đổi), khiến chờ dropdown bên dưới bị timeout. Bỏ qua ô đã đúng sẵn.
            current = (await input_.input_value()).strip()
            if current and account.lower() in current.lower():
                continue
            await input_.fill(account)
            dropdown = self.page.locator(AUTOCOMPLETE_MENU).last
            await dropdown.wait_for(state="visible", timeout=timeout)
            await self._pick_record_option(dropdown, column or field_name, account, timeout)
        share = row.locator("[name=percentage] input").first
        if (await share.input_value()).strip() not in (str(percentage), str(percentage) + ".00"):
            await share.fill(str(percentage))
            await share.press("Tab")
        close = popup.locator(".popupButtons .o_button")
        if await close.count():
            await close.first.click(timeout=timeout)
        await popup.wait_for(state="hidden", timeout=timeout)
        await self.wait.for_all()

    async def clear_field(self, field_name: str) -> None:
        field = self.get_field(field_name)
        control = field.locator("xpath=self::input | self::textarea | .//input | .//textarea").first
        await control.fill("")
        await control.press("Tab")
        await self.wait.for_ajax()

    async def go_to_tab(self, tab_name: str) -> None:
        tab = self.page.locator(".o_notebook, .o_notebook_tabs").get_by_role("tab", name=tab_name, exact=True)
        await tab.click()
        await self.wait.for_ajax()

    async def search(self, query: str, clear_previous: bool = True) -> None:
        if clear_previous:
            await self.clear_search()
        control = self.page.locator(self.selectors.get("search_input")).first
        await control.fill(query)
        await control.press("Enter")
        await self.wait.for_all()

    async def clear_search(self) -> None:
        facets = self.page.locator(self.selectors.get("search_clear"))
        while await facets.count():
            await facets.first.click()
        await self.wait.for_ajax()

    async def filter_by(self, filter_name: str) -> None:
        await self.page.locator("button:has-text('Filters'), .o_filters_menu").click()
        await self.page.get_by_text(filter_name, exact=True).click()
        await self.wait.for_all()

    async def group_by(self, field_name: str) -> None:
        await self.page.locator("button:has-text('Group By'), .o_group_by_menu").click()
        await self.page.get_by_text(field_name, exact=True).click()
        await self.wait.for_all()

    def get_list_rows(self) -> Locator:
        return self.page.locator(self.selectors.get("list_row"))

    async def get_list_row_count(self) -> int:
        return await self.get_list_rows().count()

    async def click_list_row(self, row_index: int = 0) -> None:
        await self.get_list_rows().nth(row_index).click()
        await self.wait.for_all()

    async def click_list_row_by_value(self, column: str, value: str) -> None:
        cell = self.page.locator(f"td:is([name='{column}'], [data-field='{column}'])").get_by_text(value, exact=True)
        row = self.get_list_rows().filter(has=cell).first
        await row.click()
        await self.wait.for_all()

    async def select_list_rows(self, column: str, value: str) -> None:
        cell = self.page.locator(f"td:is([name='{column}'], [data-field='{column}'])").get_by_text(value, exact=True)
        rows = self.get_list_rows().filter(has=cell)
        for i in range(await rows.count()):
            await rows.nth(i).locator(".o_list_record_selector input").set_checked(True)
        await self.wait.for_ajax()

    async def select_all_rows(self) -> None:
        await self.page.locator(
            ".o_list_view thead .o_list_record_selector input, "
            "thead input[type='checkbox']"
        ).click()
        await self.wait.for_ajax()

    async def get_list_values(self, columns: Optional[list[str]] = None) -> list[dict[str, str]]:
        rows = self.get_list_rows()
        result = []

        count = await rows.count()
        for i in range(count):
            row = rows.nth(i)
            row_data = {}

            if columns:
                for col in columns:
                    cell = row.locator(f"td[name='{col}'], td[data-field='{col}']")
                    row_data[col] = await cell.inner_text() if await cell.count() > 0 else ""
            else:
                cells = row.locator("td.o_data_cell")
                cell_count = await cells.count()
                for j in range(cell_count):
                    cell = cells.nth(j)
                    field_name = await cell.get_attribute("name") or await cell.get_attribute("data-field") or f"col_{j}"
                    row_data[field_name] = await cell.inner_text()

            result.append(row_data)

        return result

    async def pager_next(self) -> bool:
        next_btn = self.page.locator(self.selectors.get("pager_next"))
        if await next_btn.is_disabled():
            return False
        await next_btn.click()
        await self.wait.for_all()
        return True

    async def pager_previous(self) -> bool:
        prev_btn = self.page.locator(self.selectors.get("pager_prev"))
        if await prev_btn.is_disabled():
            return False
        await prev_btn.click()
        await self.wait.for_all()
        return True

    async def get_pager_info(self) -> dict[str, int]:
        info_elem = self.page.locator(self.selectors.get("pager_info"))
        text = await info_elem.inner_text()

        match = re.search(r"(\d+)-(\d+)\s*(?:of|/)\s*(\d+)", text)
        if match:
            return {
                "from": int(match.group(1)),
                "to": int(match.group(2)),
                "total": int(match.group(3)),
            }
        return {"from": 0, "to": 0, "total": 0}

    async def open_kanban_card(self, card_index: int = 0) -> None:
        await self.page.locator(self.selectors.get("kanban_card")).nth(card_index).click()
        await self.wait.for_all()

    def get_kanban_cards(self) -> Locator:
        return self.page.locator(self.selectors.get("kanban_card"))

    async def get_kanban_card_count(self) -> int:
        return await self.get_kanban_cards().count()

    async def is_modal_open(self) -> bool:
        return await self.page.locator(self.selectors.get("modal")).count() > 0

    async def close_modal(self, save: bool = False) -> None:
        modal = self.page.locator(self.selectors.get("modal") + ":visible").last
        pattern = r"^(Save|Lưu)$" if save else r"^(Cancel|Discard|Close|Hủy|Đóng)$"
        await modal.get_by_role("button", name=re.compile(pattern)).first.click()
        await modal.wait_for(state="hidden")
        await self.wait.for_all()

    async def confirm_dialog(self) -> None:
        await self.page.get_by_role("button", name="OK").click()
        await self.wait.for_all()

    async def cancel_dialog(self) -> None:
        await self.page.get_by_role("button", name="Cancel").click()
        await self.wait.for_all()

    async def get_notification(self) -> Optional[dict[str, str]]:
        notif = self.page.locator(self.selectors.get("notification")).first
        if await notif.count() == 0:
            return None

        classes = await notif.get_attribute("class") or ""
        if "success" in classes:
            notification_type = "success"
        elif "danger" in classes or "error" in classes:
            notification_type = "error"
        elif "warning" in classes:
            notification_type = "warning"
        else:
            notification_type = "info"

        return {
            "type": notification_type,
            "message": await notif.inner_text(),
        }

    async def wait_for_notification(self, timeout: int = 5000) -> Optional[dict[str, str]]:
        await self.page.wait_for_selector(self.selectors.get("notification"), timeout=timeout)
        return await self.get_notification()

    async def dismiss_notification(self) -> None:
        close_btn = self.page.locator(f"{self.selectors.get('notification')} .close, .toast-close")
        if await close_btn.count() > 0:
            await close_btn.click()

    async def take_screenshot(self, path: str) -> None:
        await self.page.screenshot(path=path)

    async def wait_for_url_contains(self, text: str, timeout: int = 10000) -> None:
        await self.page.wait_for_url(f"**/*{text}*", timeout=timeout)

    @asynccontextmanager
    async def expect_ajax(self, timeout: int = 30000) -> AsyncGenerator[None, None]:
        yield
        await self.wait.for_all()

    async def execute_js(self, script: str, *args: Any) -> Any:
        return await self.page.evaluate(script, *args)

    async def get_odoo_version(self) -> Optional[str]:
        return await self.execute_js("typeof odoo !== 'undefined' ? odoo.version_info : null")

    async def install_module(self, module_name: str, upgrade: bool = False) -> bool:
        await self.go_to_app("Apps")
        await self.search(f"module:{module_name}")

        card = self.page.locator(f".o_kanban_record:has-text('{module_name}')").first
        if await card.count() == 0:
            return False

        status_elem = card.locator(".o_module_status")
        status = await status_elem.inner_text() if await status_elem.count() > 0 else ""

        if "Installed" in status and not upgrade:
            return True

        await card.click()

        install_btn = self.page.get_by_role("button", name="Install")
        if await install_btn.count() > 0:
            await install_btn.click()
            await self.wait.for_all(timeout=120000)
            return True

        return False

    def page(self, name: str):
        from odoo_playwright.page_async import AsyncOdooPage
        return AsyncOdooPage(self, name)

    def view(self, model: str, view_type: str = "form"):
        from odoo_playwright.views_async import AsyncFormView, AsyncKanbanView, AsyncListView

        view_classes = {
            "form": AsyncFormView,
            "list": AsyncListView,
            "tree": AsyncListView,
            "kanban": AsyncKanbanView,
        }

        view_class = view_classes.get(view_type, AsyncFormView)
        return view_class(self, model)
