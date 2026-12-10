# Odoo Playwright

Bộ công cụ điều khiển giao diện Odoo bằng [Playwright](https://playwright.dev/python/), dùng để viết test tự động hoá (E2E) cho Odoo 16, 17, 18 và 19. Hướng dẫn này tập trung vào Odoo 17 (phiên bản được dùng và kiểm chứng nhiều nhất trong repo).

Repo gồm 4 phần:

1. **Thư viện `odoo_playwright`** (`src/odoo_playwright/`): các lớp `OdooUI`, `FormView`, `ListView`, `KanbanView`, `OdooPage` để thao tác giao diện Odoo — mỗi lớp có bản sync và async.
2. **Plugin pytest** (`src/odoo_playwright/testing/`): cấp sẵn các fixture (`odoo_ui`, `async_odoo_ui`, `odoo_data`...), đăng nhập, dọn dữ liệu, bảng tiến trình và xuất file Word hướng dẫn khi test chạy có giao diện.
3. **Bộ test nghiệp vụ** trong `tests/`: mỗi luồng nghiệp vụ Odoo 17 (bán hàng, mua hàng, SCM...) là một thư mục riêng.
4. **MCP server** (`odoo-playwright-mcp`) và bộ sinh test bằng AI (`odoo_playwright.ai_testgen`), để coding agent tự viết và chạy test.

## Mục lục

- [Cấu trúc thư mục](#cấu-trúc-thư-mục)
- [Yêu cầu hệ thống](#yêu-cầu-hệ-thống)
- [Cài đặt](#cài-đặt)
- [Cấu hình kết nối Odoo](#cấu-hình-kết-nối-odoo)
- [Chạy test](#chạy-test)
- [Viết test mới cho một luồng nghiệp vụ](#viết-test-mới-cho-một-luồng-nghiệp-vụ)
- [Tạo đơn mua hàng từ hóa đơn PDF của nhà cung cấp](#tạo-đơn-mua-hàng-từ-hóa-đơn-pdf-của-nhà-cung-cấp)
- [Dùng thư viện trực tiếp (ngoài pytest)](#dùng-thư-viện-trực-tiếp-ngoài-pytest)
- [MCP server cho coding agent](#mcp-server-cho-coding-agent)
- [Phát triển](#phát-triển)
- [Lưu ý / vấn đề đã biết](#lưu-ý--vấn-đề-đã-biết)

## Cấu trúc thư mục

```
odoo-playwright/
├── src/odoo_playwright/
│   ├── ui.py / ui_async.py           OdooUI / AsyncOdooUI: đối tượng gốc thao tác giao diện
│   ├── views.py / views_async.py     FormView, ListView, KanbanView (+ bản Async)
│   ├── page.py / page_async.py       OdooPage, OdooSubMenu (+ bản Async)
│   ├── wait.py                       WaitHelper / AsyncWaitHelper
│   ├── selectors.py                  selector theo từng phiên bản Odoo 16–19
│   ├── configuration.py              Settings: đọc .env / common.env, không module nào khác đọc os.environ
│   ├── authentication.py             phiên đăng nhập dùng lại (storage_state, trình duyệt CDP dùng chung)
│   ├── menus.py                      đọc menus/*.json
│   ├── mcp_server.py                 MCP server
│   ├── ai_testgen/                   bộ sinh test bằng AI cục bộ (Ollama)
│   └── testing/                      PLUGIN PYTEST — mọi fixture nằm ở đây, không phải tests/conftest.py
│       ├── plugin.py                     fixture: odoo_ui, async_odoo_ui, odoo_data, odoo_config...
│       ├── guide.py                      GuideBook/GuideSpec: bảng tiến trình + file Word hướng dẫn
│       ├── support.py                    OdooData, add_order_line, displayed_amounts...
│       ├── master_data.py                đọc dữ liệu có sẵn qua XML-RPC (chỉ đọc)
│       ├── po_completion.py              xác nhận PO, nhập kho, tạo hóa đơn, thanh toán
│       ├── vendor_invoice_parser.py      đọc PDF hóa đơn (pdfplumber)
│       └── launcher.py                   cho phép `python tests/<flow>/test_<flow>.py` chạy trực tiếp
├── tests/
│   ├── conftest.py                   CHỈ khai báo option --invoice/--stop-at-po/--pay, không có fixture
│   ├── unit/, mcp_server/            test nhanh, không cần Odoo
│   ├── smoke/, odoo17_functions/     test giao diện/chức năng chung Odoo 17
│   ├── sale_order/, purchase_order/, scm_e2e/, mua_hang_rfq_den_thanh_toan/...
│   │                                 mỗi thư mục = 1 luồng nghiệp vụ, file test_<flow>.py + results/
│   └── po_from_vendor_invoice/       PDF hóa đơn → PO → nhập kho → hóa đơn mua
├── menus/                            một file <app>.json cho mỗi app Odoo (đường dẫn menu)
├── docs/
│   ├── odoo17-testing/                hướng dẫn và checklist bộ test Odoo 17
│   ├── scm/                            nghiệp vụ cung ứng: quy trình, test case
│   ├── xb-knowledge/                   tài liệu nghiệp vụ Xboss (đọc qua SKILL.md, không load cả thư mục)
│   └── ai-testgen.md                   hướng dẫn bộ sinh test bằng AI
├── scripts/
│   ├── check_test.py                  kiểm 1 file test so với API thật của thư viện, KHÔNG cần Odoo
│   ├── setup.sh                       tạo venv riêng cho test + cài đặt (macOS/Linux)
│   └── run_odoo17_tests.sh            chạy theo nhóm: unit|smoke|functions|sale|purchase|po-invoice|live|all
├── .env.example                      mẫu cấu hình kết nối Odoo (chép thành .env)
├── common.env                        giá trị mặc định dùng chung, commit được (không chứa mật khẩu)
└── pyproject.toml, pytest.ini, CLAUDE.md, LICENSE
```

## Yêu cầu hệ thống

- Python ≥ 3.9 (khuyến nghị 3.12).
- Một Odoo 17 đang chạy mà bạn có tài khoản đăng nhập — **luôn trỏ vào database test, không bao giờ production**, vì các test tạo (và có khi xóa) dữ liệu thật.
- Git.

## Cài đặt

```bash
git clone <repo-url> odoo-playwright
cd odoo-playwright
python -m venv .venv
# Windows:        .venv\Scripts\activate
# Linux/macOS:    source .venv/bin/activate

pip install -e ".[dev]"      # thư viện + pytest, ruff, mypy, pdfplumber, python-docx, openpyxl
playwright install chromium
```

Thêm tuỳ chọn, nếu cần:

```bash
pip install -e ".[mcp]"      # MCP server (odoo-playwright-mcp) cho coding agent
```

Có extra `testing` tương đương `dev` nhưng không kèm `ruff`/`mypy` (dùng khi chỉ cần chạy test, không sửa thư viện): `pip install -e ".[testing]"`.

**Mỗi khi `pyproject.toml` đổi (thêm dependency mới), chạy lại `pip install -e ".[dev]"`** — fixture của plugin pytest chỉ nạp đúng khi gói được cài lại, nếu không sẽ gặp lỗi `fixture not found` hoặc `No module named 'dotenv'`.

### Cách khác: dùng venv riêng cho test (khuyến nghị nếu máy có nhiều dự án Python)

```bash
./scripts/setup.sh      # macOS/Linux: tạo venv ở $TMPDIR/xboss-odoo-playwright-py312, cài xong, tạo .env
```

Venv này được `python tests/<flow>/test_<flow>.py` (chạy trực tiếp 1 file test để xem có giao diện) tự tìm và dùng lại, qua biến `ODOO_TEST_VENV` trong `.env`. Trên Windows chưa có script tương ứng — làm tay theo các bước ở mục "Cài đặt" phía trên.

### Lỗi `pytest is not recognized` trên Windows

PowerShell báo `The term 'pytest' is not recognized...` khi `.venv` chưa được kích hoạt trong cửa sổ đang dùng:

```powershell
# Cách 1: gọi thẳng Python của .venv, không cần kích hoạt
.\.venv\Scripts\python.exe -m pytest tests/sale_order --odoo-live -vs

# Cách 2: kích hoạt .venv (làm lại mỗi khi mở cửa sổ PowerShell mới)
.\.venv\Scripts\Activate.ps1
pytest tests/sale_order --odoo-live -vs
```

Nếu `Activate.ps1` báo *"running scripts is disabled on this system"*, chạy 1 lần rồi kích hoạt lại:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## Cấu hình kết nối Odoo

Mọi thiết lập đi qua `Settings` (`src/odoo_playwright/configuration.py`); không module nào khác đọc `os.environ` trực tiếp. Thứ tự ưu tiên, cao nhất trước:

1. Biến môi trường của shell (`$env:...`, `export ...`)
2. File `.env` ở gốc repo (riêng tư, đã nằm trong `.gitignore` — **không commit**)
3. File `common.env` (dữ liệu test dùng chung, commit được — **không chứa mật khẩu**)
4. Giá trị mặc định trong `Settings`

### Bước đầu tiên: tạo `.env`

```bash
cp .env.example .env      # bash
Copy-Item .env.example .env   # PowerShell
```

Mở `.env` và điền tối thiểu khối kết nối:

```ini
ODOO_URL=https://your-odoo.example.com
ODOO_USER=ten-dang-nhap
ODOO_PASSWORD=mat-khau
ODOO_DB=ten-database
ODOO_VERSION=17
```

Bốn biến `ODOO_URL`/`ODOO_USER`/`ODOO_PASSWORD`/`ODOO_DB` là **bắt buộc** để chạy `--odoo-live` (xem mục tiếp theo); mọi biến khác đã có giá trị mặc định hợp lý, chỉ khai khi muốn đổi.

Lưu ý khi sửa `.env`/`common.env`: mỗi dòng `TEN=gia-tri`; đặt ghi chú trên dòng riêng (`KEY=   # ghi chú` sẽ biến ghi chú thành một phần giá trị).

### Các biến hay dùng

| Biến | Mặc định | Ý nghĩa |
|------|----------|---------|
| `ODOO_URL` | `http://localhost:8069` | Địa chỉ Odoo |
| `ODOO_USER` | `admin` | Tài khoản đăng nhập |
| `ODOO_PASSWORD` | `admin` | Mật khẩu |
| `ODOO_DB` | `test` | Tên database |
| `ODOO_VERSION` | `17` | Phiên bản Odoo (chọn bộ selector) |
| `HEADLESS` | `true` | Đặt `false` để xem trình duyệt thao tác (bắt buộc nếu tài khoản có TOTP/2FA, xem bên dưới) |
| `SLOW_MO` | (trống = 0) | Làm chậm mỗi thao tác (ms), ví dụ `500`, để dễ quan sát |
| `ODOO_VIEWPORT` | (trống = auto) | Kích thước cửa sổ: trống, `screen`, hoặc `WIDTHxHEIGHT` |
| `ODOO_TIMEOUT_MS` | `30000` | Timeout mặc định cho mỗi thao tác Playwright |
| `ODOO_MENUS_DIR` | `menus` | Thư mục chứa các file `<app>.json` khai báo đường dẫn menu |
| `VENDOR_INVOICE_PATH` | (trống) | Đường dẫn PDF hóa đơn cho test tạo PO từ hóa đơn (xem mục riêng bên dưới) |

Danh sách đầy đủ (gồm cả biến điều khiển bảng tiến trình khi chạy có giao diện: `TEST_STEP_PANEL`, `TEST_STEP_PAUSE_MS`...) nằm sẵn trong `.env.example`, kèm chú thích.

### Tài khoản có TOTP / 2FA

`login()` tự phát hiện khi Odoo chuyển sang trang `/totp` và **chờ người dùng tự gõ mã 6 số** trong cửa sổ trình duyệt (tối đa 120 giây mỗi lần thử, tối đa 5 lần) — thư viện không bao giờ tự đọc hay nhập mã OTP thay bạn. Điều kiện bắt buộc: `HEADLESS=false`, để bạn nhìn thấy và gõ được vào ô mã.

### Dùng lại một trình duyệt thật đã đăng nhập sẵn (nâng cao, tuỳ chọn)

Thư viện có cơ chế kết nối qua CDP vào một trình duyệt đang chạy sẵn (`ODOO_CDP_ENDPOINT`, mặc định `http://127.0.0.1:9223`) hoặc tái dùng phiên đăng nhập đã lưu (`ODOO_STORAGE_STATE`), để khỏi phải đăng nhập/nhập OTP lại mỗi lần chạy test. Cơ chế này cần một bước thiết lập ban đầu (mở trình duyệt ở chế độ debug, đăng nhập tay một lần) mà script hỗ trợ cho bước đó (`scripts/auth_setup.py`, được nhắc tới trong thông báo lỗi của `authentication.py`) **hiện chưa có trong repo** — nếu nhóm bạn chưa có quy trình riêng cho việc này, bỏ qua 2 biến trên và dùng cách đăng nhập thường (mục trên) là đủ.

## Chạy test

```bash
pytest                                   # toàn bộ test KHÔNG cần Odoo (test cần Odoo tự bị loại, không báo lỗi)
pytest tests/unit tests/mcp_server       # test nhanh nhất, không cần Odoo
pytest tests/sale_order --odoo-live      # 1 luồng nghiệp vụ, cần Odoo thật
pytest tests/sale_order/test_sale_order.py::test_zero_tax_sale_order --odoo-live -vvs -x   # 1 test, dừng ở lỗi đầu
```

Điểm quan trọng: **test cần Odoo chỉ chạy khi có cờ `--odoo-live`**; không truyền cờ này, `pytest` chạy xong vẫn báo "passed", các test đó chỉ bị loại ra êm chứ không fail — đây là hành vi cố ý (`pytest_collection_modifyitems` trong `plugin.py`), không phải lỗi.

Chạy theo nhóm bằng script (bash; ghi kết quả vào `tests/<flow>/results/`):

```bash
./run_odoo17_tests.sh unit | smoke | functions | sale | purchase | po-invoice | live | all
```

Xem một test chạy có giao diện, trực tiếp (không qua `pytest`):

```bash
python tests/sale_order/test_sale_order.py
```

Cách này tự tìm venv test (biến `ODOO_TEST_VENV` trong `.env`, xem `scripts/setup.sh`) và hiện bảng tiến trình từng bước trên trình duyệt, cùng ảnh chụp + file Word hướng dẫn ghi vào `tests/sale_order/results/`.

Trên Windows, nếu gặp `UnicodeEncodeError` khi script in ký tự có dấu, đặt `PYTHONIOENCODING=utf-8` trước khi chạy.

Marker đăng ký trong `pytest.ini` (file này **luôn thắng** `[tool.pytest.ini_options]` trong `pyproject.toml`, nên marker mới phải khai ở `pytest.ini`): `integration`, `slow`, `smoke`, `permissions`, `fix_needed`, `case(code)`, `assumption(code)`.

Chi tiết về bộ test giao diện Odoo 17 chung nằm trong [`docs/odoo17-testing/`](docs/odoo17-testing/).

## Viết test mới cho một luồng nghiệp vụ

Mỗi luồng nghiệp vụ là một file `tests/<flow>/test_<flow>.py`, theo khuôn của `tests/sale_order/test_sale_order.py` (file mẫu tốt nhất để đọc trước):

- Khối **`KHAI BÁO DỮ LIỆU TEST`** ở đầu file là phần duy nhất một tester (không rành Python) cần sửa: master data, số liệu từng trường hợp, tiêu đề các bước.
- `GuideSpec`/`GuideBook` (`odoo_playwright.testing.guide`) hiện bảng tiến trình khi chạy có giao diện và ghi ra file Word hướng dẫn nghiệp vụ — tiêu đề trong `FLOWS` phải khớp từng chữ với các lệnh gọi `guide.step(...)`.
- `odoo_playwright.testing.master_data` đọc dữ liệu có sẵn qua XML-RPC (chỉ đọc, không tạo).
- `odoo_playwright.testing.support` có sẵn `OdooData` (fixture `odoo_data`: tạo/dọn dữ liệu test, tên bản ghi phải chứa `odoo_data.token`, dạng `PWTEST-...`, để được tự dọn) cùng các hàm tiện ích (`add_order_line`, `displayed_amounts`...).

Trước khi chạy `pytest --odoo-live` thật, luôn kiểm file bằng:

```bash
python scripts/check_test.py tests/<flow>/test_<flow>.py
```

Lệnh này bắt được phần lớn lỗi máy móc **mà không cần Odoo đang chạy**: fixture không tồn tại, gọi sai tên/sai số đối số của thư viện thật, thiếu `await`, menu không khai trong `menus/*.json`, khoá `CASE_DATA`/`CASES`/`FLOWS` lệch nhau... Phải ra "0 lỗi" rồi mới chạy `pytest --odoo-live`.

App menu dùng trong test phải có trong `menus/<app>.json` (danh sách app hiện có: xem thư mục `menus/`) — thiếu app thì thêm 1 file JSON mới, không gõ cứng đường dẫn menu trong code.

Nếu dùng Claude Code, có sẵn skill hướng dẫn quy trình này đầy đủ hơn (thăm dò trên trình duyệt thật, viết file, kiểm, chạy) — xem `CLAUDE.md` ở gốc repo.

## Tạo đơn mua hàng từ hóa đơn PDF của nhà cung cấp

`tests/po_from_vendor_invoice/test_create_po_from_vendor_invoice.py` đọc hóa đơn PDF của nhà cung cấp và tự làm trên giao diện Odoo 17: tạo RFQ → xác nhận thành PO → nhập kho → tạo hóa đơn mua hàng (và thanh toán nếu muốn).

### Chuẩn bị

1. `pdfplumber` đã có sẵn khi cài `.[dev]` hoặc `.[testing]` (không còn extra `[pdf]` riêng).
2. Cấu hình kết nối Odoo (xem mục trên) và dùng **database test**: PO, phiếu nhập kho, hóa đơn tạo ra sẽ được giữ lại.
3. **Nhà cung cấp và sản phẩm trên hóa đơn phải có sẵn trong Odoo** — test không tự tạo dữ liệu gốc, thiếu thì test báo lỗi.

### Yêu cầu với file PDF

- PDF dạng text (xuất từ phần mềm hóa đơn điện tử), không đọc được PDF scan/ảnh chụp.
- Có nhãn nhà cung cấp ("Đơn vị bán", "Người bán", "Seller", "Vendor"...).
- Có bảng hàng hóa với cột tên hàng, số lượng, đơn giá; cột "Thành tiền"/"Thuế suất" không bắt buộc.

Trước khi mở Odoo, test tự đối chiếu số lượng × đơn giá với thành tiền từng dòng, và tổng các dòng với cộng tiền hàng (cho phép lệch 1đ); không khớp thì dừng và báo tên file — thường cần bổ sung từ khóa vào `VENDOR_LABELS`/`COLUMN_KEYWORDS` trong `odoo_playwright/testing/vendor_invoice_parser.py`.

### Chạy

4 cách chỉ định hóa đơn, theo thứ tự ưu tiên:

```bash
# 1. --invoice: một file, một folder, hoặc lặp lại nhiều lần
pytest tests/po_from_vendor_invoice --odoo-live --invoice "D:\HoaDon\thang10"

# 2. Biến môi trường VENDOR_INVOICE_PATH (nhiều đường dẫn cách nhau bằng ';')
VENDOR_INVOICE_PATH="a.pdf;D:\HoaDon\thang10" pytest tests/po_from_vendor_invoice --odoo-live

# 3. Không truyền gì: test hỏi đường dẫn trên terminal

# 4. Không trả lời ở bước 3: dùng các file *.pdf trong tests/po_from_vendor_invoice/data/
```

| Tùy chọn | Ý nghĩa |
|----------|---------|
| `--stop-at-po` | Dừng sau khi xác nhận PO, không nhập kho, không tạo hóa đơn |
| `--pay` | Thanh toán toàn bộ hóa đơn mua hàng sau khi vào sổ |
| `-s` | Hiện log chi tiết từng bước |

Khi folder có nhiều hóa đơn: các hóa đơn **cùng nhà cung cấp** (tên giống hệt, chỉ bỏ qua khác hoa/thường và khoảng trắng) gộp vào **1 PO**; trong 1 PO, xử lý theo **ngày hóa đơn, cũ nhất trước**; mỗi hóa đơn PDF ứng với 1 lần nhập kho (phần còn lại chuyển backorder) + 1 hóa đơn mua hàng vào sổ. Mỗi bước kiểm trạng thái thật qua JSON-RPC trước khi làm, nên chạy lại trên cùng PO sẽ tiếp tục từ chỗ dừng thay vì tạo trùng.

### Khi test lỗi

- Chạy với `-s` để xem log trạng thái tại thời điểm lỗi.
- Ảnh chụp lúc lỗi lưu trong `tests/po_from_vendor_invoice/results/`.
- Lỗi thường gặp: thiếu nhà cung cấp/sản phẩm trong Odoo; tên trên PDF không khớp tên trong Odoo; PDF có bố cục/nhãn lạ; Odoo từ chối lưu vì còn trường bắt buộc trống.

## Dùng thư viện trực tiếp (ngoài pytest)

```python
from playwright.async_api import async_playwright
from odoo_playwright.ui_async import AsyncOdooUI

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        ui = AsyncOdooUI(page, base_url="http://localhost:8069", version=17)
        await ui.login("admin", "admin", "mydb")

        await ui.go_to_app("Contacts")
        await ui.click_create()
        await ui.fill_field("name", "My New Partner")
        await ui.click_save()

        await browser.close()
```

Bản sync tương đương: `from odoo_playwright.ui import OdooUI`, cùng tên phương thức, không `await`.

### Page object và view

```python
from odoo_playwright.page_async import AsyncOdooPage
from odoo_playwright.views_async import AsyncFormView, AsyncListView, AsyncKanbanView

# Dùng OdooPage(ui, ...), KHÔNG dùng ui.page(...) — xem mục "Lưu ý" bên dưới
await AsyncOdooPage(ui, "Sales").navigate()

form = AsyncFormView(ui, "res.partner")
await form.create(name="John Doe", email="john@example.com")
await form.save()

list_view = AsyncListView(ui, "res.partner")
await list_view.search("My Partner")

kanban = AsyncKanbanView(ui, "project.task")
await kanban.open_card(0)
```

Bản sync cùng tên không có tiền tố `Async`: `OdooPage`, `FormView`, `ListView`, `KanbanView`.

### Chờ Odoo xử lý xong

Odoo dùng AJAX và render bất đồng bộ, nên luôn chờ trước khi đọc kết quả. `ui.wait` là `WaitHelper`/`AsyncWaitHelper`:

```python
await ui.wait.for_loading()       # chờ hết lớp phủ loading
await ui.wait.for_ajax()          # chờ hết request AJAX
await ui.wait.for_odoo_ready()    # chờ framework JS của Odoo sẵn sàng
await ui.wait.for_all()           # cả 3 bước trên
```

### Selector theo phiên bản

`selectors.py` có một dict cho mỗi phiên bản Odoo. Phiên bản không có trong danh sách dùng bộ V17. Lấy selector qua `self.selectors.get(...)` thay vì viết CSS cứng trong code.

## MCP server cho coding agent

Chạy cục bộ qua stdio, để agent (Claude Code...) tự sinh và chạy test hồi quy Playwright. Chạy lệnh từ thư mục repo nơi test sẽ được tạo:

```bash
pip install -e ".[mcp]"
playwright install chromium
odoo-playwright-mcp
```

Cấu hình MCP client, ví dụ:

```json
{
  "mcpServers": {
    "odoo-playwright": {
      "command": "odoo-playwright-mcp",
      "env": {
        "ODOO_URL": "http://localhost:8069",
        "ODOO_USER": "admin",
        "ODOO_PASSWORD": "admin",
        "ODOO_DB": "test",
        "ODOO_VERSION": "17",
        "HEADLESS": "true"
      }
    }
  }
}
```

`write_test` chỉ được ghi vào `tests/**/test_*.py`; `run_tests` chỉ nhận biến môi trường nằm trong danh sách cho phép (`ALLOWED_ENV_KEYS`), không chạy qua shell.

Ngoài ra còn có bộ sinh test bằng AI cục bộ (Ollama), độc lập với MCP — xem `docs/ai-testgen.md`:

```bash
python -m odoo_playwright.ai_testgen draft --from <brief.md> --suite <name>   # viết testcases/<name>.md
python -m odoo_playwright.ai_testgen build testcases/<name>.md                # sinh, chạy, tự sửa, lặp lại
```

## Phát triển

```bash
ruff check .        # lint (line-length 100, rules E,F,I,N,W,UP; bỏ qua E501)
mypy src            # kiểm tra kiểu (Python 3.9)
pytest tests/unit tests/mcp_server   # test nhanh, không cần Odoo
```

- **Sync và async là hai bản viết tay song song** (`ui.py` ↔ `ui_async.py`, `views.py` ↔ `views_async.py`, `page.py` ↔ `page_async.py`, `wait.py` chứa cả `WaitHelper` và `AsyncWaitHelper`). Sửa hành vi hay selector ở một bản thì phải sửa cả bản còn lại.
- Hướng dẫn chi tiết hơn cho Claude Code (kiến trúc, quy ước, các điểm hay nhầm) nằm trong `CLAUDE.md` ở gốc repo — đọc file đó trước khi sửa thư viện hoặc viết test mới, kể cả khi không dùng Claude Code.

## Lưu ý / vấn đề đã biết

- **`ui.page` là đối tượng Playwright `Page`, không phải phương thức.** Thuộc tính `page` gán trong `__init__` ghi đè phương thức `page(name)`, nên `ui.page("Sales")` không chạy — dùng `OdooPage(ui, "Sales")` / `AsyncOdooPage(ui, "Sales")`.
- Các hàm sau biết là có lỗi trên Odoo 17, tránh dùng trong test mới (xem `CLAUDE.md` và `docs/odoo17-testing/FIX_CHECKLIST.md`): `click_delete`, `close_modal`, `go_to_tab`.
- `scripts/test_runner.py`, `scripts/run_odoo17_tests.sh` (bản trong `scripts/`, khác bản ở gốc repo) và một phần `README.md` cũ dùng đường dẫn test cũ — dùng bản `run_odoo17_tests.sh` ở **gốc repo**, không phải bản trong `scripts/`.
- `scripts/auth_setup.py` và `scripts/setup.ps1` được nhắc tới trong thông báo lỗi/comment của thư viện nhưng **hiện chưa có trong repo** — xem mục "Dùng lại một trình duyệt thật đã đăng nhập sẵn" ở trên.
- Test nghiệp vụ được viết cho Odoo 17 tùy biến theo nghiệp vụ cụ thể của từng khách hàng, nhãn tiếng Việt — môi trường Odoo khác (chuẩn hoặc phiên bản khác) có thể cần chỉnh lại nhãn, selector và dữ liệu test.

## License

MIT. Lấy cảm hứng từ [odooselenium](https://github.com/meta-it/odooselenium).
