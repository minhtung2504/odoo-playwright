# Lỗi hệ thống ghi nhận được khi chạy live bộ test FRM (01_frm_ke_toan, 02_frm_bao_cao)

File làm việc cá nhân, chưa commit. Chỉ ghi lỗi **từ hệ thống `integration.cc1.vn`** (dữ liệu/cấu
hình/UI/server thật), không ghi lỗi do cách chạy test hay chập chờn hạ tầng thuần túy (timeout do
server chậm tạm thời, đã retry pass).

Môi trường: `integration.cc1.vn`, db `integration_cc1_261207`, company 1 (Tổng công ty xây dựng
CC1), tài khoản `tungle@xboss.com`.

---

## 1. Sản phẩm "Khoản trả trước" có Product Category chứa nhóm con — chặn tạo hóa đơn trả trước

- **Test**: `tests/01_frm_ke_toan/account_move_down_payment/test_account_move_down_payment.py::test_customer_down_payment_post`
- **Tái lập**: 2/2 lần chạy.
- **Thông báo Odoo**: "Sản phẩm Khoản trả trước (ID: 163838/163839): Product Category: vui lòng
  chọn lại Product Category không có nhóm con."
- **Mô tả**: Khi tạo hóa đơn trả trước (percentage) từ đơn bán, Odoo tự chặn vì category của sản
  phẩm "Khoản trả trước" đang có nhóm con — một ràng buộc chuẩn của Odoo mà dữ liệu CC1 đang vi
  phạm.
- **Cần BA/Admin xác nhận**: sửa lại Product Category của sản phẩm "Khoản trả trước" (bỏ nhóm con),
  hoặc đây là có chủ ý và luồng trả trước percentage chưa dùng được trên CC1.

## 2. Hóa đơn bán liên công ty bấm "Vào sổ" nhưng không chuyển sang Posted

- **Test**: `tests/01_frm_ke_toan/account_move_inter_company/test_account_move_inter_company.py::test_posting_creates_counterpart_bill`
- **Tái lập**: 2/2 lần chạy.
- **Hiện tượng**: Bấm nút vào sổ xong, không có thông báo lỗi nào hiện ra, nhưng `state` của chứng
  từ vẫn là `draft` khi đọc lại qua RPC.
- **Cần điều tra thêm**: có thể quy trình liên công ty của CC1 cần một bước xác nhận/wizard khác mà
  giao diện không báo lỗi rõ ràng — cần BA xem trực tiếp luồng "Vào sổ hóa đơn bán cho công ty
  trong tập đoàn" trên UI thật.

## 3. Form bút toán thủ công (Journal Entry) không có ô "Ngoại tệ" như tài liệu mô tả

- **Test**: `tests/01_frm_ke_toan/account_move_journal_entry/test_account_move_journal_entry.py::test_manual_entry_foreign_currency_checkbox`
- **Tái lập**: 2/2 lần chạy.
- **Hiện tượng**: Không tìm thấy nhãn "Ngoại tệ" (checkbox) trên form; form hiện tại chỉ có ô
  "Tiền tệ *" (combobox, mặc định VND). Có thể giao diện CC1 đã đổi khác với lúc viết test case
  (checkbox "Ngoại tệ" không còn tồn tại, hoặc đổi tên/đổi cơ chế).
- **Cần BA xác nhận**: cách chọn ngoại tệ hiện tại cho bút toán thủ công trên CC1 là gì.

## 4. In "Phiếu kế toán tổng hợp" (PDF) lỗi server — file PDF hỏng

- **Test**: `tests/01_frm_ke_toan/account_move_send_print/test_account_move_send_print.py::test_voucher_lists_all_lines`
- **Thông báo lỗi server (traceback)**:
  ```
  zipfile.BadZipFile
  File "/mnt/extra-addons/xboss/report/xb_report_office/controllers/main.py", line 124, in report_download
      out = render_...
  ```
- **Mô tả**: Server trả lỗi 500 thật khi in báo cáo "Phiếu kế toán tổng hợp" dạng PDF — module
  `xb_report_office` lỗi khi render file (không phải lỗi click/selector của test).
- **Cần dev backend CC1 xem lại** `xb_report_office/controllers/main.py:124`.

## 5. Tính thuế sai khi tổng hợp dòng hóa đơn trước khi lưu

- **Test**: `tests/01_frm_ke_toan/account_move_tax_rounding/test_account_move_tax_rounding.py::test_totals_update_before_save`
- **Hiện tượng**: Mong đợi `amount_tax = 24.000 đ`, giao diện hiển thị `amount_tax = 16.000 đ`
  (amount_untaxed = 300.000 đ, amount_total = 316.000 đ khớp 300.000+16.000, nên số hiển thị tự nó
  nhất quán — vấn đề là **16.000 không phải thuế suất đúng** theo kịch bản case này).
- **Cần kiểm tra lại**: có thể một dòng/thuế suất bị tính sai trên UI trước khi lưu, hoặc giả định
  thuế suất trong `CASE_DATA` của test không còn khớp cấu hình thuế hiện tại trên CC1 — cần xem lại
  cả hai phía (cấu hình thuế thật + giả định của test) trước khi kết luận bên nào sai.

## 6. Tài khoản phân tích "Doanh thu Xây lắp" (x_plan4_id) đôi lúc không tìm thấy trong dropdown khi thêm dòng thứ 2+

- **Test**: xuất hiện ở ít nhất 3 test khác nhau: `test_credit_note_keeps_analytic`,
  `test_manual_rate_converts_to_vnd` (tự pass khi retry riêng lẻ), `test_send_button_visibility`.
- **Thông báo**: `ValueError: No existing x_plan4_id matches 'Doanh thu Xây lắp'; options: []`
- **Đã loại trừ qua RPC (chỉ đọc)**: tài khoản phân tích tồn tại, `active=True`, `company_id=False`
  (toàn cục), là leaf node (không phải nhóm/parent), không bị applicability chặn cho domain liên
  quan.
- **Đánh giá hiện tại**: nghiêng về chập chờn khi tìm kiếm dropdown dưới tải cao (đã thấy tự pass
  khi chạy lại đơn lẻ), nhưng tái lập ở ĐÚNG MỘT giá trị "Doanh thu Xây lắp" nhiều lần hơn các giá
  trị analytic khác — chưa loại trừ hoàn toàn khả năng có vấn đề cấu hình riêng với bản ghi này.
  Cần theo dõi thêm nếu còn tái lập ở các lần chạy sau.

## 7. [MÔI TRƯỜNG] Tài khoản test bị đổi ngôn ngữ giao diện từ vi_VN sang en_US giữa lúc đang chạy

- **Không phải lỗi CC1/nghiệp vụ, nhưng cần ghi nhận vì ảnh hưởng hàng loạt test**: tài khoản
  `tungle@xboss.com` (uid 4714) có `lang = en_US` tại thời điểm kiểm tra (RPC), trong khi mọi test
  được viết giả định giao diện tiếng Việt. Gây FAILED hàng loạt do so khớp chuỗi tiếng Việt
  không tìm thấy (ví dụ mong đợi "Bạn chỉ có thể yêu cầu thanh toán cho một đối tượng tại một thời
  điểm." nhưng server trả "You can only request payment for one partner at a time.").
- **Nguyên nhân chưa rõ**: không phải do bộ test gây ra (không có dòng code nào đổi `lang`). Có thể
  do thay đổi tay ở nơi khác hoặc do hệ thống tự reset.
- **Đang chờ xác nhận của người dùng** trước khi đổi lại `lang = vi_VN` qua RPC.

---

*Cập nhật lần cuối: 2026-12-18, trong lúc chạy live `01_frm_ke_toan` (17/17 sub-suite đã chạy ít
nhất 1 lần). `02_frm_bao_cao` (9 sub-suite) chưa chạy.*
