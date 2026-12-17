"""Helpers for Odoo's `account.report` engine: opening a report, its date filter, and PDF/Excel.

Shared by every flow under `tests/02_frm_bao_cao/` that drives a financial report built on this
engine (a toolbar with a date-filter dropdown and PDF/Excel buttons), whichever report group it
belongs to. A report is opened by its action id, not by clicking through the app's menu: this
install's sidebar is a Bootstrap-collapse accordion (`subnav_section_header` /
`dropdown-item subnav_entry`), not the breadcrumb bar `AsyncOdooUI.go_to_menu` expects, and the
action id is the stable, already-verified way in.
"""
from __future__ import annotations

import time

from playwright.async_api import TimeoutError as PlaywrightTimeoutError

from odoo_playwright.testing.report_wizards import press_button

# Several toolbar buttons share these exact Bootstrap classes (date filter, "So sánh" comparison,
# and others depending on the report) — this alone never identifies the date filter uniquely.
DATE_FILTER_TOGGLE = ".dropdown-toggle.btn.btn-secondary"


async def open_report(ui, action_path, *, timeout=120_000):
    """Load a report's action URL (e.g. "/web#action=2322") from a blank page and wait for it.

    Going through about:blank forces a full page load: a hash-only change keeps the previous
    report on screen long enough to satisfy every "rendered" check here.
    """
    await ui.page.goto("about:blank")
    await ui.navigate(action_path)
    await ui.page.locator(".o_action_manager > *").first.wait_for(state="visible", timeout=timeout)
    await visible(ui.page.get_by_text("PDF", exact=True), timeout=timeout)


async def visible(locator, *, timeout=10_000):
    """The first match of `locator` that is actually visible, waiting out a momentary "none yet".

    The toolbar renders a hidden duplicate of each button (a responsive variant Odoo keeps in
    the DOM); `.first` alone can land on the hidden one, after which every action on it times
    out with no error, so every exact match is checked here instead. A single check right after
    the first match attaches is not enough when hopping from one report straight to another by
    hash change, without a full reload: a stale match from the view being torn down can still be
    attached (invisible) while the new view's real match has not rendered yet, so every candidate
    found at that instant can be momentarily invisible — this polls until the timeout instead of
    failing on that instant, rather than checking `count()`/`is_visible()` only once.
    """
    deadline = time.monotonic() + timeout / 1000
    await locator.first.wait_for(state="attached", timeout=timeout)
    while True:
        count = await locator.count()
        for index in range(count):
            candidate = locator.nth(index)
            if await candidate.is_visible():
                return candidate
        if time.monotonic() >= deadline:
            raise AssertionError(f"Không có kết quả nào hiển thị trong {count} phần tử khớp locator")
        await locator.page.wait_for_timeout(200)


async def _select_custom_period_option(ui):
    """Open the date filter and click "Tùy chỉnh", without reloading the report if possible.

    Several toolbar buttons share `DATE_FILTER_TOGGLE`; only the date filter has that option.
    After one period change, the next click on that toggle often only closes a dropdown state
    left open by the re-render, so each toggle is clicked up to twice. If that still fails, the
    page is reloaded once.
    """
    for reload_first in (False, True):
        if reload_first:
            await ui.page.reload()
            await visible(ui.page.get_by_text("PDF", exact=True), timeout=120_000)
        toggles = ui.page.locator(DATE_FILTER_TOGGLE)
        await toggles.first.wait_for(state="attached")
        for index in range(await toggles.count()):
            candidate = toggles.nth(index)
            if not await candidate.is_visible() or "So sánh" in await candidate.inner_text():
                continue
            option = ui.page.get_by_text("Tùy chỉnh", exact=True).first
            for _attempt in range(2):
                await candidate.click()
                try:
                    # Báo cáo nhiều dòng làm trang ì, menu có thể mất vài giây mới mở.
                    await option.wait_for(state="visible", timeout=10_000)
                    await option.click(timeout=10_000)
                    return
                except PlaywrightTimeoutError:
                    continue
            await ui.page.keyboard.press("Escape")
    raise AssertionError('Không tìm thấy nút lọc kỳ có tuỳ chọn "Tùy chỉnh" trong toolbar báo cáo')


async def fill_custom_period(ui, *, to_date, from_date=None):
    """Open the date filter, choose "Tùy chỉnh" and type the range (or single date), not applied.

    `from_date` is omitted for a "point in time" report (one date input, "Đến ngày"); given,
    both inputs are filled, for a "khoảng thời gian" (date-range) report. Each `o_datetime_input`
    opens a calendar on click rather than accepting `.fill()`, so it is clicked into focus, typed
    into and confirmed with Enter instead.
    """
    await _select_custom_period_option(ui)
    inputs = ui.page.locator(".o_datetime_input")

    async def set_date(index, value):
        await inputs.nth(index).click()
        await ui.page.keyboard.press("Control+a")
        await ui.page.keyboard.type(value)
        await ui.page.keyboard.press("Enter")

    if from_date is not None:
        await set_date(0, from_date)
        await set_date(1, to_date)
    else:
        await set_date(0, to_date)


async def confirm_custom_period(ui, *, expected_label, timeout=120_000):
    """Click "Áp dụng" and wait until the report shows the new period."""
    apply_button = await visible(ui.page.get_by_text("Áp dụng", exact=True), timeout=60_000)
    await apply_button.click()
    await visible(ui.page.get_by_text(expected_label, exact=False), timeout=timeout)
    # The menu stays open after "Áp dụng": close it, or the next click on the toggle only closes it.
    await ui.page.keyboard.press("Escape")


async def export_report_file(ui, label, *, timeout=120_000):
    """Click the export button labelled `label` ("PDF", "XLSX" or "XLS") and return the download.

    `label` must be the report's own button text: 4 of the 5 financial statements say "XLSX",
    Bảng cân đối phát sinh says "XLS" (both still download a `.xlsx` file) — never hard-code one
    label for every report.
    """
    button = await visible(ui.page.get_by_text(label, exact=True))
    # Chờ cả file lẫn hộp thoại lỗi: nếu chỉ chờ file thì lỗi hệ thống bị ghi nhầm thành "quá hạn".
    suffixes = (".pdf",) if label == "PDF" else (".xlsx", ".xls")
    return await press_button(ui, button, expect_download=True, timeout=timeout,
                              suffixes=suffixes)
