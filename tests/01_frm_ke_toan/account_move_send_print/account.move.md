# Scenario kiểm thử: Gửi, in, xem trước

- Thư mục: `tests/01_frm_ke_toan/account_move_send_print/`
- QC: task 8455
- **Trạng thái: ĐÃ CÓ CODE, chạy thật ngày 08/12/2026 trên `integration.cc1.vn` (database `integration_cc1_261207`): 2 đạt, 2 đỏ.** `<xác minh>` trong bảng là điểm chưa chắc lúc viết nháp; kết quả thực tế ở mục cuối file.

Nguồn: [S] đã quan sát trên server (2026-12-03) · [F] đọc từ định nghĩa form (2026-12-03) · [QC n] test case QC · [TL] tài liệu XB-KNOWLEDGE, chưa kiểm chứng.

## Đã biết

- Gửi & In (`action_invoice_sent`) khi đã vào sổ, loại bán, chưa có PDF; Xem trước chỉ loại bán [F]
- **Bug đã biết:** QC 8455 TC01 "Chưa đạt": in Phiếu kế toán tổng hợp

## Test case

| Mã | Hàm test | Tiêu đề | Các bước | Mong đợi |
|---|---|---|---|---|
| SP-01 | `test_print_general_voucher` | In Phiếu kế toán tổng hợp | Bút toán đã vào sổ, menu In | Tải được PDF [QC 8455 TC01]; để đỏ nếu còn lỗi |
| SP-02 | `test_voucher_lists_all_lines` | Đủ dòng Nợ/Có | In bút toán nhiều Nợ nhiều Có | PDF có đủ mọi dòng [QC 8455 TC05] |
| SP-03 | `test_send_button_visibility` | Nút Gửi & In | So nháp, đã vào sổ, hóa đơn mua | Chỉ hóa đơn bán đã vào sổ có nút [F]. Không bấm |
| SP-04 | `test_preview_opens_portal` | Xem trước | Bấm Xem trước trên hóa đơn test | Mở trang portal đúng số hóa đơn |

## Rủi ro và cách dọn

**Không gửi email.**

## Kết quả chạy thật (08/12/2026)

- SP-01, SP-02: **đỏ, lỗi hệ thống.** Cả "Phiếu kế toán tổng hợp" và bản (.pdf) đều lỗi `zipfile.BadZipFile` ở `xboss/report/xb_report_office`. Nguyên nhân chưa kiểm chứng (nghi file mẫu in thiếu hoặc hỏng trên database mới).
- SP-03, SP-04: đạt. Không gửi email nào.
