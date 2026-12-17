# Scenario kiểm thử: Tỷ giá theo hóa đơn

- Thư mục: `tests/01_frm_ke_toan/account_move_currency_rate/`
- QC: task 10823
- **Trạng thái: ĐÃ CÓ CODE, chạy thật ngày 08/12/2026 trên `integration.cc1.vn` (database `integration_cc1_261207`): 4/4 đạt.** `<xác minh>` trong bảng là điểm chưa chắc lúc viết nháp; kết quả thực tế ở mục cuối file.

Nguồn: [S] đã quan sát trên server (2026-12-03) · [F] đọc từ định nghĩa form (2026-12-03) · [QC n] test case QC · [TL] tài liệu XB-KNOWLEDGE, chưa kiểm chứng.

## Đã biết

- `manual_currency_rate` bắt buộc khi tick `manual_currency_rate_active`; hai ô khóa khi đã vào sổ [F]
- Hiện theo `is_display_manual_currency` [F]

## Test case

| Mã | Hàm test | Tiêu đề | Các bước | Mong đợi |
|---|---|---|---|---|
| CR-01 | `test_manual_rate_shown_for_foreign_currency` | Hiện ô tỷ giá | Chọn USD | Hiện checkbox và ô Tỷ giá [QC 10823 TC01] |
| CR-02 | `test_manual_rate_required_when_ticked` | Bắt buộc nhập tỷ giá | Tick, để trống, Lưu | Ô tỷ giá bị đánh dấu lỗi [F] |
| CR-03 | `test_manual_rate_converts_to_vnd` | Quy đổi đúng | 100 USD, tỷ giá 25.000, vào sổ | Nợ/Có 2.500.000 VND, số nguyên tệ 100 USD [QC 10823 TC03-05] |
| CR-04 | `test_vnd_invoice_hides_rate` | VND không hiện | Chọn VND | Không thấy checkbox |

## Rủi ro và cách dọn

Không sửa bảng tỷ giá. USD phải đang bật sẵn.

## Kết quả chạy thật (08/12/2026)

- CR-01 đến CR-04: đạt.
