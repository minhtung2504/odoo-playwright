# Scenario kiểm thử: Hóa đơn điện tử và số hóa đơn

- Thư mục: `tests/01_frm_ke_toan/account_move_einvoice_legal_number/`
- QC: task 12658, 13887, 10188, 8498
- **Trạng thái: ĐÃ CÓ CODE, chạy thật ngày 08/12/2026 trên `integration.cc1.vn` (database `integration_cc1_261207`): 3/3 đạt.** `<xác minh>` trong bảng là điểm chưa chắc lúc viết nháp; kết quả thực tế ở mục cuối file.

Nguồn: [S] đã quan sát trên server (2026-12-03) · [F] đọc từ định nghĩa form (2026-12-03) · [QC n] test case QC · [TL] tài liệu XB-KNOWLEDGE, chưa kiểm chứng.

## Đã biết

- Khi có `account_einvoice_serial_id`: ẩn `serial_no`, `ref`, hiện `legal_number` (khóa) [F]
- Yêu cầu hủy chỉ khi `need_cancel_request` [F]

## Test case

| Mã | Hàm test | Tiêu đề | Các bước | Mong đợi |
|---|---|---|---|---|
| EI-01 | `test_einvoice_journal_hides_manual_number` | Nhật ký HĐĐT ẩn ô số tay | Nháp trên nhật ký HĐĐT | Ẩn `serial_no`, `ref`; hiện `legal_number` [F] |
| EI-02 | `test_normal_journal_allows_manual_number` | Nhật ký thường nhập tay | Nháp, nhập Ký hiệu và Số HĐ | Lưu được; `legal_number` `<xác minh>` |
| EI-03 | `test_einvoice_buttons_hidden_before_send` | Nút thay thế/điều chỉnh thông tin | Hóa đơn chưa phát hành | Không có Replace Invoice, Credit Note Information [F] |

## Rủi ro và cách dọn

**Không phát hành** hóa đơn điện tử, không bấm Preview Draft S-invoice hay nút đồng bộ. Chỉ kiểm tra ở nháp. QC 13887 (quyền ghi sổ) cần nhiều tài khoản: để test tay.

## Kết quả chạy thật (08/12/2026)

- EI-01 đến EI-03: đạt. Không phát hành hóa đơn điện tử nào.
