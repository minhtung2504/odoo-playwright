# Hồ sơ kỹ thuật: `account.payment.counterpart`

Mô tả: Payment Counterpart  
Loại: model  
Thuộc tính: _description=Payment Counterpart, _order=payment_id,id, _check_company_auto=True

## Số liệu

- Trường: 18 (Xboss 18, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 18, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account | Tùy chỉnh Xboss | define | models/account_payment_counterpart.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Label | `name` | Char | Tùy chỉnh Xboss | False | - | - | related `move_line_id.name` | - | xb_account:13 | - |
| - | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | xb_account:14 | - |
| Payment | `payment_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.payment | xb_account:15 | - |
| Journal Items | `move_line_id` | Many2one | Tùy chỉnh Xboss | False | - | - | - | account.move.line | xb_account:16 | - |
| Account | `account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `move_line_id.account_id` | account.account | xb_account:17 | - |
| - | `move_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `move_line_id.move_id` | account.move | xb_account:18 | - |
| - | `move_state` | Selection | Tùy chỉnh Xboss | - | - | - | related `move_id.state` | - | xb_account:19 | - |
| Payment Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `payment_id.currency_id` | res.currency | xb_account:20 | - |
| Journal Entry Currency | `move_currency_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `move_line_id.currency_id` | res.currency | xb_account:21 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `payment_id.company_id` | res.company | xb_account:22 | - |
| Reference | `reference` | Char | Tùy chỉnh Xboss | - | - | - | related `move_line_id.ref` | - | xb_account:25 | - |
| Due Date | `date_due` | Date | Tùy chỉnh Xboss | - | - | - | related `move_line_id.date_maturity` | - | xb_account:26 | - |
| Total | `amount` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount` (lưu) | - | xb_account:29 | - |
| To Pay | `to_paid` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_to_pay` | - | xb_account:30 | - |
| Is Exception | `is_exception` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_exception` | - | xb_account:31 | - |
| Allocate | `allocate` | Monetary | Tùy chỉnh Xboss | False | False | - | compute `_compute_allocate` (lưu) | - | xb_account:33 | - |
| Force Total | `force_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:34 | - |
| Force To Pay | `force_to_paid` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:35 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_id` | related | move_line_id.account_id | - |
| `allocate` | compute | ['move_line_id', 'payment_id', 'force_to_paid'] | xb_account |
| `amount` | compute | ['move_line_id', 'force_amount'] | xb_account |
| `company_id` | related | payment_id.company_id | - |
| `currency_id` | related | payment_id.currency_id | - |
| `date_due` | related | move_line_id.date_maturity | - |
| `is_exception` | compute | - | xb_account |
| `move_currency_id` | related | move_line_id.currency_id | - |
| `move_id` | related | move_line_id.move_id | - |
| `move_state` | related | move_id.state | - |
| `name` | related | move_line_id.name | - |
| `reference` | related | move_line_id.ref | - |
| `sequence` | field_default | 10 | xb_account |
| `to_paid` | compute | - | xb_account |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `amount` | `_compute_amount` | Có | move_line_id, force_amount | xb_account/models/account_payment_counterpart.py:70 |
| `to_paid` | `_compute_to_pay` | Không | - | xb_account/models/account_payment_counterpart.py:54 |
| `is_exception` | `_compute_is_exception` | Không | - | xb_account/models/account_payment_counterpart.py:85 |
| `allocate` | `_compute_allocate` | Có | move_line_id, payment_id, force_to_paid | xb_account/models/account_payment_counterpart.py:44 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_constrains_allocate` | allocate | The payment amount cannot be negative and greather than zero. | xb_account/models/account_payment_counterpart.py:38 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_allocate`
Decorator: `api.depends('move_line_id', 'payment_id', 'force_to_paid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment_counterpart.py:44 | Không | - | allocate | - | - | - | - | - |

### `_compute_amount`
Decorator: `api.depends('move_line_id', 'force_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment_counterpart.py:70 | Không | - | amount | - | - | - | - | - |

### `_compute_is_exception`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment_counterpart.py:85 | Không | - | is_exception | - | - | - | - | - |

### `_compute_to_pay`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment_counterpart.py:54 | Không | - | to_paid | - | - | - | - | - |

### `_constrains_allocate`
Decorator: `api.constrains('allocate')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment_counterpart.py:38 | Không | - | - | - | - | - | The payment amount cannot be negative and greather than zero. | - |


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
| `base.group_user` | RWCD | xb_account |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:13 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:14 | Trường sequence không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:15 | Trường payment_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:16 | Trường move_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:17 | Trường account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:18 | Trường move_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:19 | Trường move_state không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:20 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:21 | Trường move_currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:22 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:25 | Trường reference không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:26 | Trường date_due không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:29 | Trường amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:30 | Trường to_paid không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:31 | Trường is_exception không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:33 | Trường allocate không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:34 | Trường force_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_counterpart.py:35 | Trường force_to_paid không có trên view nào đã quét |
