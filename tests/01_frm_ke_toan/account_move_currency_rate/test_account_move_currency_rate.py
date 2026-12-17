"""Tỷ giá theo hóa đơn (account.move): nhập tỷ giá tay cho hóa đơn ngoại tệ.

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_currency_rate/test_account_move_currency_rate.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_currency_rate/results/.

Chạy ở công ty 1, sổ INV; USD phải đang bật sẵn, không sửa bảng tỷ giá. CR-03 vào sổ nên để lại
hóa đơn Đã hủy.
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

from dataclasses import replace
from decimal import Decimal

import pytest
from playwright.async_api import expect

from odoo_playwright.testing.guide import GuideSpec

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import am_common as am

# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
# Nghiệp vụ: kế toán lập hóa đơn ngoại tệ với tỷ giá riêng của hóa đơn.

# --- 1. MASTER DATA ------------------------------------------------------------------
DOC = am.Doc(
    move_type="out_invoice", menu="account_move_customer_invoice", journal="INV", account="511101",
    partner=("customers", [("customer_rank", ">", 0), ("active", "=", True)]),
    product=("products_ban", [("sale_ok", "=", True), ("active", "=", True)]),
    analytic={1: "analytic_1_Mã vụ việc", 3: "analytic_3_Departments",
              4: "analytic_4_Revenue Items", 6: "analytic_6_Loại hình"})
FOREIGN = "USD"
LOCAL = "VND"

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
CASE_DATA = {
    "test_manual_rate_shown_for_foreign_currency": {},
    "test_manual_rate_required_when_ticked": {"expected_error": "Trường tỷ giá là bắt buộc"},
    # 100 USD x 25.000 = 2.500.000 VND (QC 10823 TC03-05).
    "test_manual_rate_converts_to_vnd": {"price": Decimal("100"), "rate": Decimal("25000"),
                                         "local": Decimal("2500000")},
    "test_vnd_invoice_hides_rate": {},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP --------------------------------
CASES = {
    "test_manual_rate_shown_for_foreign_currency": ("Hiện ô tỷ giá", "Chọn USD thì nhập được tỷ giá."),
    "test_manual_rate_required_when_ticked": ("Bắt buộc nhập tỷ giá", "Đã tick mà để trống thì không lưu được."),
    "test_manual_rate_converts_to_vnd": ("Quy đổi đúng", "Bút toán ghi VND theo tỷ giá đã nhập."),
    "test_vnd_invoice_hides_rate": ("VND không hiện", "Hóa đơn VND không có ô tỷ giá."),
}
FLOWS = {
    "test_manual_rate_shown_for_foreign_currency": ["Chọn tiền tệ USD"],
    "test_manual_rate_required_when_ticked": ["Tick tỷ giá, để trống rồi lưu"],
    "test_manual_rate_converts_to_vnd": ["Lập hóa đơn 100 USD tỷ giá 25.000", "Vào sổ"],
    "test_vnd_invoice_hides_rate": ["Mở hóa đơn VND"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(600),
              pytest.mark.asyncio(loop_scope="module")]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: tỷ giá theo hóa đơn",
    subject="hóa đơn ngoại tệ",
    stem="HuongDan_KeToan_ty_gia",
    cases=CASES,
    flows=FLOWS,
    notes=("Không sửa bảng tỷ giá chung.",),
)


async def choose_currency(ui, name):
    if await am.field_text(ui, "currency_id") != name:
        await ui.fill_many2one("currency_id", name)
        await ui.wait.for_all()


async def tick_manual_rate(ui):
    box = am.widget(ui, "manual_currency_rate_active").locator("input")
    if not await box.is_checked():
        await box.dispatch_event("click")
        await ui.wait.for_all()
    await expect(box).to_be_checked()


async def test_manual_rate_shown_for_foreign_currency(ui, data, master, guide):
    await am.open_new(ui, DOC)
    await guide.step(ui, "Chọn tiền tệ USD", "Checkbox và ô Tỷ giá hiện ra.")
    await choose_currency(ui, FOREIGN)
    await expect(am.widget(ui, "manual_currency_rate_active")).to_be_visible()
    await tick_manual_rate(ui)
    await expect(am.widget(ui, "manual_currency_rate")).to_be_visible()
    await guide.shot(ui)


async def test_manual_rate_required_when_ticked(ui, data, master, guide):
    await am.open_new(ui, DOC)

    async def currency():
        await choose_currency(ui, FOREIGN)
        await tick_manual_rate(ui)

    await am.fill_invoice(ui, data, DOC, master, before_lines=currency)
    await guide.step(ui, "Tick tỷ giá, để trống rồi lưu", "Xóa trắng ô Tỷ giá rồi bấm Lưu.")
    control = am.widget(ui, "manual_currency_rate").locator("input").first
    await control.fill("")
    await control.press("Tab")
    await ui.wait.for_all()
    await am.click_save(ui)
    await am.expect_message(ui, CASE_DATA["test_manual_rate_required_when_ticked"]["expected_error"])
    await guide.shot(ui)
    assert not await am.moves_of(data), "Hóa đơn vẫn lưu được khi để trống tỷ giá"


async def test_manual_rate_converts_to_vnd(ui, data, master, guide):
    case = CASE_DATA["test_manual_rate_converts_to_vnd"]
    doc = replace(DOC, quantity=Decimal("1"), price=case["price"])

    async def currency():
        await choose_currency(ui, FOREIGN)
        await tick_manual_rate(ui)
        await am.type_in(ui, "manual_currency_rate", str(case["rate"]))

    await guide.step(ui, "Lập hóa đơn 100 USD tỷ giá 25.000", "Không thuế để số quy đổi tròn.")
    await am.open_new(ui, doc)
    await am.fill_invoice(ui, data, doc, master, analytic=True, before_lines=currency)
    await am.set_taxes(ui, doc, [])
    move = await am.save_draft(ui, data)
    assert Decimal(str(move["amount_total"])) == case["price"], move
    await guide.shot(ui)

    await guide.step(ui, "Vào sổ", "Mỗi bên 2.500.000 VND, nguyên tệ 100 USD.")
    await am.press(ui, "action_post")
    await am.wait_state(data, move["id"], "posted")
    await guide.shot(ui)
    lines = await data.records("account.move.line", [("move_id", "=", move["id"])],
                               ["debit", "credit", "amount_currency", "currency_id"])
    assert sum(Decimal(str(line["debit"])) for line in lines) == case["local"], lines
    assert sum(Decimal(str(line["credit"])) for line in lines) == case["local"], lines
    assert sorted(Decimal(str(line["amount_currency"])) for line in lines) == [-case["price"], case["price"]], lines
    assert all(line["currency_id"][1] == FOREIGN for line in lines), lines


async def test_vnd_invoice_hides_rate(ui, data, master, guide):
    await am.open_new(ui, DOC)
    await guide.step(ui, "Mở hóa đơn VND", "Không có checkbox tỷ giá.")
    await choose_currency(ui, LOCAL)
    await expect(am.widget(ui, "currency_id")).to_be_visible()
    await expect(am.widget(ui, "manual_currency_rate_active")).to_have_count(0)
    await expect(am.widget(ui, "manual_currency_rate")).to_have_count(0)
    await guide.shot(ui)
