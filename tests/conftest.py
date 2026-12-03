"""Project-only pytest options. Fixtures come from the odoo_playwright pytest plugin
(`src/odoo_playwright/testing/plugin.py`, registered as a `pytest11` entry point)."""


def pytest_addoption(parser):
    # Read by tests/po_from_vendor_invoice/test_create_po_from_vendor_invoice.py.
    parser.addoption(
        "--invoice",
        action="append",
        default=[],
        help="Vendor invoice PDF file or folder; repeatable. Falls back to VENDOR_INVOICE_PATH "
             "in common.env/.env, then an interactive prompt, then "
             "tests/po_from_vendor_invoice/data/vendor_invoices.",
    )
    parser.addoption("--stop-at-po", action="store_true",
                     help="Stop after the purchase order is confirmed; skip receipt and bill.")
    parser.addoption("--pay", action="store_true",
                     help="Also register the payment after the vendor bill is posted.")
