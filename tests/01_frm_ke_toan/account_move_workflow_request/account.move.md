# Scenario kiểm thử: Đề nghị thanh toán

- Thư mục: `tests/01_frm_ke_toan/account_move_workflow_request/`
- QC: task 11515, 13033
- **Trạng thái: ĐÃ CÓ CODE, chạy thật ngày 08/12/2026 trên `integration.cc1.vn` (database `integration_cc1_261207`): 3/3 đạt.** `<xác minh>` trong bảng là điểm chưa chắc lúc viết nháp; kết quả thực tế ở mục cuối file.

Nguồn: [S] đã quan sát trên server (2026-12-03) · [F] đọc từ định nghĩa form (2026-12-03) · [QC n] test case QC · [TL] tài liệu XB-KNOWLEDGE, chưa kiểm chứng.

## Đã biết

- Nút Đề Nghị Thanh Toán hiện với `in_invoice`, `out_refund`, `in_receipt`, chưa hủy, còn nợ khác 0 [F]
- Chặn khi chọn nhiều hóa đơn khác đối tác, tiền tệ, công ty [TL mục 8]

## Test case

| Mã | Hàm test | Tiêu đề | Các bước | Mong đợi |
|---|---|---|---|---|
| WR-01 | `test_button_visibility_by_type` | Nút theo loại chứng từ | Mở hóa đơn mua, bán, hóa đơn đã hủy | Chỉ hóa đơn mua còn nợ có nút [F] |
| WR-02 | `test_mixed_partners_blocked` | Khác đối tác | Chọn 2 hóa đơn mua khác NCC ở danh sách, tạo đề nghị | Bị chặn [TL]; thông báo `<xác minh>` |
| WR-03 | `test_smart_button_counts_requests` | Smart button đếm đề nghị | Hóa đơn được tham chiếu trong 1 đề nghị | Hiện nút với số 1; chưa tham chiếu thì ẩn [QC 11515 TC01-04, trên hóa đơn bán] |

## Rủi ro và cách dọn

Đề nghị thanh toán có quy trình duyệt, có thể gửi thông báo cho người thật: xác minh cách hủy trước khi tạo.

## Kết quả chạy thật (08/12/2026)

- WR-01 đến WR-03: đạt. Không tạo đề nghị thanh toán nào.
