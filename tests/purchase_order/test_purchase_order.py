"""Live purchase tests on real integration data, with a Word guide built from the run.

Run it directly to watch it in Edge:  python tests/purchase_order/test_purchase_order.py
Each step shows a banner in the browser; screenshots and the Word guide go to
tests/purchase_order/results/.
"""
# ruff: noqa: E402  (the script launcher below must run before the test-only imports)
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GUIDE_DIR = Path(__file__).resolve().parent / "results"

if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "src"))  # launched as a script, so the package is not on the path yet
    from odoo_playwright.testing.launcher import run_as_script

    run_as_script(__file__, GUIDE_DIR)

from decimal import Decimal
from uuid import uuid4

import pytest
from playwright.async_api import TimeoutError as PlaywrightTimeoutError
from playwright.async_api import expect

from odoo_playwright.configuration import Settings
from odoo_playwright.testing.guide import GuideBook, GuideSpec, outcome_of
from odoo_playwright.testing.support import (
    OdooData,
    OdooRPCError,
    add_order_line,
    displayed_amounts,
    mandatory_analytic_accounts,
    open_menu,
    unambiguous_record,
)
from odoo_playwright.ui_async import AsyncOdooUI

# Headed runs pause on every step, so the default 120 s per test is too short.
pytestmark = [pytest.mark.integration, pytest.mark.timeout(600)]

# Real records that exist for testing, named in common.env (ODOO_TEST_VENDOR / ODOO_TEST_PRODUCT).
# The product's category must be a leaf: CC1 refuses to confirm an order whose product
# sits in a category that still has child categories.
SETTINGS = Settings.load()
VENDOR = SETTINGS.test_vendor
PRODUCT = SETTINGS.test_product
PRICE = Decimal("50000")

CASES = {
    "test_create_edit_confirm_purchase_order": (
        "Tạo, sửa và xác nhận đơn mua",
        "Lập yêu cầu báo giá (RFQ) cho nhà cung cấp, sửa số lượng, gán phân bổ phân tích rồi "
        "xác nhận thành đơn mua. Tiền hàng, tiền thuế và tổng tiền phải khớp ở mọi bước."),
    "test_zero_tax_purchase_order": (
        "Đơn mua không áp thuế",
        "Bỏ thuế trên dòng sản phẩm thì tiền thuế bằng 0 và tổng tiền bằng tiền hàng. "
        "Các bước tạo đơn giống mục 1."),
    "test_purchase_order_requires_vendor": (
        "Bắt buộc chọn nhà cung cấp",
        "Không lưu được yêu cầu báo giá khi chưa chọn nhà cung cấp."),
    "test_lock_blocks_line_edit_then_cancel": (
        "Khóa, mở khóa và hủy đơn mua",
        "Đơn đã xác nhận tự khóa và không sửa được dòng sản phẩm. Muốn hủy phải mở khóa trước. "
        "Các bước tạo và xác nhận đơn giống mục 1."),
    "test_receive_bill_and_return": (
        "Nhận hàng, lập hóa đơn và trả hàng",
        "Nhận hàng vào kho từ đơn mua, lập hóa đơn nhà cung cấp rồi trả hàng lại. Với hàng hóa, "
        "hệ thống không cho lập hóa đơn thẳng từ đơn mua mà bắt lập từ phiếu nhập. "
        "Các bước tạo và xác nhận đơn giống mục 1."),
    "test_readonly_user_cannot_create_purchase_order": (
        "Phân quyền chỉ đọc",
        "Người dùng chỉ có quyền xem thì không thấy nút tạo và không tạo được đơn mua."),
}

# The steps each test walks, in order, so the browser panel can show what runs next as well
# as what runs now. A step a run legitimately passes over — the untaxed line, an order the
# company already auto-locked — is crossed out rather than missing, and a title that is not
# declared here still shows up, with a warning, instead of breaking the panel.
CREATE_STEPS = ["Mở ứng dụng Mua hàng", "Tạo yêu cầu báo giá", "Thêm sản phẩm vào đơn",
                "Lưu yêu cầu báo giá"]
CREATE_STEPS_UNTAXED = [*CREATE_STEPS[:3], "Bỏ thuế trên dòng sản phẩm", CREATE_STEPS[3]]

FLOWS = {
    "test_create_edit_confirm_purchase_order": [
        *CREATE_STEPS, "Sửa số lượng", "Gán phân bổ phân tích", "Xác nhận đơn mua"],
    "test_zero_tax_purchase_order": [
        *CREATE_STEPS_UNTAXED, "Kiểm tra tổng tiền không có thuế"],
    "test_purchase_order_requires_vendor": [
        "Lưu khi chưa chọn nhà cung cấp"],
    "test_lock_blocks_line_edit_then_cancel": [
        *CREATE_STEPS, "Xác nhận đơn mua", "Khóa đơn mua", "Đơn đã khóa", "Mở khóa đơn",
        "Hủy đơn mua"],
    "test_receive_bill_and_return": [
        *CREATE_STEPS, "Xác nhận đơn mua", "Mở phiếu nhập kho", "Xác nhận nhận hàng",
        "Hàng hóa không lập hóa đơn thẳng từ đơn mua", "Lập hóa đơn từ phiếu nhập",
        "Kiểm tra và hủy hóa đơn nháp", "Trả hàng cho nhà cung cấp", "Xác nhận phiếu trả hàng"],
    "test_readonly_user_cannot_create_purchase_order": [
        "Người dùng chỉ đọc mở Mua hàng"],
}


GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Mua hàng",
    subject="đơn mua hàng (purchase.order)",
    stem="HuongDan_MuaHang_purchase_order",
    cases=CASES,
    flows=FLOWS,
    notes=(f"Dữ liệu dùng để chụp: nhà cung cấp {VENDOR}, sản phẩm {PRODUCT}, đơn giá "
           f"{PRICE:,.0f}. Mỗi đơn test ghi một mã bắt đầu bằng 8888 ở ô \"Vendor "
           "Reference\" để phân biệt với đơn thật.",),
)


@pytest.fixture(scope="module")
def guide_book():
    book = GuideBook(GUIDE)
    yield book
    book.write()


@pytest.fixture
async def guide(guide_book, request):
    case = guide_book.begin(request.node.originalname)
    yield case
    case.result = outcome_of(request.node)
    await case.announce_result()


async def open_purchases(ui):
    await open_menu(ui, "purchase")


async def open_record(ui, model, record_id):
    await ui.navigate(f"/web#model={model}&id={record_id}&view_type=form")
    await expect(ui.page.locator(".o_form_view").first).to_be_visible()
    await ui.wait.for_all()


async def contract_requirements(data):
    """Billing Journal shows a required asterisk on this live form regardless of the
    is_required_journal flag's own default, so this always supplies one when the field exists.
    """
    present = await data.call("purchase.order", "fields_get", [["journal_id"]], attributes=["relation"])
    required = {}
    if "journal_id" in present:
        required["journal_id"] = await unambiguous_record(
            data, "account.journal", label="Nhật ký hóa đơn mua", wanted=SETTINGS.test_purchase_journal,
            extra_domain=[("type", "=", "purchase")])
    return required


async def exactly_one(data, model, name, domain, env_var):
    if not name:
        pytest.skip(f"Đặt {env_var} trong common.env (tên {model} có sẵn để test)")
    rows = await data.records(model, [("name", "=", name), *domain], ["id", "name"])
    if len(rows) != 1:
        pytest.skip(f"Cần đúng 1 {model} tên '{name}' (đang có {len(rows)}); đặt {env_var} trong common.env")
    return rows[0]["id"]


@pytest.fixture
async def purchase_ctx(odoo_data):
    """The real vendor and stock product these tests buy, with the taxes Odoo will apply."""
    data = odoo_data
    vendor_id = await exactly_one(data, "res.partner", VENDOR, [("supplier_rank", ">", 0)],
                                  "ODOO_TEST_VENDOR")
    product_id = await exactly_one(data, "product.product", PRODUCT,
        [("purchase_ok", "=", True), ("detailed_type", "in", ["product", "consu"])], "ODOO_TEST_PRODUCT")
    product = (await data.call("product.product", "read", [[product_id]], fields=["supplier_taxes_id"]))[0]
    companies = set(data.rpc_context.get("allowed_company_ids") or [])
    taxes = await data.call("account.tax", "read", [product["supplier_taxes_id"]],
                            fields=["amount", "amount_type", "price_include", "company_id"])
    taxes = [tax for tax in taxes if not companies or tax["company_id"][0] in companies]
    if any(tax["amount_type"] != "percent" or tax["price_include"] for tax in taxes):
        pytest.skip("Thuế mua của sản phẩm test không phải thuế % chưa gồm trong giá")
    return dict(vendor=VENDOR, vendor_id=vendor_id, product=PRODUCT, product_id=product_id,
                tax_ids=sorted(tax["id"] for tax in taxes),
                tax_rate=sum((Decimal(str(tax["amount"])) for tax in taxes), Decimal(0)),
                contracts=await contract_requirements(data),
                analytic=await mandatory_analytic_accounts(data, "purchase_order"))


async def wait_for_value(ui, data, model, record_id, field, wanted, attempts=20):
    for _ in range(attempts):
        row = (await data.call(model, "read", [[record_id]], fields=[field]))[0]
        if row[field] in wanted:
            return row
        await ui.page.wait_for_timeout(500)
    raise AssertionError(f"{model} {record_id}: {field} vẫn là {row[field]!r}, cần {wanted!r}")


async def return_receipt(data, picking_id):
    """Send a validated receipt's goods back, so a test run leaves stock as it found it."""
    wizard = await data.call("stock.return.picking", "create", [{"picking_id": picking_id}],
        context={"active_id": picking_id, "active_model": "stock.picking", "active_ids": [picking_id]})
    action = await data.call("stock.return.picking", "create_returns", [[wizard]])
    await data.call("stock.picking", "button_validate", [[action["res_id"]]])
    return action["res_id"]


async def clean_test_orders(data, ref):
    """Undo what one test bought, touching only orders that carry its own Vendor Reference.

    An order whose goods were received can no longer be cancelled in Odoo, so it stays
    locked and only its stock effect is undone; anything else is cancelled outright.
    """
    orders = await data.records("purchase.order", [("partner_ref", "=", ref)],
                                ["id", "name", "invoice_ids", "picking_ids"])
    for order in orders:
        bills = await data.call("account.move", "read", [order["invoice_ids"]], fields=["state"]) \
            if order["invoice_ids"] else []
        for bill in bills:
            if bill["state"] == "posted":
                await data._call_tolerate_empty_result("account.move", "button_draft", [[bill["id"]]])
            if bill["state"] != "cancel":
                await data._call_tolerate_empty_result("account.move", "button_cancel", [[bill["id"]]])
        pickings = await data.call("stock.picking", "read", [order["picking_ids"]],
            fields=["state", "picking_type_code"]) if order["picking_ids"] else []
        received = [p["id"] for p in pickings if p["picking_type_code"] == "incoming" and p["state"] == "done"]
        if not received:
            await data.cancel_purchase_orders([order["id"]])
            continue
        returned = {row["return_id"][0] for row in await data.records(
            "stock.picking", [("return_id", "in", received), ("state", "=", "done")], ["return_id"])}
        for picking_id in received:
            if picking_id not in returned:
                await return_receipt(data, picking_id)


@pytest.fixture
async def order_ref(odoo_data):
    """The Vendor Reference this test writes on its orders, and their cleanup afterwards.

    It has to be digits only: a vendor bill made from the order copies this into its Bill
    Number, which CC1 refuses unless it is a number. The leading 8888 marks it as test data.
    """
    ref = "8888" + str(uuid4().int)[:8]
    yield ref
    await clean_test_orders(odoo_data, ref)


async def create_purchase_order(ui, guide, ctx, ref, *, qty=2, taxed=True, document=True):
    await guide.step(ui, "Mở ứng dụng Mua hàng",
                     "Từ màn hình chính chọn ứng dụng \"Purchase\". Danh sách mặc định là các yêu cầu "
                     "báo giá (Requests for Quotation).", document=document)
    await open_purchases(ui)
    await guide.shot(ui)
    await guide.step(ui, "Tạo yêu cầu báo giá",
                     "Bấm \"New\". Ở ô \"Vendor\" chọn nhà cung cấp, ô \"Vendor Reference\" ghi số "
                     "tham chiếu của nhà cung cấp, ô \"Billing Journal\" chọn nhật ký hóa đơn mua.",
                     document=document)
    await ui.click_create()
    await ui.fill_many2one("partner_id", ctx["vendor"])
    await ui.fill_field("partner_ref", ref)
    for field, (_, label) in ctx["contracts"].items():
        if await ui.page.locator(".o_form_view [name='" + field + "']").count():
            await ui.fill_many2one(field, label)
    await guide.shot(ui)
    await guide.step(ui, "Thêm sản phẩm vào đơn",
                     "Ở tab \"Products\" bấm \"Add a product\", chọn sản phẩm, nhập \"Quantity\" và "
                     "\"Unit Price\". Thuế mua mặc định của sản phẩm tự điền vào cột \"Taxes\".",
                     document=document)
    row = await add_order_line(ui)
    product_field = "product_template_id" if await row.locator(
        ".o_field_widget[name=product_template_id]").count() else "product_id"
    await ui.fill_many2one(product_field, ctx["product"], within=row)
    await ui.fill_field("product_qty", qty, within=row)
    await ui.fill_field("price_unit", PRICE, within=row)
    await guide.shot(ui)
    if not taxed:
        await guide.step(ui, "Bỏ thuế trên dòng sản phẩm",
                         "Ở cột \"Taxes\" của dòng, bấm dấu x trên từng thuế để bỏ.")
        tags = row.locator(".o_field_widget[name=taxes_id] .o_delete")
        while await tags.count():
            await tags.first.click()
        await expect(row.locator(".o_field_widget[name=taxes_id] .o_tag")).to_have_count(0)
        await guide.shot(ui)
    await guide.step(ui, "Lưu yêu cầu báo giá",
                     "Bấm biểu tượng lưu (đám mây) cạnh tên đơn. Đơn ở trạng thái \"RFQ\".",
                     document=document)
    await ui.click_save()
    await guide.shot(ui)


async def apply_analytic_distribution(ui, ctx):
    """CC1 refuses to confirm until every purchase line carries a 100% analytic distribution."""
    row = ui.page.locator("[name=order_line] .o_data_row").first
    if not await row.locator(".o_field_widget[name=analytic_distribution]").count():
        return
    accounts = ctx.get("analytic") or {}
    if not accounts:
        pytest.skip("No uniquely named analytic account for the plans CC1 requires on purchases")
    await row.click()
    try:
        await ui.fill_analytic_distribution(
            "analytic_distribution", {column: name for column, (_, name) in accounts.items()}, within=row)
    except (ValueError, PlaywrightTimeoutError):
        # The plan/account pairing CC1 marks mandatory has at times not been selectable on a
        # purchase line; that needs BA confirmation, so this does not guess another account.
        await ui.click_discard()
        pytest.skip("Mandatory purchase analytic account did not resolve to a selectable option")
    await ui.click_save()


def top_dialog(ui):
    """Dialogs stack, and only the last one on screen takes clicks."""
    return ui.page.locator(".modal-dialog:visible").last


async def dialog_text(ui, timeout=2000):
    """Odoo's refusals render client-side a beat after wait.for_all(); poll briefly for one."""
    try:
        await top_dialog(ui).wait_for(state="visible", timeout=timeout)
    except PlaywrightTimeoutError:
        return None
    return " ".join((await top_dialog(ui).inner_text()).split())


async def close_dialog(ui, timeout=10000):
    await top_dialog(ui).get_by_role("button").last.click(timeout=timeout)
    await ui.wait.for_all()


async def dismiss_dialogs(ui, limit=3):
    """Leave no modal open behind a step, whatever shape Odoo answered with."""
    for _ in range(limit):
        if not await ui.page.locator(".modal-dialog:visible").count():
            return
        await ui.page.keyboard.press("Escape")
        await ui.page.wait_for_timeout(400)


async def fail_on_dialog(ui, what):
    message = await dialog_text(ui)
    if message is None:
        return
    await close_dialog(ui)
    raise AssertionError(what + ": " + message[:300])


async def expect_dialog(ui, contains, what):
    """Assert Odoo refuses something, and say so in the message when it does not."""
    message = await dialog_text(ui, timeout=8000)
    assert message is not None, what + ": Odoo không báo lỗi như mong đợi"
    assert contains.casefold() in message.casefold(), (
        what + ": thông báo là " + message[:300])
    return message


async def confirm_order(ui, attempts=20):
    """Confirm, and judge it by the button going away rather than by the screen settling.

    A refusal here can render well after wait.for_all() returns, so a single look for a
    dialog reports "confirmed" on an order that is still a draft.
    """
    confirm = ui.page.locator("button[name=button_confirm]:visible")
    await confirm.first.click()
    await ui.wait.for_all()
    for _ in range(attempts):
        if not await confirm.count():
            return
        message = await dialog_text(ui, timeout=500)
        if message:
            await close_dialog(ui)
            raise AssertionError("Odoo từ chối xác nhận đơn mua: " + message[:300])
        await ui.page.wait_for_timeout(500)
    raise AssertionError("Đơn mua vẫn chưa được xác nhận sau khi bấm Confirm Order")


def expected_amounts(ctx, qty, taxed):
    untaxed = Decimal(qty) * PRICE
    rate = ctx["tax_rate"] if taxed else Decimal(0)
    tax = (untaxed * rate / 100).quantize(Decimal(".01"))
    return {"amount_untaxed": untaxed, "amount_tax": tax, "amount_total": untaxed + tax}


async def assert_displayed(ui, expected, what):
    displayed = await displayed_amounts(ui)
    assert displayed, what + " không hiển thị tổng tiền"
    for field, value in displayed.items():
        assert value == expected[field], (
            f"{what} hiển thị {value} cho {field}, cần {expected[field]}")


async def assert_order(ui, data, ctx, ref, *, qty, taxed, states):
    contracts = ctx["contracts"]
    fields = ["id", "name", "partner_id", "order_line", "state", "amount_untaxed", "amount_tax",
              "amount_total", *contracts]
    rows = await data.records_after_save("purchase.order", [("partner_ref", "=", ref)], fields)
    assert len(rows) == 1, "Cần đúng 1 đơn mua test có Vendor Reference " + ref
    order = rows[0]
    assert order["partner_id"][0] == ctx["vendor_id"]
    states = (states,) if isinstance(states, str) else tuple(states)
    assert order["state"] in states, "Trạng thái " + repr(order["state"]) + ", cần " + repr(states)
    for field, (record_id, _) in contracts.items():
        assert order[field] and order[field][0] == record_id, "Sai " + field + " trên đơn đã lưu"
    lines = await data.call("purchase.order.line", "read", [order["order_line"]],
        fields=["product_id", "product_qty", "price_unit", "taxes_id"])
    assert len(lines) == 1
    line = lines[0]
    assert line["product_id"][0] == ctx["product_id"]
    assert Decimal(str(line["product_qty"])) == Decimal(qty)
    assert Decimal(str(line["price_unit"])) == PRICE
    assert sorted(line["taxes_id"]) == (ctx["tax_ids"] if taxed else [])
    expected = expected_amounts(ctx, qty, taxed)
    for field, value in expected.items():
        assert Decimal(str(order[field])).quantize(Decimal(".01")) == value.quantize(Decimal(".01")), (
            f"{field} đã lưu là {order[field]}, cần {value}")
    await assert_displayed(ui, expected, "Form đơn mua")
    return order


async def test_create_edit_confirm_purchase_order(async_odoo_ui, odoo_data, purchase_ctx, order_ref, guide):
    ui, data, ctx = async_odoo_ui, odoo_data, purchase_ctx
    await create_purchase_order(ui, guide, ctx, order_ref)
    await assert_order(ui, data, ctx, order_ref, qty=2, taxed=True, states="draft")
    await guide.step(ui, "Sửa số lượng",
                     "Bấm vào dòng sản phẩm, sửa \"Quantity\" rồi lưu. Tổng tiền tự tính lại.")
    await ui.page.locator("[name=order_line] .o_data_row").first.click()
    await ui.fill_field("product_qty", 3)
    await ui.click_save()
    await guide.shot(ui)
    await assert_order(ui, data, ctx, order_ref, qty=3, taxed=True, states="draft")
    await guide.step(ui, "Gán phân bổ phân tích",
                     "Bấm vào ô \"Analytic\" của dòng, chọn đủ tài khoản phân tích cho từng nhóm bắt "
                     "buộc (100%) rồi lưu. Thiếu phân bổ thì Odoo không cho xác nhận đơn.")
    await apply_analytic_distribution(ui, ctx)
    await guide.shot(ui)
    await guide.step(ui, "Xác nhận đơn mua",
                     "Bấm \"Confirm Order\". Công ty đang bật tự khóa nên đơn chuyển thẳng sang "
                     "\"Locked\" và có thêm nút nhận hàng.")
    await confirm_order(ui)
    await guide.shot(ui)
    # "to approve" depends on the two-step approval limit; "done" is the company's auto-lock.
    await assert_order(ui, data, ctx, order_ref, qty=3, taxed=True, states=("purchase", "to approve", "done"))


async def test_zero_tax_purchase_order(async_odoo_ui, odoo_data, purchase_ctx, order_ref, guide):
    ui, data, ctx = async_odoo_ui, odoo_data, purchase_ctx
    await create_purchase_order(ui, guide, ctx, order_ref, taxed=False, document=False)
    await guide.step(ui, "Kiểm tra tổng tiền không có thuế",
                     "Sau khi lưu, phần tổng cuối đơn không còn dòng thuế; tổng tiền bằng tiền hàng.")
    await assert_order(ui, data, ctx, order_ref, qty=2, taxed=False, states="draft")
    await guide.shot(ui)


async def test_purchase_order_requires_vendor(async_odoo_ui, guide):
    """Saving an RFQ with no vendor must be refused, not silently accepted."""
    ui = async_odoo_ui
    await open_purchases(ui)
    await guide.step(ui, "Lưu khi chưa chọn nhà cung cấp",
                     "Bấm \"New\" rồi lưu ngay. Odoo báo thiếu thông tin và tô đỏ ô \"Vendor\"; đơn "
                     "không được tạo.")
    await ui.click_create()
    with pytest.raises(ValueError, match="invalid"):
        await ui.click_save()
    await expect(ui.page.locator(".o_field_invalid[name=partner_id]")).to_be_visible()
    await guide.shot(ui)
    await ui.click_discard()


async def test_lock_blocks_line_edit_then_cancel(async_odoo_ui, odoo_data, purchase_ctx, order_ref, guide):
    """A confirmed order that gets locked must refuse line edits until unlocked, then cancel cleanly."""
    ui, data, ctx = async_odoo_ui, odoo_data, purchase_ctx
    await create_purchase_order(ui, guide, ctx, order_ref, document=False)
    await apply_analytic_distribution(ui, ctx)
    await guide.step(ui, "Xác nhận đơn mua", "Bấm \"Confirm Order\".", document=False)
    await confirm_order(ui)
    lock_button = ui.page.locator("button[name=button_lock]:visible").first
    unlock_button = ui.page.locator("button[name=button_unlock]:visible").first
    # Some companies auto-lock (po_lock='lock') as soon as the order confirms, so there is
    # no separate "Lock" click to make here; either way, end up unlocked before cancelling.
    if not await unlock_button.count() and await lock_button.count():
        await guide.step(ui, "Khóa đơn mua", "Bấm \"Lock\" để khóa đơn.")
        await lock_button.click()
        await ui.wait.for_all()
    await guide.step(ui, "Đơn đã khóa",
                     "Đơn ở trạng thái \"Locked\": dòng sản phẩm chỉ xem, không sửa được số lượng.")
    await expect(unlock_button).to_be_visible()
    await expect(ui.page.locator("[name=order_line] .o_data_row").first
        .locator(".o_field_widget[name=product_qty] input")).to_have_count(0)
    await guide.shot(ui)
    await guide.step(ui, "Mở khóa đơn", "Bấm \"Unlock\". Đơn trở về \"Purchase Order\" và các nút "
                     "thao tác hiện lại.")
    await unlock_button.click()
    await ui.wait.for_all()
    await guide.shot(ui)
    await guide.step(ui, "Hủy đơn mua", "Bấm \"Cancel\". Đơn chuyển sang \"Cancelled\".")
    await ui.page.locator("button[name=button_cancel]:visible").first.click()
    await ui.wait.for_all()
    await fail_on_dialog(ui, "Odoo từ chối hủy đơn mua")
    order = await data.records("purchase.order", [("partner_ref", "=", order_ref)], ["id", "state"])
    assert len(order) == 1
    await wait_for_value(ui, data, "purchase.order", order[0]["id"], "state", ("cancel",))
    await guide.shot(ui)


async def test_receive_bill_and_return(async_odoo_ui, odoo_data, purchase_ctx, order_ref, guide):
    """Receive a real stock product, bill it the way this install requires, then send it back."""
    ui, data, ctx = async_odoo_ui, odoo_data, purchase_ctx
    qty = 2
    await create_purchase_order(ui, guide, ctx, order_ref, qty=qty, document=False)
    await apply_analytic_distribution(ui, ctx)
    await guide.step(ui, "Xác nhận đơn mua", "Bấm \"Confirm Order\".", document=False)
    await confirm_order(ui)
    order = await assert_order(ui, data, ctx, order_ref, qty=qty, taxed=True, states=("purchase", "done"))

    await guide.step(ui, "Mở phiếu nhập kho",
                     "Trên đơn đã xác nhận, bấm \"Receive Products\" (hoặc nút \"Receipt\" phía trên). "
                     "Phiếu nhập kho mở ra với số lượng cần nhận bằng số lượng đặt.")
    await ui.page.locator("button[name=action_view_picking]:visible").first.click()
    await ui.wait.for_all()
    await expect(ui.page.locator("button[name=button_validate]:visible").first).to_be_visible()
    await guide.shot(ui)
    pickings = await data.records("stock.picking", [("purchase_id", "=", order["id"]),
        ("picking_type_code", "=", "incoming")], ["id", "name", "state", "move_ids"])
    assert len(pickings) == 1, "Đơn mua cần đúng 1 phiếu nhập kho"
    receipt = pickings[0]
    moves = await data.call("stock.move", "read", [receipt["move_ids"]], fields=["product_id", "product_uom_qty"])
    assert [(m["product_id"][0], Decimal(str(m["product_uom_qty"]))) for m in moves] == \
        [(ctx["product_id"], Decimal(qty))]

    await guide.step(ui, "Xác nhận nhận hàng",
                     "Kiểm tra cột \"Quantity\" đúng số hàng thực nhận rồi bấm \"Validate\". Phiếu "
                     "chuyển sang \"Done\", hàng được cộng vào kho.")
    await ui.page.locator("button[name=button_validate]:visible").first.click()
    await ui.wait.for_all()
    await fail_on_dialog(ui, "Odoo từ chối xác nhận phiếu nhập")
    await wait_for_value(ui, data, "stock.picking", receipt["id"], "state", ("done",))
    await guide.shot(ui)
    await wait_for_value(ui, data, "purchase.order", order["id"], "receipt_status", ("full",))
    line = (await data.call("purchase.order.line", "read", [order["order_line"]], fields=["qty_received"]))[0]
    assert Decimal(str(line["qty_received"])) == Decimal(qty)

    await open_record(ui, "purchase.order", order["id"])
    await guide.step(ui, "Hàng hóa không lập hóa đơn thẳng từ đơn mua",
                     "Bấm \"Create Bill\" trên đơn mua hàng hóa, hệ thống từ chối và chỉ sang lập hóa "
                     "đơn từ phiếu nhập (\"Create Bill from Receipts\"). Hóa đơn mua hàng hóa đi theo "
                     "quy trình Vendor Inbound Bill riêng, không nằm trong phạm vi tài liệu này.")
    await ui.page.locator("button[name=action_create_invoice]:visible").first.click()
    await ui.wait.for_all()
    await expect_dialog(ui, "Create Bill from Receipts", "Lập hóa đơn từ đơn mua hàng hóa")
    await guide.shot(ui)
    await close_dialog(ui)
    assert not await bills_of(ui, data, order["id"], attempts=2), "Không được tạo ra hóa đơn nào"

    await guide.step(ui, "Lập hóa đơn từ phiếu nhập",
                     "Bấm \"Create Bill From Receipts\". Hộp thoại \"Create Invoices from Transfers\" "
                     "liệt kê đơn mua kèm tổng tiền và điền sẵn \"Invoice Date\". Ở ô \"Transfers\" "
                     "phải chọn phiếu nhập muốn lập hóa đơn, nếu bỏ trống hệ thống báo \"Select at "
                     "least one transfer or return\". Chọn xong bấm \"Create Invoices\".")
    await ui.page.locator("button[name=action_open_picking_invoice_wizard]:visible").first.click()
    wizard = top_dialog(ui)
    await wizard.wait_for(state="visible")
    await ui.fill_many2one("picking_ids", receipt["name"], within=wizard)
    await guide.shot(ui)
    await wizard.locator("button[name=action_create_invoices]").first.click()
    await ui.wait.for_all()
    # Judge this by whether a bill exists, not by what is on screen: this step can answer with
    # the new bill in a dialog, with a refusal, or with nothing at all.
    bill_ids = await bills_of(ui, data, order["id"])
    if not bill_ids:
        message = await dialog_text(ui)
        raise AssertionError("Không lập được hóa đơn từ phiếu nhập" + (": " + message[:300] if message else ""))
    await dismiss_dialogs(ui)
    assert len(bill_ids) == 1, "Đơn mua cần đúng 1 hóa đơn sau khi lập"
    bill = (await data.call("account.move", "read", [bill_ids], fields=[
        "move_type", "state", "partner_id", "journal_id", "invoice_line_ids",
        "amount_untaxed", "amount_tax", "amount_total"]))[0]
    assert bill["move_type"] == "in_invoice" and bill["state"] == "draft"
    assert bill["partner_id"][0] == ctx["vendor_id"]
    if "journal_id" in ctx["contracts"]:
        assert bill["journal_id"][0] == ctx["contracts"]["journal_id"][0], (
            "Hóa đơn dùng nhật ký " + bill["journal_id"][1] + ", không phải Billing Journal của đơn")
    bill_lines = [row for row in await data.call("account.move.line", "read", [bill["invoice_line_ids"]],
        fields=["display_type", "product_id", "quantity", "price_unit", "tax_ids"])
        if row["display_type"] == "product"]
    assert len(bill_lines) == 1
    assert bill_lines[0]["product_id"][0] == ctx["product_id"]
    assert Decimal(str(bill_lines[0]["quantity"])) == Decimal(qty)
    assert Decimal(str(bill_lines[0]["price_unit"])) == PRICE
    assert sorted(bill_lines[0]["tax_ids"]) == ctx["tax_ids"]
    for field, value in expected_amounts(ctx, qty, taxed=True).items():
        assert Decimal(str(bill[field])).quantize(Decimal(".01")) == value, (
            f"Hóa đơn {field} là {bill[field]}, cần {value}")

    await open_record(ui, "account.move", bill_ids[0])
    await guide.step(ui, "Kiểm tra và hủy hóa đơn nháp",
                     "Hóa đơn ở trạng thái \"Draft\" với đúng sản phẩm, số lượng đã nhận và tiền thuế. "
                     "Hóa đơn lập sai khi chưa ghi sổ thì hủy bằng \"Cancel\" trong menu \"Action\" "
                     "hoặc nút \"Cancel Entry\".")
    await guide.shot(ui)
    await data._call_tolerate_empty_result("account.move", "button_cancel", [[bill_ids[0]]])
    await wait_for_value(ui, data, "account.move", bill_ids[0], "state", ("cancel",))

    await open_record(ui, "stock.picking", receipt["id"])
    await guide.step(ui, "Trả hàng cho nhà cung cấp",
                     "Mở phiếu nhập đã hoàn tất, bấm \"Return\". Hộp thoại hiện sẵn sản phẩm và số "
                     "lượng có thể trả; kiểm tra rồi bấm \"Return\".")
    await ui.page.locator(".o_form_view .o_statusbar_buttons").get_by_role(
        "button", name="Return", exact=True).click()
    dialog = ui.page.locator(".modal-dialog:visible").first
    await dialog.wait_for(state="visible")
    await guide.shot(ui)
    await dialog.locator("button[name=create_returns], button[name=action_create_returns]").first.click()
    await ui.wait.for_all()
    returns = await data.records_after_save("stock.picking", [("return_id", "=", receipt["id"])], ["id"])
    assert len(returns) == 1, "Cần đúng 1 phiếu trả hàng"
    await guide.step(ui, "Xác nhận phiếu trả hàng",
                     "Trên phiếu trả hàng vừa tạo, bấm \"Validate\". Hàng được xuất trả, tồn kho về như "
                     "trước khi nhận.")
    await expect(ui.page.locator("button[name=button_validate]:visible").first).to_be_visible()
    await ui.page.locator("button[name=button_validate]:visible").first.click()
    await ui.wait.for_all()
    await fail_on_dialog(ui, "Odoo từ chối xác nhận phiếu trả hàng")
    await wait_for_value(ui, data, "stock.picking", returns[0]["id"], "state", ("done",))
    await guide.shot(ui)
    returned = await data.records("stock.move", [("picking_id", "=", returns[0]["id"])],
                                  ["product_id", "quantity"])
    assert [(m["product_id"][0], Decimal(str(m["quantity"]))) for m in returned] == \
        [(ctx["product_id"], Decimal(qty))]


async def bills_of(ui, data, order_id, attempts=20):
    for _ in range(attempts):
        row = (await data.call("purchase.order", "read", [[order_id]], fields=["invoice_ids"]))[0]
        if row["invoice_ids"]:
            return row["invoice_ids"]
        await ui.page.wait_for_timeout(500)
    return []


async def xmlid(data, module, name):
    rows = await data.call("ir.model.data", "search_read",
                           [[("module", "=", module), ("name", "=", name)]], fields=["res_id"], limit=1)
    assert rows, "Missing Odoo record " + module + "." + name
    return rows[0]["res_id"]


@pytest.fixture
async def readonly_purchase_login(odoo_data):
    """The read-only account this case signs in as.

    Normally ODOO_READONLY_USER/ODOO_READONLY_PASSWORD name an existing account. Only when
    ODOO_ALLOW_TEMP_USER=true does the test create a throwaway user and group and delete
    them again: never create logins on a shared database without being asked to.
    """
    settings = Settings.load()
    if settings.readonly_user:
        return settings.readonly_user, settings.readonly_password
    if not settings.allow_temp_user:
        pytest.skip("Set ODOO_READONLY_USER/PASSWORD, or ODOO_ALLOW_TEMP_USER=true to create one")
    data = odoo_data
    if not await data.call("res.users", "check_access_rights", ["create"], raise_exception=False):
        pytest.skip("This account may not create the temporary read-only user")
    employees = await xmlid(data, "base", "group_user")
    group_id = await data.create("res.groups", {"name": data.token + "-readonly-purchase",
                                                "implied_ids": [(6, 0, [employees])]})
    model = await data.call("ir.model", "search_read", [[("model", "=", "purchase.order")]],
                            fields=["id"], limit=1)
    await data.create("ir.model.access", {"name": data.token + "-purchase-order-read",
        "model_id": model[0]["id"], "group_id": group_id,
        "perm_read": True, "perm_write": False, "perm_create": False, "perm_unlink": False})
    login = data.token.lower() + "-po@example.invalid"
    password = uuid4().hex
    await data.create("res.users", {"name": data.token + "-readonly-po", "login": login,
                                    "password": password, "groups_id": [(6, 0, [employees, group_id])]},
                      context={"no_reset_password": True})
    return login, password


@pytest.mark.permissions
async def test_readonly_user_cannot_create_purchase_order(async_browser, browser_context_args,
                                                           odoo_config, odoo_data, purchase_ctx,
                                                           readonly_purchase_login, order_ref, guide):
    username, password = readonly_purchase_login
    if not password:
        pytest.skip("ODOO_READONLY_USER is set without ODOO_READONLY_PASSWORD")
    context = await async_browser.new_context(**browser_context_args)
    ui = AsyncOdooUI(await context.new_page(), odoo_config.base_url, odoo_config.version)
    readonly_data = OdooData(ui)
    try:
        await ui.login(username, password, odoo_config.database)
        assert await readonly_data.call("purchase.order", "check_access_rights", ["read"], raise_exception=False)
        assert not await readonly_data.call("purchase.order", "check_access_rights", ["create"],
                                            raise_exception=False)
        await guide.step(ui, "Người dùng chỉ đọc mở Mua hàng",
                         "Đăng nhập bằng tài khoản chỉ có quyền xem: danh sách vẫn hiện nhưng không có "
                         "nút \"New\".")
        await open_purchases(ui)
        await expect(ui.page.locator(ui.selectors.get("button_create"))).to_have_count(0)
        await guide.shot(ui)
        with pytest.raises(OdooRPCError) as rejected:
            await readonly_data.call("purchase.order", "create",
                                     [{"partner_id": purchase_ctx["vendor_id"], "partner_ref": order_ref}])
        assert rejected.value.odoo_name.endswith("AccessError")
        assert await odoo_data.call("purchase.order", "search_count",
                                    [[("partner_ref", "=", order_ref)]]) == 0
    finally:
        await context.close()
