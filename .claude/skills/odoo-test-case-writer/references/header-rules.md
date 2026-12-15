# Quy định phần khai báo đầu file test

File mẫu chuẩn: `tests/scm_e2e/test_scm_e2e.py`. Mọi file test mới dưới `tests/<flow>/`
phải có phần đầu theo đúng thứ tự dưới đây. Tester chỉ sửa trong khối KHAI BÁO; code bên dưới
banner HẾT PHẦN KHAI BÁO không chứa dữ liệu nghiệp vụ ghi cứng.

## Thứ tự bắt buộc

```
1. Docstring module
2. Khối launcher (chạy trực tiếp bằng python)
3. Imports
4. Banner mở:   KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
   4.0 Dòng "# Nghiệp vụ: ..."
   4.1 # --- 1. MASTER DATA ---
   4.2 # --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ---      -> CASE_DATA
   4.3 # --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC ... -> CASES, các list bước dùng chung, FLOWS
5. Banner đóng: HẾT PHẦN KHAI BÁO — bên dưới là code
6. Code: pytestmark, hằng số suy ra, GUIDE = GuideSpec(...), fixture, helper, hàm test
```

## R1. Docstring module

- Dòng 1: một câu tiếng Anh hoặc tiếng Việt nói luồng nghiệp vụ được kiểm tra.
- Dòng tiếp: cách chạy trực tiếp và nơi ghi kết quả:
  `Run it directly to watch it in Edge:  python tests/<flow>/test_<flow>.py` và
  `... screenshots and the Word guide go to tests/<flow>/results/.`

## R2. Launcher và imports

Chép nguyên văn từ file mẫu, không sửa:

```python
# ruff: noqa: E402  (the script launcher below must run before the test-only imports)
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GUIDE_DIR = Path(__file__).resolve().parent / "results"

if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "src"))  # launched as a script, so the package is not on the path yet
    from odoo_playwright.testing.launcher import run_as_script

    run_as_script(__file__, GUIDE_DIR)
```

Sau đó mới đến `from decimal import Decimal`, `pytest`, `playwright`, `odoo_playwright...`.
Chỉ import cái thực sự dùng.

## R3. Banner

Hai banner dùng đúng chuỗi và độ rộng 85 dấu `=` như file mẫu:

```python
# =====================================================================================
#                     KHAI BÁO DỮ LIỆU TEST  —  tester chỉ cần sửa ở phần này
# =====================================================================================
...
# =====================================================================================
#                          HẾT PHẦN KHAI BÁO — bên dưới là code
# =====================================================================================
```

Ngay dưới banner mở là một dòng `# Nghiệp vụ: <ai làm gì, cho ai>.` bằng tiếng Việt.

## R4. Mục 1 — MASTER DATA

Tiêu đề mục: `# --- 1. MASTER DATA ----...`, theo sau là 3 dòng chú thích cố định về tiền tố
`PWTEST-` (chép từ file mẫu).

Mỗi bản ghi test tự tạo là một hằng số dict:
- Tên hằng IN_HOA số ít theo nghiệp vụ: `CUSTOMER`, `PRODUCT`, `TAX`, `MATERIAL`, `LABOUR`...
- Dòng chú thích ngay trên: `# <Tên tiếng Việt> (<model kỹ thuật>)`, thêm dòng giải thích nếu có
  ràng buộc riêng của database (ví dụ "Database này chỉ chấp nhận loại service hoặc product").
- Khóa là **tên trường kỹ thuật thật** (đã xác minh bằng `fields_get`), giá trị là literal.
- Tiền và đơn giá dùng `Decimal("...")`, không dùng float.
- Giá trị selection ghi giá trị kỹ thuật, chú thích nhãn hiển thị cùng dòng:
  `"labour_qty_option": "generic",   # Generic`.
- Mã (`default_code`...) ghi phần đuôi; tiền tố token được code ghép, ghi rõ bằng chú thích.
- Bản ghi chỉ tạo khi có điều kiện (trường chỉ có ở CC1, user tạm) ghi điều kiện trong chú thích.

Dữ liệu **không** tự tạo được (dự án, sổ nhật ký, user thật) không khai báo ở đây: thêm biến vào
`common.env`, thêm trường vào `Settings`, đọc bằng `Settings.load()` trong code.

**Biến thể dùng dữ liệu có sẵn (mặc định khi case không cần tạo mới).** Mục 1 không khai báo dict
bản ghi và không ghi tên. Thay 3 dòng chú thích `PWTEST-` bằng đoạn chú thích nói: dữ liệu lấy qua
XML-RPC (`src/odoo_playwright/testing/master_data.py`), biến `ODOO_TEST_*` nào ghim bản ghi, điều
kiện từng loại phải thỏa (loại sản phẩm, thuế, nhóm...), và rằng thiếu thì test đỏ có lý do. Các
giá trị phụ thuộc bản ghi (thuế suất, đơn vị tính) lấy từ bản ghi đó, không ghi literal. Tham số
chứng từ do test sinh (số hóa đơn, ngày) vẫn đặt ở mục này. Không còn file mẫu nào trong repo cho
biến thể tra cứu động qua `master_data.py` (file trước đây minh hoạ đã bị xoá); `tests/scm_e2e/
test_scm_e2e.py` dùng một biến thể đơn giản hơn của "dữ liệu có sẵn" — ghi thẳng tên hiển thị đã
xác minh bằng RPC lúc thăm dò làm hằng số literal (`CUSTOMER`, `PRODUCT`...), không tra cứu lại
lúc chạy — tham khảo mục 1 MASTER DATA của file đó cho biến thể này.

## R5. Mục 2 — CASE_DATA

Tiêu đề mục: `# --- 2. DỮ LIỆU TỪNG TRƯỜNG HỢP ----...`.

1. Trước `CASE_DATA` là bảng chú giải: mỗi khóa dùng trong các case một dòng
   `# <khóa> : <ý nghĩa, đơn vị>`, căn thẳng dấu `:`.
2. `CASE_DATA` là dict; **khóa = tên hàm test chính xác**.
3. Mỗi case có chú thích ngay trên gồm:
   - Một câu kịch bản nghiệp vụ (ai làm gì, vì sao).
   - Với case có số tiền: phép tính tay ra kết quả mong đợi,
     ví dụ `# Lúc lưu: 200 x 120.000 = 24.000.000 đ; VAT 10% = 2.400.000 đ; tổng 26.400.000 đ.`
4. Giá trị mong đợi đặt tên `expected_*` hoặc `state_after_<hành động>`; state ghi giá trị kỹ thuật
   (`"draft"`, `"confirm"`...), không ghi nhãn.
5. Case âm (bị chặn) khai báo `expected_error` (đoạn thông báo hoặc tên exception) và, nếu là
   ô bắt buộc, `invalid_field`.
6. Không khai báo số tiền mong đợi đã tính sẵn nếu code tự tính được từ master data; chỉ ghi trong
   chú thích để người đọc đối chiếu.

## R6. Mục 3 — CASES, bước dùng chung, FLOWS

Tiêu đề mục: `# --- 3. TIÊU ĐỀ, MÔ TẢ VÀ CÁC BƯỚC CỦA TỪNG TRƯỜNG HỢP (dùng cho tài liệu hướng dẫn) ----`.

- `CASES = {tên_hàm_test: ("Tiêu đề ngắn", "Mô tả 1–3 câu")}`, tiếng Việt, dùng làm mục lục
  file Word hướng dẫn. Mô tả có thể f-string lấy số từ `CASE_DATA`/master data (như `_MAIN`
  trong file mẫu) để không lặp số liệu.
- Bước lặp ở nhiều case khai báo thành list hằng: `CREATE_STEPS = [...]`.
- `FLOWS = {tên_hàm_test: [tiêu đề bước, ...]}`; mỗi chuỗi phải **trùng khít** với tiêu đề truyền
  vào `guide.step(ui, "<tiêu đề>", ...)` trong code, theo đúng thứ tự chạy.

## R7. Nhất quán giữa các khối

- Tập khóa của `CASE_DATA`, `CASES`, `FLOWS` = tập tên hàm `test_*` trong file.
- Mỗi test case trong `tests/<flow>/scenarios.md` có đúng một hàm test tương ứng.
- Script `scripts/check_header.py` của skill kiểm tra R2, R3, R5.2, R6, R7.

## R8. Ngay dưới banner đóng

```python
# Headed runs pause on every step, so the default 120 s per test is too short.
pytestmark = [pytest.mark.integration, pytest.mark.timeout(600)]
```

Sau đó: hằng số suy ra từ khai báo (ví dụ `PRICE = PRODUCT["list_price"]`), rồi
`GUIDE = GuideSpec(folder=GUIDE_DIR, title=..., subject="<tên> (<model>)", stem="HuongDan_<App>_<model>", cases=CASES, flows=FLOWS, notes=(...))`.

## R9. Quy ước đặt tên

| Thứ | Quy ước | Ví dụ |
|---|---|---|
| Thư mục | `tests/<model_gạch_dưới>/` | `tests/job_costing/` |
| File | `test_<model_gạch_dưới>.py` | `test_job_costing.py` |
| Hàm test | `test_<hành động>_<đối tượng>[_<điều kiện>]` | `test_job_costing_requires_customer` |
| Hằng master data | IN_HOA, số ít | `CUSTOMER`, `MATERIAL` |
| Tiêu đề bước | Động từ đứng đầu, tiếng Việt | "Xác nhận dự toán" |
