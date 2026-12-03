"""odoo-playwright - Tools to interact with Odoo UI using Playwright.

Names are imported on first use, so stdlib-only submodules such as
`odoo_playwright.testing.launcher` can be imported before Playwright is installed.
"""
from importlib import import_module

__version__ = "1.0.0"

_EXPORTS = {
    "OdooUI": "odoo_playwright.ui",
    "OdooTestCase": "odoo_playwright.testcase",
    "OdooPage": "odoo_playwright.page",
    "FormView": "odoo_playwright.views",
    "ListView": "odoo_playwright.views",
    "KanbanView": "odoo_playwright.views",
}
__all__ = list(_EXPORTS)


def __getattr__(name):
    if name in _EXPORTS:
        return getattr(import_module(_EXPORTS[name]), name)
    raise AttributeError(f"module 'odoo_playwright' has no attribute {name!r}")
