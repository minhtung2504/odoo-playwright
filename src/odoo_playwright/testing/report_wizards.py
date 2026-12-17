"""Accounting report wizards (`l10n_vn.*`, `*.wizard`): open one, fill it, press a report button.

`account_reports.py` covers the reports run by the shared `account.report` engine; this module
covers the ones that open as a dialog with their own fields and buttons. Nothing here creates a
business record: a wizard is a transient model, and only its report buttons are pressed.
"""
import asyncio
import re
import time

from playwright.async_api import Error as PlaywrightError

# Trang nhẹ nằm trong phân hệ Kế toán để đứng trước khi mở wizard. Mở thẳng URL của wizard khi
# chưa ở trong phân hệ nào làm trang báo "Lỗi phía máy khách" (Cannot read properties of null
# (reading 'action')) — xảy ra với mọi wizard, không xảy ra khi mở từ menu.
BASE_PATH = "/web#action=4884&model=account.asset.asset&view_type=list"

BASE_VIEW = ".o_action_manager .o_tools_register_list_view"  # màn hình của BASE_PATH
# Sau khi hết tải, chờ thêm chừng này mới kết luận là báo cáo không hiện.
NO_REPORT_GRACE_S = 8
# Quá hạn rồi vẫn chờ thêm chừng này cho file về: để nút sau không nhận nhầm file cũ.
LATE_FILE_WAIT_S = 120
# Tab không trả lời một lệnh tầm thường sau chừng này là treo.
HUNG_TAB_S = 30

WIZARD = ".modal:has(.o_form_view)"
# Khung xem trước file (có nút "Tải xuống") không phải hộp thoại lỗi: nó có thể hiện ra ngay
# giữa lúc kiểm, và bị tính nhầm thành lỗi hệ thống.
ERROR_DIALOG = (".o_error_dialog, .modal:not(:has(.o_form_view))"
                ":not(:has(button:has-text('Tải xuống'))) .modal-content")


class ReportError(AssertionError):
    """The server or the page answered a report button with an error dialog."""


class LateFileError(AssertionError):
    """The file did arrive, but after the time limit."""


async def session_company(ui):
    """The company the web client is in: the first id of the `cids` cookie, else CC1 (1).

    Dữ liệu chọn qua RPC phải cùng công ty với màn hình, nếu không gợi ý trên hộp thoại sẽ trống.
    """
    cookies = await ui.page.context.cookies([ui.url("/")])
    raw = next((cookie["value"] for cookie in cookies if cookie["name"] == "cids"), "")
    found = re.findall(r"\d+", raw)
    return int(found[0]) if found else 1


async def rpc(ui, model, method, args=(), kwargs=None, company=None):
    """Read-only helper for picking real master data; runs in `company` (default: the screen's)."""
    if company is None:
        company = await session_company(ui)
    kwargs = dict(kwargs or {})
    kwargs.setdefault("context", {"allowed_company_ids": [company], "lang": "vi_VN"})
    response = await ui.page.request.post(
        ui.url(f"/web/dataset/call_kw/{model}/{method}"),
        data={"jsonrpc": "2.0", "method": "call",
              "params": {"model": model, "method": method, "args": list(args), "kwargs": kwargs}})
    body = await response.json()
    if "error" in body:
        raise AssertionError(f"{model}.{method}: {body['error']['data']['message']}")
    return body["result"]


async def busiest_account(ui, prefix, year, company=None):
    """Code of the account under `prefix` with the most posted lines this year."""
    company = company or await session_company(ui)
    groups = await rpc(ui, "account.move.line", "read_group",
                       [[["company_id", "=", company], ["parent_state", "=", "posted"],
                         ["date", ">=", f"{year}-01-01"], ["account_id.code", "=like", f"{prefix}%"]],
                        ["account_id"], ["account_id"]], company=company)
    groups = [group for group in groups if group["account_id"]]
    assert groups, f"Không có tài khoản {prefix}* nào có phát sinh năm {year} để lập báo cáo"
    best = max(groups, key=lambda group: group["account_id_count"])
    return best["account_id"][1].split()[0]


async def busiest_partner(ui, prefix, year, company=None):
    """Name of the partner with the most posted lines on accounts `prefix` this year."""
    company = company or await session_company(ui)
    groups = await rpc(ui, "account.move.line", "read_group",
                       [[["company_id", "=", company], ["parent_state", "=", "posted"],
                         ["date", ">=", f"{year}-01-01"], ["account_id.code", "=like", f"{prefix}%"],
                         ["partner_id", "!=", False]],
                        ["partner_id"], ["partner_id"]], company=company)
    assert groups, f"Không có đối tác nào có phát sinh tài khoản {prefix}* năm {year}"
    return max(groups, key=lambda group: group["partner_id_count"])["partner_id"][1]


async def busiest_product(ui, year, company=None):
    """Internal reference (or name) of the stock product with the most done moves this year."""
    company = company or await session_company(ui)
    groups = await rpc(ui, "stock.move.line", "read_group",
                       [[["company_id", "=", company], ["state", "=", "done"],
                         ["date", ">=", f"{year}-01-01"],
                         ["location_dest_id.usage", "=", "internal"],
                         ["product_id.detailed_type", "=", "product"]],
                        ["product_id"], ["product_id"]], company=company)
    assert groups, f"Không có sản phẩm tồn kho nào có nhập kho năm {year}"
    name = max(groups, key=lambda group: group["product_id_count"])["product_id"][1]
    return name[1:name.index("]")] if name.startswith("[") else name


async def error_shown(page):
    dialog = page.locator(ERROR_DIALOG)
    return bool(await dialog.count()) and await dialog.first.is_visible()


async def error_message(page):
    """The message of the error dialog on screen, with the server's own cause when it gives one."""
    dialog = page.locator(ERROR_DIALOG).first
    shown = " ".join((await dialog.inner_text()).split())
    # Hộp thoại "Lỗi hệ thống" giấu nguyên nhân sau "Xem chi tiết": mở ra để ghi cho đội phát triển.
    more = dialog.get_by_text("Xem chi tiết")
    if await more.count():
        try:
            await more.first.click(timeout=15_000)
            await page.wait_for_timeout(1000)
            text = await dialog.inner_text()
        except PlaywrightError:
            text = ""
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        # Dòng ngay trước câu này là nguyên nhân từ server (dòng cuối traceback, hay "413 ...").
        causes = [lines[index - 1] for index, line in enumerate(lines)
                  if index and line.startswith("The above server error")]
        causes = causes or [line for line in lines
                            if re.match(r"[\w.]*(Error|Exception|Warning)\b", line)]
        if causes:
            return f"Hệ thống báo lỗi: {causes[-1][:250]}"
    return f"Hệ thống báo lỗi: {shown[:250]}"


async def close_error(page):
    """Dismiss the error dialog: left open it blocks every button pressed afterwards."""
    if not await error_shown(page):
        return
    dialog = page.locator(ERROR_DIALOG).first
    button = dialog.locator("button:has-text('Đóng'), button:has-text('Ok'), .btn-close").first
    try:
        await button.click(timeout=3000)
    except PlaywrightError:
        await page.keyboard.press("Escape")


async def revive_page(ui):
    """Replace a tab a huge report crashed or hung, keeping the signed-in context.

    Returns True when the tab was replaced. A hung tab answers nothing and most Playwright calls
    on it have no time limit of their own, so it must be checked before touching the page.
    """
    try:
        await asyncio.wait_for(ui.page.evaluate("1"), HUNG_TAB_S)
        return False
    except (PlaywrightError, asyncio.TimeoutError, TimeoutError):
        context = ui.page.context
        try:
            await asyncio.wait_for(ui.page.close(), HUNG_TAB_S)
        except (PlaywrightError, asyncio.TimeoutError, TimeoutError):
            pass
        ui.page = await context.new_page()
        ui.wait = type(ui.wait)(ui.page)  # bộ chờ của ui giữ riêng một tham chiếu tới tab
        print("[STEP] tab trình duyệt đã sập hoặc treo, mở tab mới", flush=True)
        return True


async def open_wizard(ui, action_id, *, timeout=120_000):
    """Open the wizard of `action_id` on top of an Accounting screen; return its dialog."""
    await revive_page(ui)
    page = ui.page
    await page.goto("about:blank")
    await ui.navigate(BASE_PATH)
    await page.locator(".o_action_manager .o_content").first.wait_for(timeout=timeout)
    await page.evaluate("action => { location.hash = 'action=' + action; }", action_id)
    wizard = page.locator(WIZARD).last
    await wizard.wait_for(timeout=timeout)
    return wizard


def widget(wizard, name):
    return wizard.locator(f".o_field_widget[name='{name}']").first


async def type_value(wizard, name, value):
    """A date or datetime box: replace its text and leave the box so Odoo reads it."""
    box = widget(wizard, name).locator("input").first
    await box.click()
    await box.press("Control+a")
    await box.press_sequentially(value)
    await box.press("Tab")


async def choose_radio(wizard, name, value):
    # `check()` đọc trạng thái ngay sau cú bấm, lúc Odoo còn đang vẽ lại, nên báo "không đổi".
    await widget(wizard, name).locator(f"input[data-value='{value}']").click()


async def choose_radio_label(wizard, label):
    """Tick the radio option shown as `label`."""
    item = wizard.locator(".o_radio_item").filter(
        has_text=re.compile(rf"^\s*{re.escape(label)}\s*$"))
    await item.locator("input").first.click()


async def choose_option(wizard, name, value):
    """A selection box; Odoo stores each option's value as a JSON string."""
    await widget(wizard, name).locator("select").select_option(f'"{value}"')


async def pick_record(ui, wizard, name, search, *, timeout=30_000):
    """Type `search` in a many2one / many2many box and click the first matching suggestion."""
    box = widget(wizard, name).locator("input").first
    await box.click()
    await box.fill(search)
    option = ui.page.locator(".o-autocomplete--dropdown-menu li a").filter(has_text=search).first
    await option.wait_for(state="visible", timeout=timeout)
    await option.click()


async def press_button(ui, button, *, expect_download, timeout=120_000, suffixes=None):
    """Press a report button and wait for what it produces.

    With `expect_download` the file the browser starts downloading is returned; with `suffixes`
    a file of another type is ignored, because a print that timed out earlier can still deliver
    its file while the next button is being waited on. Otherwise it
    waits until the report screen has replaced the page behind the wizard and returns None; the
    dialog closing is not enough, the report is still loading then. `ReportError` ends the wait at
    once for an error dialog, or when the page finishes loading without any report on it.
    """
    page = ui.page
    downloads = []

    others = []

    def on_download(download):  # Playwright không nhận `downloads.append` làm handler
        if suffixes and not download.suggested_filename.lower().endswith(suffixes):
            others.append(download.suggested_filename)
            print(f"[FILE] bỏ qua file khác loại: {download.suggested_filename}", flush=True)
        else:
            downloads.append(download)

    page.on("download", on_download)
    try:
        # Trang đang bận (báo cáo rất dài) thì cú bấm cũng phải chờ: phần chờ đó nằm trong hạn đo,
        # không phải hạn mặc định 30s của Playwright.
        end = time.monotonic() + timeout / 1000
        await button.click(timeout=timeout)
        stuck_since, notices, previewed, ignored = None, [], False, 0
        while time.monotonic() < end:
            if downloads:
                return downloads[0]
            if len(others) > ignored:  # khung xem trước của file cũ: đóng, chờ khung của nút này
                ignored, previewed = len(others), False
                close = page.locator(".modal:has(button:has-text('Tải xuống')) .btn-close")
                if await close.count():
                    await close.first.click()
                continue
            # Kiểm hộp thoại lỗi trước: lỗi có thể hiện ra khi khung xem trước vẫn còn mở.
            if await error_shown(page):
                raise ReportError(await error_message(page))
            # Một số nút "In" mở khung xem trước, file chỉ tải khi bấm tiếp "Tải xuống" ở đó.
            preview = page.locator(".modal button:has-text('Tải xuống')")
            if expect_download and await preview.count() and await preview.first.is_visible():
                if not previewed:
                    previewed = True
                    await preview.first.click()
                await page.wait_for_timeout(200)
                continue
            for text in await page.locator(".o_notification").all_inner_texts():
                notice = " ".join(text.split())[:120]
                if notice not in notices:
                    notices.append(notice)
            if not expect_download and not await page.locator(WIZARD).count():
                loading = await page.locator(".o_loading_indicator").count()
                if not loading and not await page.locator(BASE_VIEW).count():
                    return None
                if loading:
                    stuck_since = None
                else:  # hết tải mà vẫn là trang cũ: báo cáo không hiện ra
                    stuck_since = stuck_since or time.monotonic()
                    if time.monotonic() - stuck_since > NO_REPORT_GRACE_S:
                        said = f" Thông báo trên trang: {' / '.join(notices)}" if notices else ""
                        raise ReportError("Báo cáo không hiện ra, trang quay về màn hình cũ."
                                          + said)
            await page.wait_for_timeout(200)
        if expect_download:
            started = time.monotonic() - timeout / 1000
            while not downloads and time.monotonic() < end + LATE_FILE_WAIT_S:
                if await error_shown(page):
                    raise ReportError(await error_message(page))
                await page.wait_for_timeout(500)
            if downloads:
                took = time.monotonic() - started
                raise LateFileError(f"Mất {took:.0f}s mới có file, quá 2 phút — không đạt")
        got = f", chỉ nhận được file {', '.join(others)}" if others else ""
        raise AssertionError(f"Chờ quá lâu, nút không cho ra kết quả{got}")
    finally:
        page.remove_listener("download", on_download)
