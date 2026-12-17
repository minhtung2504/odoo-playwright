"""Fixture dùng chung cho các bộ test `account.move` đọc `DOC` và `GUIDE` từ file test.

Bộ hóa đơn mua tự khai fixture cùng tên nên không dùng các fixture ở đây.
"""
import sys
from pathlib import Path

import pytest
import pytest_asyncio
from playwright.async_api import async_playwright

from odoo_playwright.authentication import (
    active_browser_endpoint,
    configured_storage_state,
    verify_identity,
)
from odoo_playwright.configuration import OdooConfig
from odoo_playwright.testing.artifacts import artifact_dir, failed
from odoo_playwright.testing.guide import GuideBook, outcome_of
from odoo_playwright.testing.support import OdooData
from odoo_playwright.ui_async import AsyncOdooUI

sys.path.insert(0, str(Path(__file__).resolve().parent))
import am_common as am  # noqa: E402


@pytest.fixture(scope="module")
def guide_book(request):
    book = GuideBook(request.module.GUIDE)
    yield book
    book.write()


@pytest_asyncio.fixture(scope="module", loop_scope="module")
async def session_ui(odoo_settings):
    """Một trình duyệt, một lần đăng nhập cho cả file, ở đúng công ty ODOO_TEST_COMPANY.

    Tự dựng tham số trình duyệt từ ``odoo_settings`` thay vì dùng ``browser_type_launch_args`` /
    ``browser_context_args``: pytest-playwright ghi đè hai fixture đó và kéo theo ``playwright``
    đồng bộ, làm event loop module không khởi động được (RuntimeError "Runner.run() cannot be
    called from a running event loop" ở setup, như tests/ar_ap_reconciliation và
    tests/payment_dossier_dashboard đã né trước đó).
    """
    browser_type_launch_args: dict = {"headless": odoo_settings.headless, "slow_mo": odoo_settings.slow_mo}
    browser_context_args: dict = {"locale": odoo_settings.locale, "timezone_id": odoo_settings.timezone}
    viewport = odoo_settings.browser_viewport()
    if viewport is None:
        browser_type_launch_args["args"] = ["--start-maximized"]
        browser_context_args["no_viewport"] = True
    else:
        browser_context_args["viewport"] = viewport
    if odoo_settings.playwright_channel:
        browser_type_launch_args["channel"] = odoo_settings.playwright_channel
    config = OdooConfig.require_live()
    endpoint = active_browser_endpoint(config)
    async with async_playwright() as playwright:
        if endpoint:
            browser = await playwright.chromium.connect_over_cdp(
                endpoint, slow_mo=odoo_settings.shared_slow_mo)
            context = browser.contexts[0]
            page = context.pages[0] if context.pages else await context.new_page()
        else:
            browser = await playwright.chromium.launch(**browser_type_launch_args)
            args = dict(browser_context_args)
            state = configured_storage_state(config)
            if state:
                args["storage_state"] = state
            context = await browser.new_context(**args)
            page = await context.new_page()
        context.set_default_timeout(odoo_settings.timeout_ms)
        if odoo_settings.test_company:
            await context.add_cookies([{"name": "cids", "value": odoo_settings.test_company,
                                        "url": config.base_url.rstrip("/")}])
        await page.bring_to_front()
        ui = AsyncOdooUI(page, base_url=config.base_url, version=config.version)
        try:
            if not endpoint:
                await ui.login(config.username, config.password, config.database)
            response = await page.request.post(
                ui.url("/web/session/get_session_info"),
                data={"jsonrpc": "2.0", "method": "call", "params": {}})
            verify_identity((await response.json()).get("result", {}), config)
            yield ui
        finally:
            if not endpoint:
                await browser.close()


@pytest_asyncio.fixture(loop_scope="module")
async def ui(session_ui, request):
    session_ui.results_dir = artifact_dir(request, create=False)
    yield session_ui
    page = session_ui.page
    if not page.is_closed() and failed(request):
        await page.screenshot(path=str(artifact_dir(request) / "page-0.png"),
                              mask=[page.locator("input[type=password]")])


@pytest_asyncio.fixture(loop_scope="module")
async def guide(guide_book, request):
    case = guide_book.begin(request.node.originalname)
    yield case
    case.result = outcome_of(request.node)
    await case.announce_result()


@pytest_asyncio.fixture(scope="module", loop_scope="module")
async def master(session_ui, request):
    """Bản ghi có sẵn mà các case dùng, hỏi lại Odoo một lần cho cả file."""
    data = OdooData(session_ui)
    await session_ui.navigate("/web")
    await data.initialize_context()
    return await am.resolve_master(data, request.module.DOC)


@pytest_asyncio.fixture(loop_scope="module")
async def data(ui, master):
    """Mã PWTEST- riêng cho từng case; sau case thì bỏ form dở và dọn chứng từ của mã đó."""
    test_data = OdooData(ui)
    await ui.navigate("/web")
    await test_data.initialize_context()
    yield test_data
    await am.close_dialogs(ui)
    await ui.discard_changes()
    await am.clean(test_data)
