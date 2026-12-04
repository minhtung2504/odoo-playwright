# Hồ sơ kỹ thuật: `abstract.disbursement.payment.match`

Mô tả: Disbursement Payment Match Abstract  
Loại: abstract  
Kế thừa: `abstract.payment.match`  
Thuộc tính: _description=Disbursement Payment Match Abstract

## Số liệu

- Trường: 4 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 4, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/abstract_disbursement_payment_match.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Payment | `payment_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | loan.disbursement.payment | xb_loan_management:11 | - |
| - | `name` | Char | Tùy chỉnh Xboss | - | - | - | related `payment_id.name` | - | xb_loan_management:12 | - |
| - | `payment_date` | Date | Tùy chỉnh Xboss | - | - | - | related `payment_id.payment_date` | - | xb_loan_management:13 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `payment_id.currency_id` | - | xb_loan_management:14 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `currency_id` | related | payment_id.currency_id | - |
| `name` | related | payment_id.name | - |
| `payment_date` | related | payment_id.payment_date | - |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_matched_amount_vs_disbursment_amount` | disbursement_id, matched_amount | Matched Amount must not be greater than the disbursement amount. | xb_loan_management/models/abstract_disbursement_payment_match.py:17 |
| `_check_currency_id_vs_disbursment` | disbursement_id, payment_id | Currency discrepancy between Disbursement and Payment. | xb_loan_management/models/abstract_disbursement_payment_match.py:23 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_currency_id_vs_disbursment`
Decorator: `api.constrains('disbursement_id', 'payment_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_disbursement_payment_match.py:23 | Không | - | - | - | - | - | Currency discrepancy between Disbursement and Payment. | - |

### `_check_matched_amount_vs_disbursment_amount`
Decorator: `api.constrains('disbursement_id', 'matched_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_disbursement_payment_match.py:17 | Không | - | - | - | - | - | Matched Amount must not be greater than the disbursement amount. | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_disbursement_payment_match.py:28 | Có | 3/0 | - | - | - | - | - | - |


## Action mở màn hình

không có

## Menu

không có

## Báo cáo in

không có

## Cron

không có

## Hành động tự động

không có

## Server action

không có

## Mẫu email

không có

## Record rule

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_loan_management/models/abstract_disbursement_payment_match.py:11 | Trường payment_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_disbursement_payment_match.py:12 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_disbursement_payment_match.py:13 | Trường payment_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_disbursement_payment_match.py:14 | Trường currency_id không có trên view nào đã quét |
