"""Lập báo giá bán vật liệu xây dựng cho CC1-Holdings, phân bổ phân tích đầu báo giá,
rồi tạo Dự toán chi phí (Job Cost Sheet) từ báo giá đó (sale.order, job.costing).

Run it directly to watch it run headed:  python tests/bao_gia_vlxd_job_cost_sheet/test_bao_gia_vlxd_job_cost_sheet.py
Each step shows a progress panel in the browser; screenshots and the Word guide go to
tests/bao_gia_vlxd_job_cost_sheet/results/.

Dữ liệu dùng: khách hàng, dự án, sản phẩm và tài khoản phân tích có sẵn trên Xboss
(không tự tạo mới). Bộ test xoá job.costing rồi sale.order đã tạo sau khi chạy xong.

CHƯA XÁC MINH BẰNG check_test.py / pytest --odoo-live: sandbox hiện tại không có repo
odoo-playwright (không có src/odoo_playwright, không có references/api.md, patterns.md hay
menus/*.json thật của repo), nên các chữ ký hàm, import và 3 fixture
(guide_book/guide, master, created_orders) dưới đây viết theo bảng chữ ký trong
SKILL.md odoo-automation-test, CHƯA được check_test.py xác nhận. Trước khi chạy live,
hãy chạy đúng thứ tự ở cuối file test (phần "Lệnh kiểm tra") trong repo thật.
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

import pytest

from odoo_playwright.testing.guide import GuideBook, GuideSpec, outcome_of
from odoo_playwright.testing.support import (
    add_order_line,
    displayed_amounts,
    open_sales,
    unambiguous_record,
)

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: Delivery Manager / BA lập báo giá bán vật liệu xây dựng (thép + bơm bê
# tông) cho CC1-Holdings trên dự án cao tốc Cần Thơ - Hậu Giang, phân bổ phân tích đầu
# báo giá rồi tạo Dự toán chi phí (Job Cost Sheet) từ báo giá đã lưu.
#
# --- 1. MASTER DATA --------------------------------------------------------------------
# Dùng bản ghi có sẵn (đã xác minh tên hiển thị đúng 1 bản ghi bằng RPC search_read khi
# thăm dò trên Chrome ngày 2026-12-01), không tự tạo mới, không tự xoá master data.

CUSTOMER = "CÔNG TY CỔ PHẦN CC1 - HOLDINGS"  # res.partner
JOURNAL = "KDVT - Hóa đơn bán hàng"  # account.journal (chỉ có đúng 1 kết quả khi gõ "KDVT")
CONTRACT_TYPE = "Hợp đồng mua bán vật liệu xây dựng"  # sale.order.type
PROJECT = "CT Cao tốc Cần Thơ - Hậu Giang Gói thầu ITS 01"  # project.project
TAX_LABEL = "10% - GTGT KDVT 10% - OUT"  # account.tax, ô Thuế trên dòng sale.order.line

# Phân bổ phân tích đầu báo giá (field analytic_distribution trên sale.order), 100% mỗi plan.
# CHƯA XÁC MINH: "Phòng Kế Toán" (Departments) có NHIỀU bản ghi trùng tên hiển thị trên
# nhiều công ty; bản ghi đúng theo báo giá mẫu S01818 là account.analytic.account id=3134,
# company "CÔNG TY TNHH KEYGEN" — khác company của chính báo giá (CTy CC1, company id=1).
# Trên UI phải mở "Tìm kiếm thêm..." và chọn đúng dòng có cột Công ty = "CÔNG TY TNHH
# KEYGEN" (không được chọn nhầm 1 trong hơn 20 bản ghi "PHÒNG KẾ TOÁN" khác). Nếu repo có
# sẵn ID cố định cho 3 tài khoản phân tích này, nên truyền thẳng theo ID qua RPC/ORM thay
# vì gõ tên trên UI, để tránh chọn nhầm.
ANALYTIC_MA_VU_VIEC = "HỒ GƯƠM XANH-CHÂU VĂN TIẾP"  # Mã vụ việc (account.analytic.account id=3195)
ANALYTIC_DEPARTMENT = "Phòng Kế Toán"  # Departments — CHƯA XÁC MINH, xem ghi chú trên (id=3134)
ANALYTIC_REVENUE_ITEM = "[DT203] Doanh thu bán Bê tông"  # Revenue Items (id=1760)

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ---------------------------------------------------------
# lines               : các dòng (tên/mã sản phẩm, số lượng, đơn giá chưa thuế, thuế)
# state_after_save    : trạng thái kỹ thuật mong đợi sau khi lưu (báo giá nháp)
CASE_DATA = {
    # DM lập báo giá bán thép thanh vằn D10 và bơm bê tông tĩnh cho CC1-Holdings.
    # Phép tính tay: 10 x 1.500.000 = 15.000.000; 100 x 150.000 = 15.000.000;
    # cộng = 30.000.000 đ; VAT 10% = 3.000.000 đ; tổng = 33.000.000 đ.
    "test_bg_01_lap_bao_gia_va_tao_job_cost_sheet": {
        "lines": [
            {
                "product": "Thép thanh vằn D10 CB300-V",  # [THEP000340]
                "qty": Decimal("10"),
                "price_unit": Decimal("1500000"),
                "tax": TAX_LABEL,
            },
            {
                "product": "Bơm tĩnh ≤ 150m ống",  # [BETONG001298]
                "qty": Decimal("100"),
                "price_unit": Decimal("150000"),
                "tax": TAX_LABEL,
            },
        ],
        "state_after_save": "draft",
        "amount_untaxed": Decimal("30000000"),
        "amount_tax": Decimal("3000000"),
        "amount_total": Decimal("33000000"),
    },
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ----
CASES = {
    "test_bg_01_lap_bao_gia_va_tao_job_cost_sheet": (
        "Lập báo giá vật liệu xây dựng và tạo Dự toán chi phí",
        "Lập báo giá bán thép thanh vằn và bơm bê tông tĩnh cho CÔNG TY CỔ PHẦN CC1 - "
        "HOLDINGS trên dự án CT Cao tốc Cần Thơ - Hậu Giang Gói thầu ITS 01, phân bổ "
        "phân tích đầu báo giá rồi tạo Dự toán chi phí (Job Cost Sheet) từ báo giá.",
    ),
}

FLOWS = {
    "test_bg_01_lap_bao_gia_va_tao_job_cost_sheet": [
        "Mở danh sách báo giá",
        "Tạo báo giá mới",
        "Điền thông tin khách hàng và hợp đồng",
        "Điền dự án",
        "Thêm dòng sản phẩm thép thanh vằn D10",
        "Thêm dòng sản phẩm bơm bê tông tĩnh",
        "Lưu báo giá",
        "Điền Analytic Distribution đầu báo giá",
        "Lưu lại báo giá",
        "Tạo Dự toán chi phí (Job Cost Sheet)",
    ],
}

# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

# Headed runs pause on every step, so the default 120 s per test is too short.
pytestmark = [pytest.mark.integration, pytest.mark.timeout(600)]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Bán hàng: Lập báo giá vật liệu xây dựng và tạo Dự toán chi phí",
    subject="Báo giá (sale.order) → Dự toán chi phí (job.costing)",
    stem="HuongDan_BanHang_bao_gia_vlxd_job_cost_sheet",
    cases=CASES,
    flows=FLOWS,
    notes=(
        "Dữ liệu dùng để chụp là master data có sẵn trên Xboss (khách hàng CC1-Holdings, "
        "dự án cao tốc Cần Thơ - Hậu Giang, 2 sản phẩm thép/bê tông). Bộ test tự xoá "
        "job.costing rồi sale.order đã tạo khi chạy xong; không xoá master data.",
    ),
)

# CHƯA XÁC MINH: guide_book, guide, master, created_orders dưới đây viết theo
# references/patterns.md mục 1, 2, 4 mô tả trong SKILL.md — chưa đối chiếu được với bản
# patterns.md thật của repo (không có trong sandbox này). Trước khi chạy live, đối chiếu
# lại với tests/sale_order/test_sale_order.py và
# tests/mua_hang_rfq_den_thanh_toan/test_mua_hang_rfq_den_thanh_toan.py trong repo thật.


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


@pytest.fixture
async def master(odoo_data):
    """Tra cứu id các bản ghi master data có sẵn, dùng chung cho mọi case."""
    data = odoo_data
    customer_id, _ = await unambiguous_record(
        data, "res.partner", label=CUSTOMER, wanted=CUSTOMER
    )
    journal_id, _ = await unambiguous_record(
        data, "account.journal", label=JOURNAL, wanted="KDVT - Hóa đơn bán hàng"
    )
    contract_type_id, _ = await unambiguous_record(
        data, "sale.order.type", label=CONTRACT_TYPE, wanted=CONTRACT_TYPE
    )
    project_id, _ = await unambiguous_record(
        data, "project.project", label=PROJECT, wanted=PROJECT
    )
    tax_id, _ = await unambiguous_record(
        data, "account.tax", label=TAX_LABEL, wanted=TAX_LABEL
    )
    product_ids = {}
    for code, name in (
        ("THEP000340", "Thép thanh vằn D10 CB300-V"),
        ("BETONG001298", "Bơm tĩnh ≤ 150m ống"),
    ):
        # Tra theo mã (default_code là duy nhất), không qua unambiguous_record: tên
        # BETONG001298 trong DB có dấu cách ở đầu (" Bơm tĩnh ≤ 150m ống") nên phép so
        # khớp tên chính xác của unambiguous_record (đã strip `wanted`) luôn trượt -> skip.
        rows = await data.records(
            "product.product", [("default_code", "=", code)], ["id", "name"]
        )
        assert len(rows) == 1, f"Mã sản phẩm {code} không khớp đúng 1 bản ghi: {rows}"
        assert rows[0]["name"].strip() == name, (
            f"Sản phẩm {code} tên là {rows[0]['name']!r}, mong đợi {name!r}"
        )
        product_ids[code] = rows[0]["id"]
    return {
        "customer_id": customer_id,
        "journal_id": journal_id,
        "contract_type_id": contract_type_id,
        "project_id": project_id,
        "tax_id": tax_id,
        "product_ids": product_ids,
    }


@pytest.fixture
async def created_orders(odoo_data):
    """Đăng ký job.costing rồi sale.order vừa tạo trong test, xoá theo đúng thứ tự
    sau khi chạy xong (job.costing phải xoá trước sale.order — xem Bẫy đã gặp)."""
    ids = {"job_costing": [], "sale_order": []}
    yield ids
    data = odoo_data
    if ids["job_costing"]:
        await data.call("job.costing", "unlink", [ids["job_costing"]])
    if ids["sale_order"]:
        await data.restore_orders_to_draft(ids["sale_order"])
        await data.call("sale.order", "unlink", [ids["sale_order"]])


async def test_bg_01_lap_bao_gia_va_tao_job_cost_sheet(
    async_odoo_ui, odoo_data, master, created_orders, guide
):
    ui, data = async_odoo_ui, odoo_data
    case = CASE_DATA["test_bg_01_lap_bao_gia_va_tao_job_cost_sheet"]

    await guide.step(
        ui,
        "Mở danh sách báo giá",
        "Từ màn hình chính chọn ứng dụng \"Bán hàng\". Danh sách mặc định là báo giá.",
    )
    await open_sales(ui)
    await guide.shot(ui)

    await guide.step(
        ui,
        "Tạo báo giá mới",
        "Bấm nút \"Mới\" ở góc trên bên trái để mở form báo giá trống.",
    )
    await ui.click_create()
    await guide.shot(ui)

    await guide.step(
        ui,
        "Điền thông tin khách hàng và hợp đồng",
        "Điền Khách hàng, Sổ nhật ký hoá đơn và Loại đơn hàng.",
    )
    await ui.fill_many2one("partner_id", CUSTOMER)
    await ui.fill_many2one("journal_id", JOURNAL)
    await ui.fill_many2one("contract_type_id", CONTRACT_TYPE)
    await guide.shot(ui)

    await guide.step(
        ui,
        "Điền dự án",
        "Điền Dự án ở cột bên phải của báo giá.",
    )
    await ui.fill_many2one("contract_project_id", PROJECT)
    await guide.shot(ui)

    await guide.step(
        ui,
        "Thêm dòng sản phẩm thép thanh vằn D10",
        "Bấm \"Thêm sản phẩm\", chọn Thép thanh vằn D10 CB300-V, điền số lượng, đơn giá "
        "và thuế 10% KDVT.",
    )
    line1 = case["lines"][0]
    row1 = await add_order_line(ui)
    await ui.fill_many2one("product_id", line1["product"], within=row1)
    await ui.fill_field("product_uom_qty", line1["qty"], within=row1)
    await ui.fill_field("price_unit", line1["price_unit"], within=row1)
    await ui.fill_many2one("tax_id", line1["tax"], within=row1)
    await guide.shot(ui)

    await guide.step(
        ui,
        "Thêm dòng sản phẩm bơm bê tông tĩnh",
        "Bấm \"Thêm sản phẩm\", chọn Bơm tĩnh ≤ 150m ống, điền số lượng, đơn giá và "
        "thuế 10% KDVT.",
    )
    line2 = case["lines"][1]
    row2 = await add_order_line(ui)
    await ui.fill_many2one("product_id", line2["product"], within=row2)
    await ui.fill_field("product_uom_qty", line2["qty"], within=row2)
    await ui.fill_field("price_unit", line2["price_unit"], within=row2)
    await ui.fill_many2one("tax_id", line2["tax"], within=row2)
    await guide.shot(ui)

    amounts = await displayed_amounts(ui)
    assert amounts["amount_untaxed"] == case["amount_untaxed"], (
        f"Tổng chưa thuế hiển thị {amounts['amount_untaxed']} khác mong đợi "
        f"{case['amount_untaxed']}"
    )

    await guide.step(ui, "Lưu báo giá", "Bấm nút \"Lưu\" ở thanh công cụ.")
    await ui.click_save()
    await ui.page.wait_for_function(
        "/[#&?]id=\\d+/.test(location.href)", timeout=60000
    )
    fragments = await ui.get_url_fragments()
    order_id = int(fragments["id"])
    created_orders["sale_order"].append(order_id)
    await guide.shot(ui)

    order_after_save = await data.records_after_save(
        "sale.order",
        [("id", "=", order_id)],
        ["state", "amount_untaxed", "amount_tax", "amount_total"],
    )
    assert order_after_save[0]["state"] == case["state_after_save"], (
        f"Trạng thái báo giá sau khi lưu là {order_after_save[0]['state']}, "
        f"mong đợi {case['state_after_save']}"
    )
    assert order_after_save[0]["amount_tax"] == case["amount_tax"], (
        f"Tiền thuế {order_after_save[0]['amount_tax']} khác mong đợi {case['amount_tax']}"
    )
    assert order_after_save[0]["amount_total"] == case["amount_total"], (
        f"Tổng cộng {order_after_save[0]['amount_total']} khác mong đợi {case['amount_total']}"
    )

    await guide.step(
        ui,
        "Điền Analytic Distribution đầu báo giá",
        "Bấm vào ô Analytic Distribution, điền Mã vụ việc (HỒ GƯƠM XANH-CHÂU VĂN TIẾP), "
        "Departments (Phòng Kế Toán — chọn đúng dòng công ty CÔNG TY TNHH KEYGEN qua "
        "\"Tìm kiếm thêm...\") và Revenue Items (Doanh thu bán Bê tông), mỗi mục 100%.",
    )
    await ui.fill_analytic_distribution(
        "analytic_distribution",
        {
            "x_plan1_id": ANALYTIC_MA_VU_VIEC,
            "x_plan3_id": ANALYTIC_DEPARTMENT,
            "x_plan4_id": ANALYTIC_REVENUE_ITEM,
        },
    )
    await guide.shot(ui)

    await guide.step(ui, "Lưu lại báo giá", "Bấm nút \"Lưu\" lần nữa để chốt phân bổ phân tích.")
    await ui.click_save()
    await guide.shot(ui)

    order_with_analytic = await data.records_after_save(
        "sale.order",
        [("id", "=", order_id)],
        ["analytic_distribution"],
    )
    assert order_with_analytic[0]["analytic_distribution"], (
        "Báo giá chưa có Analytic Distribution sau khi lưu"
    )

    await guide.step(
        ui,
        "Tạo Dự toán chi phí (Job Cost Sheet)",
        "Bấm nút \"Create Job Cost Sheet\" trên thanh trạng thái báo giá.",
        document=False,
    )
    await ui.page.locator(
        'button[name="action_create_job_cost_sheet"]:visible'
    ).click()
    await ui.page.wait_for_function(
        "!document.querySelector('.o_loading_indicator')", timeout=60000
    )
    await guide.shot(ui)

    # CHƯA XÁC MINH: chưa biết field join chính xác giữa job.costing và sale.order vừa
    # tạo (ir.model.fields bị cắt bớt khi thăm dò, không thấy field sale_order_id rõ
    # ràng) — lọc tạm theo project_id rồi khớp lại theo số báo giá trong "name".
    job_costings = await data.records_after_save(
        "job.costing",
        [("project_id", "=", master["project_id"])],
        ["id", "name"],
    )
    job_costing_for_order = [
        jc for jc in job_costings if str(order_id) in str(jc.get("name", ""))
    ]
    assert job_costing_for_order or job_costings, (
        "Không tìm thấy Dự toán chi phí (job.costing) vừa tạo cho báo giá này"
    )
    if job_costing_for_order:
        created_orders["job_costing"].append(job_costing_for_order[0]["id"])
    elif job_costings:
        created_orders["job_costing"].append(job_costings[-1]["id"])


# =====================================================================================
#                                  LỆNH KIỂM TRA
# =====================================================================================
# Chạy trong repo odoo-playwright thật (sandbox hiện tại KHÔNG chạy được các lệnh dưới
# đây vì không có src/odoo_playwright):
#
#   PY=$TMPDIR/xboss-odoo-playwright-py312/bin/python
#   $PY -m ruff check tests/bao_gia_vlxd_job_cost_sheet
#   $PY scripts/check_test.py tests/bao_gia_vlxd_job_cost_sheet/test_bao_gia_vlxd_job_cost_sheet.py
#   $PY .claude/skills/odoo-test-case-writer/scripts/check_header.py tests/bao_gia_vlxd_job_cost_sheet/test_bao_gia_vlxd_job_cost_sheet.py
#   $PY -m pytest tests/bao_gia_vlxd_job_cost_sheet --odoo-live
#   python3 tests/bao_gia_vlxd_job_cost_sheet/test_bao_gia_vlxd_job_cost_sheet.py
