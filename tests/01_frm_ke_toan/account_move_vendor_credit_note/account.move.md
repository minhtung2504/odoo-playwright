# Scenario kiểm thử: Hóa đơn điều chỉnh giảm nhà cung cấp (`in_refund`)

- Thư mục: `tests/01_frm_ke_toan/account_move_vendor_credit_note/`
- QC: task 11297, 10668, 8579, 11037
- File test: `tests/01_frm_ke_toan/account_move_vendor_credit_note/test_account_move_vendor_credit_note.py`
- **Trạng thái: ĐÃ CÓ CODE.** 4 case, chạy thật 08/12/2026: **4/4 đạt**.

Nguồn: [S] đã quan sát trên server (2026-12-03) · [F] đọc từ định nghĩa form (2026-12-03) · [QC n] test case QC · [TL] tài liệu XB-KNOWLEDGE, chưa kiểm chứng.

## Đã biết

- Menu `Accounting/Purchases - AP/Credit Notes` [S]
- Diễn giải công nợ bắt buộc khi nháp; Ký hiệu, Số HĐ bắt buộc theo `is_required_ref` [F]
- Không có nút Đề nghị thanh toán (chỉ `in_invoice`, `out_refund`, `in_receipt`) [F]

## Test case

| Mã | Hàm test | Tiêu đề | Các bước | Mong đợi |
|---|---|---|---|---|
| VCN-01 | `test_credit_note_from_bill` | Tạo từ hóa đơn mua | Hóa đơn mua đã vào sổ, bấm Điều Chỉnh Giảm | Sinh `in_refund` nháp, số tiền dương, liên kết hóa đơn gốc [QC 11037] |
| VCN-02 | `test_reason_goes_to_log_note` | Lý do được ghi vào log | Nhập lý do trong wizard | Lý do hiện ở Log Note, không ghi vào `ref` [QC 10668 TC01-03] |
| VCN-03 | `test_required_fields_block_save` | Ô bắt buộc | Tạo tay từ menu, để trống Diễn giải công nợ | `description` bị đánh dấu lỗi, không lưu [F] |
| VCN-04 | `test_negative_tax_not_reset` | Sửa thuế âm không bị đưa về 0 | Nhập tiền thuế âm trên phiếu nháp | Giá trị giữ nguyên sau khi lưu [QC 11037 TC02] |

## Rủi ro và cách dọn

Phiếu chưa vào sổ thì xóa được. Hóa đơn gốc đã vào sổ chỉ hủy được.
