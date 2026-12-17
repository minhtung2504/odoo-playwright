"""Phân bổ phân tích (account.move): chặn phân bổ thiếu, cập nhật xuống dòng, tách cột phân tích.

Run it directly to watch it in Edge:  python tests/01_frm_ke_toan/account_move_analytic/test_account_move_analytic.py
screenshots and the Word guide go to tests/01_frm_ke_toan/account_move_analytic/results/.

Chạy ở công ty 1, sổ BILL (và KTH cho AN-04). AN-03 vào sổ nên để lại hóa đơn Đã hủy.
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
# Nghiệp vụ: kế toán phân bổ phân tích trên hóa đơn mua và bút toán tổng hợp.

# --- 1. MASTER DATA ------------------------------------------------------------------
ANALYTIC = {1: "analytic_1_Mã vụ việc", 3: "analytic_3_Departments",
            5: "analytic_5_Cost Items", 6: "analytic_6_Loại hình"}
DOC = am.Doc(
    move_type="in_invoice", menu="account_move", journal="BILL", account="156101",
    partner=("vendors", [("supplier_rank", ">", 0), ("active", "=", True)]),
    product=("products_mua", [("purchase_ok", "=", True), ("active", "=", True)]),
    analytic=ANALYTIC)
ENTRY = am.Doc(move_type="entry", menu="account_move_journal_entry", journal="KTH", analytic=ANALYTIC)
DEBIT_ACCOUNT = "156101"
CREDIT_ACCOUNT = "711801"
# Cột phân tích trên Hạng mục bút toán ứng với từng nhóm (ID nhóm -> tên trường).
PLAN_COLUMNS = {1: "analytic_account_id", 3: "x_plan3_id", 5: "x_plan5_id", 6: "x_plan6_id"}
UPDATE_ACTION = "Cập nhật Phân bổ phân tích"

# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ------------------------------------------------------
CASE_DATA = {
    "test_distribution_below_100_blocked": {"percentage": 50,
                                            "expected_error": r"phân phối phân tích 100%"},
    "test_header_distribution_updates_lines": {"lines": 2},
    "test_journal_items_split_analytic_columns": {"tab": "Hạng mục bút toán"},
    "test_entry_update_analytic_keeps_all": {"amount": Decimal("100000")},
}

# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP --------------------------------
CASES = {
    "test_distribution_below_100_blocked": ("Phân bổ 50%", "Phân bổ thiếu thì không vào sổ được."),
    "test_header_distribution_updates_lines": ("Cập nhật xuống dòng", "Phân bổ đầu chứng từ áp cho mọi dòng."),
    "test_journal_items_split_analytic_columns": ("Tách cột phân tích", "Mỗi cột đúng tài khoản của nhóm."),
    "test_entry_update_analytic_keeps_all": ("Bút toán giữ đủ phân tích", "Cập nhật không bỏ bớt (QC 10980)."),
}
FLOWS = {
    "test_distribution_below_100_blocked": ["Phân bổ thiếu rồi lưu", "Xác nhận và đọc thông báo"],
    "test_header_distribution_updates_lines": ["Đặt phân bổ đầu chứng từ", "Bấm cập nhật xuống dòng"],
    "test_journal_items_split_analytic_columns": ["Vào sổ và mở Hạng mục bút toán"],
    "test_entry_update_analytic_keeps_all": ["Lập bút toán có phân bổ", "Chạy Cập nhật Phân bổ phân tích"],
}
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================

pytestmark = [pytest.mark.integration, pytest.mark.timeout(600),
              pytest.mark.asyncio(loop_scope="module")]

GUIDE = GuideSpec(
    folder=GUIDE_DIR,
    title="Hướng dẫn nghiệp vụ Kế toán: phân bổ phân tích",
    subject="phân bổ phân tích trên chứng từ kế toán",
    stem="HuongDan_KeToan_phan_tich",
    cases=CASES,
    flows=FLOWS,
    notes=("Hóa đơn đã vào sổ không xóa được nên được để ở trạng thái Đã hủy.",),
)


def account_ids(distribution):
    """ID các tài khoản phân tích trong một phân bổ {"12,34": 100.0}."""
    return {int(part) for key in (distribution or {}) for part in key.split(",")}


async def plans_of(data, ids):
    """ID nhóm phân tích -> ID tài khoản phân tích."""
    rows = await data.call("account.analytic.account", "read", [sorted(ids), ["root_plan_id"]])
    return {row["root_plan_id"][0]: row["id"] for row in rows}


async def product_lines(data, move_id, fields):
    rows = await data.records("account.move.line",
                              [("move_id", "=", move_id), ("display_type", "=", "product")], fields)
    return sorted(rows, key=lambda row: row["id"])


async def test_distribution_below_100_blocked(ui, data, master, guide):
    case = CASE_DATA["test_distribution_below_100_blocked"]
    await guide.step(ui, "Phân bổ thiếu rồi lưu", "Dòng hàng chỉ phân bổ 50%.")
    await am.open_new(ui, DOC)
    await am.fill_invoice(ui, data, DOC, master, analytic=True, percentage=case["percentage"])
    move = await am.save_draft(ui, data)
    await guide.shot(ui)
    await am.blocked_post(ui, data, guide, move["id"], case["expected_error"])


async def test_header_distribution_updates_lines(ui, data, master, guide):
    count = CASE_DATA["test_header_distribution_updates_lines"]["lines"]
    await am.open_new(ui, DOC)
    await am.fill_invoice(ui, data, DOC, master, lines=count)

    await guide.step(ui, "Đặt phân bổ đầu chứng từ", "Chọn đủ bốn nhóm ở ô phân bổ phía trên.")
    header = ui.page.locator(".o_form_view [name='div_analytic_distribution']")
    await ui.fill_analytic_distribution("analytic_distribution", master["analytic"], within=header)
    await guide.shot(ui)

    await guide.step(ui, "Bấm cập nhật xuống dòng", "Mọi dòng nhận phân bổ của đầu chứng từ.")
    await header.locator("button[name='update_analytic_distribution']").click()
    await ui.wait.for_all()
    move = await am.save_draft(ui, data)
    await guide.shot(ui)
    wanted = (await am.read_move(data, move["id"], ["analytic_distribution"]))["analytic_distribution"]
    assert wanted and len(account_ids(wanted)) == len(master["analytic"]), f"Phân bổ đầu chứng từ: {wanted}"
    lines = await product_lines(data, move["id"], ["analytic_distribution"])
    assert len(lines) == count, lines
    for line in lines:
        assert line["analytic_distribution"] == wanted, f"Dòng không nhận đúng phân bổ: {lines}"


async def test_journal_items_split_analytic_columns(ui, data, master, guide):
    posted = await am.create_posted_invoice(ui, data, DOC, master)
    await guide.step(ui, "Vào sổ và mở Hạng mục bút toán", "Mỗi nhóm phân tích nằm ở cột riêng.")
    await am.open_record(ui, DOC, posted["id"])
    await ui.go_to_tab(CASE_DATA["test_journal_items_split_analytic_columns"]["tab"])
    await guide.shot(ui)
    line = (await product_lines(data, posted["id"], ["analytic_distribution", *PLAN_COLUMNS.values()]))[0]
    by_plan = await plans_of(data, account_ids(line["analytic_distribution"]))
    assert set(by_plan) == set(PLAN_COLUMNS), f"Dòng không đủ bốn nhóm: {line['analytic_distribution']}"
    table = ui.page.locator(".o_field_widget[name='line_ids']")
    for plan, column in PLAN_COLUMNS.items():
        assert line[column] and line[column][0] == by_plan[plan], f"Cột {column} sai: {line}"
        await expect(table.locator(f"td[name='{column}']").filter(
            has_text=re.compile(re.escape(master["analytic"][f"x_plan{plan}_id"]))).first).to_be_attached()


@pytest_asyncio.fixture(loop_scope="module")
async def entry_master(data):
    return await am.resolve_master(data, ENTRY)


async def test_entry_update_analytic_keeps_all(ui, data, entry_master, guide):
    amount = CASE_DATA["test_entry_update_analytic_keeps_all"]["amount"]
    await guide.step(ui, "Lập bút toán có phân bổ", "Dòng Nợ phân bổ đủ bốn nhóm.")
    await am.new_entry(ui, data, ENTRY, entry_master)
    await am.entry_line(ui, data, ENTRY, DEBIT_ACCOUNT, "debit", amount,
                        analytic=entry_master["analytic"])
    await am.entry_line(ui, data, ENTRY, CREDIT_ACCOUNT, "credit", amount)
    await am.click_save(ui)
    await expect(ui.page).to_have_url(re.compile(r"[#&]id=\d+"), timeout=30000)
    move = await am.only_move(data)
    await guide.shot(ui)

    async def debit_line():
        rows = await data.records("account.move.line", [("move_id", "=", move["id"]), ("debit", ">", 0)],
                                  ["analytic_distribution", *PLAN_COLUMNS.values()])
        return rows[0]

    before = (await debit_line())["analytic_distribution"]
    assert len(account_ids(before)) == len(PLAN_COLUMNS), f"Phân bổ đã nhập không đủ: {before}"

    await guide.step(ui, "Chạy Cập nhật Phân bổ phân tích", "Menu bánh răng, chọn đúng hành động.")
    menu = await ui.open_action_menu()
    await menu.get_by_text(UPDATE_ACTION, exact=True).click()
    await ui.wait.for_all()
    await guide.shot(ui)
    after = await debit_line()
    assert account_ids(after["analytic_distribution"]) == account_ids(before), (
        f"Phân bổ bị đổi sau khi cập nhật: {before} -> {after['analytic_distribution']}")
    by_plan = await plans_of(data, account_ids(before))
    for plan, column in PLAN_COLUMNS.items():
        assert after[column] and after[column][0] == by_plan[plan], f"Cột {column} bị bỏ trống: {after}"
