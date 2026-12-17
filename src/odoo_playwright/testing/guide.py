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

import json
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from playwright.async_api import Error as PlaywrightError

from odoo_playwright.testing.support import panel_placement, show_step, step_pause_ms

# The step panel keeps this id so a screenshot can hide exactly it and nothing else.
HIDE_BANNER = "v => { const e = document.getElementById('pw-test-step'); if (e) e.style.visibility = v; }"

# Red numbered boxes drawn over the page for one screenshot, then removed.
DRAW_MARKS = """boxes => {
  const root = document.createElement('div');
  root.id = 'pw-marks';
  const add = (css, text) => {
    const el = document.createElement('div');
    el.style.cssText = 'position:fixed;z-index:2147483647;pointer-events:none;' + css;
    el.textContent = text;
    root.appendChild(el);
  };
  const taken = boxes.map(b => [b.x - 3, b.y - 3, b.width + 6, b.height + 6]);
  const free = ([x, y]) => x >= 0 && y >= 0 && x + 24 <= innerWidth && y + 24 <= innerHeight
      && !taken.some(([l, t, w, h]) => x < l + w && x + 24 > l && y < t + h && y + 24 > t);
  for (const b of boxes) {
    add(`left:${b.x - 3}px;top:${b.y - 3}px;width:${b.width + 6}px;height:${b.height + 6}px;`
        + 'box-sizing:border-box;border:3px solid #e60000;border-radius:4px;', '');
    const middle = b.y + b.height / 2 - 12;
    const spots = [[b.x - 29, middle], [b.x, b.y - 29], [b.x, b.y + b.height + 5],
                   [b.x + b.width + 5, middle]];
    const [left, top] = spots.find(free) || [Math.max(0, b.x - 12), Math.max(0, b.y - 12)];
    taken.push([left, top, 24, 24]);
    add(`left:${left}px;top:${top}px;width:24px;height:24px;border-radius:12px;`
        + 'background:#e60000;color:#fff;font:bold 14px/24px Arial;text-align:center;', b.n);
  }
  document.body.appendChild(root);
}"""
CLEAR_MARKS = "() => document.getElementById('pw-marks')?.remove()"


async def mark_boxes(marks):
    """Viewport boxes of the first visible match of each locator, numbered in the order given."""
    found = []
    for number, locator in enumerate(marks, 1):
        try:
            for index in range(await locator.count()):
                item = locator.nth(index)
                if await item.is_visible():
                    await item.scroll_into_view_if_needed(timeout=2000)
                    found.append((number, item))
                    break
        except PlaywrightError as error:
            print(f"[STEP] không tô được mục ({number}): {str(error)[:120]}", flush=True)
    boxes = []
    for number, item in found:  # measured after all scrolling, so every box is where it now is
        box = await item.bounding_box()
        if box:
            boxes.append({**box, "n": number})
    return boxes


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
    # Chạy lại vài case thì tài liệu vẫn giữ kết quả các case không chạy (lưu ở <stem>.json).
    keep_previous: bool = False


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
        self.current = None  # the current step's (title, how, shots) once it has a screenshot
        self.result = ("Chưa chạy", "")
        self.ran = datetime.now()
        self.where = ("", "")  # (kỳ, nút) đang làm, để case lỗi thì báo đúng chỗ
        self.errors = []  # lỗi đã ghi của case chạy tiếp sau khi một nút hỏng
        self.failed_positions = set()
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
            if index in self.failed_positions:
                state = "failed"
            elif index in self.jumped:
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
            if index in self.failed_positions:
                state = "failed"
            elif index in self.jumped:
                state = "skipped"
            elif index < self.position:
                state = "done"
            elif index == self.position:
                state = "failed" if failed and self._unrecorded() else "done"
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
        self.current = None
        self.where = ("", "")

    def set_how(self, how):
        """Replace the step's instructions once the screen told what they are (before a shot)."""
        if self.pending is not None and self.current is None:
            self.pending = (self.pending[0], how)

    def at(self, period="", button=""):
        """Say which period and button the next action is on; a failure is reported there."""
        self.where = (period, button)

    def add_error(self, error):
        """Keep a failure of the current step and let the case go on to its other buttons."""
        self.errors.append({**self._here(), "error": error[:300]})
        self.failed_positions.add(self.position)

    def _here(self):
        step = self.plan[self.position] if 0 <= self.position < len(self.plan) else ""
        return {"step": step, "period": self.where[0], "button": self.where[1]}

    def failures(self):
        """Every failure of this case (step, period, button, message); empty unless it failed."""
        label, note = self.result
        if label != "Lỗi":
            return []
        failures = list(self.errors)
        if self._unrecorded():
            failures.append({**self._here(), "error": note})
        return failures

    def _unrecorded(self):
        """False when the case failed only to report the errors add_error already kept.

        A suite that collects errors ends on "<n> lỗi ở ..."; any other message is a separate
        failure (a crash after a recorded one) and must reach the report too.
        """
        return not (self.errors and self.result[1].startswith(f"{len(self.errors)} lỗi ở "))

    def record(self):
        """What the guide needs from this case, in a form that can be saved for a later run."""
        steps = [{"title": title, "how": how,
                  "shots": [[path.relative_to(self.book.folder).as_posix(), caption]
                            for path, caption in shots]}
                 for title, how, shots in self.steps]
        return {"key": self.key, "number": self.number, "title": self.title,
                "purpose": self.purpose, "result": list(self.result),
                "ran": f"{self.ran:%H:%M %d/%m}", "failures": self.failures(), "steps": steps}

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

    async def shot(self, ui, marks=(), caption=""):
        """Capture the screen of the current step, without the test panel.

        `marks` are locators to box in red and number (1), (2)... in the order given, matching
        the numbers in the step's text. A step may take several shots, each with its `caption`.
        """
        if self.pending is None:
            return
        if self.current is None:
            self.current = (*self.pending, [])
            self.steps.append(self.current)
        shots = self.current[2]
        prefix = self.key if self.book.spec.keep_previous else f"{self.number:02d}"
        path = self.book.images / f"{prefix}_{len(self.steps):02d}_{len(shots) + 1}.jpg"
        await ui.page.evaluate(HIDE_BANNER, "hidden")
        try:
            boxes = await mark_boxes(marks)
            if boxes:
                await ui.page.evaluate(DRAW_MARKS, boxes)
            await ui.page.screenshot(path=str(path), type="jpeg", quality=80,
                                     mask=[ui.page.locator("input[type=password]")])
        finally:
            await ui.page.evaluate(CLEAR_MARKS)
            await ui.page.evaluate(HIDE_BANNER, "visible")
        shots.append((path, caption))


class GuideBook:
    """Every case of one run, written out as a Word guide when the module finishes."""

    def __init__(self, spec: GuideSpec):
        self.spec = spec
        self.folder = Path(spec.folder)
        self.images = self.folder / "anh"
        self.images.mkdir(parents=True, exist_ok=True)
        if not spec.keep_previous:
            for old in self.images.glob("*.jpg"):
                old.unlink()
        self.cases = []
        self.started = datetime.now()

    def begin(self, key):
        title, purpose = self.spec.cases.get(key, (key, ""))
        number = len(self.cases) + 1
        if self.spec.keep_previous:
            if key in self.spec.cases:
                number = list(self.spec.cases).index(key) + 1
            for old in self.images.glob(f"{key}_[0-9][0-9]_*.jpg"):
                old.unlink()  # ảnh của lần chạy trước của chính case này
        case = GuideCase(self, number, key, title, purpose, self.spec.flows.get(key, ()))
        self.cases.append(case)
        return case

    def records(self):
        """This run's cases, plus, with `keep_previous`, the saved ones that did not run."""
        records = [case.record() for case in self.cases]
        if not self.spec.keep_previous:
            return records
        state = self.folder / f"{self.spec.stem}.json"
        try:
            saved = json.loads(state.read_text(encoding="utf-8"))
        except FileNotFoundError:
            saved = {}
        for record in records:  # lỗi từng gặp được giữ lại, kể cả khi lần này đã đạt
            previous = saved.get(record["key"])
            history = (previous or {}).get("history", [])
            history = history + [{"ran": record["ran"], **item} for item in record["failures"]]
            if previous and record["result"][0] == "Chưa chạy":
                previous["history"] = history  # bị dừng giữa chừng: giữ kết quả thật lần trước
                continue
            record["history"] = history
            saved[record["key"]] = record
        state.write_text(json.dumps(saved, ensure_ascii=False, indent=1), encoding="utf-8")
        declared = list(self.spec.cases)
        ordered = [saved[key] for key in declared if key in saved]
        return ordered + [record for record in records if record["key"] not in declared]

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
        when = f"lúc {self.started:%H:%M ngày %d/%m/%Y}"
        if self.spec.keep_previous:
            when = f"(lần chạy gần nhất {when}; giờ chạy từng mục ghi trong bảng kết quả)"
        doc.add_paragraph(f"Đối tượng: {self.spec.subject}. Ảnh chụp tự động từ bộ auto test "
                          f"{when} trên môi trường integration.")
        for note in self.spec.notes:
            doc.add_paragraph(note)

        def add_table(headers, widths, rows):
            table = doc.add_table(rows=1, cols=len(headers))
            table.style = "Table Grid"
            for cell, text, width in zip(table.rows[0].cells, headers, widths):
                cell.width = width
                cell.paragraphs[0].add_run(text).bold = True
            for row in rows:
                for cell, text, width in zip(table.add_row().cells, row, widths):
                    cell.width = width
                    cell.text = text

        def where(failure):
            parts = [f"{name}: {value}" for name, value in
                     (("Kỳ", failure["period"]), ("Nút", failure["button"])) if value]
            return "; ".join(parts)

        records = self.records()
        for record in records:  # kết quả lưu từ trước chỉ có một lỗi, ở khóa "failure"
            if "failures" not in record:
                record["failures"] = [record["failure"]] if record.get("failure") else []
        doc.add_heading("Kết quả lần chạy", level=1)
        summary = []
        for record in records:
            label, note = record["result"]
            if record["failures"]:
                note = " | ".join(where(item) or item["error"] for item in record["failures"])
            elif record.get("history"):
                note = f"Lần trước lỗi — {where(record['history'][-1])}. Chạy lại: {label.lower()}."
            row = [f"{record['number']}. {record['title']}", label, note]
            if self.spec.keep_previous:
                row.insert(2, record["ran"])
            summary.append(row)
        if self.spec.keep_previous:
            add_table(("Mục", "Kết quả", "Chạy lúc", "Ghi chú"),
                      (Cm(6.5), Cm(2), Cm(2.5), Cm(6)), summary)
        else:
            add_table(("Mục", "Kết quả", "Ghi chú"), (Cm(7.5), Cm(2.5), Cm(7)), summary)

        failed = [(record, item) for record in records for item in record["failures"]]
        if failed:
            doc.add_heading("Chi tiết lỗi", level=1)
            add_table(("Mục và bước lỗi", "Kỳ lỗi", "Nút lỗi", "Nội dung lỗi"),
                      (Cm(4.5), Cm(3.5), Cm(2.5), Cm(6.5)),
                      [[f"{record['number']}. {record['title']}\nBước: {item['step']}",
                        item["period"] or "—", item["button"] or "—", item["error"]]
                       for record, item in failed])

        earlier = [(record, item) for record in records for item in record.get("history", [])
                   if not (record["failures"] and item["ran"] == record["ran"])]
        if earlier:
            doc.add_heading("Lỗi đã gặp ở lần chạy trước", level=1)
            add_table(("Lúc chạy", "Mục và bước lỗi", "Kỳ lỗi", "Nút lỗi", "Nội dung lỗi"),
                      (Cm(2), Cm(4), Cm(3.5), Cm(2.5), Cm(5)),
                      [[item["ran"], f"{record['number']}. {record['title']}\nBước: {item['step']}",
                        item["period"] or "—", item["button"] or "—", item["error"]]
                       for record, item in earlier])

        for record in records:
            if not record["steps"] and not record["failures"]:
                continue
            doc.add_page_break()
            doc.add_heading(f"{record['number']}. {record['title']}", level=1)
            doc.add_paragraph(record["purpose"])
            for failure in record["failures"]:
                run = doc.add_paragraph().add_run(
                    f"LỖI ở bước \"{failure['step']}\". {where(failure)}. {failure['error']}")
                run.bold, run.font.color.rgb = True, RGBColor(0xC0, 0, 0)
            for index, step in enumerate(record["steps"], 1):
                doc.add_heading(f"Bước {index}: {step['title']}", level=2)
                for line in step["how"].splitlines():
                    doc.add_paragraph(line)
                for name, caption in step["shots"]:
                    path = self.folder / name
                    if caption:
                        doc.add_paragraph(caption)
                    if path.exists():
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
        # Dòng đầu của thông báo lỗi mới nói được lỗi gì; dòng cuối traceback chỉ là "assert a < b".
        crash = getattr(report.longrepr, "reprcrash", None)
        text = crash.message if crash else report.longreprtext
        lines = [line for line in text.splitlines() if line.strip()]
        line = lines[0 if crash else -1] if lines else ""
        return "Lỗi", line.removeprefix("AssertionError: ")[:300]
    if getattr(node, "rep_call", None) is None:  # stopped after setup: the test never finished
        return "Chưa chạy", "Lần chạy bị dừng giữa chừng"
    return "Đạt", ""
