"""Đơn bán, đơn mua làm nguồn cho hóa đơn trong các bộ test `account.move`.

Dùng sản phẩm dịch vụ tính hóa đơn theo số đặt: tạo được hóa đơn ngay sau khi xác nhận, không sinh
phiếu kho. Đơn bán dọn bằng hủy rồi xóa. Đơn mua trên bản cài này không xóa được: hủy và in ra số.

Đơn được lập ở công ty ORDER_COMPANY: ở công ty 1 và 7 đơn phải qua quy trình duyệt nhiều cấp (báo
cho người duyệt thật) nên không xác nhận được trong test.
"""
import contextlib
import re
from decimal import Decimal

import am_common as am
import pytest
from playwright.async_api import expect

from odoo_playwright.configuration import Settings
from odoo_playwright.testing.support import (
    add_order_line,
    mandatory_analytic_accounts,
    open_menu,
    unambiguous_record,
)

ORDER_COMPANY = 8   # CÔNG TY CỔ PHẦN CC1 - HOLDINGS
SERVICE = "Chi phí dịch vụ khác"
PRICE = Decimal("100000")
QUOTATION_ACTION = 2157   # sale.action_quotations_with_onboarding


async def use_company(data, company):
    await data.ui.page.context.add_cookies(
        [{"name": "cids", "value": str(company), "url": data.ui.base_url.rstrip("/")}])
    await data.ui.page.goto("about:blank")
    await data.ui.navigate(f"/web#cids={company}")
    await data.initialize_context()
    assert data.rpc_context["allowed_company_ids"] == [company], data.rpc_context


@contextlib.asynccontextmanager
async def order_company(data):
    """Chuyển giao diện sang ORDER_COMPANY trong một case rồi chuyển về."""
    home = data.rpc_context["allowed_company_ids"][0]
    await use_company(data, ORDER_COMPANY)
    try:
        yield
    finally:
        try:
            await am.close_dialogs(data.ui)
            await data.ui.discard_changes()
        except Exception as exc:  # vẫn phải chuyển về công ty cũ cho các case sau
            print(f"  Không bỏ được form dở: {str(exc)[:150]}")
        await use_company(data, home)


async def choose(ui, name, value):
    """Chọn ô many2one, thử lại khi server chậm trả gợi ý."""
    for attempt in range(3):
        try:
            await ui.fill_many2one(name, value)
            return
        except Exception:
            if attempt == 2:
                raise
            await am.widget(ui, name).locator("input").first.fill("")
            await ui.wait.for_all()


async def service_product(data, flag):
    rows = await data.call("product.product", "search_read",
                           [[("name", "=", SERVICE), (flag, "=", True), ("detailed_type", "=", "service")]],
                           fields=["invoice_policy", "purchase_method"])
    if len(rows) != 1 or (flag == "sale_ok" and rows[0]["invoice_policy"] != "order") or (
            flag == "purchase_ok" and rows[0]["purchase_method"] != "purchase"):
        pytest.skip(f"Cần đúng một dịch vụ '{SERVICE}' tính hóa đơn theo số đặt, có: {rows}")
    return SERVICE


async def sale_context(data, master):
    """Các ô bắt buộc của đơn bán, lấy từ bản ghi có sẵn."""
    return {
        "customer": master["partner"],
        "journal": master["journal"]["name"],
        "product": await service_product(data, "sale_ok"),
        "contract_type_id": (await unambiguous_record(
            data, "sale.order.type", label="Loại đơn hàng",
            extra_domain=[("order_type", "in", ["steel_order", "other"])]))[1],
        "contract_project_id": (await unambiguous_record(
            data, "project.project", label="Dự án", wanted=Settings.load().test_project))[1],
        "analytic": {column: name for column, (_, name)
                     in (await mandatory_analytic_accounts(data, "sale_order")).items()},
    }


async def purchase_context(data, vendor, journal_code, company):
    journals = await data.call("account.journal", "search_read",
                               [[("code", "=", journal_code), ("company_id", "=", company)]], fields=["name"])
    if len(journals) != 1:
        pytest.skip(f"Không có đúng một sổ mua {journal_code}")
    default = await data.call("account.journal", "search",
                              [[("type", "=", "purchase"), ("company_id", "=", company)]],
                              limit=1, order="sequence, type, code")
    if default == [journals[0]["id"]]:
        pytest.skip(f"Sổ {journal_code} là sổ mua mặc định: hóa đơn trùng sổ không chứng minh được gì")
    return {
        "vendor": vendor,
        "journal": journals[0]["name"],
        "journal_id": journals[0]["id"],
        "product": await service_product(data, "purchase_ok"),
        "analytic": {column: name for column, (_, name)
                     in (await mandatory_analytic_accounts(data, "purchase_order")).items()},
    }


async def order_line(ui, ctx, quantity_field):
    row = await add_order_line(ui)
    product_field = "product_template_id" if await row.locator(
        ".o_field_widget[name=product_template_id]").count() else "product_id"
    await ui.fill_many2one(product_field, ctx["product"], within=row)
    await ui.fill_field(quantity_field, 1, within=row)
    await ui.fill_field("price_unit", PRICE, within=row)
    if ctx["analytic"]:
        row = ui.page.locator("[name=order_line] .o_data_row").first
        if not await row.locator("[name=analytic_distribution] input").count():
            await row.locator("td[name=analytic_distribution]").click()
        await ui.fill_analytic_distribution("analytic_distribution", ctx["analytic"], within=row)


async def record_id(ui):
    await expect(ui.page).to_have_url(re.compile(r"[#&]id=\d+"), timeout=60000)
    return int(re.search(r"[#&]id=(\d+)", ui.page.url).group(1))


async def confirm(ui, data, model, order_id, method, wanted):
    """Bấm nút xác nhận và đợi trạng thái; hệ thống từ chối thì lỗi kèm nguyên văn thông báo."""
    await ui.page.locator(f".o_statusbar_buttons button[name={method}]:visible").first.click()
    await ui.wait.for_all()
    for _ in range(60):
        row = (await data.call(model, "read", [[order_id], ["state", "name"]]))[0]
        if row["state"] in wanted:
            return row
        dialog = ui.page.locator(".modal-dialog:visible")
        if await dialog.count():
            raise AssertionError("Hệ thống không cho xác nhận: "
                                 + " ".join((await dialog.last.inner_text()).split())[:300])
        await ui.page.wait_for_timeout(500)
    raise AssertionError(f"Đơn không sang trạng thái {wanted}: {row}")


async def confirmed_sale_order(ui, data, ctx):
    await ui.page.goto("about:blank")
    await ui.navigate(f"/web#action={QUOTATION_ACTION}&model=sale.order&view_type=form")
    await expect(am.widget(ui, "partner_id")).to_be_visible(timeout=60000)
    await choose(ui, "partner_id", ctx["customer"])
    for name in ("contract_type_id", "contract_project_id"):
        if await ui.page.locator(f".o_form_view [name={name}]").count():
            await choose(ui, name, ctx[name])
    if await ui.page.locator(".o_form_view [name=journal_id]").count():
        await choose(ui, "journal_id", ctx["journal"])
    await order_line(ui, ctx, "product_uom_qty")
    await am.click_save(ui)
    order_id = await record_id(ui)
    # Mã nhận dạng nằm ở tab khác của form; ghi thẳng lên đơn vừa tự tạo để dọn đúng đơn.
    await data.call("sale.order", "write", [[order_id], {"client_order_ref": data.token}])
    order = await confirm(ui, data, "sale.order", order_id, "action_confirm", ("sale", "done"))
    print(f"  Đơn bán test: {order['name']} id={order_id}")
    return order


async def invoice_from_sale_order(ui, data, order_id, *, method="delivered", amount=None):
    """Mở wizard Tạo hoá đơn trên đơn bán đang hiển thị và trả về ID hóa đơn nháp vừa sinh."""
    await ui.page.locator(".o_statusbar_buttons button[name='2155']:visible").first.click()
    modal = ui.page.locator(".modal-dialog:visible").last
    await expect(modal.locator("button[name=create_invoices]")).to_be_visible(timeout=60000)
    if method != "delivered":
        radio = modal.locator(f"[name=advance_payment_method] input[data-value='{method}']")
        # Bấm vào nhãn: .check() trên ô radio của wizard không đổi được trạng thái.
        await modal.locator(f"label[for='{await radio.get_attribute('id')}']").click()
        await expect(radio).to_be_checked()
        await ui.wait.for_all()
        control = modal.locator("[name=amount] input").first
        await control.fill(str(amount))
        await control.press("Tab")
        await ui.wait.for_all()
    await modal.locator("button[name=create_invoices]").click()
    await ui.wait.for_all()
    for _ in range(60):
        order = (await data.call("sale.order", "read", [[order_id], ["invoice_ids"]]))[0]
        if order["invoice_ids"]:
            return order["invoice_ids"][0]
        await ui.page.wait_for_timeout(500)
    texts = await ui.page.locator(am.MESSAGES).all_inner_texts()
    raise AssertionError(f"Đơn bán không sinh hóa đơn: {texts}")


async def clean_sale_orders(data):
    orders = await data.records("sale.order", [("client_order_ref", "=", data.token)],
                                ["id", "name", "invoice_ids", "locked"])
    for order in orders:
        await am.clean(data, extra_ids=order["invoice_ids"])
        try:
            if order["locked"]:   # đơn xác nhận xong bị khóa, phải mở mới hủy được
                await data._call_tolerate_empty_result("sale.order", "action_unlock", [[order["id"]]])
            await data.restore_orders_to_draft([order["id"]])
            await data.call("sale.order", "unlink", [[order["id"]]])
        except Exception as exc:  # còn lại thì báo ra, không che lỗi của case
            print(f"  Còn lại trên server (đơn bán): {order['name']} id={order['id']} ({str(exc)[:150]})")


async def confirmed_purchase_order(ui, data, ctx, reference):
    await ui.page.goto("about:blank")
    await open_menu(ui, "purchase")
    await ui.click_create()
    await choose(ui, "partner_id", ctx["vendor"])
    await am.type_in(ui, "partner_ref", reference)
    await choose(ui, "journal_id", ctx["journal"])
    await order_line(ui, ctx, "product_qty")
    await am.click_save(ui)
    order_id = await record_id(ui)
    order = await confirm(ui, data, "purchase.order", order_id, "button_confirm", ("purchase", "done"))
    print(f"  Đơn mua test: {order['name']} id={order_id}")
    return order


async def bill_from_purchase_order(ui, data, order_id):
    await ui.page.locator(".o_statusbar_buttons button[name=action_create_invoice]:visible").first.click()
    await ui.wait.for_all()
    for _ in range(60):
        order = (await data.call("purchase.order", "read", [[order_id], ["invoice_ids"]]))[0]
        if order["invoice_ids"]:
            return order["invoice_ids"][0]
        dialog = ui.page.locator(".modal-dialog:visible")
        if await dialog.count():
            raise AssertionError("Đơn mua không tạo được hóa đơn: "
                                 + " ".join((await dialog.last.inner_text()).split())[:300])
        await ui.page.wait_for_timeout(500)
    texts = await ui.page.locator(am.MESSAGES).all_inner_texts()
    raise AssertionError(f"Đơn mua không sinh hóa đơn: {texts}")


async def clean_purchase_orders(data):
    orders = await data.records("purchase.order", [("partner_ref", "like", data.token)],
                                ["id", "name", "invoice_ids"])
    for order in orders:
        await am.clean(data, extra_ids=order["invoice_ids"])
        await data.cancel_purchase_orders([order["id"]])
        print(f"  Còn lại trên server (đơn mua đã hủy, không xóa được): {order['name']} id={order['id']}")
