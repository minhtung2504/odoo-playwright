"""Test case declarations written by testers: YAML, Markdown or CSV, read into one model.

A declaration file holds one suite (one future test file) and its cases. Every format maps to
the same fields; see docs/ai-testgen.md for examples of each.

Suite fields:   suite, title, model, menu, business (Nghiệp vụ), notes, status
Case fields:    id, func, title, description, preconditions, kind, data, steps, expected, status

`status` is the review gate: the model drafts cases as "draft"; only cases the tester marks
"approved" (duyệt / đã duyệt / chốt) are turned into code. A case without its own status
takes the suite's.
Step fields:    title, how
"""
from __future__ import annotations

import csv
import json
import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


class SpecError(ValueError):
    """The declaration file is missing something the generator needs."""


@dataclass
class Step:
    title: str
    how: str = ""


@dataclass
class Case:
    id: str
    title: str
    func: str = ""
    description: str = ""
    preconditions: str = ""
    kind: str = "positive"  # positive | negative
    data: dict[str, Any] = field(default_factory=dict)
    steps: list[Step] = field(default_factory=list)
    expected: list[str] = field(default_factory=list)
    status: str = ""  # draft | approved; empty = inherit the suite's
    depends: list[str] = field(default_factory=list)  # ids of earlier cases this one continues
    assumptions: list[tuple[str, str]] = field(default_factory=list)  # (code, text), e.g. ("M1", "...")

    @property
    def approved(self) -> bool:
        return self.status == "approved"


@dataclass
class Suite:
    suite: str
    title: str
    cases: list[Case]
    model: str = ""
    menu: str = ""
    business: str = ""
    notes: str = ""
    source: str = ""
    status: str = "draft"

    @property
    def approved_cases(self) -> list[Case]:
        return [case for case in self.cases if case.approved]

    @property
    def test_file(self) -> str:
        return f"tests/{self.suite}/test_{self.suite}.py"

    def case(self, func: str) -> Case:
        for case in self.cases:
            if case.func == func:
                return case
        raise KeyError(func)


# Keys testers may write, in Vietnamese or English, mapped to the field names above.
ALIASES = {
    "bo_test": "suite", "suite": "suite", "ten_bo": "suite",
    "tieu_de": "title", "title": "title", "ten": "title",
    "model": "model", "mo_hinh": "model",
    "menu": "menu", "ung_dung": "menu", "app": "menu",
    "nghiep_vu": "business", "business": "business",
    "ghi_chu": "notes", "notes": "notes",
    "id": "id", "ma": "id", "ma_case": "id", "case_id": "id",
    "ham": "func", "ham_test": "func", "func": "func", "function": "func",
    "mo_ta": "description", "description": "description",
    "tien_dieu_kien": "preconditions", "preconditions": "preconditions",
    "loai": "kind", "kind": "kind", "type": "kind",
    "du_lieu": "data", "data": "data",
    "cac_buoc": "steps", "buoc": "steps", "steps": "steps", "step": "steps",
    "ket_qua_mong_doi": "expected", "ket_qua": "expected", "expected": "expected",
    "cach_lam": "how", "how": "how", "thao_tac": "how",
    "cases": "cases", "test_cases": "cases", "danh_sach": "cases",
    "trang_thai": "status", "status": "status", "duyet": "status",
    "phu_thuoc": "depends", "depends": "depends", "sau_case": "depends",
    "gia_dinh": "assumptions", "assumptions": "assumptions", "assumption": "assumptions",
}

APPROVED_WORDS = {"approved", "duyet", "da_duyet", "chot", "da_chot", "ok"}
DRAFT_WORDS = {"draft", "nhap", "ban_nhap", "chua_duyet", "dang_sua"}


def parse_status(value: object, default: str = "draft") -> str:
    slug = ascii_slug(_text(value))
    if not slug:
        return default
    if slug in APPROVED_WORDS:
        return "approved"
    if slug in DRAFT_WORDS:
        return "draft"
    raise SpecError(f"Trạng thái '{value}' không hiểu được: dùng 'nháp' (draft) hoặc 'duyệt' (approved)")

NEGATIVE_WORDS = {"negative", "am", "âm", "chan", "chặn", "loi", "lỗi"}


def ascii_slug(text: str) -> str:
    """'Tạo liên hệ công ty' -> 'tao_lien_he_cong_ty' (đ -> d, accents dropped)."""
    text = text.replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


def key_of(raw: str) -> str:
    slug = ascii_slug(raw)
    return ALIASES.get(slug, slug)


def _normalise(mapping: dict) -> dict:
    return {key_of(str(k)): v for k, v in mapping.items()}


def _text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        return " ".join(_text(v) for v in value)
    return str(value).strip()


def _as_list(value: Any) -> list:
    if value is None or value == "":
        return []
    return value if isinstance(value, list) else [value]


def _split_list(value: Any) -> list[str]:
    """A list, or text separated by ';' (and ',' for plain ids)."""
    if isinstance(value, list):
        return [_text(v) for v in value if _text(v)]
    return [part.strip() for part in _text(value).split(";") if part.strip()]


def _ids(value: Any) -> list[str]:
    return [i.strip() for part in _split_list(value) for i in part.split(",") if i.strip()]


def _assumption(value: Any) -> tuple[str, str]:
    """'M1: nút Send hiện ở RFQ' -> ('M1', 'nút Send hiện ở RFQ')."""
    if isinstance(value, dict) and value:
        code, text = next(iter(value.items()))
        return _text(code), _text(text)
    code, sep, text = _text(value).partition(":")
    return (code.strip(), text.strip()) if sep else ("", code.strip())


def _step(value: Any) -> Step:
    if isinstance(value, dict):
        raw = _normalise(value)
        return Step(title=_text(raw.get("title")), how=_text(raw.get("how")))
    text = _text(value)
    title, sep, how = text.partition("|")
    if not sep:
        title, sep, how = text.partition(":")
        if not sep:
            return Step(title=text)
    return Step(title=title.strip(), how=how.strip())


def coerce_scalar(text: str) -> Any:
    """Data values written as text: numbers, booleans and null become Python values."""
    value = text.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    lowered = value.lower()
    if lowered in ("true", "yes", "có", "co"):
        return True
    if lowered in ("false", "no", "không", "khong"):
        return False
    if lowered in ("null", "none", "~"):
        return None
    if re.fullmatch(r"-?\d+", value):
        return int(value)
    if re.fullmatch(r"-?\d+\.\d+", value):
        return float(value)
    if value.startswith(("[", "{")):
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            pass
    return value


def build_suite(raw: dict, source: str = "") -> Suite:
    """Validate a plain dict (as YAML/JSON would give) and turn it into a Suite."""
    top = _normalise(raw)
    cases = []
    for index, item in enumerate(_as_list(top.get("cases")), 1):
        if not isinstance(item, dict):
            raise SpecError(f"Case số {index} phải là một nhóm khóa: giá trị, không phải {item!r}")
        values = _normalise(item)
        data = values.get("data") or {}
        if not isinstance(data, dict):
            raise SpecError(f"Case số {index}: 'du_lieu' phải là các cặp khóa: giá trị")
        kind = ascii_slug(_text(values.get("kind")) or "positive")
        cases.append(Case(
            id=_text(values.get("id")) or f"TC-{index:02d}",
            title=_text(values.get("title")),
            func=_text(values.get("func")),
            description=_text(values.get("description")),
            preconditions=_text(values.get("preconditions")),
            kind="negative" if kind in {ascii_slug(w) for w in NEGATIVE_WORDS} else "positive",
            data={str(k): v for k, v in data.items()},
            steps=[_step(s) for s in _as_list(values.get("steps"))],
            expected=[_text(e) for e in _as_list(values.get("expected")) if _text(e)],
            status=_text(values.get("status")),
            depends=_ids(values.get("depends")),
            assumptions=[_assumption(a) for a in _split_list(values.get("assumptions"))],
        ))
    title = _text(top.get("title"))
    suite_status = parse_status(top.get("status"))
    for case in cases:
        case.status = parse_status(case.status, suite_status)
    suite = Suite(
        suite=ascii_slug(_text(top.get("suite")) or title or Path(source).stem),
        title=title, cases=cases, model=_text(top.get("model")), menu=_text(top.get("menu")),
        business=_text(top.get("business")), notes=_text(top.get("notes")), source=source,
        status=suite_status)
    validate(suite)
    return suite


def validate(suite: Suite) -> None:
    problems = []
    if not suite.suite:
        problems.append("thiếu 'bo_test' (tên bộ test, dùng làm tên thư mục tests/<bo_test>/)")
    if not suite.title:
        suite.title = suite.suite.replace("_", " ").capitalize()
    if not suite.cases:
        problems.append("chưa có test case nào")
    seen = set()
    for case in suite.cases:
        if not case.title:
            problems.append(f"{case.id}: thiếu tiêu đề")
        case.func = case.func or "test_" + (ascii_slug(case.title) or ascii_slug(case.id))
        if not case.func.startswith("test_"):
            case.func = "test_" + case.func
        if not re.fullmatch(r"test_[a-z0-9_]+", case.func):
            problems.append(f"{case.id}: tên hàm '{case.func}' chỉ được dùng a-z, 0-9 và _")
        if case.func in seen:
            problems.append(f"{case.id}: tên hàm '{case.func}' bị trùng, khai báo 'ham' khác đi")
        seen.add(case.func)
        # A draft may still be incomplete; an approved case must be ready to turn into code.
        if case.approved and not case.steps:
            problems.append(f"{case.id}: đã duyệt nhưng chưa có bước nào")
        if case.approved and not case.expected:
            problems.append(f"{case.id}: đã duyệt nhưng chưa có kết quả mong đợi "
                            "(không có thì không kiểm tra được)")
        titles = [s.title for s in case.steps]
        if any(not t for t in titles):
            problems.append(f"{case.id}: có bước không có tiêu đề")
        if len(set(titles)) != len(titles):
            problems.append(f"{case.id}: tiêu đề bước bị trùng trong cùng một case")
        for code, text in case.assumptions:
            if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_.-]*", code) or not text:
                problems.append(f"{case.id}: giả định phải viết dạng 'M1: nội dung', nhận được {code!r}")
        bad_keys = [k for k in case.data if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", k)]
        if bad_keys:
            problems.append(f"{case.id}: khóa dữ liệu phải là tên biến/tên trường kỹ thuật: {bad_keys}")
    order = {case.id: i for i, case in enumerate(suite.cases)}
    by_id = {case.id: case for case in suite.cases}
    for i, case in enumerate(suite.cases):
        for dep in case.depends:
            if dep not in by_id:
                problems.append(f"{case.id}: phụ thuộc '{dep}' không có trong file")
            elif order[dep] >= i:
                problems.append(f"{case.id}: phụ thuộc '{dep}' phải đứng trước nó (test chạy theo thứ tự file)")
            elif case.approved and not by_id[dep].approved:
                problems.append(f"{case.id}: đã duyệt nhưng case nó phụ thuộc ({dep}) còn nháp")
    if problems:
        raise SpecError("Khai báo test case chưa hợp lệ (" + (suite.source or suite.suite) + "):\n- "
                        + "\n- ".join(problems))


# --------------------------------------------------------------------------- loaders

def load_yaml(path: Path) -> Suite:
    try:
        import yaml  # type: ignore[import-untyped]
    except ImportError as exc:
        raise SpecError("Đọc file YAML cần PyYAML: pip install pyyaml "
                        "(hoặc viết khai báo bằng Markdown/CSV, không cần cài thêm)") from exc
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise SpecError(f"{path}: file YAML phải là một nhóm khóa: giá trị")
    return build_suite(raw, str(path))


def load_json(path: Path) -> Suite:
    return build_suite(json.loads(path.read_text(encoding="utf-8")), str(path))


HEADING = re.compile(r"^(#{1,3})\s+(.*)$")
BULLET = re.compile(r"^(\s*)(?:[-*]|\d+[.)])\s+(.*)$")


def _split_key(text: str) -> tuple[str, str] | None:
    key, sep, value = text.partition(":")
    if not sep or not key.strip() or len(key) > 40:
        return None
    return key.strip(), value.strip()


def load_markdown(path: Path) -> Suite:
    """Headings structure the file:

    # <tiêu đề bộ test>            then '- khóa: giá trị' lines for the suite
    ## <ID>: <tiêu đề case>        then '- khóa: giá trị' lines for the case
    ### Dữ liệu | Các bước | Kết quả mong đợi   then list items
    """
    raw: dict[str, Any] = {"cases": []}
    case: dict[str, Any] | None = None
    section = ""
    last_key = ""
    in_comment = False
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if in_comment or stripped.startswith("<!--"):
            in_comment = "-->" not in stripped
            continue
        if not stripped:
            continue
        heading = HEADING.match(line)
        if heading:
            level, text = len(heading.group(1)), heading.group(2).strip()
            if level == 1:
                raw["title"] = text
                case, section = None, ""
            elif level == 2:
                ident, sep, title = text.partition(":")
                if not sep:
                    ident, sep, title = text.partition(" - ")
                case = {"id": ident.strip(), "title": title.strip()} if sep else {"title": text}
                case.update({"data": {}, "steps": [], "expected": []})
                raw["cases"].append(case)
                section = ""
            else:
                section = key_of(text)
            continue
        bullet = BULLET.match(line)
        body = bullet.group(2).strip() if bullet else line.strip()
        target = case if case is not None else raw
        if section in ("steps", "expected", "assumptions") and case is not None:
            case.setdefault(section, []).append(body)
            continue
        if section == "data" and case is not None:
            pair = _split_key(body)
            if pair:
                case["data"][pair[0]] = coerce_scalar(pair[1])
            continue
        if bullet and bullet.group(1) and case is not None and last_key == "data":
            sub = _split_key(body)
            if sub:
                case["data"][sub[0]] = coerce_scalar(sub[1])
            continue
        pair = _split_key(body)
        if pair:
            key = key_of(pair[0])
            if key == "data" and case is not None:
                last_key = "data"
                continue
            last_key = key
            if key in ("steps", "expected") and case is not None:
                if pair[1]:
                    case[key].extend(p.strip() for p in pair[1].split(";") if p.strip())
                continue
            target[key] = pair[1]
    return build_suite(raw, str(path))


def load_csv(path: Path) -> Suite:
    """One row per step. Case columns only need a value on the case's first row.

    Columns (Vietnamese or English): bo_test, tieu_de_bo, model, menu, nghiep_vu, ma, ham,
    tieu_de, mo_ta, tien_dieu_kien, loai, buoc, cach_lam, ket_qua_mong_doi, du_lieu
    ('du_lieu' as key=value pairs separated by ';').
    """
    text = path.read_text(encoding="utf-8-sig")
    dialect = csv.Sniffer().sniff(text.splitlines()[0], delimiters=",;\t")
    rows = list(csv.DictReader(text.splitlines(), dialect=dialect))
    raw: dict[str, Any] = {"cases": []}
    cases: dict[str, dict] = {}
    for row in rows:
        values = {}
        for k, v in row.items():
            if k is None:
                continue
            slug = ascii_slug(k)
            values["suite_title" if slug in ("tieu_de_bo", "suite_title") else key_of(k)] = (v or "").strip()
        for key in ("suite", "model", "menu", "business", "notes"):
            if values.get(key) and not raw.get(key):
                raw[key] = values[key]
        if values.get("suite_title") and not raw.get("title"):
            raw["title"] = values["suite_title"]
        ident = values.get("id") or (list(cases)[-1] if cases else "")
        if not ident:
            raise SpecError(f"{path}: dòng đầu tiên phải có cột 'ma' (mã test case)")
        case = cases.get(ident)
        if case is None:
            case = cases[ident] = {"id": ident, "data": {}, "steps": [], "expected": []}
            raw["cases"].append(case)
        for key in ("func", "title", "description", "preconditions", "kind", "status", "depends",
                    "assumptions"):
            if values.get(key) and not case.get(key):
                case[key] = values[key]
        if values.get("steps"):
            case["steps"].append({"title": values["steps"], "how": values.get("how", "")})
        if values.get("expected"):
            case["expected"].append(values["expected"])
        for pair in filter(None, (p.strip() for p in values.get("data", "").split(";"))):
            key, sep, value = pair.partition("=")
            if sep:
                case["data"][key.strip()] = coerce_scalar(value)
    return build_suite(raw, str(path))


LOADERS = {".yaml": load_yaml, ".yml": load_yaml, ".json": load_json,
           ".md": load_markdown, ".markdown": load_markdown, ".csv": load_csv}


def load_suite(path: str | Path) -> Suite:
    file = Path(path)
    if not file.is_file():
        raise SpecError(f"Không tìm thấy file khai báo: {file}")
    loader = LOADERS.get(file.suffix.lower())
    if loader is None:
        raise SpecError(f"{file}: chỉ đọc được {', '.join(sorted(LOADERS))}")
    return loader(file)


# --------------------------------------------------------------------------- writer

STATUS_LABEL = {"draft": "nháp", "approved": "duyệt"}


def _md_value(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "null"
    if isinstance(value, (list, dict)):
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, str) and coerce_scalar(value) != value:
        return json.dumps(value, ensure_ascii=False)  # keep "0123" or "true" as text
    return str(value)


def to_markdown(suite: Suite, review_notes: list[str] | None = None) -> str:
    """The Markdown declaration for `suite`; `load_markdown` reads it back unchanged."""
    out = [f"# {suite.title}", "",
           "<!-- Tester duyệt từng case: sửa nội dung nếu cần, rồi đổi 'trạng thái: nháp' thành",
           "     'trạng thái: duyệt'. Generator chỉ viết code cho case đã duyệt. -->", "",
           f"- bộ test: {suite.suite}"]
    for label, value in (("model", suite.model), ("menu", suite.menu),
                         ("nghiệp vụ", suite.business), ("ghi chú", suite.notes)):
        if value:
            out.append(f"- {label}: {value}")
    for case in suite.cases:
        out += ["", f"## {case.id}: {case.title}", "",
                f"- trạng thái: {STATUS_LABEL.get(case.status or 'draft', case.status)}",
                f"- hàm: {case.func}"]
        if case.description:
            out.append(f"- mô tả: {case.description}")
        if case.preconditions:
            out.append(f"- tiền điều kiện: {case.preconditions}")
        out.append(f"- loại: {'âm' if case.kind == 'negative' else 'dương'}")
        if case.depends:
            out.append(f"- phụ thuộc: {', '.join(case.depends)}")
        if case.data:
            out += ["", "### Dữ liệu", ""]
            out += [f"- {key}: {_md_value(value)}" for key, value in case.data.items()]
        out += ["", "### Các bước", ""]
        out += [f"{i}. {s.title}" + (f" | {s.how}" if s.how else "")
                for i, s in enumerate(case.steps, 1)]
        out += ["", "### Kết quả mong đợi", ""]
        out += [f"- {e}" for e in case.expected]
        if case.assumptions:
            out += ["", "### Giả định", ""]
            out += [f"- {code}: {text}" for code, text in case.assumptions]
    if review_notes:
        out += ["", "<!-- Điểm model chưa chắc, tester cần xác nhận trên màn hình thật:"]
        out += [f"     - {n}" for n in review_notes]
        out.append("-->")
    return "\n".join(out) + "\n"


CASE_HEADING = re.compile(r"^##\s+([^:#]+?)\s*:")


def set_case_statuses(text: str, statuses: dict[str, str]) -> str:
    """Rewrite the '- trạng thái:' line of each case named in `statuses` in a Markdown declaration.

    Values: "approved", "draft", or "removed" (the case section is deleted). Everything else in
    the file (comments, wording the tester edited) is kept as it is.
    """
    out: list[str] = []
    current, removing, skip_blank = None, False, False
    for line in text.splitlines():
        heading = CASE_HEADING.match(line)
        if heading or line.startswith("# ") or line.startswith("<!-- Điểm model"):
            current = heading.group(1).strip() if heading else None
            removing = statuses.get(current) == "removed"
            if removing:
                continue
            out.append(line)
            if current in statuses:
                out += ["", f"- trạng thái: {STATUS_LABEL[statuses[current]]}"]
                skip_blank = True
            continue
        if removing:
            continue
        if skip_blank and not line.strip():
            skip_blank = False
            continue
        skip_blank = False
        if current in statuses and re.match(r"^\s*-\s*(trạng thái|trang thai|status)\s*:", line, re.IGNORECASE):
            continue  # replaced by the line written under the heading
        out.append(line)
    cleaned = re.sub(r"\n{3,}", "\n\n", "\n".join(out))
    return cleaned.rstrip("\n") + "\n"
