"""Hóa đơn điện tử và số hóa đơn (account.move): sổ HĐĐT khác sổ thường ở các ô số hóa đơn.

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_einvoice_legal_number/test_account_move_einvoice_legal_number.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_einvoice_legal_number/results/.

KHÔNG phát hành hóa đơn điện tử: EI-01 chỉ chọn sổ HĐĐT trên form rồi bỏ, không lưu; EI-03 vào sổ ở
sổ INV (không gắn HĐĐT) nên để lại hóa đơn Đã hủy. Không bấm Xem trước Bản nháp S-invoice.
"""
# ruff: noqa: E402  (the script launcher below must run before the test-only imports)
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GUIDE_DIR = Path(__file__).resolve().parent / "results"

if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "src"))  # launched as a script, so the package is not on the path yet
    from odoo_playwright.testing.launcher import run_as_script

    run_as_script(__file__, GUIDE_DIR)

import pytest
from playwright.async_api import expect

from odoo_playwright.testing.guide import GuideSpec

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import am_common as am

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: sổ hóa đơn điện tử lấy số hóa đơn từ nhà cung cấp, sổ thường nhập tay.

# --- 1. MASTER DATA ------------------------------------------------------------------
DOC = am.Doc(
    move_type="out_invoice", menu="account_move_customer_invoice", journal="INV", account="511101",
    partner=("customers", [("customer_rank", ">", 0), ("active", "=", True)]),
    product=("products_ban", [("sale_ok", "=", True), ("active", "=", True)]),
    analytic={1: "analytic_1_Mã vụ việc", 3: "analytic_3_Departments",
              4: "analytic_4_Revenue Items", 6: "analytic_6_Loại hình"})
EINVOICE_JOURNAL = "BVT"   # sổ bán hàng có gắn ký hiệu hóa đơn điện tử

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
CASE_DATA = {
    "test_einvoice_journal_hides_manual_number": {"hidden": ["serial_no", "ref"], "shown": "legal_number"},
    "test_normal_journal_allows_manual_number": {},
    "test_einvoice_buttons_hidden_before_send": {
        "buttons": ["action_edi_replace_invoice", "action_sinvoice_credit_note_information"]},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP --------------------------------
CASES = {
    "test_einvoice_journal_hides_manual_number": ("Sổ HĐĐT ẩn ô số tay", "Ẩn Ký hiệu và Số hóa đơn."),
    "test_normal_journal_allows_manual_number": ("Sổ thường nhập tay", "Nhập Ký hiệu, Số hóa đơn và lưu."),
    "test_einvoice_buttons_hidden_before_send": (
        "Chưa phát hành", "Không có nút Thay thế, Điều chỉnh thông tin."),
}
FLOWS = {
    "test_einvoice_journal_hides_manual_number": ["Chọn sổ hóa đơn điện tử"],
    "test_normal_journal_allows_manual_number": ["Lưu hóa đơn ở sổ thường"],
    "test_einvoice_buttons_hidden_before_send": ["Mở hóa đơn đã vào sổ chưa phát hành"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(600),
              pytest.mark.asyncio(loop_scope="module")]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: hóa đơn điện tử và số hóa đơn",
    subject="số hóa đơn theo loại sổ nhật ký",
    stem="HuongDan_KeToan_hoa_don_dien_tu",
    cases=CASES,
    flows=FLOWS,
    notes=("Không phát hành hóa đơn điện tử trong bộ test này.",),
)


def field(ui, name):
    return ui.page.locator(f".o_form_view .o_field_widget[name='{name}']")


async def test_einvoice_journal_hides_manual_number(ui, data, master, guide):
    case = CASE_DATA["test_einvoice_journal_hides_manual_number"]
    journals = await data.call("account.journal", "search_read",
                               [[("code", "=", EINVOICE_JOURNAL), ("company_id", "=", master["company"]),
                                 ("account_einvoice_serial_id", "!=", False)]], fields=["name"])
    if len(journals) != 1:
        pytest.skip(f"Không có sổ {EINVOICE_JOURNAL} gắn hóa đơn điện tử")
    name = journals[0]["name"]
    if await data.call("account.journal", "search_count",
                       [[("name", "ilike", name), ("company_id", "=", master["company"])]]) != 1:
        pytest.skip(f"Tên sổ '{name}' trùng một phần với sổ khác")

    await am.open_new(ui, DOC)
    for hidden in case["hidden"]:
        await expect(field(ui, hidden).first).to_be_visible()
    await guide.step(ui, "Chọn sổ hóa đơn điện tử", "Ô Ký hiệu, Số hóa đơn ẩn đi; không lưu.")
    await ui.fill_many2one("journal_id", name)
    for hidden in case["hidden"]:
        # Cột cùng tên trên bảng hạng mục bút toán không tính.
        await expect(ui.page.locator(
            f".o_form_view .o_field_widget[name='{hidden}']:not(.o_field_x2many *)")).to_have_count(0)
    await expect(field(ui, case["shown"])).to_have_count(1)
    await guide.shot(ui)
    await ui.discard_changes()


async def test_normal_journal_allows_manual_number(ui, data, master, guide):
    await am.open_new(ui, DOC)
    await am.fill_invoice(ui, data, DOC, master)
    typed = {name: await am.field_text(ui, name) for name in ("serial_no", "ref")}
    await guide.step(ui, "Lưu hóa đơn ở sổ thường", "Ký hiệu và Số hóa đơn nhập tay được lưu lại.")
    move = await am.save_draft(ui, data)
    await guide.shot(ui)
    stored = await am.read_move(data, move["id"], ["serial_no", "ref"])
    assert stored["serial_no"] == typed["serial_no"] and stored["ref"] == typed["ref"], (typed, stored)
    await expect(field(ui, "legal_number")).to_have_count(0)


async def test_einvoice_buttons_hidden_before_send(ui, data, master, guide):
    posted = await am.create_posted_invoice(ui, data, DOC, master)
    await guide.step(ui, "Mở hóa đơn đã vào sổ chưa phát hành", "Không có hai nút của hóa đơn đã phát hành.")
    await am.open_record(ui, DOC, posted["id"])
    for name in CASE_DATA["test_einvoice_buttons_hidden_before_send"]["buttons"]:
        await expect(am.status_button(ui, name)).to_have_count(0)
    await guide.shot(ui)
