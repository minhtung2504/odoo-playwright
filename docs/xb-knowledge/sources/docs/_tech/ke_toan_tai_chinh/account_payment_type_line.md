# Hồ sơ kỹ thuật: `account.payment.type.line`

Mô tả: Payment Type Lines  
Loại: model  
Thuộc tính: _description=Payment Type Lines, _order=sequence, id

## Số liệu

- Trường: 8 (Xboss 8, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 1, 'Thấp': 8, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account | Tùy chỉnh Xboss | define | models/account_payment_type.py:41 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_name` (lưu) | - | xb_account:47 | - |
| - | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | xb_account:48 | - |
| Payment Type | `payment_type_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.payment.type | xb_account:49 | - |
| - | `payment_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account:50 | - |
| - | `journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_account:53 | - |
| - | `code` | Char | Tùy chỉnh Xboss | - | - | - | related `payment_type_id.code` | - | xb_account:55 | - |
| - | `payment_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `payment_type_id.payment_type` | - | xb_account:56 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `journal_id.company_id` | - | xb_account:57 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `code` | related | payment_type_id.code | - |
| `company_id` | related | journal_id.company_id | - |
| `name` | compute | ['payment_type_id.name'] | xb_account |
| `payment_type` | related | payment_type_id.payment_type | - |
| `sequence` | field_default | 10 | xb_account |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | payment_type_id.name | xb_account/models/account_payment_type.py:68 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_ensure_unique_name_for_journal` | name | You can't have two payment type lines of the same payment type (%s) and with the same name (%s) on a single journal. | xb_account/models/account_payment_type.py:74 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_display_name`
Decorator: `api.depends('journal_id')`, `api.depends_context('show_payment_journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment_type.py:61 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_name`
Decorator: `api.depends('payment_type_id.name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment_type.py:68 | Không | - | name | - | - | - | - | - |

### `_ensure_unique_name_for_journal`
Decorator: `api.constrains('name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment_type.py:74 | Không | - | - | - | 1 | - | You can't have two payment type lines of the same payment type (%s) and with the same name (%s) on a single journal. | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment_type.py:90 | Có | 3/0 | journal_id | - | - | 1 | - | - |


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
| raw_sql | Cao | xb_account/models/account_payment_type.py:74 _ensure_unique_name_for_journal | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| sudo | Trung bình | xb_account/models/account_payment_type.py:90 unlink | Chạy quyền hệ thống (1 chỗ) |
| field_not_on_view | Thấp | xb_account/models/account_payment_type.py:47 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_type.py:48 | Trường sequence không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_type.py:49 | Trường payment_type_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_type.py:50 | Trường payment_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_type.py:53 | Trường journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_type.py:55 | Trường code không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_type.py:56 | Trường payment_type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_payment_type.py:57 | Trường company_id không có trên view nào đã quét |
