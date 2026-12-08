"""Background knowledge from XB-KNOWLEDGE for the model: business doc and technical profile.

XB-KNOWLEDGE/docs holds, per Odoo model:
- a business doc  `docs/<lĩnh vực>/models/<model>.md` (frontmatter `model: <model>`) with the
  fixed sections the odoo-test-case-writer skill maps to test cases (Quy trình, Quy tắc chặn...);
- a technical profile `docs/_tech/<lĩnh vực>/<model_with_underscores>.md` with the real field
  names, constraints and their error messages, and the buttons on the views.

Both files are 100-200 KB, far more than a local model's context, so only the sections that
turn into test cases are kept, each cut to a budget. The business docs are machine drafts that
can be wrong: the prompt says so, and doubtful points go to the tester as review notes.
"""
from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from pathlib import Path

ENV_VAR = "XB_KNOWLEDGE_DIR"

# Business-doc sections, in the order the skill's doc-to-scenario.md prioritises them, with a
# character budget each.
BUSINESS_SECTIONS = [
    ("Quy trình", 3500),
    ("Hướng dẫn thao tác", 2500),
    ("Kịch bản minh họa", 2000),
    ("Quy tắc chặn", 2500),
    ("Cấu hình trước khi dùng", 1500),
    ("Sửa và xóa theo trạng thái", 1500),
    ("Nút bấm và chức năng", 2000),
    ("Giá trị tự động điền", 1200),
    ("Phân quyền", 1200),
]
TECH_SECTIONS = [("Ràng buộc", 2500), ("Nút trên view", 2500)]
FIELD_ROWS = 70


@dataclass
class Knowledge:
    model: str
    business_file: Path | None = None
    tech_file: Path | None = None
    meta: dict[str, str] = field(default_factory=dict)
    business: str = ""
    tech: str = ""
    buttons: list = field(default_factory=list)  # [{label, name, kind, visible, group, confirm}]
    fields: dict = field(default_factory=dict)   # technical name -> label

    @property
    def found(self) -> bool:
        return bool(self.business or self.tech)

    def source_line(self, root: Path) -> str:
        files = [f.relative_to(root.parent).as_posix() for f in (self.business_file, self.tech_file) if f]
        extra = ", ".join(f"{k} {v}" for k, v in self.meta.items() if k in ("cap_nhat", "do_tin_cay"))
        return "Tài liệu nền: " + "; ".join(files) + (f" ({extra})" if extra else "")

    def for_draft(self) -> str:
        if not self.found:
            return ""
        parts = [f"# Background from XB-KNOWLEDGE for {self.model}",
                 "This documentation was drafted by a model from the source code and may contain "
                 "mistakes (for example states or buttons that do not exist on this model). Use it "
                 "for business wording, rules and field names; anything you are not sure about goes "
                 "to review_notes, never into expected results as a fact."]
        if self.business:
            parts.append("## Business documentation\n" + self.business)
        if self.tech:
            parts.append("## Technical profile (real field names, constraints, buttons)\n" + self.tech)
        return "\n\n".join(parts)

    def for_code(self) -> str:
        if not self.tech:
            return ""
        return ("# Technical profile of " + self.model + " from XB-KNOWLEDGE (real field names, "
                "constraint messages, buttons; may be incomplete)\n" + self.tech)


def find_root(repo: Path, explicit: str = "") -> Path | None:
    """XB-KNOWLEDGE/docs: explicit path, $XB_KNOWLEDGE_DIR, or a sibling of the repo."""
    candidates = [explicit, os.environ.get(ENV_VAR, "")]
    for base in [repo, *list(repo.parents)[:3]]:
        candidates.append(str(base / "XB-KNOWLEDGE"))
    candidates.append(str(Path.home() / "Documents" / "Code" / "XB-KNOWLEDGE"))
    for raw in filter(None, candidates):
        path = Path(raw).expanduser()
        if (path / "docs").is_dir():
            return path / "docs"
        if path.name == "docs" and path.is_dir():
            return path
    return None


def _frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    block = text[3:text.find("\n---", 3)] if "\n---" in text[3:] else ""
    values = {}
    for line in block.splitlines():
        key, sep, value = line.partition(":")
        if sep:
            values[key.strip()] = value.strip()
    return values


def find_business_doc(root: Path, model: str) -> Path | None:
    pattern = re.compile(r"^model:\s*" + re.escape(model) + r"\s*$", re.MULTILINE)
    for file in sorted(root.glob("*/models/*.md")):
        try:
            with file.open(encoding="utf-8") as handle:
                head = handle.read(600)
        except OSError:
            continue
        if pattern.search(head):
            return file
    return None


def find_tech_doc(root: Path, model: str) -> Path | None:
    name = model.replace(".", "_") + ".md"
    title = f"`{model}`"
    for file in sorted((root / "_tech").glob(f"*/{name}")):
        try:
            with file.open(encoding="utf-8") as handle:
                if title in handle.readline():
                    return file
        except OSError:
            continue
    return None


def sections(text: str, level: str = "## ") -> dict[str, str]:
    found, current, lines = {}, None, []
    for line in text.splitlines():
        if line.startswith(level) and not line.startswith(level + "#"):
            if current is not None:
                found[current] = "\n".join(lines).strip()
            current, lines = line[len(level):].strip(), []
        elif current is not None:
            lines.append(line)
    if current is not None:
        found[current] = "\n".join(lines).strip()
    return found


def _cut(text: str, budget: int) -> str:
    if len(text) <= budget:
        return text
    cut = text.rfind("\n", 0, budget)
    return text[:cut if cut > budget // 2 else budget] + "\n…(cắt bớt)"


def _useful_field_rows(table: str, limit: int = FIELD_ROWS) -> str:
    """Keep the field rows a test can use: required, selections, Xboss fields, editable relations."""
    rows = [line for line in table.splitlines() if line.startswith("|")]
    if len(rows) < 3:
        return ""
    ranked = []
    for order, line in enumerate(rows[2:]):
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 9:
            continue
        label, name, kind, source, required, readonly = cells[:6]
        choices = cells[8]
        if readonly == "True" or "compute" in cells[7] or "related" in cells[7]:
            continue
        is_required = required not in ("-", "")
        if kind in ("One2many", "Many2many", "Binary", "Html") and not is_required:
            continue
        rank = 0 if is_required else 1 if kind == "Selection" else 2 if "Xboss" in source else 3
        if rank == 3 and kind != "Many2one":
            continue
        ranked.append((rank, order, f"| {label} | {name} | {kind} | {required} | {choices[:120]} |"))
    kept = [row for _, _, row in sorted(ranked)[:limit]]
    if not kept:
        return ""
    return "| Nhãn | Tên kỹ thuật | Kiểu | Bắt buộc | Giá trị chọn / model |\n|---|---|---|---|---|\n" \
        + "\n".join(kept)


def load(root: Path | None, model: str) -> Knowledge:
    knowledge = Knowledge(model=model)
    if root is None or not model:
        return knowledge
    business = find_business_doc(root, model)
    if business:
        text = business.read_text(encoding="utf-8")
        knowledge.business_file, knowledge.meta = business, _frontmatter(text)
        found = sections(text)
        parts = [f"Title: {knowledge.meta.get('title', '')} · confidence {knowledge.meta.get('do_tin_cay', '?')}"]
        for title, budget in BUSINESS_SECTIONS:
            body = found.get(title, "").strip()
            if body and body not in ("-", "không có"):
                parts.append(f"### {title}\n{_cut(body, budget)}")
        fields_part = sections(found.get("Các trường", ""), "### ")
        for title in ("Trường lựa chọn",):
            if fields_part.get(title):
                parts.append(f"### {title}\n{_cut(fields_part[title], 1500)}")
        knowledge.business = "\n\n".join(parts)
    tech = find_tech_doc(root, model)
    if tech:
        found = sections(tech.read_text(encoding="utf-8"))
        knowledge.tech_file = tech
        knowledge.buttons = parse_buttons(found.get("Nút trên view", ""))
        knowledge.fields = parse_field_labels(found.get("Trường", ""))
        parts = []
        fields_table = _useful_field_rows(found.get("Trường", ""))
        if fields_table:
            parts.append("### Fields (editable; required, selection, relations, Xboss)\n" + fields_table)
        for title, budget in TECH_SECTIONS:
            if found.get(title):
                parts.append(f"### {title}\n{_cut(found[title], budget)}")
        knowledge.tech = "\n\n".join(parts)
    return knowledge


def _rows(table: str) -> list[list[str]]:
    rows = [line for line in table.splitlines() if line.startswith("|")]
    return [[c.strip() for c in line.strip().strip("|").split("|")] for line in rows[2:]]


def parse_buttons(table: str) -> list[dict]:
    """Rows of the technical profile's 'Nút trên view' table."""
    buttons = []
    for cells in _rows(table):
        if len(cells) < 3:
            continue
        name = cells[1].strip("`")
        if not name or name == "-":
            continue
        buttons.append({"label": cells[0] if cells[0] != "-" else "", "name": name, "kind": cells[2],
                        "visible": cells[3] if len(cells) > 3 and cells[3] != "-" else "",
                        "group": cells[4] if len(cells) > 4 and cells[4] != "-" else "",
                        "confirm": cells[5] if len(cells) > 5 and cells[5] != "-" else ""})
    return buttons


def parse_field_labels(table: str) -> dict:
    labels = {}
    for cells in _rows(table):
        if len(cells) > 1 and cells[1].startswith("`"):
            labels[cells[1].strip("`")] = cells[0] if cells[0] != "-" else ""
    return labels


def describe_buttons(buttons: list, limit: int = 60) -> str:
    lines = [f"- {b['label'] or '(no label)'} -> button[name='{b['name']}'] ({b['kind']})"
             + (f", visible when {b['visible']}" if b["visible"] else "")
             + (f", group {b['group']}" if b["group"] else "")
             + (f", asks confirmation: {b['confirm']}" if b["confirm"] else "") for b in buttons[:limit]]
    return "\n".join(lines)
