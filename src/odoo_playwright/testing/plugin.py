"""pytest plugin: browser, Odoo session and test-data fixtures.

Registered through the `pytest11` entry point, so any project that installs odoo-playwright
gets these fixtures. Live Odoo tests run only with `--odoo-live`. All settings come from
`.env` through `Settings`; results go to `results/` beside each test file.
"""
from __future__ import annotations

from pathlib import Path

import pytest
from playwright.async_api import async_playwright
from playwright.sync_api import sync_playwright

from odoo_playwright.authentication import (
    active_browser_endpoint,
    configured_storage_state,
    verify_identity,
)
from odoo_playwright.configuration import MAXIMIZE_ARGS, OdooConfig, Settings, load_project_env
from odoo_playwright.testing.artifacts import artifact_dir, failed
from odoo_playwright.ui import OdooUI
from odoo_playwright.ui_async import AsyncOdooUI

LIVE_FIXTURES = {"odoo_ui", "async_odoo_ui", "odoo_page"}


def pytest_addoption(parser):
    parser.addoption("--odoo-live", action="store_true",
                     help="Run integration tests against the Odoo configured in .env")


def pytest_configure(config):
    load_project_env(config.rootpath)
    config.addinivalue_line("markers", "integration: test needs a live Odoo (--odoo-live)")
    if config.getoption("--odoo-live"):
        try:
            OdooConfig.require_live()
        except ValueError as exc:
            raise pytest.UsageError(str(exc)) from exc


def pytest_collection_modifyitems(config, items):
    kept, removed = [], []
    for item in items:
        live = item.get_closest_marker("integration") is not None or bool(
            LIVE_FIXTURES & set(getattr(item, "fixturenames", ())))
        if live and item.get_closest_marker("integration") is None:
            item.add_marker(pytest.mark.integration)
        if live and not config.getoption("--odoo-live"):
            removed.append(item)
        else:
            kept.append(item)
    items[:] = kept
    if removed:
        config.hook.pytest_deselected(items=removed)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
    recorder = getattr(item, "_flow_recorder", None)
    if recorder:
        recorder.add("result", rep.when + ": " + rep.outcome,
                     error=str(rep.longrepr)[-4000:] if rep.failed else None)


@pytest.fixture(scope="session")
def odoo_settings() -> Settings:
    return Settings.load()


@pytest.fixture(scope="session")
def browser_type_launch_args(odoo_settings):
    args: dict = {"headless": odoo_settings.headless, "slow_mo": odoo_settings.slow_mo}
    if odoo_settings.browser_viewport() is None:
        # No fixed viewport, so the window keeps whatever size Chromium opens it at.
        args["args"] = list(MAXIMIZE_ARGS)
    if odoo_settings.playwright_channel:
        args["channel"] = odoo_settings.playwright_channel
    return args


@pytest.fixture(scope="session")
def browser_context_args(odoo_settings):
    args: dict = {"locale": odoo_settings.locale, "timezone_id": odoo_settings.timezone}
    viewport = odoo_settings.browser_viewport()
    if viewport is None:
        args["no_viewport"] = True
    else:
        args["viewport"] = viewport
    return args


def _shared_endpoint(request):
    if not request.node.get_closest_marker("integration"):
        return None
    return active_browser_endpoint(OdooConfig.require_live())


def _context_args(browser_context_args, request):
    args = dict(browser_context_args)
    if request.node.get_closest_marker("integration"):
        state = configured_storage_state(OdooConfig.require_live())
        if state:
            args["storage_state"] = state
    return args


def _password_mask(tab):
    return [tab.locator("input[type=password]")]


@pytest.fixture
def playwright():
    with sync_playwright() as instance:
        yield instance


@pytest.fixture
def browser(playwright, browser_type_launch_args, odoo_settings, request):
    endpoint = _shared_endpoint(request)
    request.node._shared_browser = bool(endpoint)
    if endpoint:
        instance = playwright.chromium.connect_over_cdp(endpoint, slow_mo=odoo_settings.shared_slow_mo)
    else:
        instance = playwright.chromium.launch(**browser_type_launch_args)
    yield instance
    if not endpoint:
        instance.close()


@pytest.fixture
def context(browser, browser_context_args, odoo_settings, request):
    shared = request.node._shared_browser
    instance = browser.contexts[0] if shared else browser.new_context(**_context_args(browser_context_args, request))
    instance.set_default_timeout(odoo_settings.timeout_ms)
    request.node._sync_trace = not bool(request.node.get_closest_marker("integration"))
    if request.node._sync_trace:
        instance.tracing.start(screenshots=True, snapshots=True, sources=True)
    yield instance
    try:
        if failed(request):
            folder = artifact_dir(request)
            for i, tab in enumerate(instance.pages):
                if not tab.is_closed():
                    tab.screenshot(path=str(folder / f"page-{i}.png"), mask=_password_mask(tab))
            if request.node._sync_trace:
                instance.tracing.stop(path=str(folder / "trace.zip"))
        elif request.node._sync_trace:
            instance.tracing.stop()
    finally:
        if not shared:
            instance.close()


@pytest.fixture
def page(context, request):
    tab = context.pages[0] if request.node._shared_browser and context.pages else context.new_page()
    tab.bring_to_front()
    yield tab


@pytest.fixture
def odoo_config():
    return OdooConfig.require_live()


@pytest.fixture
def odoo_ui(page, odoo_config, request):
    ui = OdooUI(page, base_url=odoo_config.base_url, version=odoo_config.version)
    if not request.node._shared_browser:
        ui.login(odoo_config.username, odoo_config.password, odoo_config.database)
    response = page.request.post(ui.url("/web/session/get_session_info"),
                                 data={"jsonrpc": "2.0", "method": "call", "params": {}})
    verify_identity(response.json().get("result", {}), odoo_config)
    page.context.tracing.start(screenshots=True, snapshots=True, sources=True)
    request.node._sync_trace = True
    ui.results_dir = artifact_dir(request, create=False)
    return ui


@pytest.fixture
def odoo_page(odoo_ui):
    return odoo_ui


@pytest.fixture
async def async_playwright_instance():
    async with async_playwright() as instance:
        yield instance


@pytest.fixture
async def async_browser(async_playwright_instance, browser_type_launch_args, odoo_settings, request):
    endpoint = _shared_endpoint(request)
    request.node._shared_browser = bool(endpoint)
    chromium = async_playwright_instance.chromium
    if endpoint:
        instance = await chromium.connect_over_cdp(endpoint, slow_mo=odoo_settings.shared_slow_mo)
    else:
        instance = await chromium.launch(**browser_type_launch_args)
    yield instance
    if not endpoint:
        await instance.close()


@pytest.fixture
async def async_context(async_browser, browser_context_args, odoo_settings, request):
    shared = request.node._shared_browser
    instance = async_browser.contexts[0] if shared else await async_browser.new_context(
        **_context_args(browser_context_args, request))
    instance.set_default_timeout(odoo_settings.timeout_ms)
    request.node._async_trace = not bool(request.node.get_closest_marker("integration"))
    if request.node._async_trace:
        await instance.tracing.start(screenshots=True, snapshots=True, sources=True)
    yield instance
    try:
        if failed(request):
            folder = artifact_dir(request)
            for i, tab in enumerate(instance.pages):
                if not tab.is_closed():
                    await tab.screenshot(path=str(folder / f"page-{i}.png"), mask=_password_mask(tab))
            if request.node._async_trace:
                await instance.tracing.stop(path=str(folder / "trace.zip"))
        elif request.node._async_trace:
            await instance.tracing.stop()
    finally:
        if not shared:
            await instance.close()


@pytest.fixture
async def async_page(async_context, request):
    shared = request.node._shared_browser
    tab = async_context.pages[0] if shared and async_context.pages else await async_context.new_page()
    await tab.bring_to_front()
    yield tab


@pytest.fixture
async def async_odoo_ui(async_page, odoo_config, request):
    ui = AsyncOdooUI(async_page, base_url=odoo_config.base_url, version=odoo_config.version)
    if not request.node._shared_browser:
        await ui.login(odoo_config.username, odoo_config.password, odoo_config.database)
    response = await async_page.request.post(ui.url("/web/session/get_session_info"),
                                             data={"jsonrpc": "2.0", "method": "call", "params": {}})
    verify_identity((await response.json()).get("result", {}), odoo_config)
    if request.node._shared_browser:
        # A failed test can leave a half-filled form on the shared tab.
        await ui.discard_changes()
    await async_page.context.tracing.start(screenshots=True, snapshots=True, sources=True)
    request.node._async_trace = True
    ui.results_dir = artifact_dir(request, create=False)
    return ui


@pytest.fixture
def screenshot_on_failure(page):
    # Compatibility alias: artifacts are automatic in context/async_context.
    yield


@pytest.fixture
def results_dir(request) -> Path:
    """`results/<test name>/` beside the running test file."""
    return artifact_dir(request)


@pytest.fixture
async def odoo_data(async_odoo_ui, request):
    """Test-data helper; records the business flow to `results/<test>/flow.{json,md}`."""
    from odoo_playwright.testing.recording import FlowRecorder
    from odoo_playwright.testing.support import OdooData

    data = OdooData(async_odoo_ui)
    data.recorder = FlowRecorder(artifact_dir(request), request.node.nodeid, data.token)
    request.node._flow_recorder = data.recorder
    async_odoo_ui._flow_recorder = data.recorder
    try:
        yield data
    finally:
        await data.cleanup()
