# Scenario kiểm thử: Thanh toán và trạng thái thanh toán

- Thư mục: `tests/01_frm_ke_toan/account_move_payment_state/`
- QC: task 13615, 10595
- **Trạng thái: ĐÃ CÓ CODE, chạy thật ngày 08/12/2026 trên `integration.cc1.vn` (database `integration_cc1_261207`): 3 đạt, 1 đỏ.** `<xác minh>` trong bảng là điểm chưa chắc lúc viết nháp; kết quả thực tế ở mục cuối file.

Nguồn: [S] đã quan sát trên server (2026-12-03) · [F] đọc từ định nghĩa form (2026-12-03) · [QC n] test case QC · [TL] tài liệu XB-KNOWLEDGE, chưa kiểm chứng.

## Đã biết

- Ghi nhận thanh toán hiện khi đã vào sổ và `payment_state` là `not_paid`, `partial` [F]
- `is_late_payment` tính theo ngày đối soát lớn nhất so với hạn trả [QC 13615]

## Test case

| Mã | Hàm test | Tiêu đề | Các bước | Mong đợi |
|---|---|---|---|---|
| PS-01 | `test_partial_then_full_payment` | Trả một phần rồi trả hết | Hóa đơn 220.000: trả 100.000, rồi 120.000 | `partial`, còn 120.000; sau đó `paid` hoặc `in_payment` `<xác minh>`, còn 0 |
| PS-02 | `test_paid_on_due_date_not_late` | Trả đúng hạn | Ngày thanh toán = hạn trả | `is_late_payment` = False [QC 13615 TC03] |
| PS-03 | `test_paid_after_due_date_is_late` | Trả sau hạn | Ngày thanh toán > hạn trả | `is_late_payment` = True [QC 13615 TC04] |
| PS-04 | `test_payment_ref_equals_bill_number` | Ref trùng Số HĐ không bị chặn | Thanh toán hóa đơn mua, Ref = Số HĐ | Tạo được phiếu chi, không báo trùng [QC 10595] |

## Rủi ro và cách dọn

Tạo phiếu thu/chi thật, tốn số của nhật ký tiền. Cần `probe_cleanup` cho `account.payment` và hỏi anh trước khi chạy.

## Kết quả chạy thật (08/12/2026)

- PS-01, PS-02, PS-04: đạt. Phiếu thu/chi test được đưa về Đã hủy.
- PS-03: **đỏ, lỗi hệ thống.** "Trễ hạn thanh toán" bật khi quá hạn chưa trả nhưng tắt sau khi trả trễ (QC 13615 TC04).
