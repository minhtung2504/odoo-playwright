"""Phần dùng chung của các bộ test `account.move` trong 01. FRM: thao tác form, đối chiếu, dọn dẹp.

Fixture đăng nhập và master data nằm ở `conftest.py` cạnh file này. Mỗi file test khai báo `DOC`
(loại chứng từ và dữ liệu nền) và `GUIDE`.
"""
import re
from dataclasses import dataclass, field
from decimal import Decimal
from functools import partial
from uuid import uuid4

import pytest
from playwright.async_api import expect

from odoo_playwright.configuration import Settings
from odoo_playwright.testing import live_data
from odoo_playwright.testing.po_completion import rpc
from odoo_playwright.testing.support import displayed_amounts, open_menu
from odoo_playwright.ui_async import CONFIRM_DELETE_LABEL, DELETE_LABEL

DATE_FORMAT = "%d/%m/%Y"
CENT = Decimal("0.01")
MESSAGES = ".o_notification:visible, .modal-body:visible"
MOVE_FIELDS = ["id", "name", "move_type", "state", "payment_state", "amount_untaxed", "amount_tax",
               "amount_total", "amount_residual", "date", "invoice_date", "journal_id",
               "partner_id", "reversed_entry_id", "ref"]


@dataclass(frozen=True)
class Doc:
    """Một loại chứng từ: menu, dữ liệu nền và tham số dòng."""
    move_type: str
    menu: str                                   # tên file trong menus/
    journal: str                                # mã sổ nhật ký
    account: str = ""                           # tài khoản con đặt cho dòng
    partner: tuple = ()                         # (sheet master, domain)
    product: tuple = ()                         # (sheet master, domain)
    analytic: dict = field(default_factory=dict)  # ID nhóm phân tích -> sheet
    quantity: Decimal = Decimal("2")
    price: Decimal = Decimal("100000")
    serial_no: str = "1C26TPW"
    company: int = 1                            # công ty mà sổ, tài khoản ở trên thuộc về

    @property
    def lines(self):
        return ".o_field_widget[name='{}']".format(
            "line_ids" if self.move_type == "entry" else "invoice_line_ids")


# --------------------------------------------------------------------------
# Dữ liệu
# --------------------------------------------------------------------------
async def moves_of(data, **extra):
    """Chứng từ mang mã của case (mã nằm ở Diễn giải công nợ), cũ trước."""
    domain = [("description", "like", data.token)]
    domain += [(key, "=", value) for key, value in extra.items()]
    rows = await data.records("account.move", domain, MOVE_FIELDS)
    return sorted(rows, key=lambda row: row["id"])


async def only_move(data, **extra):
    rows = await moves_of(data, **extra)
    assert len(rows) == 1, f"Mong đúng một chứng từ mang mã {data.token}, có {rows}"
    return rows[0]


async def read_move(data, move_id, fields=None):
    return (await data.call("account.move", "read", [[move_id], fields or MOVE_FIELDS]))[0]


async def wait_state(data, move_id, state):
    for _ in range(40):
        move = await read_move(data, move_id)
        if move["state"] == state:
            return move
        await data.ui.page.wait_for_timeout(500)
    raise AssertionError(f"Chứng từ không sang trạng thái {state}: {move}")


async def clean(data, extra_ids=()):
    """Chưa từng vào sổ thì xóa; đã có số thì chỉ hủy được. Phiếu điều chỉnh dọn trước."""
    rows = await moves_of(data)
    ids = {row["id"] for row in rows} | set(extra_ids)
    if not ids:
        return
    reverses = await data.records("account.move", [("reversed_entry_id", "in", list(ids))], ["id"])
    ids |= {row["id"] for row in reverses}
    for move_id in sorted(ids, reverse=True):
        found = await data.records("account.move", [("id", "=", move_id)], ["name", "state"])
        if not found:
            continue
        move = found[0]
        if move["state"] == "posted":
            await data._call_tolerate_empty_result("account.move", "button_draft", [[move_id]])
        if move["name"] in ("/", False):
            await data.call("account.move", "unlink", [[move_id]])
            continue
        if move["state"] != "cancel":
            await data._call_tolerate_empty_result("account.move", "button_cancel", [[move_id]])
        print(f"  Còn lại trên server (đã hủy, không xóa được): {move['name']} id={move_id}")


def text_of(data, text):
    return f"{data.token} {text}"


def new_number():
    return "99" + str(uuid4().int)[:8]


# --------------------------------------------------------------------------
# Thao tác giao diện
# --------------------------------------------------------------------------
def widget(ui, name):
    return ui.page.locator(f".o_form_view .o_field_widget[name='{name}']:visible").first


async def type_in(ui, name, value):
    control = widget(ui, name).locator("input, textarea").first
    await control.fill(value)
    await control.press("Tab")
    await ui.wait.for_all()


async def field_text(ui, name):
    box = widget(ui, name)
    control = box.locator("input")
    if await control.count():
        return (await control.first.input_value()).strip()
    return (await box.inner_text()).strip()


async def open_list(ui, doc):
    # Tải mới trang: đổi hash trong cùng tài liệu đôi khi không mở được danh sách.
    await ui.page.goto("about:blank")
    await open_menu(ui, doc.menu)


async def open_new(ui, doc):
    await open_list(ui, doc)
    await ui.click_create()
    await expect(widget(ui, "description")).to_be_visible()


async def open_record(ui, doc, move_id):
    await ui.page.goto("about:blank")
    await ui.navigate(f"/web#id={move_id}&model=account.move&view_type=form")
    await expect(ui.page.locator(".o_form_view .o_statusbar_status").first).to_be_visible(timeout=60000)
    await ui.wait.for_all()


async def add_line(ui, data, doc, master, *, product=True, account=None, analytic=False, price=None,
                   analytic_values=None, percentage=100):
    """Thêm một dòng hóa đơn. `product=False`: chỉ nhập nhãn, tài khoản mặc định của nhật ký."""
    lines = doc.lines
    count = await ui.page.locator(f"{lines} .o_data_row").count()
    await ui.page.locator(f"{lines} .o_field_x2many_list_row_add a").first.click()
    # Đợi dòng mới thật sự có mặt, không thì gõ đè lên dòng đang sửa trước đó.
    await expect(ui.page.locator(f"{lines} .o_data_row")).to_have_count(count + 1)
    row = ui.page.locator(f"{lines} .o_data_row").nth(count)
    await expect(row).to_have_class(re.compile(r"\bo_selected_row\b"))
    row = ui.page.locator(f"{lines} .o_selected_row").first
    if product:
        await ui.fill_many2one("product_id", master["product"], within=row)
        code = master["account"] if account is None else account
    else:
        await row.locator("[name='name'] textarea, [name='name'] input").first.fill(
            text_of(data, f"dong {count + 1}"))
        code = account
    if code:
        await pick_account(ui, row, code)
    for name, value in (("quantity", doc.quantity), ("price_unit", price if price is not None else doc.price)):
        control = row.locator(f"[name='{name}'] input")
        await control.fill(str(value))
        await control.press("Tab")
        await ui.wait.for_all()
    if analytic:
        row = ui.page.locator(f"{lines} .o_selected_row").first
        if not await row.count():
            await ui.page.locator(f"{lines} .o_data_row").nth(count).locator(
                "td[name='analytic_distribution']").click()
            row = ui.page.locator(f"{lines} .o_selected_row").first
        await ui.fill_analytic_distribution("analytic_distribution",
                                            analytic_values or master["analytic"],
                                            percentage=percentage, within=row)


async def pick_account(ui, row, code):
    control = row.locator("[name='account_id'] input").first
    if (await control.input_value()).split()[:1] == [code]:
        return  # dòng đã mang đúng tài khoản: gõ lại cùng giá trị không bật gợi ý
    # Khớp đúng mã: gõ "5111" còn gợi ý cả các tài khoản con "511101"...
    option = ui.page.locator(".o-autocomplete--dropdown-menu:visible li",
                             has_text=re.compile(rf"^\s*{re.escape(code)}(\s|$)")).first
    await ui.wait.for_all()
    await pick_option(ui, control, code, option)


async def pick_option(ui, control, text, option):
    """Gõ vào ô gợi ý rồi bấm `option`; dòng bị vẽ lại sau onchange xóa mất chữ thì gõ lại."""
    for attempt in range(3):
        await control.fill(text)
        try:
            await option.click(timeout=15000)
            break
        except Exception:
            if attempt == 2:
                raise
            await control.fill("")
            await ui.wait.for_all()
    await ui.wait.for_all()


async def fill_invoice(ui, data, doc, master, *, partner=True, invoice_date=True, number=True,
                       analytic=False, product=True, account=None, price=None, lines=1,
                       percentage=100, before_lines=None):
    """Điền một hóa đơn/biên lai; các cờ cho phép bỏ đúng thứ case muốn thiếu."""
    # "Hôm nay" theo server, đọc trước khi chọn đối tác: phía mua là Ngày hạch toán, phía bán
    # (không có ô đó) là Ngày đến hạn.
    purchase = doc.move_type.startswith("in_")
    today = await field_text(ui, "date" if purchase else "invoice_date_due")
    if partner:
        await ui.fill_many2one("partner_id", master["partner"])
    if number:
        await type_in(ui, "serial_no", doc.serial_no)
        await type_in(ui, "ref", new_number())
    await type_in(ui, "description", text_of(data, "test tu dong, khong dung"))
    if invoice_date:
        await type_in(ui, "invoice_date", today)
    if before_lines:
        await before_lines()
    for _ in range(lines):
        await add_line(ui, data, doc, master, product=product, account=account,
                       analytic=analytic, price=price, percentage=percentage)
    await type_in(ui, "tax_description", text_of(data, "hang hoa test"))


async def clear_analytic(ui, doc):
    """Xóa trong popup mọi phân bổ phân tích mà hệ thống tự điền trên dòng đầu."""
    await ui.page.locator(f"{doc.lines} .o_data_row").first.locator("td[name='analytic_distribution']").click()
    row = ui.page.locator(f"{doc.lines} .o_selected_row").first
    await row.locator("[name='analytic_distribution']").first.click()
    popup = ui.page.locator(".analytic_distribution_popup").last
    await popup.wait_for()
    delete = popup.locator("tbody .fa-trash-o, tbody .fa-trash, tbody .o_list_record_remove")
    for _ in range(10):
        if not await delete.count():
            break
        await delete.first.click()
        await ui.wait.for_all()
    close = popup.locator(".popupButtons .o_button")
    if await close.count():
        await close.first.click()
    await popup.wait_for(state="hidden")
    await ui.wait.for_all()


async def click_save(ui):
    button = ui.page.locator(".o_form_button_save:visible")
    await button.first.click()
    await ui.wait.for_all()
    # web_save có thể chậm hơn wait.for_all: đợi nút Lưu biến mất, trừ khi form báo lỗi.
    refused = ui.page.locator(f"{MESSAGES}, .o_form_view .o_field_invalid, .o_form_view .o_invalid_cell")
    for _ in range(120):
        if not await button.count() or await refused.count():
            break
        await ui.page.wait_for_timeout(500)


async def save_draft(ui, data, known=()):
    """Lưu và trả về chứng từ nháp mới của case; `known` là ID các chứng từ đã lập trước đó."""
    await click_save(ui)
    await expect(ui.page).to_have_url(re.compile(r"[#&]id=\d+"), timeout=30000)
    rows = [row for row in await moves_of(data) if row["id"] not in known]
    assert len(rows) == 1, f"Mong đúng một chứng từ mới mang mã {data.token}, có {rows}"
    move = rows[0]
    assert move["state"] == "draft" and move["name"] == "/", move
    return move


def status_button(ui, method):
    return ui.page.locator(f".o_statusbar_buttons button[name='{method}']:visible")


async def einvoice_links(call, journal_id):
    """Cấu hình hóa đơn điện tử đang gắn trên sổ, dạng {tên trường: giá trị}; rỗng là không gắn."""
    fields = await call("account.journal", "fields_get", [], attributes=["type"])
    names = [name for name in ("account_einvoice_serial_id", "einvoice_service_id") if name in fields]
    if not names:
        return {}
    setting = (await call("account.journal", "read", [[journal_id], names]))[0]
    return {name: setting[name] for name in names if setting[name]}


async def guard_post(ui):
    """Trước khi vào sổ: bỏ qua case nếu sổ thật của chứng từ đang mở gắn hóa đơn điện tử."""
    url = ui.page.url
    record = re.search(r"[#&?]id=(\d+)", url)
    assert record and "model=account.move" in url, (
        f"Không xác định được chứng từ sắp vào sổ nên không bấm Xác Nhận: {url}")
    call = partial(rpc, ui)
    move = (await call("account.move", "read", [[int(record[1])], ["journal_id"]]))[0]
    journal_id, journal_name = move["journal_id"]
    linked = await einvoice_links(call, journal_id)
    if linked:
        pytest.skip(f"Chứng từ đang dùng sổ {journal_name} có gắn hóa đơn điện tử {linked}: "
                    "không vào sổ để tránh phát hành hóa đơn thật")


async def press(ui, method):
    if method == "action_post":
        await guard_post(ui)
    await status_button(ui, method).first.click()
    await ui.wait.for_all()


async def expect_buttons(ui, buttons):
    for method in buttons.get("visible", []):
        await expect(status_button(ui, method).first).to_be_visible()
    for method in buttons.get("hidden", []):
        await expect(status_button(ui, method)).to_have_count(0)


async def expect_locked(ui, names):
    for name in names:
        await expect(widget(ui, name)).to_have_class(re.compile(r"\bo_readonly_modifier\b"))


async def expect_invalid(ui, names):
    for name in names:
        await expect(widget(ui, name)).to_have_class(re.compile(r"\bo_field_invalid\b"))


async def expect_message(ui, pattern):
    message = ui.page.locator(MESSAGES).filter(has_text=re.compile(pattern, re.IGNORECASE))
    await expect(message.first).to_be_visible(timeout=30000)
    print("  Thông báo:", " ".join((await message.first.inner_text()).split())[:300])


async def close_dialogs(ui):
    for _ in range(3):
        if not await ui.page.locator(".modal-dialog:visible").count():
            return
        await ui.page.keyboard.press("Escape")
        await ui.page.wait_for_timeout(500)


async def attempt_delete(ui, pattern):
    menu = await ui.open_action_menu()
    await menu.get_by_text(DELETE_LABEL, exact=True).first.click()
    await ui.page.locator(".modal-dialog:visible").last.get_by_role(
        "button", name=CONFIRM_DELETE_LABEL).click()
    await expect_message(ui, pattern)


async def create_posted_invoice(ui, data, doc, master, *, known=(), taxes=None, **options):
    """Lập và vào sổ một hóa đơn làm chứng từ gốc. `taxes`: thay thuế của dòng đầu."""
    await open_new(ui, doc)
    await fill_invoice(ui, data, doc, master, analytic=True, **options)
    if taxes is not None:
        await set_taxes(ui, doc, taxes)
    move = await save_draft(ui, data, known)
    await press(ui, "action_post")
    return await wait_state(data, move["id"], "posted")


async def open_reverse_wizard(ui):
    await press(ui, "action_reverse")
    modal = ui.page.locator(".modal-dialog:visible").last
    await expect(modal.locator("button[name='refund_moves']")).to_be_visible()
    return modal


async def confirm_reverse(ui, data, origin, reason):
    """Điền lý do, bấm nút đảo trong wizard, trả về phiếu điều chỉnh vừa sinh."""
    modal = await open_reverse_wizard(ui)
    control = modal.locator("[name='reason'] input, [name='reason'] textarea")
    if reason:
        if not await control.count():
            raise AssertionError("Hộp thoại Điều Chỉnh Giảm không có ô Lý do")
        await control.first.fill(reason)
        await control.first.press("Tab")
        await ui.wait.for_all()
    await modal.locator("button[name='refund_moves']").click()
    await ui.wait.for_all()
    for _ in range(40):
        rows = await data.records("account.move", [("reversed_entry_id", "=", origin["id"])], MOVE_FIELDS)
        if rows:
            return rows[0]
        await ui.page.wait_for_timeout(500)
    texts = await ui.page.locator(MESSAGES).all_inner_texts()
    raise AssertionError(f"Wizard không sinh phiếu điều chỉnh: {texts}")


async def edit_row(ui, doc, index=0, cell="price_unit"):
    """Đưa dòng thứ `index` vào chế độ sửa (bấm vào ô `cell`)."""
    row = ui.page.locator(f"{doc.lines} .o_data_row").nth(index)
    if "o_selected_row" not in (await row.get_attribute("class") or ""):
        await row.locator(f"td[name='{cell}']").click()
        await ui.wait.for_all()
    await expect(row).to_have_class(re.compile(r"\bo_selected_row\b"))
    return row


async def set_cell(ui, doc, name, value, index=0):
    row = await edit_row(ui, doc, index)
    control = row.locator(f"[name='{name}'] input").first
    await control.fill(str(value))
    await control.press("Tab")
    await ui.wait.for_all()


async def set_taxes(ui, doc, names, index=0):
    """Bỏ thuế đang có trên dòng rồi chọn đúng các thuế trong `names`."""
    row = await edit_row(ui, doc, index)
    box = row.locator("[name='tax_ids']").first
    delete = box.locator(".o_tag .o_delete")
    for _ in range(10):
        if not await delete.count():
            break
        await delete.first.click()
        await ui.wait.for_all()
    for name in names:
        option = ui.page.locator(".o-autocomplete--dropdown-menu:visible li",
                                 has_text=re.compile(rf"^\s*{re.escape(name)}\s*$")).first
        await pick_option(ui, box.locator("input").first, name, option)
    await expect(box.locator(".o_tag")).to_have_count(len(names))


async def new_entry(ui, data, doc, master):
    """Mở bút toán thủ công mới ở đúng sổ, đã điền Diễn giải công nợ mang mã của case."""
    await open_new(ui, doc)
    await ui.fill_many2one("journal_id", master["journal"]["name"])
    await type_in(ui, "description", text_of(data, "but toan test"))


async def entry_line(ui, data, doc, account, side, amount, analytic=None):
    """Thêm một dòng bút toán; `side` là "debit" hoặc "credit"."""
    count = await ui.page.locator(f"{doc.lines} .o_data_row").count()
    await ui.page.locator(f"{doc.lines} .o_field_x2many_list_row_add a").first.click()
    await expect(ui.page.locator(f"{doc.lines} .o_data_row")).to_have_count(count + 1)
    await expect(ui.page.locator(f"{doc.lines} .o_data_row").nth(count)).to_have_class(
        re.compile(r"\bo_selected_row\b"))
    row = ui.page.locator(f"{doc.lines} .o_selected_row").first
    await pick_account(ui, row, account)
    await row.locator("[name='name'] textarea, [name='name'] input").first.fill(
        text_of(data, f"dong {count + 1}"))
    control = row.locator(f"[name='{side}'] input")
    await control.fill(str(amount))
    await control.press("Tab")
    await ui.wait.for_all()
    if analytic:
        row = await edit_row(ui, doc, count, "account_id")
        await ui.fill_analytic_distribution("analytic_distribution", analytic, within=row)


# --------------------------------------------------------------------------
# Master data
# --------------------------------------------------------------------------
async def resolve_master(data, doc, current=None):
    """Hỏi lại Odoo các bản ghi có sẵn mà `doc` cần; thiếu hoặc không an toàn thì bỏ qua case."""
    # `current`: công ty giao diện đang đứng, khi case tự chuyển khỏi ODOO_TEST_COMPANY.
    configured = str(current) if current else (Settings.load().test_company or "").strip()
    if configured != str(doc.company):
        pytest.skip(f"Bộ test này dùng sổ và tài khoản của công ty {doc.company}: đặt "
                    f"ODOO_TEST_COMPANY={doc.company} (đang là {configured or 'trống'})")
    company = doc.company
    chosen = {}

    async def pick(model, sheet, label, **options):
        return await live_data.choose_from_sheet(data, model, sheet, label=label, **options)

    if doc.partner:
        sheet, domain = doc.partner
        chosen["partner"] = (await pick("res.partner", sheet, "Đối tác",
                                        where=lambda row: row.get("company_type") == "company",
                                        domain=domain)).name
    if doc.product:
        sheet, domain = doc.product
        chosen["product"] = (await pick("product.product", sheet, "Sản phẩm",
                                        where=live_data.applied_tax, domain=domain)).name
    journals = await data.call("account.journal", "search_read",
                               [[("code", "=", doc.journal), ("company_id", "=", company)]],
                               fields=["code", "name"])
    if len(journals) != 1:
        pytest.skip(f"Cần đúng một sổ {doc.journal} ở công ty {company}, tìm thấy {len(journals)}")
    chosen["journal"] = journals[0]
    # Không bao giờ vào sổ trên sổ có gắn hóa đơn điện tử: vào sổ là phát hành hóa đơn thật.
    linked = await einvoice_links(data.call, journals[0]["id"])
    if linked:
        pytest.skip(f"Sổ {doc.journal} đang gắn hóa đơn điện tử {linked}: không chạy để tránh "
                    "phát hành hóa đơn thật")
    # Chỉ bút toán chọn sổ bằng cách gõ tên; hóa đơn dùng sổ mặc định và được đối chiếu ID.
    same_name = 1 if doc.move_type != "entry" else await data.call(
        "account.journal", "search_count",
        [[("name", "ilike", journals[0]["name"]), ("company_id", "=", company)]])
    if same_name != 1:
        pytest.skip(f"Tên sổ '{journals[0]['name']}' trùng một phần với {same_name - 1} sổ khác: "
                    "ô chọn sổ sẽ không chọn chắc chắn đúng")
    chosen["account"] = doc.account
    chosen["analytic"] = {}
    for plan, sheet in doc.analytic.items():
        record = await pick("account.analytic.account", sheet, f"Nhóm phân tích {plan}",
                            domain=[("plan_id", "=", plan)], pool_domain=[("plan_id", "=", plan)],
                            fields=["plan_id"])
        chosen["analytic"][f"x_plan{plan}_id"] = record.name
    chosen["company"] = company
    print(f"  Dữ liệu: {chosen}")
    return chosen


# --------------------------------------------------------------------------
# Đối chiếu
# --------------------------------------------------------------------------
async def assert_amounts(ui, data, doc, master, move_id, *, state):
    """Đúng trạng thái, đúng nhật ký, tiền khớp ở cả database lẫn trên form."""
    move = await read_move(data, move_id)
    assert move["state"] == state, f"Đang ở trạng thái {move['state']}, cần {state}"
    assert move["move_type"] == doc.move_type, move
    assert move["journal_id"][0] == master["journal"]["id"], move["journal_id"]
    lines = await data.records("account.move.line",
                               [("move_id", "=", move_id), ("display_type", "=", "product")], ["tax_ids"])
    assert len(lines) == 1, f"Chứng từ test phải có đúng 1 dòng, có {len(lines)}"
    taxes = await data.call("account.tax", "read", [lines[0]["tax_ids"], ["amount", "price_include"]])
    if any(tax["price_include"] for tax in taxes):
        pytest.skip("Thuế của sản phẩm đã gồm trong giá: phép tính tay không áp dụng")
    untaxed = doc.quantity * doc.price
    tax = sum((untaxed * Decimal(str(t["amount"])) / 100 for t in taxes), Decimal(0))
    expected = {"amount_untaxed": untaxed, "amount_tax": tax, "amount_total": untaxed + tax}
    displayed = await displayed_amounts(ui)
    for name, value in expected.items():
        value = value.quantize(CENT)
        stored = Decimal(str(move[name])).quantize(CENT)
        assert stored == value, f"Đã lưu {name} = {move[name]}, cần {value}"
        assert name in displayed, f"Form không hiển thị {name}"
        assert displayed[name] == value, f"Form hiển thị {displayed[name]} cho {name}, cần {value}"
    return move


async def blocked_post(ui, data, guide, move_id, pattern):
    """Bấm Xác Nhận, đợi đúng thông báo chặn; chứng từ phải còn nháp chưa có số."""
    await guide.step(ui, "Xác nhận và đọc thông báo", "Bấm Xác Nhận, đọc lý do bị chặn.")
    await press(ui, "action_post")
    await expect_message(ui, pattern)
    await guide.shot(ui)
    move = await read_move(data, move_id)
    assert move["state"] == "draft" and move["name"] == "/", move
