"""Khóa sổ (account.move): chứng từ không được ghi vào kỳ đã khóa.

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_lock_date/test_account_move_lock_date.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_lock_date/results/.

KHÔNG đổi ngày khóa sổ: chỉ dùng ngày khóa công ty đang có. LD-01 và LD-02 có thể vào sổ nên để
lại chứng từ Đã hủy. LD-03 chỉ mở xem một bút toán cũ, không bấm gì.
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

import re
from datetime import date, timedelta
from decimal import Decimal

import pytest
import pytest_asyncio
from playwright.async_api import expect

from odoo_playwright.testing.guide import GuideSpec

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import am_common as am

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: kỳ kế toán đã khóa thì không ghi thêm chứng từ vào kỳ đó.

# --- 1. MASTER DATA ------------------------------------------------------------------
DOC = am.Doc(
    move_type="out_invoice", menu="account_move_customer_invoice", journal="INV", account="511101",
    partner=("customers", [("customer_rank", ">", 0), ("active", "=", True)]),
    product=("products_ban", [("sale_ok", "=", True), ("active", "=", True)]),
    analytic={1: "analytic_1_Mã vụ việc", 3: "analytic_3_Departments",
              4: "analytic_4_Revenue Items", 6: "analytic_6_Loại hình"})
ENTRY = am.Doc(move_type="entry", menu="account_move_journal_entry", journal="KTH")
DEBIT_ACCOUNT = "156101"
CREDIT_ACCOUNT = "711801"

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
CASE_DATA = {
    # Lùi vào trong kỳ đã khóa bấy nhiêu ngày, tính từ ngày khóa sổ đang có.
    "test_invoice_date_before_lock_blocks_post": {"days_before_lock": 15,
                                                  "expected_error": "Ngày khóa sổ hiện tại là"},
    "test_post_entry_in_locked_period": {"days_before_lock": 15, "amount": Decimal("100000")},
    "test_old_posted_entry_cannot_reset": {},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP --------------------------------
CASES = {
    "test_invoice_date_before_lock_blocks_post": (
        "Hóa đơn bán trước ngày khóa", "Không vào sổ được, hệ thống báo ngày khóa sổ."),
    "test_post_entry_in_locked_period": (
        "Bút toán trong kỳ khóa", "Hoặc bị chặn, hoặc bị đổi ngày; không được ghi vào kỳ khóa."),
    "test_old_posted_entry_cannot_reset": (
        "Chứng từ kỳ khóa", "Quan sát nút Đặt lại nháp, không bấm."),
}
FLOWS = {
    "test_invoice_date_before_lock_blocks_post": ["Nhập Ngày hóa đơn trong kỳ khóa", "Vào sổ"],
    "test_post_entry_in_locked_period": ["Lập bút toán ngày trong kỳ khóa", "Vào sổ"],
    "test_old_posted_entry_cannot_reset": ["Mở bút toán cũ đã vào sổ"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(600),
              pytest.mark.asyncio(loop_scope="module")]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: khóa sổ",
    subject="khóa sổ kế toán",
    stem="HuongDan_KeToan_khoa_so",
    cases=CASES,
    flows=FLOWS,
    notes=("Không đổi ngày khóa sổ trên server dùng chung.",),
)


async def lock_date(data, company):
    """Ngày khóa muộn nhất đang áp dụng cho công ty."""
    row = (await data.call("res.company", "read",
                           [[company], ["fiscalyear_lock_date", "period_lock_date"]]))[0]
    values = [date.fromisoformat(row[name]) for name in ("fiscalyear_lock_date", "period_lock_date")
              if row[name]]
    if not values:
        pytest.skip("Công ty test chưa khóa sổ")
    return max(values)


async def test_invoice_date_before_lock_blocks_post(ui, data, master, guide):
    """Quan sát 2026-12-08: hóa đơn bán bị chặn (khớp QC 7085). Hóa đơn mua thì khác: Ngày hạch toán tự
    được đẩy ra sau ngày khóa (xem bộ hóa đơn mua). Cần BA xác nhận sự khác nhau này có chủ đích."""
    case = CASE_DATA["test_invoice_date_before_lock_blocks_post"]
    lock = await lock_date(data, master["company"])
    inside = lock - timedelta(days=case["days_before_lock"])

    await guide.step(ui, "Nhập Ngày hóa đơn trong kỳ khóa", f"Ngày hóa đơn {inside:%d/%m/%Y}.")
    await am.open_new(ui, DOC)
    await am.fill_invoice(ui, data, DOC, master, analytic=True, invoice_date=False)
    await am.type_in(ui, "invoice_date", inside.strftime(am.DATE_FORMAT))
    move = await am.save_draft(ui, data)
    await guide.shot(ui)

    await guide.step(ui, "Vào sổ", "Hệ thống chặn và báo ngày khóa sổ.")
    await am.press(ui, "action_post")
    warning = ui.page.locator(f".o_form_view .alert, {am.MESSAGES}").filter(has_text=case["expected_error"])
    await expect(warning.first).to_be_visible(timeout=30000)
    print("  Thông báo:", " ".join((await warning.first.inner_text()).split())[:300])
    await guide.shot(ui)
    after = await am.read_move(data, move["id"])
    assert after["state"] == "draft" and after["name"] == "/", f"Vào sổ được trong kỳ khóa: {after}"


@pytest_asyncio.fixture(loop_scope="module")
async def entry_master(data):
    return await am.resolve_master(data, ENTRY)


async def test_post_entry_in_locked_period(ui, data, entry_master, guide):
    """QC 7085 ghi hệ thống chặn; quan sát 2026-12-03 thấy tự đẩy ngày. Chờ BA xác nhận, nên case
    chấp nhận cả hai, chỉ cấm điều cả hai nguồn đều cấm: bút toán vào sổ mà ngày nằm trong kỳ khóa."""
    case = CASE_DATA["test_post_entry_in_locked_period"]
    lock = await lock_date(data, entry_master["company"])
    inside = lock - timedelta(days=case["days_before_lock"])

    await guide.step(ui, "Lập bút toán ngày trong kỳ khóa", f"Ngày {inside:%d/%m/%Y}.")
    await am.new_entry(ui, data, ENTRY, entry_master)
    await am.type_in(ui, "date", inside.strftime(am.DATE_FORMAT))
    await am.entry_line(ui, data, ENTRY, DEBIT_ACCOUNT, "debit", case["amount"])
    await am.entry_line(ui, data, ENTRY, CREDIT_ACCOUNT, "credit", case["amount"])
    await am.click_save(ui)
    if not await am.moves_of(data):
        messages = await ui.page.locator(am.MESSAGES).all_inner_texts()
        assert messages, "Không lưu được mà cũng không có thông báo"
        print("  Bị chặn ngay khi Lưu:", " ".join(" ".join(messages).split())[:300])
        await guide.shot(ui)
        return
    await expect(ui.page).to_have_url(re.compile(r"[#&]id=\d+"), timeout=30000)
    move = await am.only_move(data)
    await guide.shot(ui)

    await guide.step(ui, "Vào sổ", "Đọc kết quả: bị chặn hay bị đổi ngày.")
    await am.press(ui, "action_post")
    after = await am.read_move(data, move["id"])
    await guide.shot(ui)
    if after["state"] == "posted":
        print(f"  Hệ thống tự đổi ngày hạch toán thành {after['date']}")
        assert date.fromisoformat(after["date"]) > lock, f"Vào sổ trong kỳ đã khóa đến {lock}: {after}"
    else:
        messages = await ui.page.locator(am.MESSAGES).all_inner_texts()
        assert messages, f"Không vào sổ mà cũng không có thông báo: {after}"
        print("  Bị chặn khi vào sổ:", " ".join(" ".join(messages).split())[:300])


async def test_old_posted_entry_cannot_reset(ui, data, master, guide):
    """Chỉ quan sát. Không bấm Đặt lại nháp trên chứng từ của người khác, nên khi nút còn hiện thì
    không kết luận được hệ thống có chặn hay không: case bỏ qua và ghi lại để BA xác nhận."""
    lock = await lock_date(data, master["company"])
    rows = await data.records("account.move",
                              [("move_type", "=", "entry"), ("state", "=", "posted"),
                               ("company_id", "=", master["company"]), ("date", "<=", lock.isoformat()),
                               ("journal_id.code", "=", ENTRY.journal)], ["name", "date"])
    if not rows:
        pytest.skip(f"Không có bút toán đã vào sổ trong kỳ khóa ở sổ {ENTRY.journal}")
    target = max(rows, key=lambda row: row["date"])

    await guide.step(ui, "Mở bút toán cũ đã vào sổ", "Chỉ xem, không bấm nút nào.")
    await am.open_record(ui, ENTRY, target["id"])
    await guide.shot(ui)
    if await am.status_button(ui, "button_draft").count():
        pytest.skip(f"{target['name']} ngày {target['date']} (khóa đến {lock}) vẫn hiện nút Đặt lại "
                    "nháp; không bấm để thử, cần BA xác nhận")
    await expect(am.status_button(ui, "button_draft")).to_have_count(0)
