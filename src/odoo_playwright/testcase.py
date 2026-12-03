"""Test case base class for Odoo UI testing."""
from __future__ import annotations

from pathlib import Path

import pytest
from playwright.sync_api import Browser, BrowserContext, Playwright

# Re-exported for backward compatibility: OdooConfig used to live in this module.
from odoo_playwright.configuration import OdooConfig, Settings  # noqa: F401


def _apply_settings(case) -> None:
    """Fill the attributes a subclass left unset from .env."""
    settings = Settings.load()
    defaults = {
        "base_url": settings.odoo_url, "username": settings.odoo_user,
        "password": settings.odoo_password, "database": settings.odoo_db,
        "version": settings.odoo_version, "locale": settings.locale,
        "timezone": settings.timezone,
        "viewport": settings.browser_viewport() or {"width": 1440, "height": 1000},
    }
    for name, value in defaults.items():
        if getattr(case, name) is None:
            setattr(case, name, value)


class OdooTestCase:
    """Base test case for Odoo UI tests with Playwright.

    Provides setup/teardown for Odoo login and common utilities.

    Usage with pytest:
        class TestMyFeature(OdooTestCase):
            def test_something(self, odoo_ui):
                odoo_ui.go_to_app("Sales")
                # ...
    """

    # Unset (None) values come from .env through Settings when the test starts;
    # a subclass may still pin any of them.
    base_url: str | None = None
    username: str | None = None
    password: str | None = None
    database: str | None = None
    version: int | None = None
    viewport: dict | None = None
    locale: str | None = None
    timezone: str | None = None

    @pytest.fixture(autouse=True)
    def setup_playwright(self, playwright: Playwright, browser: Browser):
        """Setup playwright browser and page."""
        _apply_settings(self)
        self.playwright = playwright
        self.browser = browser
        self.context = self._create_context()
        self.page = self.context.new_page()
        self.ui = self._create_ui()
        self._login()
        yield
        self._teardown()

    def _create_context(self) -> BrowserContext:
        """Create browser context with options."""
        return self.browser.new_context(
            viewport=self.viewport,
            locale=self.locale,
            timezone_id=self.timezone,
        )

    def _create_ui(self):
        """Create OdooUI instance."""
        from odoo_playwright.ui import OdooUI
        return OdooUI(
            page=self.page,
            base_url=self.base_url,
            version=self.version,
        )

    def _login(self):
        """Login to Odoo."""
        self.ui.login(self.username, self.password, self.database)

    def _teardown(self):
        """Cleanup after test."""
        self.context.close()

    def take_screenshot(self, name: str) -> None:
        """Take a screenshot with given name."""
        folder = Path("screenshots")
        folder.mkdir(exist_ok=True)
        self.page.screenshot(path=str(folder / f"{name}.png"))


class AsyncOdooTestCase:
    """Async base test case for Odoo UI tests with Playwright.

    Usage with pytest:
        class TestMyFeature(AsyncOdooTestCase):
            async def test_something(self, odoo_ui):
                await odoo_ui.go_to_app("Sales")
                # ...
    """

    # Unset (None) values come from .env through Settings when the test starts;
    # a subclass may still pin any of them.
    base_url: str | None = None
    username: str | None = None
    password: str | None = None
    database: str | None = None
    version: int | None = None
    viewport: dict | None = None
    locale: str | None = None
    timezone: str | None = None

    @pytest.fixture(autouse=True)
    async def setup_playwright(self, async_playwright_instance, async_browser):
        """Setup playwright browser and page."""
        _apply_settings(self)
        self.playwright = async_playwright_instance
        self.browser = async_browser
        self.context = await self._create_context()
        self.page = await self.context.new_page()
        self.ui = await self._create_ui()
        await self._login()
        yield
        await self._teardown()

    async def _create_context(self):
        """Create browser context with options."""
        return await self.browser.new_context(
            viewport=self.viewport,
            locale=self.locale,
            timezone_id=self.timezone,
        )

    async def _create_ui(self):
        """Create AsyncOdooUI instance."""
        from odoo_playwright.ui_async import AsyncOdooUI
        return AsyncOdooUI(
            page=self.page,
            base_url=self.base_url,
            version=self.version,
        )

    async def _login(self):
        """Login to Odoo."""
        await self.ui.login(self.username, self.password, self.database)

    async def _teardown(self):
        """Cleanup after test."""
        await self.context.close()

    async def take_screenshot(self, name: str) -> None:
        """Take a screenshot with given name."""
        folder = Path("screenshots")
        folder.mkdir(exist_ok=True)
        await self.page.screenshot(path=str(folder / f"{name}.png"))
