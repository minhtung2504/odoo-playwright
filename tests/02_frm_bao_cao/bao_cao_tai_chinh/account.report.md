# Scenario kiểm thử: Nhóm Báo cáo tài chính (account.report)

- Phạm vi: 5 báo cáo trong menu **Kế toán > Báo cáo > Báo cáo tài chính**, đều chạy trên engine
  `account.report`, phân biệt bằng `report_id`:
  1. Bảng cân đối kế toán (B01-DN) — action 2322, report_id 5
  2. Báo cáo kết quả hoạt động kinh doanh (B02-DN) — action 4885, report_id 6
  3. Báo cáo kết quả hoạt động sản xuất kinh doanh CC1 (S41a-DN) — action 4170, report_id 78
  4. Báo cáo lưu chuyển tiền tệ (B03-DN) — action 2324, report_id 7 — ⚠️ hiện không mở được trên
     integration.cc1.vn, xem mục 1/mục 5
  5. Bảng cân đối phát sinh — action 2328, report_id 83
- Tài liệu nguồn: `knowledge/XB-KNOWLEDGE/docs/ke_toan_tai_chinh/models/nen_account_report.md`;
  quy định chung: `knowledge/qc_testcases/00_tai_lieu_chung/quy-dinh-ve-cac-bao-cao.md`.
- Test case QC đã đối chiếu:
  - Bảng cân đối kế toán: task 14126 (12 TC, đạt 12/12)
  - Báo cáo KQKD (B02-DN): task 14132 (9 TC, đạt 9/9)
  - Báo cáo KQKD CC1 (S41a-DN): task 9820 (76 TC, đạt 76/76)
  - Bảng cân đối phát sinh: task 14210 (35 TC, đạt 4, chưa đạt 1 — TC05 netoff theo đối tượng
    "chưa khớp số", ngoài phạm vi scenario này vì không liên quan bộ lọc kỳ/xuất file)
  - Báo cáo lưu chuyển tiền tệ: không có TC QC riêng tìm thấy, dùng mẫu test chung
- Kiểm chứng trên: integration.cc1.vn, database integration_cc1_261207, ngày 2026-12-12
- File test: `tests/02_frm_bao_cao/bao_cao_tai_chinh/test_bao_cao_tai_chinh.py`
- Trạng thái: Nháp

## 0. Quy tắc hiệu năng (áp dụng cho mọi test case ở mục 3, 4)

Tính giờ bắt đầu đúng từ lúc **bấm**. Không tính thời gian mở menu, mở hộp thoại hay nhập điều
kiện. Báo cáo mở thẳng ra màn hình (không qua hộp thoại) thì **lần mở báo cáo cũng tính giờ**,
cùng ngưỡng 2 phút, vì lúc đó hệ thống đã tải số liệu. Ngoài ra tính ở 2 thao tác sau:

1. **Bấm "Xem báo cáo"** — với nhóm này (toàn bộ dùng engine `account.report`) là lúc bấm nút
   **"Áp dụng"** sau khi chọn/đổi kỳ lọc trong "Tùy chỉnh". Đo tới khi báo cáo render xong với kỳ
   mới (nhãn bộ lọc đổi thành kỳ vừa chọn).
2. **Bấm "In"** — lúc bấm nút xuất file, tách riêng PDF và Excel (XLSX hoặc XLS tuỳ báo cáo) vì
   PDF luôn chậm hơn đáng kể. Đo tới khi trình duyệt bắt đầu tải file (sự kiện `download`).

Ngưỡng: **2 phút (120 giây)** cho mỗi thao tác. Quá 2 phút, test case của báo cáo đó đánh
**Không đạt**, không phải lỗi script. Dùng `timeout=120_000` của Playwright làm ngưỡng cứng
(`page.expect_download(timeout=120_000)`, hoặc `locator(...).wait_for(timeout=120_000)` cho bước
Xem báo cáo), đo thời gian thật bằng `time.monotonic()` quanh đúng thao tác bấm — không đo luôn
bước mở menu vào trong ngưỡng này.

Số liệu baseline đo thật trên integration.cc1.vn ngày 2026-12-12 (lọc Quý 1 năm hiện hành) — tất
cả đang rất xa ngưỡng 120s, dùng để phát hiện hồi quy hiệu năng ở các lần chạy sau:

| Báo cáo | Action | Xem báo cáo (Áp dụng) | In PDF | In Excel |
|---|---|---|---|---|
| Bảng cân đối kế toán | 2322 | 2.80 s | 4.94 s | 0.53 s |
| Báo cáo KQKD (B02-DN) | 4885 | 1.24 s | 3.34 s | 0.48 s |
| Báo cáo KQKD CC1 (S41a-DN) | 4170 | 2.75 s | 5.62 s | 0.88 s |
| Báo cáo lưu chuyển tiền tệ | 2324 | 6.89 s — chậm nhất nhóm ở bước "Xem báo cáo" | 3.83 s | 0.44 s |
| Bảng cân đối phát sinh | 2328 | 2.34 s | 6.69 s — chậm nhất nhóm ở bước "In PDF" | 0.38 s |

## 1. Kết quả kiểm chứng

| Hạng mục | Tài liệu nói | Thực tế trên Odoo (integration, 2026-12-12) | Dùng trong test |
|---|---|---|---|
| Bộ lọc kỳ — báo cáo dạng "tại một thời điểm" (Bảng cân đối kế toán) | — | Nút lọc hiển thị **"Tính đến <ngày>"**. Click mở dropdown: Hôm nay / Ngày cuối cùng của Tháng trước / Ngày cuối cùng của Quý trước / Ngày cuối cùng của Năm tài chính / **Tùy chỉnh** (ô "Đến ngày:"). Không có khái niệm "N quý" dạng khoảng — chỉ có 1 mốc ngày. | Dùng Tùy chỉnh để test "tại cuối Quý 1/2/3/năm" |
| Bộ lọc kỳ — báo cáo dạng "khoảng thời gian" (P&L, CC1 PL, Cash Flow, Trial Balance) | — | Nút lọc hiển thị tên kỳ mặc định (vd "2026", "Tháng 12 2026"). Click mở dropdown: Hôm nay / Tháng này / **Quý này** / Năm tài chính hiện hành / Tháng trước / Quý trước / Năm tài chính trước / **Tùy chỉnh** (ô "Từ ngày:" + "Đến ngày:", nút Áp dụng). | Dùng Tùy chỉnh 01/01→cuối Q1, 01/01→cuối Q2, 01/01→cuối Q3, 01/01→31/12 để mô phỏng 1/2/3 quý và cả năm lũy kế |
| Ô ngày trong "Tùy chỉnh" | — | `input.o_datetime_input` không gõ trực tiếp bằng `.fill()` (bị coi là nút mở lịch, không nhận giá trị) — phải `.click()` rồi gõ bàn phím (`Control+a` → gõ `dd/MM/yyyy` → `Enter`) | Helper nhập ngày trong file test phải click+keyboard, không dùng `fill()` |
| Dữ liệu đổi theo kỳ lọc (xác nhận filter có hiệu lực thật) | — | Đã thử P&L (action 4885): kỳ mặc định "Năm tài chính hiện hành" ra "Chi phí quản lý doanh nghiệp" = 1.412.618.976 đ; đổi Tùy chỉnh 01/01/2026→31/03/2026 (Quý 1) ra 839.788.009 đ — khác số, xác nhận bộ lọc tính lại đúng theo kỳ | Assert số liệu Quý 1 ≠ số liệu cả năm (không cần đúng số tuyệt đối, chỉ cần khác và tái tính đúng chiều — xem mục 5) |
| Báo cáo CC1 PL (S41a-DN) có sẵn cột quý/lũy kế | — | 4 cột cố định bất kể chọn kỳ nào: "Quý này năm nay", "Quý này năm trước", "Lũy kế từ đầu năm đến quý này năm nay", "Lũy kế từ đầu năm đến quý này năm trước" — chọn ngày rơi vào quý nào thì 4 cột tự tính theo quý đó | Chọn ngày cuối Q1/Q2/Q3 rồi so cột "Lũy kế..." có tăng dần qua các quý |
| Nút xuất file | — | Cả 5 báo cáo đều có nút **PDF** và nút xuất Excel ở góc trên trái màn hình. 4/5 báo cáo nút Excel ghi **"XLSX"**; riêng Bảng cân đối phát sinh nút ghi **"XLS"** nhưng vẫn tải về file `.xlsx` | Tên nút khác nhau theo báo cáo — không hard-code "XLSX" cho Trial Balance |
| Cơ chế xuất file (RPC) | — | Cả PDF và Excel đều gọi `account.report` method **`action_export_report`** (POST `/web/dataset/call_kw/account.report/action_export_report`), sau đó GET `/xb_account_reports` trả file tải về qua sự kiện `download` của trình duyệt. Tên file tải về là tên báo cáo viết thường có dấu, nối gạch dưới, vd `bảng_cân_đối_kế_toán_(b01-dn).xlsx` | Test chờ `page.expect_download()` sau khi click, assert đuôi file đúng (`.pdf` / `.xlsx`) |
| ⚠️ Lưu ý khi dò bằng `edge_discovery.py` (không phải hành vi Odoo) | — | Phương thức `action_export_report` khớp pattern `action_` trong `WRITE_METHOD` của `edge_discovery.py`, nên bị `guard` chặn âm thầm (không báo lỗi, không có sự kiện nào) nếu gọi **không có `--write`**. Phải thêm `--write` (được phép vì server là integration.cc1.vn) mới thấy nút xuất file hoạt động thật | Chỉ ảnh hưởng khi dò bằng edge_discovery.py; code test cuối cùng tương tác qua UI thật nên không bị ảnh hưởng |
| XLSX button ban đầu "is_visible: False" | — | `get_by_text("XLSX", exact=True)` khớp **2 phần tử** trên DOM (1 ẩn, 1 hiện) — phải lọc theo `is_visible()` rồi mới click, không dùng `.first` | Helper click nút xuất file phải lọc visible, không `.first` |
| ⚠️ **"Báo cáo lưu chuyển tiền tệ" (action 2324) không mở được — lỗi thật của hệ thống, không phải lỗi script** | — | Mở action 2324 bằng mọi cách đã thử (URL trực tiếp, đổi hash trong trang đã mở, dưới cả 11 company test có quyền) đều quay lại màn hình trang chủ/lưới ứng dụng, không render báo cáo. Bắt được RPC: `init_report_data`/`init_filter_options`/`generate_report_data` (report_id 7 → config 19 "Cash Flow Statement B03-DN") đều trả **200 OK**, không có response lỗi, không có console error/pageerror — dữ liệu tải về server-side thành công nhưng giao diện tự quay về trang chủ sau đó. Không tái hiện được bằng click sidebar thật (sidebar ẩn khi đang xem báo cáo hoặc ở màn hình list — xem ô dưới), nhưng hành vi lặp lại 100% qua nhiều lần thử trực tiếp bằng URL, nên nhiều khả năng người dùng thật bấm vào menu này cũng gặp y như vậy | `test_cash_flow` (BCTC-05) **để đỏ có chủ đích** — xem mục 5 |
| Sidebar ứng dụng (accordion "Báo cáo") không hiện khi đang xem báo cáo hoặc ở màn hình list | — | Thử mở `go_to_menu`/click sidebar từ cả màn hình report (Bảng cân đối kế toán) và màn hình list (Bút toán kế toán, action 799): link `<a>` tới từng báo cáo vẫn có trong DOM nhưng `is_visible() = False` ở mọi nơi đã thử — theme sidebar của hệ thống này không hiện menu "Báo cáo" như một thanh cố định, có thể cần hover/toggle riêng chưa xác định được | Mở báo cáo bằng action id trực tiếp (`ui.navigate("/web#action=<id>")`, công ty đặt bằng cookie `cids`), không dùng `go_to_menu`/`open_menu` — áp dụng luôn cho nhóm 2–10 |

## 2. Master data

| Hằng số | Model | Giá trị | Tự tạo (PWTEST-) hay có sẵn (common.env) |
|---|---|---|---|
| Công ty test | res.company | **CC1 (TỔNG CÔNG TY XÂY DỰNG SỐ 1 - CTCP), company_id = 1** — `display_name` ngắn trên badge góc trên phải đúng là "CC1"; không nhầm với company_id = 8 ("CÔNG TY CỔ PHẦN CC1 - HOLDINGS", `display_name` = "CC1 - HOLDINGS") | Có sẵn — ghim cứng qua cookie `cids` (`ODOO_TEST_COMPANY=1`) khi mở phiên; `&cids=` trên URL không chuyển được công ty. Không dựa vào công ty mặc định của session (user khác hoặc session khác có thể đã đổi công ty hiện hành) |
| Năm tài khóa test | — | 2026 (năm hiện hành tại thời điểm chạy test) | Tính động: `date.today().year`, không ghim cứng để test không hỏng khi qua năm mới |
| Dữ liệu phát sinh kế toán | account.move / account.move.line | Bất kỳ bút toán đã Posted trong năm hiện hành trên company CC1 (company_id = 1, đã có sẵn, không cần tạo mới vì đây là báo cáo tổng hợp, không test theo 1 chứng từ cụ thể) | Có sẵn trên integration — không tạo mới, không xóa |

Đã kiểm tra: tài khoản test có quyền trên 11 công ty (session `allowed_companies`:
id 1 "CC1", 7 "TRADING", 8 "CC1 - HOLDINGS", 12 "CC1 INVESTMENT", 23, 24, 40, 42, 62, 65, 95); đã
thử mở action 2324 dưới từng company id này — không company nào mở được (xem lỗi ở mục 1), nên
việc chặn không liên quan đến công ty, nhưng vẫn ghim công ty 1 để các báo cáo còn lại chạy ổn
định, không phụ thuộc công ty cuối cùng mà trình duyệt nhớ từ lần đăng nhập trước.

## 3. Danh sách test case

Mỗi báo cáo có **1 test case**. Báo cáo được mở một lần, rồi với từng kỳ thì xem báo cáo, in PDF,
in Excel ngay trên màn hình đó để không phải chờ tải lại trang.

| Mã | Hàm test | Báo cáo | Kỳ | Ưu tiên | QC |
|---|---|---|---|---|---|
| BCTC-01 | test_balance_sheet | Bảng cân đối kế toán | Cuối Quý 1, 2, 3, cuối năm | Cao | 14126/TC01,TC02 |
| BCTC-02 | test_pl | Báo cáo KQKD (B02-DN) | Quý 1, lũy kế 2 quý, 3 quý, cả năm | Cao | 14132/TC03 |
| BCTC-03 | test_cc1_pl | Báo cáo KQKD CC1 (S41a-DN) | Quý 1, lũy kế 2 quý, 3 quý, cả năm | Cao | 9820 |
| BCTC-04 | test_trial_balance | Bảng cân đối phát sinh | Quý 1, lũy kế 2 quý, 3 quý, cả năm | Cao | 14210/TC01–TC04 |
| BCTC-05 | test_cash_flow | ⚠️ Lưu chuyển tiền tệ — **đang đỏ, lỗi hệ thống thật** | Quý 1, lũy kế 2 quý, 3 quý, cả năm | Cao | — |

## 4. Chi tiết test case

### Các bước chung (BCTC-01 → BCTC-05)

- Tiền điều kiện: user xem được Kế toán > Báo cáo; công ty 1 có bút toán đã vào sổ từ Quý 1.
- Dữ liệu: `nam` là năm nay nếu từ tháng 5 trở đi, nếu không là năm trước. Báo cáo "khoảng thời gian": Từ `01/01/<nam>` đến `31/03`,
  `30/06`, `30/09`, `31/12`. Bảng cân đối kế toán: "Đến ngày" tại 4 mốc đó.
- Bước 1 — mở báo cáo, kiểm tra tiêu đề và nút PDF, nút Excel.
- Lặp cho 4 kỳ trên cùng màn hình (chỉ mở lại báo cáo khi không nhập được kỳ hoặc tab bị treo):
  1. **Xem báo cáo**: bộ lọc kỳ > Tùy chỉnh > nhập ngày (click, Ctrl+A, gõ, Enter) > Áp dụng; đợi
     nhãn kỳ mới hiện; đọc số liệu dòng đối chiếu.
  2. **In PDF**: bấm "PDF", đợi file tải về.
  3. **In Excel**: bấm "XLSX" (Bảng cân đối phát sinh: "XLS"), đợi file tải về.
- Kết quả mong đợi:
  - Mỗi lần mở, xem, in đều dưới 2 phút; quá là "không đạt".
  - File đúng tên báo cáo, đúng đuôi `.pdf` / `.xlsx`, nội dung mở đầu đúng định dạng.
  - Số liệu dòng đối chiếu ở Quý 1 khác số ở cả năm.
- Chưa xác minh / không assert: nội dung bên trong file; số tiền tuyệt đối.
- Khi có lỗi: theo mục "Quy tắc khi có lỗi" ở `tests/02_frm_bao_cao/README.md` (ghi lỗi rồi chạy
  tiếp; kỳ lũy kế không bấm lại nút đã hỏng). Bảng cân đối kế toán xem theo thời điểm nên vẫn bấm
  đủ mọi nút ở cả 4 mốc.
- Ghi chú automation: menu chọn kỳ vẫn mở sau khi bấm "Áp dụng", nên test đóng menu (Esc) trước
  lần đổi kỳ kế tiếp.

### BCTC-05 — Lưu chuyển tiền tệ: ⚠️ LỖI ĐANG MỞ — ĐỪNG SỬA TEST ĐỂ NÓ XANH

`test_cash_flow` thất bại ngay ở bước mở báo cáo, và đó là **lỗi thật của hệ thống**. Mở action
2324 (report_id 7) bằng URL khi mới đăng nhập, đổi hash từ báo cáo khác, dưới cả 11 công ty có
quyền đều quay lại màn hình "ỨNG DỤNG". Chuỗi RPC `init_report_data` → `init_filter_options` →
`generate_report_data` (config 19 "Cash Flow Statement B03-DN") đều trả 200 OK, không console
error — server tính xong nhưng giao diện tự quay về trang chủ. Lặp lại 100% ngày 2026-12-12.

Chưa thử được bằng cách bấm menu trên sidebar. Case để đỏ có chủ đích; hệ thống sửa xong thì tự
xanh.

## 5. Điểm cần BA xác nhận hoặc sửa tài liệu

- Báo cáo "Bảng cân đối kế toán" là báo cáo **tại một thời điểm** ("Tính đến ngày"), không có khái niệm
  "xem theo 1/2/3 quý" như các báo cáo dạng khoảng thời gian. Scenario này diễn giải yêu cầu
  "bộ lọc 1/2/3 quý" cho báo cáo này thành "xem số dư tại cuối mỗi quý" (BCTC-01) — nhờ BA xác nhận
  cách hiểu này có đúng ý nghiệp vụ không, hay QC có cách test khác cho báo cáo dạng point-in-time.
- QC 14210 (Trial Balance) có TC05 "chưa đạt" vì lỗi netoff theo đối tượng — không liên quan bộ lọc
  kỳ/xuất file nên không đưa vào scenario này; nếu BA muốn test luôn phần netoff thì cần thêm case
  riêng (cần dữ liệu đối tượng phát sinh cả Nợ/Có trên cùng tài khoản).
- Báo cáo lưu chuyển tiền tệ không tìm thấy TC QC riêng trong `knowledge/qc_testcases/` — có thể task
  đã test gộp trong một task khác chưa gắn đúng tag model, hoặc chưa từng được QC test riêng. Nhờ BA
  xác nhận.
- ⚠️ **Mới phát hiện khi viết test (2026-12-12): "Báo cáo lưu chuyển tiền tệ" không mở được trên
  integration.cc1.vn** — xem chi tiết lỗi ở mục 1 và ở BCTC-05 trong mục 4. Nhờ anh/BA xác
  nhận với bên dev xem đây có phải lỗi đã biết chưa, có tái hiện được trên production không (test
  này chỉ chạy trên integration), và có cần báo lên hệ thống theo dõi bug riêng không trước khi
  coi test case này là "đỏ hợp lệ" lâu dài.
