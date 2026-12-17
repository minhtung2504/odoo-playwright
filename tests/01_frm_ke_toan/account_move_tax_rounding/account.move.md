# Scenario kiểm thử: Thuế và làm tròn

- Thư mục: `tests/01_frm_ke_toan/account_move_tax_rounding/`
- QC: task 10565, 10302, 10563, 10803, 11037, 6983
- **Trạng thái: ĐÃ CÓ CODE, chạy thật ngày 08/12/2026 trên `integration.cc1.vn` (database `integration_cc1_261207`): 4 đạt, 1 đỏ.** `<xác minh>` trong bảng là điểm chưa chắc lúc viết nháp; kết quả thực tế ở mục cuối file.

Nguồn: [S] đã quan sát trên server (2026-12-03) · [F] đọc từ định nghĩa form (2026-12-03) · [QC n] test case QC · [TL] tài liệu XB-KNOWLEDGE, chưa kiểm chứng.

## Đã biết

- Làm tròn thuế trên tổng (Round Globally), không làm tròn từng dòng [QC 10565]
- `tax_totals` chỉ sửa được khi nháp và theo loại chứng từ [F]

## Test case

| Mã | Hàm test | Tiêu đề | Các bước | Mong đợi |
|---|---|---|---|---|
| TX-01 | `test_vat_8_rounding` | Làm tròn VAT 8% | SL 1, đơn giá 1.981.481, VAT 8% | Thuế 158.518, tổng 2.139.999 [QC 10565 TC01] |
| TX-02 | `test_zero_rate_creates_no_tax_line` | Thuế 0% và KCT | Vào sổ hóa đơn thuế 0%, KCT | Không sinh dòng tài khoản thuế [QC 10302 TC01-03] |
| TX-03 | `test_manual_tax_survives_date_change` | Thuế sửa tay được giữ | Sửa tiền thuế, đổi Ngày hóa đơn, lưu | Giá trị sửa còn nguyên [QC 10563 TC03, TC08] |
| TX-04 | `test_totals_update_before_save` | Tổng cập nhật ngay | Sửa tiền trước thuế, chưa lưu | Dòng tổng đổi ngay [QC 10803] |
| TX-05 | `test_posted_tax_is_readonly` | Đã vào sổ thì khóa thuế | Mở hóa đơn đã vào sổ | Không sửa được thuế [QC 10563 TC04] |

## Rủi ro và cách dọn

Chọn thuế có sẵn trong sheet `taxes`. Không đổi cấu hình thuế (QC 6983 cần bật Restrict Grouping: chỉ test khi đã có thuế bật sẵn).

## Kết quả chạy thật (08/12/2026)

- TX-01, TX-02, TX-03, TX-05: đạt.
- TX-04: **đỏ, lỗi hệ thống.** Sửa tiền trước thuế của dòng thì tiền chưa thuế và tổng đổi nhưng tiền thuế giữ nguyên (VAT 8%: còn 16.000, đúng phải 24.000; VAT 10% mặc định: còn 20.000, đúng phải 30.000). Lưu xong vẫn sai (QC 10803).
