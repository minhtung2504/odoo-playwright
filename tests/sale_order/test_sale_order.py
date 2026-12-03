"""Live sales flow with persisted values, tax, confirmation and role checks.

Run it directly to watch it in Edge:  python tests/sale_order/test_sale_order.py
Each step shows a progress panel in the browser; screenshots and the Word guide go to
tests/sale_order/results/.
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
from playwright.async_api import expect

from odoo_playwright.configuration import Settings
from odoo_playwright.testing.guide import GuideBook, GuideSpec, outcome_of
from odoo_playwright.testing.support import (
    OdooData,
    OdooRPCError,
    add_order_line,
    displayed_amounts,
    mandatory_analytic_accounts,
    open_sales,
    unambiguous_record,
)
from odoo_playwright.ui_async import AsyncOdooUI

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: nhà thầu phụ lập báo giá / đơn bán dịch vụ thi công cho chủ đầu tư.
#
# --- 1. MASTER DATA --------------------------------------------------------------------
# Bộ test tự tạo các bản ghi dưới đây trước khi chạy và xoá lại sau khi chạy xong.
# Tên thực tế trên Odoo = "<PWTEST-xxxxxxxxxxxx> " + name; tiền tố giúp nhận biết dữ liệu
# test và không lẫn với dữ liệu thật.

# Khách hàng (res.partner)
CUSTOMER = {"name": "Công ty CP Đầu tư Xây dựng An Phú", "customer_rank": 1}

# Thuế bán ra (account.tax): thuế GTGT 10%, giá bán chưa gồm thuế
TAX = {"name": "Thuế GTGT bán ra 10%", "amount": 10, "amount_type": "percent",
       "type_tax_use": "sale", "price_include": False}

# Nhóm sản phẩm (product.category)
PRODUCT_CATEGORY = {"name": "Dịch vụ thi công xây dựng"}

# Sản phẩm bán (product.template). Đơn vị tính ghi trong tên vì đơn vị "m²" có thể chưa có
# trên database; Odoo dùng đơn vị mặc định "Units".
# Database này chỉ chấp nhận loại "service" (Dịch vụ) hoặc "product" (Lưu kho); loại
# "consu" (Tiêu hao) bị chặn. Dùng "service" để xác nhận đơn không sinh phiếu xuất kho.
PRODUCT = {"name": "Thi công lát gạch nền (m²)",
           "default_code": "TC-LATNEN",         # mã hàng; tiền tố PWTEST- được ghép tự động
           "detailed_type": "service",          # dịch vụ thi công
           "list_price": Decimal("120000"),     # đơn giá 120.000 đ/m², chưa gồm VAT
           "sale_ok": True, "purchase_ok": False}

# Loại đơn hàng (sale.order.type): chỉ tạo khi database có trường "Loại đơn hàng" (CC1)
CONTRACT_TYPE = {"name": "Hợp đồng thi công", "order_type": "other"}

# Nhóm quyền "chỉ xem đơn bán": chỉ tạo khi ODOO_ALLOW_TEMP_USER=true và chưa khai báo
# ODOO_READONLY_USER (xem fixture readonly_sales_login)
READONLY_GROUP = {"name": "Bán hàng - chỉ xem", "model": "sale.order",
                  "perm_read": True, "perm_write": False, "perm_create": False, "perm_unlink": False}

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ---------------------------------------------------------
# qty / qty_edited      : khối lượng (m²) khi lập báo giá / sau khi sửa
# apply_tax             : True = sản phẩm chịu thuế GTGT ở trên, False = không chịu thuế
# state_after_save      : trạng thái mong đợi sau khi lưu ("draft" = Báo giá)
# state_after_confirm   : trạng thái mong đợi sau khi xác nhận ("sale" = Đơn bán)
CASE_DATA = {
    # Báo giá lát nền 200 m², chủ đầu tư bổ sung khối lượng lên 250 m² rồi chốt đơn.
    # Lúc lưu: 200 x 120.000 = 24.000.000 đ; VAT 10% = 2.400.000 đ; tổng 26.400.000 đ.
    # Sau sửa: 250 x 120.000 = 30.000.000 đ; VAT 10% = 3.000.000 đ; tổng 33.000.000 đ.
    "test_create_edit_confirm_sale_order": {
        "qty": 200, "qty_edited": 250, "apply_tax": True,
        "state_after_save": "draft", "state_after_confirm": "sale"},
    # Dịch vụ không chịu thuế GTGT: tổng tiền = tiền hàng = 200 x 120.000 = 24.000.000 đ.
    "test_zero_tax_sale_order": {
        "qty": 200, "apply_tax": False, "state_after_save": "draft"},
    # Lưu báo giá khi chưa chọn khách hàng: Odoo phải báo lỗi và tô đỏ ô này.
    "test_sale_order_requires_customer": {
        "expected_error": "invalid", "invalid_field": "partner_id"},
    # Người dùng chỉ có quyền xem: tạo đơn qua RPC phải bị từ chối với lỗi này.
    "test_readonly_user_cannot_create_order": {
        "expected_error": "AccessError"},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ----
_MAIN = CASE_DATA["test_create_edit_confirm_sale_order"]
CASES = {
    "test_create_edit_confirm_sale_order": (
        "Tạo, sửa và xác nhận đơn bán",
        f"Lập báo giá \"{PRODUCT['name']}\" cho chủ đầu tư, tăng khối lượng từ {_MAIN['qty']} "
        f"lên {_MAIN['qty_edited']} m², gán phân bổ phân tích rồi xác nhận thành đơn bán hàng. "
        "Tiền hàng, tiền thuế và tổng tiền phải khớp ở mọi bước."),
    "test_zero_tax_sale_order": (
        "Đơn bán không áp thuế",
        "Dịch vụ không chịu thuế GTGT thì tiền thuế bằng 0 và tổng tiền bằng tiền hàng. "
        "Các bước lập báo giá giống mục 1."),
    "test_sale_order_requires_customer": (
        "Bắt buộc chọn khách hàng",
        "Không lưu được báo giá khi chưa chọn khách hàng."),
    "test_readonly_user_cannot_create_order": (
        "Phân quyền chỉ đọc",
        "Người dùng chỉ có quyền xem thì không thấy nút tạo và không tạo được đơn bán."),
}

# The steps each test walks, in order, so the browser panel can show what runs next as well
# as what runs now. A step a run legitimately passes over is crossed out rather than missing,
# and a title that is not declared here still shows up, with a warning, instead of breaking
# the panel.
CREATE_STEPS = ["Mở ứng dụng Bán hàng", "Tạo báo giá", "Thêm sản phẩm vào báo giá", "Lưu báo giá"]

FLOWS = {
    "test_create_edit_confirm_sale_order": [
        *CREATE_STEPS, "Sửa số lượng", "Gán phân bổ phân tích", "Xác nhận đơn bán"],
    "test_zero_tax_sale_order": [
        *CREATE_STEPS, "Kiểm tra tổng tiền không có thuế"],
    "test_sale_order_requires_customer": [
        "Lưu khi chưa chọn khách hàng"],
    "test_readonly_user_cannot_create_order": [
        "Người dùng chỉ đọc mở Bán hàng"],
}

# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

# Headed runs pause on every step, so the default 120 s per test is too short.
pytestmark = [pytest.mark.integration, pytest.mark.timeout(600)]

PRICE = PRODUCT["list_price"]
TAX_RATE = TAX["amount"]

CONTRACT_FIELDS = ("contract_type_id", "contract_project_id", "journal_id")

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Bán hàng",
    subject="đơn bán hàng (sale.order)",
    stem="HuongDan_BanHang_sale_order",
    cases=CASES,
    flows=FLOWS,
    notes=("Dữ liệu dùng để chụp do bộ test tự tạo trước mỗi lần chạy và xoá lại sau khi chạy "
           f"xong: khách hàng \"{CUSTOMER['name']}\", sản phẩm \"{PRODUCT['name']}\" "
           f"(đơn giá {PRICE:,.0f} đ, chưa gồm thuế) và \"{TAX['name']}\", tên đều mang tiền "
           "tố PWTEST-. Vì vậy ảnh chụp không động đến dữ liệu thật của người dùng.",),
)


def named(data, record):
    """The values to create `record` with, its name prefixed by this run's cleanup token."""
    return {**record, "name": data.token + " " + record["name"]}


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


async def contract_requirements(data):
    """CC1 makes Loại đơn hàng/Dự án/Sổ nhật ký required on quotations; stock Odoo has none of them."""
    present = await data.call("sale.order", "fields_get", [list(CONTRACT_FIELDS)], attributes=["relation"])
    required = {}
    if "contract_type_id" in present:
        values = named(data, CONTRACT_TYPE)
        required["contract_type_id"] = (await data.create("sale.order.type", values), values["name"])
    analytic = None
    if "contract_project_id" in present:
        required["contract_project_id"] = await unambiguous_record(
            data, "project.project", label="Dự án", wanted=Settings.load().test_project)
        analytic = await mandatory_analytic_accounts(data, "sale_order")
    if "journal_id" in present:
        required["journal_id"] = await unambiguous_record(
            data, "account.journal", label="Sổ nhật ký hoá đơn", wanted=Settings.load().test_journal,
            extra_domain=[("type", "=", "sale")])
    return required, analytic


@pytest.fixture
async def sale_seed(odoo_data):
    data = odoo_data
    customer = named(data, CUSTOMER)
    partner_id = await data.create("res.partner", customer)
    tax_id = await data.create("account.tax", named(data, TAX))
    category_id = await data.create("product.category", named(data, PRODUCT_CATEGORY))
    product = named(data, PRODUCT)
    template_id = await data.create("product.template", {**product,
        "default_code": data.token + "-" + PRODUCT["default_code"], "categ_id": category_id,
        "list_price": float(PRODUCT["list_price"]),
        "taxes_id": [(6, 0, [tax_id])], "supplier_taxes_id": [(6, 0, [])]})
    templates = await data.call("product.template", "read", [[template_id]], fields=["product_variant_id"])
    product_id = templates[0]["product_variant_id"][0]
    contracts, analytic = await contract_requirements(data)
    data.register_sale_orders(partner_id)
    return dict(customer=customer["name"], partner_id=partner_id, product=product["name"],
                product_id=product_id, tax_id=tax_id, contracts=contracts, analytic=analytic)


async def create_sale_order(ui, guide, seed, qty, price=PRICE, *, document=True):
    await guide.step(ui, "Mở ứng dụng Bán hàng",
                     "Từ màn hình chính chọn ứng dụng \"Sales\". Danh sách mặc định là các báo giá "
                     "(Quotations).", document=document)
    await open_sales(ui)
    await guide.shot(ui)
    await guide.step(ui, "Tạo báo giá",
                     "Bấm \"New\". Ở ô \"Customer\" chọn khách hàng, rồi điền các ô bắt buộc của "
                     "công ty: \"Loại đơn hàng\", \"Dự án\" và \"Sổ nhật ký hoá đơn\".",
                     document=document)
    await ui.click_create()
    await ui.fill_many2one("partner_id", seed["customer"])
    for field, (_, label) in seed.get("contracts", {}).items():
        if await ui.page.locator(".o_form_view [name='" + field + "']").count():
            await ui.fill_many2one(field, label)
    await guide.shot(ui)
    await guide.step(ui, "Thêm sản phẩm vào báo giá",
                     "Ở tab \"Order Lines\" bấm \"Add a product\", chọn sản phẩm, nhập "
                     "\"Quantity\" và \"Unit Price\". Thuế bán mặc định của sản phẩm tự điền vào "
                     "cột \"Taxes\".", document=document)
    row = await add_order_line(ui)
    product_field = "product_template_id" if await row.locator(
        ".o_field_widget[name=product_template_id]").count() else "product_id"
    await ui.fill_many2one(product_field, seed["product"], within=row)
    await ui.fill_field("product_uom_qty", qty, within=row)
    await ui.fill_field("price_unit", price, within=row)
    await guide.shot(ui)
    await guide.step(ui, "Lưu báo giá",
                     "Bấm biểu tượng lưu (đám mây) cạnh tên báo giá. Đơn ở trạng thái "
                     "\"Quotation\".", document=document)
    await ui.click_save()
    await guide.shot(ui)


async def apply_analytic_distribution(ui, seed):
    """CC1 refuses to confirm until every line carries a 100% analytic distribution."""
    row = ui.page.locator("[name=order_line] .o_data_row").first
    if not await row.locator(".o_field_widget[name=analytic_distribution]").count():
        return
    accounts = seed.get("analytic") or {}
    if not accounts:
        pytest.skip("No uniquely named analytic account for the plans CC1 requires on sales")
    await row.click()
    # Each popup column holds one analytic plan and is named after that plan's id.
    await ui.fill_analytic_distribution(
        "analytic_distribution", {column: name for column, (_, name) in accounts.items()}, within=row)
    await ui.click_save()
    await wait_until_saved(ui)


async def wait_until_saved(ui, timeout=20000):
    """Editing a saved line recomputes totals, so the save can still be in flight after the
    click returns; reading the order over RPC then sees the old values. Odoo hides the Save
    button once the record is written."""
    await expect(ui.page.locator(".o_form_button_save:visible")).to_have_count(0, timeout=timeout)


async def confirm_order(ui, timeout=10000):
    """Confirm, turning Odoo's refusal dialog into a readable failure."""
    confirm = ui.page.locator("button[name=action_confirm]:visible")
    await confirm.first.click()
    dialog = ui.page.locator(".modal-dialog:visible")
    # Confirming runs server-side for a while: wait until the button is gone (the order moved
    # on) or Odoo opened a dialog, so the RPC check below does not read the order too early.
    for _ in range(timeout // 250):
        await ui.wait.for_all()
        if not await confirm.count() or await dialog.count():
            break
        await ui.page.wait_for_timeout(250)
    if await dialog.count():
        message = " ".join((await dialog.first.inner_text()).split())
        await dialog.first.get_by_role("button").last.click(timeout=timeout)
        raise AssertionError("Odoo refused to confirm the order: " + message[:300])


async def assert_order(ui, data, seed, *, qty, tax_rate, state):
    contracts = seed.get("contracts", {})
    rows = await data.records_after_save("sale.order", [("partner_id", "=", seed["partner_id"])],
        ["id", "partner_id", "order_line", "state", "amount_untaxed", "amount_tax", "amount_total",
         *contracts])
    assert len(rows) == 1, "Expected exactly one test sales order"
    order = rows[0]
    assert order["partner_id"][0] == seed["partner_id"]
    assert order["state"] == state
    for field, (record_id, _) in contracts.items():
        assert order[field] and order[field][0] == record_id, "Wrong " + field + " on the saved order"
    lines = await data.call("sale.order.line", "read", [order["order_line"]],
        fields=["product_id", "product_uom_qty", "price_unit", "tax_id", "discount"])
    assert len(lines) == 1
    line = lines[0]
    assert line["product_id"][0] == seed["product_id"]
    assert Decimal(str(line["product_uom_qty"])) == Decimal(qty)
    assert Decimal(str(line["price_unit"])) == PRICE
    assert line["discount"] == 0
    assert line["tax_id"] == ([seed["tax_id"]] if tax_rate else [])
    untaxed = Decimal(qty) * PRICE
    tax = (untaxed * Decimal(tax_rate) / 100).quantize(Decimal(".01"))
    displayed = await displayed_amounts(ui)
    for field, expected in (("amount_untaxed", untaxed), ("amount_tax", tax), ("amount_total", untaxed + tax)):
        assert Decimal(str(order[field])).quantize(Decimal(".01")) == expected.quantize(Decimal(".01"))
        assert field in displayed, "The quotation form does not show " + field
        assert displayed[field] == expected, (
            "Form shows " + str(displayed[field]) + " for " + field + ", expected " + str(expected))
    if data.recorder:
        await data.recorder.capture(ui, "Đối chiếu đơn đã lưu: " + state, order=order, lines=lines, expected={"qty": qty, "untaxed": str(untaxed), "tax": str(tax), "total": str(untaxed + tax)})
    return order


async def test_create_edit_confirm_sale_order(async_odoo_ui, odoo_data, sale_seed, guide):
    ui, data, seed = async_odoo_ui, odoo_data, sale_seed
    case = CASE_DATA["test_create_edit_confirm_sale_order"]
    tax_rate = TAX_RATE if case["apply_tax"] else 0
    await create_sale_order(ui, guide, seed, case["qty"])
    await assert_order(ui, data, seed, qty=case["qty"], tax_rate=tax_rate, state=case["state_after_save"])
    await guide.step(ui, "Sửa số lượng",
                     "Bấm vào dòng sản phẩm, sửa \"Quantity\" rồi lưu. Tổng tiền tự tính lại.")
    await ui.page.locator("[name=order_line] .o_data_row").first.click()
    await ui.fill_field("product_uom_qty", case["qty_edited"])
    await ui.click_save()
    await wait_until_saved(ui)
    await guide.shot(ui)
    await assert_order(ui, data, seed, qty=case["qty_edited"], tax_rate=tax_rate,
                       state=case["state_after_save"])
    await guide.step(ui, "Gán phân bổ phân tích",
                     "Bấm vào ô \"Analytic\" của dòng, chọn đủ tài khoản phân tích cho từng nhóm "
                     "bắt buộc (100%) rồi lưu. Thiếu phân bổ thì Odoo không cho xác nhận đơn.")
    await apply_analytic_distribution(ui, seed)
    await guide.shot(ui)
    await guide.step(ui, "Xác nhận đơn bán",
                     "Bấm \"Confirm\". Báo giá chuyển sang trạng thái \"Sales Order\" và không sửa "
                     "được tự do như lúc còn là báo giá.")
    await confirm_order(ui)
    await guide.shot(ui)
    await assert_order(ui, data, seed, qty=case["qty_edited"], tax_rate=tax_rate,
                       state=case["state_after_confirm"])


async def test_zero_tax_sale_order(async_odoo_ui, odoo_data, sale_seed, guide):
    ui, data, seed = async_odoo_ui, odoo_data, sale_seed
    case = CASE_DATA["test_zero_tax_sale_order"]
    tax_rate = TAX_RATE if case["apply_tax"] else 0
    if not case["apply_tax"]:
        await data.call("product.product", "write", [[seed["product_id"]], {"taxes_id": [(6, 0, [])]}])
    await create_sale_order(ui, guide, seed, case["qty"], document=False)
    await guide.step(ui, "Kiểm tra tổng tiền không có thuế",
                     "Sau khi lưu, phần tổng cuối báo giá không còn dòng thuế; tổng tiền bằng tiền "
                     "hàng. Các bước lập báo giá giống mục 1.")
    await assert_order(ui, data, seed, qty=case["qty"], tax_rate=tax_rate, state=case["state_after_save"])
    await guide.shot(ui)


async def test_sale_order_requires_customer(async_odoo_ui, odoo_data, guide):
    """Saving a quotation with no customer must be refused, not silently accepted."""
    ui = async_odoo_ui
    case = CASE_DATA["test_sale_order_requires_customer"]
    await open_sales(ui)
    await guide.step(ui, "Lưu khi chưa chọn khách hàng",
                     "Bấm \"New\" rồi lưu ngay. Odoo báo thiếu thông tin và tô đỏ ô \"Customer\"; "
                     "báo giá không được tạo.")
    await ui.click_create()
    with pytest.raises(ValueError, match=case["expected_error"]):
        await ui.click_save()
    await expect(ui.page.locator(".o_field_invalid[name=" + case["invalid_field"] + "]")).to_be_visible()
    await guide.shot(ui)
    await ui.click_discard()


async def xmlid(data, module, name):
    rows = await data.call("ir.model.data", "search_read",
                           [[("module", "=", module), ("name", "=", name)]], fields=["res_id"], limit=1)
    assert rows, "Missing Odoo record " + module + "." + name
    return rows[0]["res_id"]


@pytest.fixture
async def readonly_sales_login(odoo_data):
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
    group_id = await data.create("res.groups", {"name": data.token + " " + READONLY_GROUP["name"],
                                                "implied_ids": [(6, 0, [employees])]})
    model = await data.call("ir.model", "search_read", [[("model", "=", READONLY_GROUP["model"])]],
                            fields=["id"], limit=1)
    rights = {key: value for key, value in READONLY_GROUP.items() if key.startswith("perm_")}
    await data.create("ir.model.access", {"name": data.token + "-sale-order-read",
        "model_id": model[0]["id"], "group_id": group_id, **rights})
    login = data.token.lower() + "@example.invalid"
    password = uuid4().hex
    await data.create("res.users", {"name": data.token + "-readonly", "login": login,
                                    "password": password, "groups_id": [(6, 0, [employees, group_id])]},
                      context={"no_reset_password": True})
    return login, password


@pytest.mark.permissions
async def test_readonly_user_cannot_create_order(async_browser, browser_context_args,
                                                 odoo_config, odoo_data, sale_seed,
                                                 readonly_sales_login, guide):
    case = CASE_DATA["test_readonly_user_cannot_create_order"]
    username, password = readonly_sales_login
    if not password:
        pytest.skip("ODOO_READONLY_USER is set without ODOO_READONLY_PASSWORD")
    context = await async_browser.new_context(**browser_context_args)
    ui = AsyncOdooUI(await context.new_page(), odoo_config.base_url, odoo_config.version)
    readonly_data = OdooData(ui)
    try:
        await ui.login(username, password, odoo_config.database)
        assert await readonly_data.call("sale.order", "check_access_rights", ["read"], raise_exception=False)
        assert not await readonly_data.call("sale.order", "check_access_rights", ["create"], raise_exception=False)
        await guide.step(ui, "Người dùng chỉ đọc mở Bán hàng",
                         "Đăng nhập bằng tài khoản chỉ có quyền xem: danh sách vẫn hiện nhưng "
                         "không có nút \"New\".")
        await open_sales(ui)
        await expect(ui.page.locator(ui.selectors.get("button_create"))).to_have_count(0)
        await guide.shot(ui)
        with pytest.raises(OdooRPCError) as rejected:
            await readonly_data.call("sale.order", "create", [{"partner_id": sale_seed["partner_id"]}])
        assert rejected.value.odoo_name.endswith(case["expected_error"])
        assert await odoo_data.call("sale.order", "search_count", [[("partner_id", "=", sale_seed["partner_id"])]]) == 0
    finally:
        await context.close()
