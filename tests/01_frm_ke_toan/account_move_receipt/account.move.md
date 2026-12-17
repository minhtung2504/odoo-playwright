# Scenario kiểm thử: Biên lai mua hàng (`in_receipt`)

- Thư mục: `tests/01_frm_ke_toan/account_move_receipt/`
- QC: task (theo quy tắc chung phía mua: 9682)
- File test: `tests/01_frm_ke_toan/account_move_receipt/test_account_move_receipt.py`
- **Trạng thái: ĐÃ CÓ CODE.** 3 case, chạy thật 08/12/2026: **3/3 đạt**.

Nguồn: [S] đã quan sát trên server (2026-12-03) · [F] đọc từ định nghĩa form (2026-12-03) · [QC n] test case QC · [TL] tài liệu XB-KNOWLEDGE, chưa kiểm chứng.

## Đã biết

- Menu `Accounting/Purchases - AP/Receipts` [S]
- Diễn giải công nợ, Ký hiệu, Số HĐ theo cùng điều kiện như hóa đơn mua [F]
- Có Đề nghị thanh toán, Ghi nhận thanh toán; không có Điều chỉnh tăng/giảm [F]

## Test case

| Mã | Hàm test | Tiêu đề | Các bước | Mong đợi |
|---|---|---|---|---|
| RC-01 | `test_receipt_post_and_cancel` | Lập, vào sổ, về nháp, hủy | Như AM-01 của hóa đơn mua | `draft` → `posted` → `draft` → `cancel`; giữ số `<xác minh>` |
| RC-02 | `test_required_fields_block_save` | Ô bắt buộc | Lưu form trống; lưu khi dòng có thuế | Đánh dấu lỗi `description`, rồi `serial_no`, `ref`, `tax_description` [F] |
| RC-03 | `test_no_credit_or_debit_note_button` | Không có nút điều chỉnh | Mở biên lai đã vào sổ | Không có `action_reverse`, `action_debit_note` [F] |

## Rủi ro và cách dọn

Giống hóa đơn mua: chứng từ đã có số chỉ hủy được. Biên lai bán (`out_receipt`) không nằm trong phạm vi.
