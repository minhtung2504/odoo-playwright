"""Thanh toán và trạng thái thanh toán của hóa đơn (account.move).

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_payment_state/test_account_move_payment_state.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_payment_state/results/.

Tạo PHIẾU THU/CHI THẬT ở sổ tiền mặt CSH1. Sau mỗi case phiếu được đưa về nháp rồi hủy, hóa đơn hủy;
phiếu và hóa đơn đã có số nên còn lại ở trạng thái Đã hủy và được in ra màn hình.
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

from datetime import datetime, timedelta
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
# Nghiệp vụ: kế toán ghi nhận thanh toán cho hóa đơn, theo dõi còn nợ và trả trễ hạn.

# --- 1. MASTER DATA ------------------------------------------------------------------
# 2 x 110.000, bỏ thuế = 220.000.
DOC = am.Doc(
    move_type="out_invoice", menu="account_move_customer_invoice", journal="INV", account="511101",
    price=Decimal("110000"),
    partner=("customers", [("customer_rank", ">", 0), ("active", "=", True)]),
    product=("products_ban", [("sale_ok", "=", True), ("active", "=", True)]),
    analytic={1: "analytic_1_Mã vụ việc", 3: "analytic_3_Departments",
              4: "analytic_4_Revenue Items", 6: "analytic_6_Loại hình"})
PURCHASE = am.Doc(
    move_type="in_invoice", menu="account_move", journal="BILL", account="156101",
    partner=("vendors", [("supplier_rank", ">", 0), ("active", "=", True)]),
    product=("products_mua", [("purchase_ok", "=", True), ("active", "=", True)]),
    analytic={1: "analytic_1_Mã vụ việc", 3: "analytic_3_Departments",
              5: "analytic_5_Cost Items", 6: "analytic_6_Loại hình"})
PAY_JOURNAL = "CSH1"   # sổ tiền mặt

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
CASE_DATA = {
    "test_partial_then_full_payment": {"total": Decimal("220000"), "first": Decimal("100000"),
                                       "rest": Decimal("120000")},
    "test_paid_on_due_date_not_late": {},
    "test_paid_after_due_date_is_late": {"days_overdue": 3},
    "test_payment_ref_equals_bill_number": {},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP --------------------------------
CASES = {
    "test_partial_then_full_payment": ("Trả một phần rồi trả hết", "Còn nợ và trạng thái đổi theo."),
    "test_paid_on_due_date_not_late": ("Trả đúng hạn", "Không đánh dấu trả trễ (QC 13615 TC03)."),
    "test_paid_after_due_date_is_late": ("Trả sau hạn", "Đánh dấu trả trễ (QC 13615 TC04)."),
    "test_payment_ref_equals_bill_number": ("Ref trùng Số hóa đơn", "Không bị chặn (QC 10595)."),
}
FLOWS = {
    "test_partial_then_full_payment": ["Trả 100.000", "Trả nốt 120.000"],
    "test_paid_on_due_date_not_late": ["Thanh toán đúng ngày đến hạn"],
    "test_paid_after_due_date_is_late": ["Thanh toán sau ngày đến hạn"],
    "test_payment_ref_equals_bill_number": ["Thanh toán với Ref bằng Số hóa đơn"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(900),
              pytest.mark.asyncio(loop_scope="module")]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: thanh toán hóa đơn",
    subject="ghi nhận thanh toán",
    stem="HuongDan_KeToan_thanh_toan",
    cases=CASES,
    flows=FLOWS,
    notes=("Phiếu thu/chi đã ghi sổ không xóa được nên được để ở trạng thái Đã hủy.",),
)


@pytest_asyncio.fixture(loop_scope="module")
async def payments(data):
    """Dọn các phiếu thu/chi do case này sinh ra: mới hơn lúc bắt đầu, do tài khoản test tạo,
    đúng đối tác mà case đã khai vào danh sách trả về."""
    last = await data.call("account.payment", "search", [[]], limit=1, order="id desc")
    me = (await data.call("res.users", "context_get", []))["uid"]
    partners = []
    yield partners
    await am.close_dialogs(data.ui)
    if not partners:
        return
    rows = await data.records("account.payment",
                              [("id", ">", last[0] if last else 0), ("create_uid", "=", me),
                               ("partner_id", "in", partners)], ["name", "state"])
    for row in rows:
        if row["state"] == "posted":
            await data._call_tolerate_empty_result("account.payment", "action_draft", [[row["id"]]])
        if row["state"] != "cancel":
            await data._call_tolerate_empty_result("account.payment", "action_cancel", [[row["id"]]])
        print(f"  Còn lại trên server (phiếu thu/chi đã hủy): {row['name']} id={row['id']}")


@pytest_asyncio.fixture(loop_scope="module")
async def purchase_master(data):
    return await am.resolve_master(data, PURCHASE)


async def pay_journal(data):
    rows = await data.call("account.journal", "search_read",
                           [[("code", "=", PAY_JOURNAL), ("company_id", "=", DOC.company),
                             ("type", "=", "cash")]], fields=["name"])
    if len(rows) != 1:
        pytest.skip(f"Không có sổ tiền mặt {PAY_JOURNAL}")
    return rows[0]["name"]


async def register_payment(ui, data, move_id, journal, *, payment_date, amount=None, communication=None):
    """Mở wizard Ghi nhận thanh toán, điền, tạo phiếu và đợi số còn nợ thay đổi."""
    before = (await am.read_move(data, move_id))["amount_residual"]
    await am.press(ui, "action_register_payment")
    modal = ui.page.locator(".modal-dialog:visible").last
    await expect(modal.locator("button[name='action_create_payments']")).to_be_visible(timeout=60000)
    # Hộp thoại mặc định là Ngân hàng: đổi sang Tiền mặt thì mới chọn được sổ tiền mặt.
    await modal.locator("[name='payment_option'] label", has_text="Tiền mặt").click()
    await ui.wait.for_all()
    await ui.fill_many2one("journal_id", journal, within=modal)
    # Ngày thanh toán điền tường minh: mặc định lệch ngày với form hóa đơn vì múi giờ.
    for name, value in (("payment_date", payment_date), ("amount", amount), ("communication", communication)):
        if value is None:
            continue
        control = modal.locator(f"[name='{name}'] input").first
        await control.fill(str(value))
        await control.press("Tab")
        await ui.wait.for_all()
    await modal.locator("button[name='action_create_payments']").click()
    await ui.wait.for_all()
    for _ in range(60):
        move = await am.read_move(data, move_id)
        if move["amount_residual"] != before:
            return move
        await ui.page.wait_for_timeout(500)
    texts = await ui.page.locator(am.MESSAGES).all_inner_texts()
    raise AssertionError("Không ghi nhận được thanh toán: " + " ".join(" ".join(texts).split())[:300])


async def posted_invoice(ui, data, master, payments, *, days_overdue=0):
    """Hóa đơn bán 220.000 đã vào sổ, hạn trả lùi `days_overdue` ngày so với hôm nay."""
    await am.open_new(ui, DOC)
    today = datetime.strptime(await am.field_text(ui, "invoice_date_due"), am.DATE_FORMAT)
    await am.fill_invoice(ui, data, DOC, master, analytic=True, invoice_date=False)
    await am.set_taxes(ui, DOC, [])
    due = (today - timedelta(days=days_overdue)).strftime(am.DATE_FORMAT)
    await am.type_in(ui, "invoice_date", due)
    await am.type_in(ui, "invoice_date_due", due)
    move = await am.save_draft(ui, data)
    await am.press(ui, "action_post")
    posted = await am.wait_state(data, move["id"], "posted")
    payments.append(posted["partner_id"][0])
    stored = await am.read_move(data, move["id"], ["invoice_date_due"])
    assert stored["invoice_date_due"] == (today - timedelta(days=days_overdue)).date().isoformat(), stored
    return posted, today.strftime(am.DATE_FORMAT)


def money(value):
    return Decimal(str(value)).quantize(am.CENT)


async def test_partial_then_full_payment(ui, data, master, payments, guide):
    case = CASE_DATA["test_partial_then_full_payment"]
    journal = await pay_journal(data)
    invoice, today = await posted_invoice(ui, data, master, payments)
    assert money(invoice["amount_total"]) == money(case["total"]), invoice

    await guide.step(ui, "Trả 100.000", "Trạng thái trả một phần, còn nợ 120.000.")
    partial = await register_payment(ui, data, invoice["id"], journal, amount=case["first"],
                                     payment_date=today, communication=am.text_of(data, "tra lan 1"))
    await guide.shot(ui)
    assert partial["payment_state"] == "partial", partial
    assert money(partial["amount_residual"]) == money(case["rest"]), partial

    await guide.step(ui, "Trả nốt 120.000", "Hết nợ.")
    full = await register_payment(ui, data, invoice["id"], journal, amount=case["rest"],
                                  payment_date=today, communication=am.text_of(data, "tra lan 2"))
    await guide.shot(ui)
    assert full["payment_state"] in ("paid", "in_payment"), full
    assert money(full["amount_residual"]) == money(0), full
    print(f"  Trạng thái sau khi trả hết: {full['payment_state']}")


async def late_flag(ui, data, master, payments, days_overdue):
    journal = await pay_journal(data)
    invoice, today = await posted_invoice(ui, data, master, payments, days_overdue=days_overdue)
    fields = ["is_late_payment", "payment_state", "invoice_date_due", "amount_residual"]
    print("  Trước khi trả:", await am.read_move(data, invoice["id"], fields))
    paid = await register_payment(ui, data, invoice["id"], journal, payment_date=today,
                                  communication=am.text_of(data, "tra du"))
    assert money(paid["amount_residual"]) == money(0), paid
    after = await am.read_move(data, invoice["id"], fields)
    made = await data.records("account.payment", [("ref", "like", data.token)], ["date", "state"])
    print("  Sau khi trả:", after, made)
    return after["is_late_payment"], f"{after}, phiếu thu: {made}"


async def test_paid_on_due_date_not_late(ui, data, master, payments, guide):
    await guide.step(ui, "Thanh toán đúng ngày đến hạn", "Hạn trả là hôm nay, trả hôm nay.")
    late, detail = await late_flag(ui, data, master, payments, 0)
    await guide.shot(ui)
    assert late is False, f"Trả đúng hạn mà bị đánh dấu trả trễ: {detail}"


async def test_paid_after_due_date_is_late(ui, data, master, payments, guide):
    """QC 13615 TC04. ĐỎ CÓ CHỦ ĐÍCH (2026-12-08): hóa đơn quá hạn chưa trả thì "Trễ hạn thanh toán"
    bật, nhưng trả hết sau hạn (payment_state = paid) thì cờ tắt. Mô tả của chính trường nói cờ dùng
    cho hóa đơn đã đối trừ với ngày thanh toán muộn hơn hạn. Giữ nguyên assert cho tới khi sửa."""
    days = CASE_DATA["test_paid_after_due_date_is_late"]["days_overdue"]
    await guide.step(ui, "Thanh toán sau ngày đến hạn", f"Hạn trả cách đây {days} ngày.")
    late, detail = await late_flag(ui, data, master, payments, days)
    await guide.shot(ui)
    assert late is True, f"Trả sau hạn mà không đánh dấu trả trễ: {detail}"


async def test_payment_ref_equals_bill_number(ui, data, purchase_master, payments, guide):
    journal = await pay_journal(data)
    bill = await am.create_posted_invoice(ui, data, PURCHASE, purchase_master)
    payments.append(bill["partner_id"][0])
    assert bill["ref"], f"Hóa đơn mua test không có Số hóa đơn: {bill}"

    await guide.step(ui, "Thanh toán với Ref bằng Số hóa đơn", "Phiếu chi tạo được, không báo trùng.")
    stored = await am.read_move(data, bill["id"], ["invoice_date"])
    paid_on = datetime.strptime(stored["invoice_date"], "%Y-%m-%d").strftime(am.DATE_FORMAT)
    paid = await register_payment(ui, data, bill["id"], journal, payment_date=paid_on,
                                  communication=bill["ref"])
    await guide.shot(ui)
    assert money(paid["amount_residual"]) == money(0), paid
    made = await data.records("account.payment",
                              [("ref", "=", bill["ref"]), ("partner_id", "=", bill["partner_id"][0])],
                              ["name", "state"])
    assert len(made) == 1 and made[0]["state"] == "posted", f"Phiếu chi Ref {bill['ref']}: {made}"
