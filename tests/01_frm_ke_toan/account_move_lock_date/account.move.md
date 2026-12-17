# Scenario kiểm thử: Khóa sổ và cảnh báo ngày

- Thư mục: `tests/01_frm_ke_toan/account_move_lock_date/`
- QC: task 7085, 11409
- **Trạng thái: ĐÃ CÓ CODE, chạy thật ngày 08/12/2026 trên `integration.cc1.vn` (database `integration_cc1_261207`): 2 đạt, 1 bỏ qua.** `<xác minh>` trong bảng là điểm chưa chắc lúc viết nháp; kết quả thực tế ở mục cuối file.

Nguồn: [S] đã quan sát trên server (2026-12-03) · [F] đọc từ định nghĩa form (2026-12-03) · [QC n] test case QC · [TL] tài liệu XB-KNOWLEDGE, chưa kiểm chứng.

## Đã biết

- Công ty 1 khóa sổ đến 31/12/2025; nhập Ngày hóa đơn 15/12/2025 thì Ngày hạch toán tự thành 31/01/2026, không chặn (mới thử trên form hóa đơn mua) [S]
- QC 7085: vào sổ trong kỳ khóa bị chặn, giữ nháp [QC, sprint cũ, khác quan sát trên]

## Test case

| Mã | Hàm test | Tiêu đề | Các bước | Mong đợi |
|---|---|---|---|---|
| LD-01 | `test_invoice_date_before_lock_blocks_post` | Hóa đơn bán trước ngày khóa | Nhập Ngày hóa đơn trước ngày khóa, vào sổ | Bị chặn, giữ nháp |
| LD-02 | `test_post_entry_in_locked_period` | Vào sổ bút toán trong kỳ khóa | Bút toán có ngày <= ngày khóa, vào sổ | Bị chặn hoặc bị đổi ngày: `<xác minh>` |
| LD-03 | `test_old_posted_entry_cannot_reset` | Chứng từ kỳ khóa không về nháp được | Chỉ quan sát nút trên chứng từ cũ, không bấm | `<xác minh>` |

## Rủi ro và cách dọn

**Không đổi ngày khóa sổ** trên server dùng chung. Chỉ dùng ngày khóa đang có. QC 11409 (khóa công ty cha/con) cần đổi cấu hình: để test tay.

## Cần BA xác nhận

- Trong kỳ khóa, hệ thống phải chặn (QC 7085) hay tự đẩy ngày (quan sát 2026-12-03)?

## Kết quả chạy thật (08/12/2026)

- LD-01: đạt. Hóa đơn bán có ngày trong kỳ khóa bị chặn khi vào sổ ("Ngày khóa sổ hiện tại là 2026-06-30..."). Hóa đơn mua thì tự đẩy Ngày hạch toán.
- LD-02: đạt.
- LD-03: bỏ qua. Chứng từ trong kỳ khóa vẫn hiện nút đưa về nháp; không bấm vì là chứng từ của người khác. Cần BA xác nhận.
