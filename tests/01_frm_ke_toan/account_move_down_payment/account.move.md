# Scenario kiểm thử: Hóa đơn trả trước, khách hàng và NCC (`is_advance`)

- Thư mục: `tests/01_frm_ke_toan/account_move_down_payment/`
- QC: task (chưa tìm thấy task riêng)
- **Trạng thái: ĐÃ CÓ CODE, chạy thật ngày 08/12/2026 trên `integration.cc1.vn` (database `integration_cc1_261207`): 1 đỏ, 4 bỏ qua.** `<xác minh>` trong bảng là điểm chưa chắc lúc viết nháp; kết quả thực tế ở mục cuối file.

Nguồn: [S] đã quan sát trên server (2026-12-03) · [F] đọc từ định nghĩa form (2026-12-03) · [QC n] test case QC · [TL] tài liệu XB-KNOWLEDGE, chưa kiểm chứng.

## Đã biết

- Menu `Accounting/Sales - AR/Down Payment Invoices`, `Accounting/Purchases - AP/Down Payment Bills` [S]
- Là hóa đơn thường có cờ `is_advance`, không phải `move_type` riêng; cờ này ẩn Điều khoản thanh toán [F]
- Quy tắc: có cờ thì phải có dòng trả trước và ngược lại (tài liệu `account_counterpart.md`, ghi rõ chưa đối chiếu giao diện) [TL]

## Test case

| Mã | Hàm test | Tiêu đề | Các bước | Mong đợi |
|---|---|---|---|---|
| DP-01 | `test_customer_down_payment_post` | Lập và vào sổ trả trước khách hàng | Tạo khoản trả trước từ đơn bán, vào sổ | `is_advance` = True, `posted`; tài khoản dòng trả trước `<xác minh>` |
| DP-02 | `test_vendor_down_payment_post` | Lập và vào sổ trả trước NCC | Như trên, phía mua | `is_advance` = True, `posted` |
| DP-03 | `test_flag_without_down_payment_line` | Có cờ nhưng thiếu dòng trả trước | Dòng thường, lưu hoặc vào sổ | Bị chặn: "Down Payment Invoice/Bill must have down payment line and vice versa." [TL]; bản tiếng Việt `<xác minh>` |
| DP-04 | `test_down_payment_line_without_flag` | Có dòng trả trước nhưng không có cờ | Hóa đơn thường kèm dòng trả trước | Bị chặn cùng thông báo [TL] |
| DP-05 | `test_payment_term_hidden` | Ẩn Điều khoản thanh toán | Mở form trả trước | Không thấy `invoice_payment_term_id` [F] |

## Rủi ro và cách dọn

Cách tạo "dòng trả trước" (sản phẩm hay tài khoản nào) phải xem trên server trước.

## Cần BA xác nhận

- Dòng trả trước dùng sản phẩm hoặc tài khoản nào?

## Kết quả chạy thật (08/12/2026)

- DP-01: **đỏ, hệ thống chặn.** Không công ty nào cấu hình sản phẩm trả trước, Odoo tự tạo sản phẩm "Khoản trả trước" và bị ràng buộc "nhóm sản phẩm không có nhóm con" từ chối. Chạy ở công ty 8.
- DP-02: bỏ qua. Không có đường lập hóa đơn trả trước phía mua trên giao diện (menu không có nút Mới, đơn mua chỉ có "Đề nghị thanh toán tạm ứng").
- DP-03, DP-04: bỏ qua. Cờ `is_advance` và `is_downpayment` không nhập được trên giao diện.
- DP-05: bỏ qua. Chưa có hóa đơn nào mang cờ `is_advance` ở công ty đang test.
