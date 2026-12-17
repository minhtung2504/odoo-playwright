# Scenario kiểm thử: Hóa đơn điều chỉnh giảm khách hàng (`out_refund`)

- Thư mục: `tests/01_frm_ke_toan/account_move_customer_credit_note/`
- QC: task 11297, 11037, 13847, 13887, 8498
- File test: `tests/01_frm_ke_toan/account_move_customer_credit_note/test_account_move_customer_credit_note.py`
- **Trạng thái: ĐÃ CÓ CODE.** 4 case, chạy thật 08/12/2026: **3/4 đạt**. CCN-04 đỏ: phiếu điều chỉnh không giữ phân bổ phân tích từng dòng của hóa đơn gốc (lỗi thật, giữ nguyên assert).

Nguồn: [S] đã quan sát trên server (2026-12-03) · [F] đọc từ định nghĩa form (2026-12-03) · [QC n] test case QC · [TL] tài liệu XB-KNOWLEDGE, chưa kiểm chứng.

## Đã biết

- Menu `Accounting/Sales - AR/Credit Notes` [S]
- Nút Điều Chỉnh Giảm (`action_reverse`) chỉ có trên `out_invoice`, `in_invoice` đã vào sổ [F]
- Ngày hóa đơn bắt buộc khi nháp [F]; có nút Đề nghị thanh toán khi còn nợ [F]
- QC 11297 (tiêu đề): bỏ nút Reverse and Create Invoice trong wizard [QC]

## Test case

| Mã | Hàm test | Tiêu đề | Các bước | Mong đợi |
|---|---|---|---|---|
| CCN-01 | `test_credit_note_from_invoice` | Tạo từ hóa đơn gốc | Hóa đơn bán đã vào sổ, bấm Điều Chỉnh Giảm, xác nhận wizard | Sinh `out_refund` nháp, số tiền dương, cùng khách hàng, liên kết hóa đơn gốc [QC 11037 TC01] |
| CCN-02 | `test_wizard_has_no_reverse_and_create` | Wizard không có Reverse and Create Invoice | Mở wizard rồi đóng | Không có nút đó [QC 11297]; nhãn nút còn lại `<xác minh>` |
| CCN-03 | `test_post_credit_note_reconciles_origin` | Vào sổ và cấn trừ hóa đơn gốc | Vào sổ phiếu điều chỉnh toàn bộ | Phiếu `posted`; còn nợ và `payment_state` của hóa đơn gốc `<xác minh>` |
| CCN-04 | `test_credit_note_keeps_analytic` | Giữ phân bổ phân tích từng dòng | Hóa đơn gốc 2 dòng phân bổ khác nhau, tạo điều chỉnh | Mỗi dòng khớp dòng gốc, còn nguyên sau khi tải lại [QC 13847 TC01] |

## Rủi ro và cách dọn

Cần một hóa đơn gốc đã vào sổ trên nhật ký không gắn HĐĐT. Mỗi lần chạy để lại 2 chứng từ có số.
