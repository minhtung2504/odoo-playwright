# Hồ sơ kỹ thuật: `account.auto.transfer.model.dest.line`

Mô tả: Account Auto Transfer Model Destination Line  
Loại: model  
Thuộc tính: _order=sequence, _check_company_auto=True, _description=Account Auto Transfer Model Destination Line

## Số liệu

- Trường: 10 (Xboss 10, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 10, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_auto_transfer | Tùy chỉnh Xboss | define | models/account_auto_transfer_model_dest_line.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | xb_account_auto_transfer:11 | - |
| - | `auto_transfer_model_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.auto.transfer.model | xb_account_auto_transfer:12 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `auto_transfer_model_id.company_id` | - | xb_account_auto_transfer:13 | - |
| - | `company_currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `company_id.currency_id` | - | xb_account_auto_transfer:14 | - |
| Destination Account | `account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account_auto_transfer:15 | - |
| Percentage | `percentage` | Float | Tùy chỉnh Xboss | - | - | 1 | - | - | xb_account_auto_transfer:20 | - |
| Amount | `fixed_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_auto_transfer:24 | - |
| Analytic Account Filter | `analytic_account_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.analytic.account | xb_account_auto_transfer:29 | - |
| Partner Filter | `partner_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_account_auto_transfer:35 | - |
| - | `forward_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `auto_transfer_model_id.forward_type` | - | xb_account_auto_transfer:41 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_currency_id` | related | company_id.currency_id | - |
| `company_id` | related | auto_transfer_model_id.company_id | - |
| `forward_type` | related | auto_transfer_model_id.forward_type | - |
| `percentage` | field_default | 1 | xb_account_auto_transfer |
| `sequence` | field_default | 10 | xb_account_auto_transfer |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_percentage` | auto_transfer_model_id, percentage | - | xb_account_auto_transfer/models/account_auto_transfer_model_dest_line.py:57 |
| `_check_percentage_fixed_amount` | percentage, fixed_amount | One and only one of the two fields 'Percentage' and 'Amount' should be set!; You must set 'Percentage' or 'Amount' to allocate! | xb_account_auto_transfer/models/account_auto_transfer_model_dest_line.py:61 |
| `_check_account_id` | auto_transfer_model_id, account_id | - | xb_account_auto_transfer/models/account_auto_transfer_model_dest_line.py:69 |
| SQL `check_percentage_possitive` | CHECK(percentage > 0 OR fixed_amount > 0) | The percentage or amount must be positive. | xb_account_auto_transfer/models/account_auto_transfer_model_dest_line.py:5 |
| SQL `check_percentage_max` | CHECK(percentage <= 1) | The percentage must not be greater than 100% | xb_account_auto_transfer/models/account_auto_transfer_model_dest_line.py:5 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_apply_filters`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model_dest_line.py:89 | Không | - | - | - | - | - | - | gọi _prepare_matched_source_move_lines_domain |

### `_check_account_id`
Decorator: `api.constrains('auto_transfer_model_id', 'account_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model_dest_line.py:69 | Không | - | - | - | - | - | - | - |

### `_check_percentage`
Decorator: `api.constrains('auto_transfer_model_id', 'percentage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model_dest_line.py:57 | Không | - | - | - | - | - | - | - |

### `_check_percentage_fixed_amount`
Decorator: `api.constrains('percentage', 'fixed_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model_dest_line.py:61 | Không | - | - | - | - | - | One and only one of the two fields 'Percentage' and 'Amount' should be set!; You must set 'Percentage' or 'Amount' to allocate! | - |

### `_prepare_matched_source_move_lines_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model_dest_line.py:72 | Không | - | - | - | - | - | - | - |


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
| `account.group_account_user` | RWCD | xb_account_auto_transfer |
| `account.group_account_readonly` | R--- | xb_account_auto_transfer |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_dest_line.py:11 | Trường sequence không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_dest_line.py:12 | Trường auto_transfer_model_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_dest_line.py:13 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_dest_line.py:14 | Trường company_currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_dest_line.py:15 | Trường account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_dest_line.py:20 | Trường percentage không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_dest_line.py:24 | Trường fixed_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_dest_line.py:29 | Trường analytic_account_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_dest_line.py:35 | Trường partner_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_dest_line.py:41 | Trường forward_type không có trên view nào đã quét |
