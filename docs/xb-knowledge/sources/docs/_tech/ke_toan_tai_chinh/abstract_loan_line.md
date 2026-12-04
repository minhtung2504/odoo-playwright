# Hồ sơ kỹ thuật: `abstract.loan.line`

Mô tả: Loan Line Abstract  
Loại: abstract  
Kế thừa: `loan.mixin`  
Thuộc tính: _description=Loan Line Abstract

## Số liệu

- Trường: 6 (Xboss 6, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 6, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_loan_management | Tùy chỉnh Xboss | define | models/abstract_loan_line.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Amount | `amount` | Monetary | Tùy chỉnh Xboss | True | - | - | - | - | xb_loan_management:11 | - |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_loan_management:12 | - |
| Date | `date` | Date | Tùy chỉnh Xboss | - | False | - | compute `_compute_date` (lưu) | - | xb_loan_management:13 | - |
| First Payment Date | `first_payment_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_dates` (lưu) | - | xb_loan_management:17 | - |
| Last Payment Date | `last_payment_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_dates` (lưu) | - | xb_loan_management:18 | - |
| Full Payment Date | `full_payment_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_dates` (lưu) | - | xb_loan_management:19 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `date` | compute | ['full_payment_date', 'date_maturity', 'date_confirmed'] | xb_loan_management |
| `first_payment_date` | compute | ['state', 'payment_ids', 'payment_ids.payment_date'] | xb_loan_management |
| `full_payment_date` | compute | ['state', 'payment_ids', 'payment_ids.payment_date'] | xb_loan_management |
| `last_payment_date` | compute | ['state', 'payment_ids', 'payment_ids.payment_date'] | xb_loan_management |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `date` | `_compute_date` | Có | full_payment_date, date_maturity, date_confirmed | xb_loan_management/models/abstract_loan_line.py:28 |
| `first_payment_date` | `_compute_payment_dates` | Có | state, payment_ids, payment_ids.payment_date | xb_loan_management/models/abstract_loan_line.py:33 |
| `last_payment_date` | `_compute_payment_dates` | Có | state, payment_ids, payment_ids.payment_date | xb_loan_management/models/abstract_loan_line.py:33 |
| `full_payment_date` | `_compute_payment_dates` | Có | state, payment_ids, payment_ids.payment_date | xb_loan_management/models/abstract_loan_line.py:33 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_amount` | amount | Zero amount makes no sense. Please input a none zero amount. | xb_loan_management/models/abstract_loan_line.py:22 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_amount`
Decorator: `api.constrains('amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_line.py:22 | Không | - | - | - | - | - | Zero amount makes no sense. Please input a none zero amount. | - |

### `_compute_date`
Decorator: `api.depends('full_payment_date', 'date_maturity', 'date_confirmed')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_line.py:28 | Không | - | date | - | - | - | - | - |

### `_compute_payment_dates`
Decorator: `api.depends('state', 'payment_ids', 'payment_ids.payment_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_line.py:33 | Không | - | first_payment_date, full_payment_date, last_payment_date | - | - | - | - | - |

### `_get_payment_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/abstract_loan_line.py:42 | Không | - | - | - | - | - | You should set date for Disbursement Plan Line (%s) before doing next actions | - |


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
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_line.py:11 | Trường amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_line.py:12 | Trường partner_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_line.py:13 | Trường date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_line.py:17 | Trường first_payment_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_line.py:18 | Trường last_payment_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/abstract_loan_line.py:19 | Trường full_payment_date không có trên view nào đã quét |
