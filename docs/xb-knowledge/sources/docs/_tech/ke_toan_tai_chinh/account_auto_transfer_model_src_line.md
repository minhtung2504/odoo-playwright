# Hồ sơ kỹ thuật: `account.auto.transfer.model.src.line`

Mô tả: Account Auto Transfer Model Source Account  
Loại: model  
Thuộc tính: _order=sequence, _check_company_auto=True, _description=Account Auto Transfer Model Source Account

## Số liệu

- Trường: 7 (Xboss 7, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 7, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_auto_transfer | Tùy chỉnh Xboss | define | models/account_auto_transfer_model_src_line.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | xb_account_auto_transfer:11 | - |
| - | `auto_transfer_model_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.auto.transfer.model | xb_account_auto_transfer:12 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `auto_transfer_model_id.company_id` | - | xb_account_auto_transfer:13 | - |
| Account Code Prefix | `account_prefix` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_account_auto_transfer:14 | - |
| - | `account_prefix_type` | Selection | Tùy chỉnh Xboss | True | - | prefix | - | `prefix` = Code Prefix; `exact` = Exact | xb_account_auto_transfer:15 | - |
| Accounts | `account_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_account_ids` | account.account | xb_account_auto_transfer:19 | - |
| - | `account_type` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_account_ids` | - | xb_account_auto_transfer:20 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_ids` | compute | ['account_prefix', 'account_prefix_type', 'company_id'] | xb_account_auto_transfer |
| `account_prefix_type` | field_default | prefix | xb_account_auto_transfer |
| `account_type` | compute | ['account_prefix', 'account_prefix_type', 'company_id'] | xb_account_auto_transfer |
| `company_id` | related | auto_transfer_model_id.company_id | - |
| `sequence` | field_default | 10 | xb_account_auto_transfer |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `account_ids` | `_compute_account_ids` | Không | account_prefix, account_prefix_type, company_id | xb_account_auto_transfer/models/account_auto_transfer_model_src_line.py:23 |
| `account_type` | `_compute_account_ids` | Không | account_prefix, account_prefix_type, company_id | xb_account_auto_transfer/models/account_auto_transfer_model_src_line.py:23 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_account_ids` | auto_transfer_model_id, account_prefix, account_prefix_type | - | xb_account_auto_transfer/models/account_auto_transfer_model_src_line.py:40 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_account_ids`
Decorator: `api.constrains('auto_transfer_model_id', 'account_prefix', 'account_prefix_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model_src_line.py:40 | Không | - | - | - | - | - | - | - |

### `_compute_account_ids`
Decorator: `api.depends('account_prefix', 'account_prefix_type', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model_src_line.py:23 | Không | - | account_ids, account_type | - | - | - | - | gọi _prepare_accounts_domain |

### `_get_move_lines_to_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model_src_line.py:85 | Không | - | - | - | - | - | - | gọi _prepare_move_lines_to_transfer_domain |

### `_prepare_accounts_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model_src_line.py:43 | Không | - | - | - | - | - | - | - |

### `_prepare_move_lines_to_transfer_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_auto_transfer_model_src_line.py:72 | Không | - | - | - | - | - | - | - |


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
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_src_line.py:11 | Trường sequence không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_src_line.py:12 | Trường auto_transfer_model_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_src_line.py:13 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_src_line.py:14 | Trường account_prefix không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_src_line.py:15 | Trường account_prefix_type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_src_line.py:19 | Trường account_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_auto_transfer_model_src_line.py:20 | Trường account_type không có trên view nào đã quét |
