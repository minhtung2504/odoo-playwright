# tests/02_frm_bao_cao: 02. FRM - Báo cáo kế toán

Test tự động của phân hệ **02. FRM - Báo cáo kế toán**. Mỗi bộ test là một thư mục con `tests/02_frm_bao_cao/<flow>/` (có `__init__.py`, `test_<flow>.py`, `<model>.md`).

- Test case QC thật của phân hệ này: `knowledge/qc_testcases/02_frm_bao_cao/` (tra bằng `scripts/find_qc_cases.py <model>`).
- Trong file test đặt ở đây, `ROOT = Path(__file__).resolve().parents[3]` (sâu hơn `tests/<flow>/` một cấp).

## Hướng dẫn chạy

Test chỉ **xem và xuất file** trên `integration.cc1.vn` (công ty CC1), không tạo, sửa hay xoá bản ghi.
Lệnh bên dưới dùng **PowerShell trên Windows** và gõ tại thư mục `auto-test` (thư mục có file `pyproject.toml`).

### Bước 1. Cài đặt (chỉ làm một lần cho mỗi máy)

Cần có sẵn **Python 3.12** và **Microsoft Edge**.

1. Tạo file `.env` từ file mẫu (bỏ qua nếu đã có):

   ```powershell
   Copy-Item .env.example .env
   ```

2. Mở `.env` và điền:

   ```text
   ODOO_URL=https://integration.cc1.vn
   ODOO_USER=<tài khoản của bạn>
   ODOO_PASSWORD=<mật khẩu>
   ODOO_DB=<tên database>
   ODOO_VERSION=17
   ODOO_TEST_VENV=C:\Users\<tên máy>\AppData\Local\xboss-venvs\auto-test-py312
   ```

   Đặt `ODOO_TEST_VENV` **ngoài Google Drive** (pip bị treo khi cài vào thư mục đang đồng bộ) và ngoài `%TEMP%` (Windows có thể dọn mất).

3. Cài môi trường test:

   ```powershell
   powershell -ExecutionPolicy Bypass -File scripts\setup.ps1 -InstallChromium
   ```

### Bước 2. Khai báo biến `$py` (làm lại mỗi khi mở cửa sổ PowerShell mới)

```powershell
$py = "$env:LOCALAPPDATA\xboss-venvs\auto-test-py312\Scripts\python.exe"
```

Nếu `ODOO_TEST_VENV` của bạn khác đường dẫn trên thì sửa theo. Phải chạy bằng `$py`; lệnh `python` thường của máy không có pytest.

### Bước 3. Đăng nhập (khi chưa đăng nhập, hoặc phiên đã hết hạn)

```powershell
& $py scripts/auth_session.py
```

1. Một cửa sổ trình duyệt mở ra và tự điền tài khoản trong `.env`.
2. Nhập OTP nếu được hỏi.
3. Chờ dòng chữ **"Đã lưu phiên test"** ở góc dưới màn hình.
4. **Đóng cửa sổ trình duyệt đó.** Phiên đã lưu ở `.auth/odoo-state.json`, các lần chạy sau dùng lại và chạy ẩn. Nếu để cửa sổ mở, test sẽ chạy ngay trên cửa sổ đó.

### Bước 4. Chạy test

| Muốn làm gì | Lệnh |
|---|---|
| Chạy **tất cả** 50 báo cáo | `& $py tests/02_frm_bao_cao/chay_tat_ca.py` |
| Chạy **một nhóm** | `& $py tests/02_frm_bao_cao/chay_tat_ca.py hang_ton_kho` |
| Chạy **nhiều nhóm** | `& $py tests/02_frm_bao_cao/chay_tat_ca.py hang_ton_kho bao_cao_thue` |
| Chạy **một báo cáo** | `& $py tests/02_frm_bao_cao/chay_tat_ca.py hang_ton_kho::test_the_kho` |
| Chỉ **lập lại file tổng hợp lỗi**, không chạy test | `& $py tests/02_frm_bao_cao/chay_tat_ca.py --word` |
| **Xem trực tiếp** trình duyệt thao tác (chạy chậm) | `& $py tests/02_frm_bao_cao/hang_ton_kho/test_hang_ton_kho.py -k test_the_kho` |

Cách cuối chỉ để xem test làm gì. Muốn lấy số đo thời gian chính thức thì dùng `chay_tat_ca.py`.

Tên nhóm để điền vào lệnh:

| Tên nhóm trong lệnh | Nhóm báo cáo | Số case |
|---|---|---|
| `bao_cao_tai_chinh` | Báo cáo tài chính | 5 |
| `ke_toan_tong_hop` | Kế toán tổng hợp | 11 |
| `tien_mat_ngan_hang` | Tiền mặt – Ngân hàng | 5 |
| `cong_no_phai_thu` | Công nợ phải thu | 11 |
| `cong_no_phai_tra` | Công nợ phải trả | 3 |
| `hang_ton_kho` | Hàng tồn kho | 5 |
| `tai_san_co_dinh` | Tài sản cố định | 3 |
| `cong_cu_dung_cu` | Công cụ dụng cụ | 2 |
| `bao_cao_thue` | Báo cáo thuế | 4 |
| `quan_tri_phan_tich` | Quản trị & Phân tích | 1 |

Xem tên các case trong một nhóm:

```powershell
Select-String -Path tests/02_frm_bao_cao/hang_ton_kho/test_hang_ton_kho.py -Pattern '^async def (test_\w+)' | ForEach-Object { $_.Matches.Groups[1].Value }
```

### Trong lúc chạy

- Chạy tất cả mất **khoảng 4 giờ** (đo ngày 13/12/2026); báo cáo lâu nhất khoảng 25 phút. Không để máy ngủ.
- **Đóng các file Word kết quả** trước khi chạy. File đang mở thì kết quả được ghi sang file mới có kèm ngày giờ.
- **Không chạy hai lệnh cùng lúc**, vì chúng ghi chung file kết quả.
- Mỗi báo cáo chạy xong hiện một dòng, ví dụ `[4/50] bao_cao_tai_chinh::test_trial_balance ĐẠT 203s 0 lỗi`.
- `KHÔNG ĐẠT` nghĩa là báo cáo có lỗi (hoặc một thao tác quá 2 phút), xem chi tiết trong file Word.
- Dừng giữa chừng bằng `Ctrl+C`; kết quả các báo cáo đã chạy xong vẫn còn. Lệnh "chạy tất cả" lần sau sẽ **chạy lại cả 50**, nên nếu chỉ muốn chạy tiếp thì ghi rõ nhóm hoặc case còn thiếu.
- Năm đem thử: từ tháng 5 trở đi là năm nay, từ tháng 1 đến tháng 4 là năm trước (đầu năm chưa đủ số liệu để so các kỳ).

### Xem kết quả

| Cần xem | File (trong `tests/02_frm_bao_cao/`) |
|---|---|
| Danh sách lỗi của **tất cả** báo cáo | `results/TongHopLoi_BaoCao.docx` |
| Hướng dẫn thao tác và ảnh từng bước của **một nhóm** | `<nhóm>/results/HuongDan_*.docx` |
| Log chạy của một báo cáo | `results/logs/<nhóm>__<tên case>.log` |

Cả hai loại file Word được cập nhật sau mỗi báo cáo chạy xong. Chạy lại một báo cáo thì các báo cáo khác vẫn giữ nguyên.
**Không xoá** file `HuongDan_*.json` trong `results/`: đó là nơi lưu kết quả và lịch sử lỗi để lập file Word.

### Lỗi thường gặp

| Hiện tượng | Cách xử lý |
|---|---|
| `No module named pytest` | Đang chạy bằng `python` thường. Làm lại Bước 2 và chạy bằng `& $py` |
| `Chưa có môi trường test ở ...` | Làm Bước 1 |
| `Missing live Odoo configuration` | Điền đủ `ODOO_URL`, `ODOO_USER`, `ODOO_PASSWORD`, `ODOO_DB` trong `.env` |
| `DỪNG: nghi phiên đăng nhập hết hạn hoặc server hỏng` | Thử mở `integration.cc1.vn` bằng tay; nếu vào được thì làm lại Bước 3 |
| `Saved Odoo session expired or requires OTP` | Làm lại Bước 3 |
| `The open test browser belongs to another target/account` hoặc `Complete OTP in the open test browser` | Hoàn tất đăng nhập ở cửa sổ đang mở, hoặc đóng nó. Nếu không còn cửa sổ nào mà vẫn báo, xoá file `.auth/browser-session.json` |

## Quy tắc hiệu năng chung (áp dụng mọi nhóm báo cáo bên dưới)

Tính giờ bắt đầu đúng từ lúc **bấm**. Không tính thời gian mở menu, mở hộp thoại hay nhập điều
kiện. Báo cáo mở thẳng ra màn hình (không qua hộp thoại) thì **lần mở báo cáo cũng tính giờ**,
cùng ngưỡng 2 phút, vì lúc đó hệ thống đã tải số liệu. Ngoài ra tính ở 2 thao tác sau:

1. **Bấm "Xem báo cáo"** — báo cáo dạng `account.report` thì đây là lúc bấm **"Áp dụng"** sau khi
   chọn/đổi kỳ lọc; báo cáo dạng wizard riêng (`l10n_vn.*`, `*.wizard`...) thì đây là lúc bấm đúng
   nút **"Xem báo cáo"** trên wizard. Đo từ lúc bấm tới khi báo cáo render xong.
2. **Bấm "In"** — lúc bấm nút xuất file (PDF hoặc Excel/XLS/XLSX, tuỳ nhãn nút thật của từng báo
   cáo). Đo từ lúc bấm tới khi trình duyệt bắt đầu tải file (sự kiện `download`).

Ngưỡng: **2 phút (120 giây)** cho mỗi thao tác ở trên. Quá 2 phút, test case của thao tác đó đánh
**Không đạt** — dùng `timeout=120_000` của Playwright làm ngưỡng cứng (vd
`page.expect_download(timeout=120_000)`, hoặc đo bằng `time.monotonic()` quanh thao tác rồi assert
`< 120`), không đoán, không tính thời gian mở menu/hộp thoại vào trong ngưỡng này.

Mỗi nhóm báo cáo bên dưới, khi viết `<model>.md` theo skill `odoo-test-case-writer`, phải có:
mục "Quy tắc hiệu năng"/test case riêng đo đúng các thao tác này cho từng báo cáo trong nhóm, kèm số
liệu baseline đo thật trên integration tại thời điểm viết test (xem mẫu ở
`tests/02_frm_bao_cao/bao_cao_tai_chinh/account.report.md`, mục 0 và test case `*_performance`).

## Quy tắc khi có lỗi (chung cho cả 10 nhóm)

Một thao tác hỏng **không** làm dừng cả báo cáo: ghi kỳ, nút, thông báo, chụp màn hình rồi làm tiếp.

| Tình huống | Test làm gì |
|---|---|
| Một nút in hỏng (quá 2 phút, hệ thống báo lỗi...) | Vẫn bấm các nút còn lại |
| Kỳ lũy kế (Quý 1, 2 quý, 3 quý, cả năm) | Nút đã hỏng ở kỳ ngắn thì không bấm lại ở kỳ dài hơn |
| Kỳ theo thời điểm hoặc từng quý | Vẫn bấm đủ mọi nút ở mọi kỳ |
| "Xem báo cáo"/"Áp dụng" hỏng, báo cáo in ngay trên màn hình | Không in kỳ đó |
| Tên file tải về sai | Ghi lỗi nhưng vẫn đo tiếp các kỳ sau |
| Tab trình duyệt treo hoặc sập | Mở tab mới rồi chạy tiếp |
| Không mở được báo cáo (loại mở thẳng ra màn hình) | Dừng báo cáo đó |

Cuối mỗi báo cáo: số liệu kỳ đầu và kỳ cuối phải khác nhau (nếu có số để so). Có từ một lỗi là
**Không đạt**.

## Công ty test (áp dụng mọi nhóm báo cáo bên dưới)

Công ty test pinned là **CC1 = company_id 1** (TỔNG CÔNG TY XÂY DỰNG SỐ 1 - CTCP) — ghim bằng
cookie `cids` đặt một lần khi mở trình duyệt (fixture `session_ui` khai báo trong từng file test), không dựa
vào công ty mặc định của session. `&cids=` trên URL **không** đổi được công ty. ⚠️ **Dễ nhầm:** trên `integration.cc1.vn` có nhiều công ty tên đều
bắt đầu bằng "CC1" — chỉ company_id = 1 có `display_name` ngắn đúng là **"CC1"** (hiện trên badge
góc trên phải màn hình); company_id = 8 là **"CÔNG TY CỔ PHẦN CC1 - HOLDINGS"**
(`display_name` = "CC1 - HOLDINGS") — một công ty khác, không phải "CC1". Khi viết test mới, xác
nhận lại bằng cách gọi `/web/session/get_session_info` và đọc `user_companies.allowed_companies`,
hoặc hỏi lại trước khi ghim cứng một id khác — đừng suy luận từ tên gần giống nhau.

## Nhóm chức năng (theo QC)

| Nhóm | Task | Test case |
|---|---|---|
| Báo cáo kho & vật tư | 15 | 411 |
| Báo cáo tài chính (CĐKT, KQKD, CĐPS) | 19 | 618 |
| Công nợ & Tuổi nợ | 21 | 1097 |
| Sổ chi tiết, Sổ cái & Nhật ký | 37 | 1583 |
| Sổ quỹ, Ngân hàng & Thu chi | 16 | 653 |
| Thuế & Bảng kê hóa đơn | 24 | 649 |
| Tài sản & CCDC | 7 | 187 |
| Tính năng chung của báo cáo | 11 | 378 |

## Danh sách báo cáo thật trên Odoo (đường dẫn menu & model)

Lấy trực tiếp từ `ir.ui.menu` / `ir.actions.*` trên intranet.cc1.vn (XML-RPC, context `lang=vi_VN`), menu gốc **Kế toán > Báo cáo**. Trang **Tổng quan báo cáo** (`menu_reports_overview`) là trang danh sách, không phải 1 báo cáo. Các báo cáo chạy qua engine chung `account.report` không có `res_model` riêng — phân biệt bằng `report_id`; các báo cáo còn lại có model/wizard riêng.

### 1. Báo cáo tài chính

| Báo cáo | Model | Report_id | Action |
|---|---|---|---|
| Bảng cân đối kế toán | account.report | 5 | ir.actions.client,2322 |
| Báo cáo kết quả hoạt động kinh doanh (B02-DN) | account.report | 6 | ir.actions.client,4885 |
| Báo cáo kết quả hoạt động sản xuất kinh doanh CC1 (S41a-DN) | account.report | 78 | ir.actions.client,4170 |
| Báo cáo lưu chuyển tiền tệ | account.report | 7 | ir.actions.client,2324 |
| Bảng cân đối phát sinh | account.report | 83 | ir.actions.client,2328 |

### 2. Kế toán tổng hợp

| Báo cáo | Model | Report_id | Action |
|---|---|---|---|
| Sổ nhật ký chung (S03a-DN) | l10n_vn.s03adn | — | ir.actions.act_window,2339 |
| Sổ cái tài khoản (S03b-DN) | l10n_vn.s03bdn | — | ir.actions.act_window,2340 |
| Sổ cái | account.report | 9 | ir.actions.client,2327 |
| Sổ chi tiết tài khoản (S38-DN) | l10n_vn.s38dn | — | ir.actions.act_window,2338 |
| Sổ Chi Tiết Tài Khoản (S38-DN) - CC1 | l10n_vn_cc1.s38dn.wizard | — | ir.actions.act_window,3513 |
| Bảng kê chứng từ (S42a-DN) | account.report | 61 | ir.actions.client,3618 |
| Bảng kê chứng từ theo tài khoản đối ứng | account.counterpart.report.wizard | — | ir.actions.act_window,3629 |
| Sổ tổng hợp chữ T của một tài khoản | t.account.summary.wizard | — | ir.actions.act_window,3616 |
| Bảng kê chứng từ theo hợp đồng | account.report | 67 | ir.actions.client,3627 |
| Chứng từ ghi sổ (S02a-DN) | account.report | 25 | ir.actions.client,3167 |
| Nhật ký – Chứng từ, Bảng kê (S05-DN) | l10n_vn.s05dn | — | ir.actions.act_window,3171 |

### 3. Tiền mặt – Ngân hàng

| Báo cáo | Model | Report_id | Action |
|---|---|---|---|
| Sổ tiền gửi ngân hàng (S08-DN) | l10n_vn.s08dn | — | ir.actions.act_window,2342 |
| Sổ quỹ tiền mặt (S07-DN) - CC1 | account.report | 47 | ir.actions.client,3509 |
| Sổ quỹ tiền mặt (S07-DN) | l10n_vn.s07dn | — | ir.actions.act_window,2341 |
| Sổ Nhật ký thu tiền (S03a1-DN) | account.report | 21 | ir.actions.client,3163 |
| Sổ Nhật ký chi tiền (S03a2-DN) | account.report | 22 | ir.actions.client,3164 |

### 4. Công nợ phải thu

| Báo cáo | Model | Report_id | Action |
|---|---|---|---|
| Sổ chi tiết bán hàng (S35-DN) | account.report | 27 | ir.actions.client,3169 |
| Sổ chi tiết công nợ của 1 khách hàng | account.partner.ledger.wizard | — | ir.actions.act_window,3630 |
| Bảng cân đối phát sinh công nợ 1 tài khoản | l10n_vn_cc1.partner_ledger_by_account.wizard | — | ir.actions.act_window,3469 |
| Bảng tổng hợp công nợ nhiều tài khoản | account.report | 64 | ir.actions.client,3622 |
| Bảng cân đối phát sinh theo vụ việc | account.report | 65 | ir.actions.client,3623 |
| Bảng cân đối phát sinh công nợ công trình | project.balance.report.wizard | — | ir.actions.act_window,3642 |
| Tuổi nợ phải thu | account.report | 12 | ir.actions.client,2330 |
| Sổ chi tiết hợp đồng (S35-DN) - CC1 | contract.detail.report.wizard | — | ir.actions.act_window,3641 |
| Sổ chi tiết công nợ theo đối tượng | account.report | 11 | ir.actions.client,2329 |
| Sổ chi tiết công nợ theo đối tượng và công trình | account.report | 70 | ir.actions.client,3640 |
| Bảng kê chi tiết thu tiền của hóa đơn | account.report | 45 | ir.actions.client,3507 |

### 5. Công nợ phải trả

| Báo cáo | Model | Report_id | Action |
|---|---|---|---|
| Bảng tổng hợp công nợ nhiều tài khoản | account.report | 64 | ir.actions.client,3622 |
| Bảng cân đối phát sinh công nợ công trình | project.balance.report.wizard | — | ir.actions.act_window,3642 |
| Tuổi nợ phải trả | account.report | 13 | ir.actions.client,2331 |

### 6. Hàng tồn kho

| Báo cáo | Model | Report_id | Action |
|---|---|---|---|
| Thẻ Kho (S12-DN) | wizard.l10n_vn.c200_s12dn | — | ir.actions.act_window,2353 |
| Sổ chi tiết vật liệu, dụng cụ (S10-DN) | wizard.l10n_vn.c200_s10dn | — | ir.actions.act_window,2351 |
| Bảng kê Xuất-Nhập-Tồn (S11-DN) | wizard.l10n_vn.c200_s11dn | — | ir.actions.act_window,2352 |
| Bảng kê phiếu nhập | stock.receipt.register.wizard | — | ir.actions.act_window,4634 |
| Bảng kê phiếu xuất | stock.receipt.register.wizard | — | ir.actions.act_window,4635 |

### 7. Tài sản cố định

| Báo cáo | Model | Report_id | Action |
|---|---|---|---|
| Sổ tài sản cố định (S21-DN) | account.report | 33 | ir.actions.client,3176 |
| Thẻ Tài sản cố định (S23-DN) | account.report | 34 | ir.actions.client,3177 |
| Bảng tính phân bổ khấu hao tài sản cố định | account.report | 73 | ir.actions.client,3658 |

### 8. Công cụ dụng cụ

| Báo cáo | Model | Report_id | Action |
|---|---|---|---|
| Sổ theo dõi công cụ dụng cụ | account.asset.asset | — | ir.actions.act_window,4884 |
| Bảng phân bổ CCDC/ PB chi phí trả trước | account.report | 40 | ir.actions.client,3351 |

### 9. Báo cáo thuế

| Báo cáo | Model | Report_id | Action |
|---|---|---|---|
| Bảng kê hóa đơn, chứng từ mua vào (01-2/GTGT) | l10n_vn.c119.02gtgt | — | ir.actions.act_window,2344 |
| Bảng kê hóa đơn, chứng từ bán ra (01-1/GTGT) | l10n_vn.c119.01gtgt | — | ir.actions.act_window,2343 |
| Bảng kê hóa đơn, chứng từ mua vào (01/GTGT-TT89/2026) | l10n_vn.c119.gtgt.tt89 | — | ir.actions.act_window,4265 |
| Bảng kê hóa đơn, chứng từ bán ra (01/GTGT-TT89/2026) | l10n_vn.c119.gtgt.tt89.sale | — | ir.actions.act_window,4469 |

### 10. Quản trị & Phân tích

| Báo cáo | Model | Report_id | Action |
|---|---|---|---|
| So sánh ngân sách và thực hiện | budget.report | — | ir.actions.act_window,2288 |

Tổng: **50 báo cáo** (không tính trang Tổng quan báo cáo), đường dẫn menu đều bắt đầu từ **Kế toán > Báo cáo > `<Nhóm>`**.
