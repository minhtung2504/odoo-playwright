"""Lập báo giá KDVT gắn hợp đồng mua bán vật liệu xây dựng và dự án (sale.order).

Run it directly to watch it run headed:  python tests/bg_hop_dong_vat_lieu_xay_dung/test_bg_hop_dong_vat_lieu_xay_dung.py
Each step shows a progress panel in the browser; screenshots and the Word guide go to
tests/bg_hop_dong_vat_lieu_xay_dung/results/.

Dùng khách hàng có sẵn CÔNG TY TNHH THƯƠNG MẠI HƯƠNG NATIK (res.partner), sổ nhật ký hoá đơn
"KDVT - Hóa đơn bán hàng" (account.journal), loại đơn hàng "Hợp đồng mua bán vật liệu xây dựng"
(sale.order.type) và dự án "DỰ ÁN THI CÔNG CẦU CÁT LÁI" (project.project), đều là master data có
sẵn, không tạo mới. Báo giá tạo ra (sale.order) được xoá sau khi test chạy xong. Chỉ chạy trên
database test.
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

import pytest

from odoo_playwright.testing.guide import GuideBook, GuideSpec, outcome_of
from odoo_playwright.testing.support import open_sales

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: lập báo giá cho khách hàng, gắn sổ nhật ký hoá đơn KDVT, loại đơn hàng là hợp đồng
# mua bán vật liệu xây dựng, và dự án thi công cầu Cát Lái.
#
# --- 1. MASTER DATA --------------------------------------------------------------------
# Dùng bản ghi có sẵn (tên hiển thị chính xác, mỗi tên đúng 1 bản ghi), không tự tạo.

# Khách hàng (res.partner)
CUSTOMER = "CÔNG TY TNHH THƯƠNG MẠI HƯƠNG NATIK"

# Sổ nhật ký hoá đơn (account.journal, field journal_id)
INVOICE_JOURNAL = "KDVT - Hóa đơn bán hàng"

# Loại đơn hàng (sale.order.type, field contract_type_id)
ORDER_TYPE = "Hợp đồng mua bán vật liệu xây dựng"

# Dự án (project.project, field contract_project_id)
PROJECT = "DỰ ÁN THI CÔNG CẦU CÁT LÁI"

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ---------------------------------------------------------
# state_after_save : trạng thái kỹ thuật mong đợi sau khi lưu
CASE_DATA = {
    # Điền khách hàng, sổ nhật ký hoá đơn, loại đơn hàng, dự án rồi lưu; chưa thêm dòng sản phẩm.
    "test_bg_01_lap_bao_gia_hop_dong_vlxd": {
        "state_after_save": "draft",
    },
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ----
CASES = {
    "test_bg_01_lap_bao_gia_hop_dong_vlxd": (
        "Lập báo giá hợp đồng mua bán vật liệu xây dựng",
        "Tạo báo giá mới cho khách hàng CÔNG TY TNHH THƯƠNG MẠI HƯƠNG NATIK, gắn sổ nhật ký hoá "
        "đơn KDVT, loại đơn hàng là hợp đồng mua bán vật liệu xây dựng và dự án thi công cầu Cát "
        "Lái, sau đó lưu báo giá.",
    ),
}

FLOWS = {
    "test_bg_01_lap_bao_gia_hop_dong_vlxd": [
        "Mở danh sách báo giá",
        "Bấm nút Mới để tạo báo giá",
        "Điền thông tin khách hàng",
        "Điền sổ nhật ký hoá đơn",
        "Điền loại đơn hàng",
        "Điền dự án",
        "Lưu báo giá",
    ],
}

# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

# Headed runs pause on every step, so the default 120 s per test is too short.
pytestmark = [pytest.mark.integration, pytest.mark.timeout(600)]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Bán Hàng: lập báo giá hợp đồng mua bán vật liệu xây dựng",
    subject="Báo giá (sale.order)",
    stem="HuongDan_BanHang_bg_hop_dong_vat_lieu_xay_dung",
    cases=CASES,
    flows=FLOWS,
    notes=(
        "Dữ liệu dùng để chụp là master data có sẵn (khách hàng, sổ nhật ký, loại đơn hàng, dự "
        "án); bộ test chỉ tạo báo giá (sale.order) và tự xoá sau khi chạy.",
    ),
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


@pytest.fixture
async def created_order(odoo_data):
    """Theo dõi báo giá do test tạo ra để xoá sau khi chạy xong, kể cả khi test lỗi giữa chừng."""
    order_ids: list[int] = []
    yield order_ids
    if order_ids:
        odoo_data.call("sale.order", "unlink", [order_ids])


async def test_bg_01_lap_bao_gia_hop_dong_vlxd(async_odoo_ui, odoo_data, created_order, guide):
    ui, data = async_odoo_ui, odoo_data
    case = CASE_DATA["test_bg_01_lap_bao_gia_hop_dong_vlxd"]

    await guide.step(
        ui,
        "Mở danh sách báo giá",
        'Từ màn hình chính chọn ứng dụng "Bán Hàng". Danh sách mặc định là báo giá.',
    )
    await open_sales(ui)
    await guide.shot(ui)

    await guide.step(ui, "Bấm nút Mới để tạo báo giá", 'Bấm nút "Mới" ở góc trên bên trái.')
    await ui.click_create()
    await guide.shot(ui)

    await guide.step(
        ui,
        "Điền thông tin khách hàng",
        f'Trong ô "Khách hàng", gõ tên khách hàng và chọn đúng bản ghi "{CUSTOMER}".',
    )
    await ui.fill_many2one("partner_id", CUSTOMER)
    await guide.shot(ui)

    await guide.step(
        ui,
        "Điền sổ nhật ký hoá đơn",
        f'Trong ô "Sổ nhật ký hoá đơn", gõ và chọn "{INVOICE_JOURNAL}".',
    )
    await ui.fill_many2one("journal_id", INVOICE_JOURNAL)
    await guide.shot(ui)

    await guide.step(
        ui,
        "Điền loại đơn hàng",
        f'Trong ô "Loại đơn hàng", chọn "{ORDER_TYPE}".',
    )
    await ui.fill_many2one("contract_type_id", ORDER_TYPE)
    await guide.shot(ui)

    await guide.step(
        ui,
        "Điền dự án",
        f'Trong ô "Dự án", gõ và chọn đúng bản ghi "{PROJECT}".',
    )
    await ui.fill_many2one("contract_project_id", PROJECT)
    await guide.shot(ui)

    await guide.step(ui, "Lưu báo giá", 'Bấm nút "Lưu" (biểu tượng đám mây) ở góc trên bên trái.')
    await ui.click_save()
    await ui.wait.for_all()
    await guide.shot(ui)

    records = await data.records_after_save("sale.order", ["partner_id", "journal_id", "contract_type_id", "contract_project_id", "state"])
    assert len(records) == 1, f"Mong đợi lưu đúng 1 báo giá, thực tế: {len(records)}"
    order = records[0]
    created_order.append(order["id"])

    assert order["partner_id"][1] == CUSTOMER, (
        f"Khách hàng không khớp: mong đợi '{CUSTOMER}', thực tế '{order['partner_id'][1]}'"
    )
    assert order["journal_id"][1] == INVOICE_JOURNAL, (
        f"Sổ nhật ký hoá đơn không khớp: mong đợi '{INVOICE_JOURNAL}', thực tế "
        f"'{order['journal_id'][1]}'"
    )
    assert order["contract_type_id"][1] == ORDER_TYPE, (
        f"Loại đơn hàng không khớp: mong đợi '{ORDER_TYPE}', thực tế '{order['contract_type_id'][1]}'"
    )
    assert order["contract_project_id"][1] == PROJECT, (
        f"Dự án không khớp: mong đợi '{PROJECT}', thực tế '{order['contract_project_id'][1]}'"
    )
    assert order["state"] == case["state_after_save"], (
        f"Trạng thái báo giá không khớp: mong đợi '{case['state_after_save']}', thực tế "
        f"'{order['state']}'"
    )
