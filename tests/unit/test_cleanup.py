from unittest.mock import AsyncMock

import pytest

from odoo_playwright.testing.support import OdooData


def test_cleanup_cannot_register_existing_customer():
    data = OdooData(None)
    with pytest.raises(ValueError):
        data.register_sale_orders(123)
    with pytest.raises(ValueError):
        data.register("res.partner", "name", "Existing Customer")

async def test_cleanup_only_deletes_owned_records_in_reverse_order():
    data = OdooData(None)
    data.created_ids["res.partner"] = {1}
    data.register("res.partner", "name", data.token + "-customer")
    data.register_sale_orders(1)
    async def records(model, domain, fields):
        if model == "sale.order":
            return [{"id": 10, "partner_id": [1, "Own customer"]}, {"id": 99, "partner_id": [2, "Other customer"]}]
        return [{"id": 1, "name": data.token + "-customer"}, {"id": 2, "name": "Other customer"}]
    data.records = records
    data.call = AsyncMock(side_effect=[[{"id": 10, "state": "sale"}], True,
                                       [{"id": 10, "state": "cancel"}], True, True, 0, True, 0])
    await data.cleanup()
    assert [(c.args[0], c.args[1], c.args[2]) for c in data.call.call_args_list] == [
        ("sale.order", "read", [[10]]), ("sale.order", "action_cancel", [[10]]),
        ("sale.order", "read", [[10]]), ("sale.order", "action_draft", [[10]]),
        ("sale.order", "unlink", [[10]]), ("sale.order", "search_count", [[("id", "in", [10])]]),
        ("res.partner", "unlink", [[1]]), ("res.partner", "search_count", [[("id", "in", [1])]])]

async def test_cleanup_errors_are_reported_and_other_cleanup_continues():
    data = OdooData(None)
    data.register("res.partner", "name", data.token + "-customer")
    data.register("product.product", "name", data.token + "-product")
    data.records = AsyncMock(side_effect=[RuntimeError("denied"), [{"id": 1, "name": data.token + "-customer"}]])
    data.call = AsyncMock(side_effect=[True, 0])
    with pytest.raises(RuntimeError, match="Cleanup failed"):
        await data.cleanup()
    assert [(c.args[0], c.args[1], c.args[2]) for c in data.call.call_args_list] == [
        ("res.partner", "unlink", [[1]]), ("res.partner", "search_count", [[("id", "in", [1])]])]

async def test_cleanup_fails_when_records_survive_unlink():
    data = OdooData(None)
    data.register("res.partner", "name", data.token + "-customer")
    data.records = AsyncMock(return_value=[{"id": 1, "name": data.token + "-customer"}])
    data.call = AsyncMock(side_effect=[True, 1])
    with pytest.raises(RuntimeError, match="Records remain after cleanup"):
        await data.cleanup()
