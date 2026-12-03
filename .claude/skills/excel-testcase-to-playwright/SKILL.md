---
name: excel-testcase-to-playwright
description: "Chuyển file Excel test case thủ công (template STT / Chức Năng / Mô tả tình huống kiểm thử / Kết quả mong đợi, thường nằm trong tests/Sprint ...) thành test Python odoo-playwright chạy trên Odoo 17 Xboss, rồi để Ollama tự sửa đến khi test đạt. Dùng khi người dùng nói: tạo test từ file excel, sinh script từ test case Excel, chuyển test case thủ công thành automation, chạy test cho file Sprint, Ollama viết test từ excel, [HIGH][...].xlsx."
---

# excel-testcase-to-playwright: Excel test case → test Playwright → Ollama tự sửa

Repo làm việc: `odoo-playwright` (thư mục gốc có `pyproject.toml`). Module sinh và sửa test là
`odoo_playwright.ai_testgen`, skill này chỉ thêm bước đọc Excel và bước chuẩn bị dữ liệu trước khi chạy.

| Bước | Việc | Lệnh / đầu ra |
|---|---|---|
| 1. Phân tích | Xem cấu trúc file, số case, nhóm, có "Bước N:" không | `scripts/excel_to_spec.py --inspect FILE` |
| 2. Chuyển | Excel → khai báo markdown, mọi case là `nháp` | `scripts/excel_to_spec.py FILE --suite <bo> --out testcases/<bo>.md` |
| 3. Chuẩn bị | Tra menu và model thật qua XML-RPC (chỉ đọc), thêm `menus/<app>.json`, sửa `model`/`menu`, chọn case `duyệt` | sửa `testcases/<bo>.md` |
| 4. Build + Ollama tự sửa | Sinh code, kiểm tra tĩnh, chạy pytest live, gửi traceback cho Ollama sửa | `python -m odoo_playwright.ai_testgen build testcases/<bo>.md --max-attempts 5` |
| 5. Đọc báo cáo | Case nào còn đỏ, vì sao | `ai_runs/<bo>/<thời điểm>/report.md` |

Cấu trúc Excel và cách ánh xạ cột: [references/excel-format.md](references/excel-format.md).

## Bước 1: Phân tích file

```bash
python .claude/skills/excel-testcase-to-playwright/scripts/excel_to_spec.py --inspect "tests/Sprint 45-46_2026/<file>.xlsx"
```

In ra tên sheet, số case, số case có "Bước N:" và danh sách nhóm. Dùng `openpyxl` của venv
`ODOO_TEST_VENV` (đã có trong `xboss-odoo-playwright-py312`).

Sheet mặc định là `Test case`. File `14941` có thêm `Test case v2`: hỏi người dùng sheet nào đúng trước khi chuyển.

## Bước 2: Chuyển sang khai báo

```bash
python .claude/skills/excel-testcase-to-playwright/scripts/excel_to_spec.py "<file>.xlsx" \
    --suite pms_progress_report --menu xay_lap --model project.progress.report \
    --out testcases/pms_progress_report.md
```

- Mã bộ test `--suite` chỉ gồm chữ thường, số, gạch dưới; tên thư mục `tests/<suite>/` lấy từ đó.
- Script đọc cột theo tiêu đề, không theo chữ cái cột. Dòng nhóm (chỉ có tên ở cột B) được gắn vào mô tả.
- Mã case trùng trong Excel được đánh lại (`TC03-2`) và có cảnh báo: báo người dùng.
- Output đi qua `to_markdown` và được đọc lại bằng `load_suite()`; nếu lỗi thì script dừng, không ghi file hỏng.
- `--approve-all` hoặc `--approve TC01,TC02` đặt trạng thái `duyệt` ngay. Mặc định là `nháp`.

## Bước 3: Chuẩn bị (Claude làm, chỉ đọc)

Excel không có tên kỹ thuật, nên trước khi duyệt phải kiểm tra trên Odoo thật bằng XML-RPC với tài
khoản trong `.env` (không in mật khẩu ra màn hình):

1. Tra menu: `ir.ui.menu` với `lang=vi_VN`, lấy `complete_name` và `action`; action `ir.actions.act_window` cho `res_model`.
   Trên DB này app hiển thị là **Xây lắp** (không phải "Xây Lắp"), menu là **Báo Cáo Sản Lượng**.
2. Đọc `domain` và `context` của action để biết nhóm mặc định, rồi đối chiếu với mô tả trong Excel.
3. Tạo `menus/<khóa>.json` (`app` theo tên hiển thị tiếng Việt, `submenus` theo đường dẫn `/`).
4. Điền `model` (kỹ thuật), kiểm tra `menu` trong khai báo.
5. Với case cần dữ liệu có sẵn (dự án, hợp đồng), lấy bản ghi thật bằng `search_read`, không bịa tên. Dữ liệu
   chỉ có ở một database cụ thể thì đưa vào `common.env` (xem README của repo), không ghi cứng.
6. Đổi `- trạng thái: duyệt` cho case tự động hoá được. Case cần đối chiếu bằng mắt (bố cục in ấn, PDF, Excel
   xuất ra) giữ `nháp` và ghi lý do trong `mô tả`.

Không gọi các method ghi (`create`, `write`, `unlink`, `action_*`, `button_*`) khi chuẩn bị.

## Bước 4: Build và Ollama tự sửa

```bash
PYTHONPATH=src python -m odoo_playwright.ai_testgen build testcases/pms_progress_report.md --max-attempts 5
```

Chạy ở thư mục gốc repo. Model mặc định `gemma4:12b` (`--model` hoặc `OLLAMA_MODEL` để đổi; model dưới 12B viết
code kém). Mỗi vòng: Ollama viết code → kiểm tra tĩnh (pass giả, thiếu assert, `try/except` nuốt lỗi...) → pytest
`--odoo-live` → traceback gửi lại cho Ollama. Chỉ `passed` mới tính là đạt.

Tùy chọn: `--no-run` chỉ sinh code và kiểm tra tĩnh; `--timeout`, `--pytest-arg=-x`.

## Bước 5: Đọc kết quả

- `ai_runs/<bo>/<thời điểm>/report.md`: từng case đạt hay không, số vòng.
- Case còn đỏ: đọc `# CẦN TESTER XEM` trong code và traceback trong `round_NN/pytest.log`.
- Sửa **khai báo** (bước, tiền điều kiện, dữ liệu) rồi build lại. Không sửa code test cho xanh, không đổi
  `assert` thành `pass`.
- Exit code: 0 khi mọi case đạt, 1 khi còn case chưa đạt, 2 khi khai báo hoặc Ollama lỗi.

## Nguyên tắc

- Không chạy live trên database thật khi chưa được người dùng đồng ý; `.env` quyết định database nào.
- Test chỉ tạo dữ liệu với tiền tố `PWTEST-` qua `odoo_data.token` để tự dọn.
- File test sinh ra có dòng `# Sinh tự động bởi odoo_playwright.ai_testgen`; không ghi đè file viết tay.
- Các phần của `ai_testgen` (`spec.py`, `orchestrator.py`, `checks.py`, `desk.py`) là code của repo
  `automation-test/odoo-playwright-ai`; đã chép sang đây, sửa ở một chỗ rồi đồng bộ nếu cần.
