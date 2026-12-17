"""Chạy tất cả case báo cáo, mỗi case một tiến trình, rồi gộp lỗi vào một file Word.

    python tests/02_frm_bao_cao/chay_tat_ca.py                  chạy hết (case chưa có kết quả trước)
    python tests/02_frm_bao_cao/chay_tat_ca.py hang_ton_kho     chạy một nhóm
    python tests/02_frm_bao_cao/chay_tat_ca.py hang_ton_kho::test_the_kho
    python tests/02_frm_bao_cao/chay_tat_ca.py --word           chỉ lập lại file tổng hợp

Chạy riêng từng case để một case làm sập tiến trình không làm mất kết quả các case khác.
File tổng hợp: results/TongHopLoi_BaoCao.docx, lập lại sau mỗi case. Log: results/logs/.
"""
import importlib.util
import json
import os
import re
import signal
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RESULTS = HERE / "results"
LOGS = RESULTS / "logs"
CASE_LIMIT_S = 3900  # một case chạy quá chừng này thì dừng tiến trình
NEEDS = ("pytest", "pytest_asyncio", "playwright", "docx", "odoo_playwright")
FOLDERS = {
    "bao_cao_tai_chinh": "Báo cáo tài chính",
    "ke_toan_tong_hop": "Kế toán tổng hợp",
    "tien_mat_ngan_hang": "Tiền mặt – Ngân hàng",
    "cong_no_phai_thu": "Công nợ phải thu",
    "cong_no_phai_tra": "Công nợ phải trả",
    "hang_ton_kho": "Hàng tồn kho",
    "tai_san_co_dinh": "Tài sản cố định",
    "cong_cu_dung_cu": "Công cụ dụng cụ",
    "bao_cao_thue": "Báo cáo thuế",
    "quan_tri_phan_tich": "Quản trị & Phân tích",
}


def cases_of(folder):
    source = (HERE / folder / f"test_{folder}.py").read_text(encoding="utf-8")
    return re.findall(r"^async def (test_\w+)", source, re.M)


def saved_records(folder):
    records = {}
    for state in (HERE / folder / "results").glob("HuongDan_*.json"):
        records.update(json.loads(state.read_text(encoding="utf-8")))
    return records


def state_file(folder):
    """The JSON file where the folder's GuideBook keeps every case's last result."""
    source = (HERE / folder / f"test_{folder}.py").read_text(encoding="utf-8")
    stem = re.search(r'stem="([^"]+)"', source)
    return HERE / folder / "results" / f"{stem.group(1) if stem else 'HuongDan_' + folder}.json"


def mark_unfinished(folder, name, cause):
    """The case ended without saving its result (killed, crashed): save it as failed.

    Không làm thế thì file tổng hợp vẫn lấy kết quả của lần chạy trước, có khi là "Đạt".
    """
    path = state_file(folder)
    saved = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    old = saved.get(name, {})
    ran = f"{datetime.now():%H:%M %d/%m}"
    failure = {"step": "—", "period": "—", "button": "—", "error": cause}
    saved[name] = {
        "key": name, "number": old.get("number", len(saved) + 1),
        "title": old.get("title", name), "purpose": old.get("purpose", ""),
        "result": ["Lỗi", cause], "ran": ran, "failures": [failure],
        "steps": [],  # ảnh của lần trước đã bị xoá khi case này bắt đầu
        "history": old.get("history", []) + [{"ran": ran, **failure}]}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(saved, ensure_ascii=False, indent=1), encoding="utf-8")


def write_summary():
    """One table of every case, then every failure with its screenshot."""
    from docx import Document
    from docx.enum.section import WD_ORIENT
    from docx.shared import Cm, Pt

    doc = Document()
    section = doc.sections[0]
    section.orientation = WD_ORIENT.LANDSCAPE
    section.page_width, section.page_height = Cm(29.7), Cm(21)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(section, side, Cm(1.5))
    doc.styles["Normal"].font.name, doc.styles["Normal"].font.size = "Arial", Pt(10)

    def table(headers, widths, rows):
        grid = doc.add_table(rows=1, cols=len(headers))
        grid.style = "Table Grid"
        for cell, text, width in zip(grid.rows[0].cells, headers, widths):
            cell.width = Cm(width)
            cell.paragraphs[0].add_run(text).bold = True
        for row in rows:
            for cell, text, width in zip(grid.add_row().cells, row, widths):
                cell.width = Cm(width)
                cell.text = str(text)

    results, failures = [], []
    for folder, group in FOLDERS.items():
        records = saved_records(folder)
        for name in cases_of(folder):
            record = records.get(name)
            if record is None:
                results.append((group, name, "Chưa chạy", ""))
                continue
            label = record["result"][0]
            results.append((group, record["title"], label, record["ran"]))
            if "failures" not in record:
                record["failures"] = [record["failure"]] if record.get("failure") else []
            found = record["failures"]
            if label == "Lỗi" and not found:  # case hỏng mà không ghi được nút nào
                found = [{"step": "—", "period": "—", "button": "—", "error": record["result"][1]}]
            failures += [(folder, group, record, item) for item in found]

    count = {label: sum(1 for row in results if row[2] == label)
             for label in ("Đạt", "Lỗi", "Bỏ qua", "Chưa chạy")}
    doc.add_heading("Tổng hợp kết quả kiểm thử báo cáo kế toán", level=0)
    doc.add_paragraph(f"Môi trường integration.cc1.vn, công ty CC1. Lập lúc "
                      f"{datetime.now():%H:%M ngày %d/%m/%Y}. Tổng {len(results)} báo cáo: "
                      f"{count['Đạt']} đạt, {count['Lỗi']} không đạt, {count['Bỏ qua']} bỏ qua, "
                      f"{count['Chưa chạy']} chưa chạy. Mỗi thao tác quá 2 phút là không đạt.")

    doc.add_heading(f"1. Danh sách lỗi ({len(failures)})", level=1)
    table(("STT", "Nhóm", "Báo cáo", "Kỳ lỗi", "Nút lỗi", "Nội dung lỗi"),
          (1, 3.5, 6, 4, 2.7, 9.5),
          [(n, group, record["title"], item["period"] or "—", item["button"] or "—", item["error"])
           for n, (_, group, record, item) in enumerate(failures, 1)])

    doc.add_heading("2. Kết quả từng báo cáo", level=1)
    table(("Nhóm", "Báo cáo", "Kết quả", "Chạy lúc"), (5, 15, 3, 3.7), results)

    doc.add_heading("3. Ảnh màn hình lúc lỗi (mỗi báo cáo lỗi đầu tiên)", level=1)
    shown = set()
    for folder, group, record, item in failures:
        if (folder, record["key"]) in shown:
            continue
        shots = [name for step in record["steps"] for name, caption in step["shots"]
                 if caption.startswith("MÀN HÌNH LÚC LỖI")]
        if not shots or not (HERE / folder / "results" / shots[0]).exists():
            continue
        shown.add((folder, record["key"]))
        doc.add_heading(f"{group} — {record['title']}", level=2)
        doc.add_paragraph(f"Kỳ: {item['period']}; nút: {item['button']}. {item['error']}")
        doc.add_picture(str(HERE / folder / "results" / shots[0]), width=Cm(22))

    RESULTS.mkdir(exist_ok=True)
    path = RESULTS / "TongHopLoi_BaoCao.docx"
    try:
        doc.save(path)
    except PermissionError:  # bản cũ đang mở trong Word
        path = RESULTS / f"TongHopLoi_BaoCao_{datetime.now():%Y%m%d_%H%M%S}.docx"
        doc.save(path)
    return path


def use_test_environment(argv):
    """Python đang chạy thiếu thư viện thì chạy lại file này bằng môi trường test.

    Không làm thế thì pytest không khởi động được và mọi case bị ghi đè thành "Lỗi".
    """
    if all(importlib.util.find_spec(name) for name in NEEDS):
        return
    sys.path.insert(0, str(ROOT / "src"))
    from odoo_playwright.testing.launcher import test_environment_python

    python = test_environment_python(ROOT)
    # So thư mục môi trường, không so file: python của venv trên macOS là link tới python hệ thống.
    if Path(sys.prefix).resolve() == python.parent.parent.resolve():
        sys.exit(f"Môi trường test {sys.prefix} thiếu thư viện ({', '.join(NEEDS)}): cài lại môi trường")
    sys.exit(subprocess.run([str(python), str(Path(__file__).resolve()), *argv]).returncode)


def kill_tree(process):
    """Dừng cả tiến trình pytest lẫn các tiến trình nó mở."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(process.pid)], check=False,
                       capture_output=True)
    else:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    process.wait()


def run(folder, name):
    """One case in its own pytest process; return (exit code, killed, seconds, log text)."""
    LOGS.mkdir(parents=True, exist_ok=True)
    log = LOGS / f"{folder}__{name}.log"
    env = dict(os.environ, PYTHONUTF8="1", HEADLESS="true")
    started = time.monotonic()
    with log.open("w", encoding="utf-8") as out:
        process = subprocess.Popen(
            [sys.executable, "-m", "pytest", f"tests/02_frm_bao_cao/{folder}/test_{folder}.py::{name}",
             "--odoo-live", "-q", "-s"], cwd=ROOT, env=env, stdout=out, stderr=subprocess.STDOUT,
            start_new_session=os.name != "nt")
        code, killed = None, False
        try:
            code = process.wait(timeout=CASE_LIMIT_S)
        except subprocess.TimeoutExpired:
            kill_tree(process)
            killed = True
        except KeyboardInterrupt:
            if os.name != "nt":  # nhóm tiến trình riêng nên pytest không tự nhận Ctrl+C
                os.killpg(process.pid, signal.SIGINT)
                process.wait()
            raise
    text = log.read_text(encoding="utf-8", errors="replace")
    return code, killed, time.monotonic() - started, text


def main(argv):
    if argv == ["--word"]:
        print(write_summary())
        return
    wanted = argv or list(FOLDERS)
    cases = []
    for item in wanted:
        folder, _, name = item.partition("::")
        if folder not in FOLDERS:
            sys.exit(f"Không có nhóm '{folder}'. Các nhóm: {', '.join(FOLDERS)}")
        if name and name not in cases_of(folder):
            sys.exit(f"Nhóm {folder} không có case '{name}'. Các case: {', '.join(cases_of(folder))}")
        cases += [(folder, name)] if name else [(folder, case) for case in cases_of(folder)]
    if not argv:  # case chưa có kết quả chạy trước
        cases.sort(key=lambda case: case[1] in saved_records(case[0]))

    dead = 0
    for index, (folder, name) in enumerate(cases, 1):
        before = saved_records(folder).get(name)
        code, killed, spent, text = run(folder, name)
        passed = code == 0
        errors = [line for line in text.splitlines() if line.startswith("[LỖI]")]
        # Hỏng ở bước đăng nhập (lúc dựng fixture): báo cáo chưa chạy, giữ kết quả cũ.
        # Mã 4, 5: pytest không chạy được case (sai tham số, conftest hỏng, không thấy case).
        setup_failed = code in (4, 5) or re.search(r"ERROR at setup of|^ERROR ", text, re.M) is not None
        print(f"[{index}/{len(cases)}] {folder}::{name} {'ĐẠT' if passed else 'KHÔNG ĐẠT'} "
              f"{spent:.0f}s {len(errors)} lỗi {errors[0][:220] if errors else ''}", flush=True)
        if not passed and not errors:
            tail = [line for line in text.splitlines() if re.search(r"^E |Error", line)]
            print(f"    KHÔNG GHI ĐƯỢC LỖI NÚT — {' | '.join(tail[:3])[:400]}", flush=True)
        if killed:
            mark_unfinished(folder, name, f"Chạy quá {CASE_LIMIT_S // 60} phút, bị dừng giữa chừng "
                            f"— không đạt (log: results/logs/{folder}__{name}.log)")
        elif not passed and not setup_failed and saved_records(folder).get(name) == before:
            mark_unfinished(folder, name, "Tiến trình kết thúc mà không lưu được kết quả — không "
                            f"đạt (log: results/logs/{folder}__{name}.log)")
        try:
            write_summary()
        except Exception as error:  # Drive đang đồng bộ: case sau lập lại
            print(f"    chưa ghi được file tổng hợp: {error}", flush=True)
        # Hai case liền nhau hỏng ngay ở bước đăng nhập (lỗi lúc dựng fixture): phiên đăng nhập
        # hoặc server hỏng. Lỗi nhanh trong thân test (sai action, không có dữ liệu) không tính.
        dead = dead + 1 if not passed and setup_failed else 0
        if dead >= 2:
            print("DỪNG: nghi phiên đăng nhập hết hạn hoặc server hỏng", flush=True)
            sys.exit(1)
    print(f"XONG — {write_summary()}", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    use_test_environment(sys.argv[1:])
    main(sys.argv[1:])
