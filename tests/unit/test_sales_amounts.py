from decimal import Decimal

import pytest

from odoo_playwright.testing.support import parse_amount


@pytest.mark.parametrize("text,value", [
    ("220,000.00 VND", "220000"), ("220.000,00 VND", "220000"),
    ("220 000", "220000"), ("220.000", "220000"), ("220,000", "220000"),
    ("1.50", "1.50"), ("-1,20", "-1.20")])
def test_monetary_values(text, value):
    assert parse_amount(text) == Decimal(value)

def test_monetary_empty_value_fails():
    with pytest.raises(ValueError):
        parse_amount("VND")
