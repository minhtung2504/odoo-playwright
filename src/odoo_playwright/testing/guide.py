"""One run of live tests written up as a Word walkthrough, with a progress panel on screen.

`tests/test_purchase_order.py` and `tests/test_sale_order.py` both build their guide here:
each declares its own cases, step flows and cover text, and gets the same browser panel,
the same screenshots and the same document layout.

A test file wires it up with three pieces:

    GUIDE = GuideSpec(folder=..., title=..., subject=..., stem=..., cases=CASES, flows=FLOWS)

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

**Name `guide` last in a test's parameters.** Fixtures tear down in reverse order of setup, so
a `guide` created last is finalised first, while the browser is still open and the verdict can
still be drawn on it.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from odoo_playwright.testing.support import panel_placement, show_step, step_pause_ms

# The step panel keeps this id so a screenshot can hide exactly it and nothing else.
HIDE_BANNER = "v => { const e = document.getElementById('pw-test-step'); if (e) e.style.visibility = v; }"


@dataclass
class GuideSpec:
    """What one test file wants its guide to look like."""

    folder: Path
    title: str
    subject: str
    stem: str
    cases: dict
    flows: dict = field(default_factory=dict)
    notes: tuple = ()


def short_hint(how, limit=165):
    """The first sentence or two of a step's instructions, short enough for the panel."""
    text = " ".join(how.split())
    if len(text) <= limit:
        return text
    return text[:text.rfind(" ", 0, limit)] + " …"


class GuideCase:
    """One test's steps: a progress panel in the browser while it runs, screenshots for the guide."""

    def __init__(self, book, number, key, title, purpose, plan=()):
        self.book, self.number, self.title, self.purpose = book, number, title, purpose
        self.key = key
        self.plan = list(plan)
        self.position = -1
        self.jumped = set()
        self.steps = []
        self.pending = None
        self.result = ("Chưa chạy", "")
        self.ui = None  # the last UI this case drove, so the verdict lands on that screen

    def advance(self, title):
        """Place this step in the declared flow, crossing out whatever it passed over."""
        try:
            index = self.plan.index(title, self.position + 1)
        except ValueError:
            index = self.position + 1
            self.plan.insert(index, title)
            print("[STEP] (chưa khai báo trong FLOWS[" + self.key + "]): " + title, flush=True)
        self.jumped.update(range(self.position + 1, index))
        self.position = index

    def panel(self):
        states = []
        for index, title in enumerate(self.plan):
            if index in self.jumped:
                state = "skipped"
            elif index < self.position:
                state = "done"
            elif index == self.position:
                state = "current"
            elif index == self.position + 1:
                state = "next"
            else:
                state = "later"
            states.append({"title": title, "state": state})
        return states

    def verdict_panel(self, failed):
        """The same checklist once the case is over: what ran, and where it stopped if it broke."""
        states = []
        for index, title in enumerate(self.plan):
            if index in self.jumped:
                state = "skipped"
            elif index < self.position:
                state = "done"
            elif index == self.position:
                state = "failed" if failed else "done"
            else:
                state = "later"
            states.append({"title": title, "state": state})
        return states

    async def hold(self, ui=None):
        """Leave the screen the last action produced up long enough to be seen."""
        page = getattr(ui or self.ui, "page", None)
        pause = step_pause_ms("after")
        if pause and page is not None and not page.is_closed():
            await page.wait_for_timeout(pause)

    async def step(self, ui, title, how, *, document=True):
        if self.position >= 0:  # a step already ran in this case: let its result be seen first
            await self.hold(ui)
        self.ui = ui
        self.advance(title)
        await show_step(ui, title, flow=f"{self.number}. {self.title}", flow_id=self.key,
                        steps=self.panel(), hint=short_hint(how))
        self.pending = (title, how) if document else None

    async def announce_result(self):
        """Put Đạt / Lỗi / Bỏ qua on screen when the case ends, and leave it up to be read.

        Best effort: the browser may already be gone by the time a fixture tears down, and a
        verdict nobody can see is not worth failing a passing test over.
        """
        label, note = self.result
        if self.ui is None or panel_placement() is None:
            return
        page = getattr(self.ui, "page", None)
        if page is None or page.is_closed():
            return
        try:
            await self.hold()
            await show_step(self.ui, label, flow=f"{self.number}. {self.title}", flow_id=self.key,
                            steps=self.verdict_panel(label == "Lỗi"), hint=note,
                            result=self.result, hold=False)
            await page.wait_for_timeout(step_pause_ms("result"))
        except Exception as error:
            print("[STEP] không hiển thị được kết quả trên màn hình: " + str(error)[:120], flush=True)

    async def shot(self, ui):
        """Capture the screen the current step ends on, without the test panel."""
        if self.pending is None:
            return
        title, how = self.pending
        self.pending = None
        path = self.book.images / f"{self.number:02d}_{len(self.steps) + 1:02d}.jpg"
        await ui.page.evaluate(HIDE_BANNER, "hidden")
        try:
            await ui.page.screenshot(path=str(path), type="jpeg", quality=80,
                                     mask=[ui.page.locator("input[type=password]")])
        finally:
            await ui.page.evaluate(HIDE_BANNER, "visible")
        self.steps.append((title, how, path))


class GuideBook:
    """Every case of one run, written out as a Word guide when the module finishes."""

    def __init__(self, spec: GuideSpec):
        self.spec = spec
        self.folder = Path(spec.folder)
        self.images = self.folder / "anh"
        self.images.mkdir(parents=True, exist_ok=True)
        for old in self.images.glob("*.jpg"):
            old.unlink()
        self.cases = []
        self.started = datetime.now()

    def begin(self, key):
        title, purpose = self.spec.cases.get(key, (key, ""))
        case = GuideCase(self, len(self.cases) + 1, key, title, purpose,
                         self.spec.flows.get(key, ()))
        self.cases.append(case)
        return case

    def write(self):
        from docx import Document
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        from docx.oxml.ns import qn
        from docx.shared import Cm, Pt, RGBColor

        doc = Document()
        section = doc.sections[0]
        section.page_width, section.page_height = Cm(21), Cm(29.7)
        for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
            setattr(section, side, Cm(2))
        for name, size, bold in (("Normal", 11, False), ("Title", 22, True),
                                 ("Heading 1", 16, True), ("Heading 2", 12.5, True)):
            style = doc.styles[name]
            style.font.name, style.font.size, style.font.bold = "Arial", Pt(size), bold
            fonts = style.element.get_or_add_rPr().get_or_add_rFonts()
            for theme in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
                fonts.attrib.pop(qn(theme), None)
            fonts.set(qn("w:eastAsia"), "Arial")
            if name != "Normal":
                style.font.color.rgb = RGBColor(0x10, 0x2D, 0x49)
                style.paragraph_format.keep_with_next = True
                style.paragraph_format.space_before = Pt(14 if name == "Heading 1" else 10)
                style.paragraph_format.space_after = Pt(6)

        doc.add_paragraph(self.spec.title, style="Title")
        doc.add_paragraph(f"Đối tượng: {self.spec.subject}. Ảnh chụp tự động từ bộ auto test "
                          f"lúc {self.started:%H:%M ngày %d/%m/%Y} trên môi trường integration.")
        doc.add_paragraph("Giao diện Odoo trong ảnh dùng tiếng Anh, nên tên nút và tên ô được giữ "
                          "nguyên tiếng Anh trong ngoặc kép.")
        for note in self.spec.notes:
            doc.add_paragraph(note)

        doc.add_heading("Kết quả lần chạy", level=1)
        widths = (Cm(7.5), Cm(2.5), Cm(7))
        table = doc.add_table(rows=1, cols=3)
        table.style = "Table Grid"
        for cell, text, width in zip(table.rows[0].cells, ("Mục", "Kết quả", "Ghi chú"), widths):
            cell.width = width
            cell.paragraphs[0].add_run(text).bold = True
        for case in self.cases:
            cells = table.add_row().cells
            for cell, text, width in zip(cells, (f"{case.number}. {case.title}", *case.result), widths):
                cell.width = width
                cell.text = text

        for case in self.cases:
            if not case.steps:
                continue
            doc.add_page_break()
            doc.add_heading(f"{case.number}. {case.title}", level=1)
            doc.add_paragraph(case.purpose)
            for index, (title, how, path) in enumerate(case.steps, 1):
                doc.add_heading(f"Bước {index}: {title}", level=2)
                if how:
                    doc.add_paragraph(how)
                doc.add_picture(str(path), width=Cm(17))
                doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

        path = self.folder / f"{self.spec.stem}.docx"
        try:
            doc.save(path)
        except PermissionError:
            # The previous guide is open in Word; keep it and write this run beside it.
            path = self.folder / f"{self.spec.stem}_{datetime.now():%Y%m%d_%H%M%S}.docx"
            doc.save(path)
        return path


def outcome_of(node):
    report = getattr(node, "rep_call", None) or getattr(node, "rep_setup", None)
    if report is None:
        return "Chưa chạy", ""
    if report.skipped:
        reason = report.longrepr[2] if isinstance(report.longrepr, tuple) else str(report.longrepr)
        return "Bỏ qua", reason.removeprefix("Skipped: ")
    if report.failed:
        lines = [line for line in report.longreprtext.splitlines() if line.strip()]
        return "Lỗi", (lines[-1] if lines else "")[:300]
    return "Đạt", ""
