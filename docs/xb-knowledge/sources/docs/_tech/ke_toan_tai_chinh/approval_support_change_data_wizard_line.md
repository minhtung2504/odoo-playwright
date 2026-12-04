# Hồ sơ kỹ thuật: `approval.support.change.data.wizard.line`

Mô tả: Approval Support Change Data Wizard Line  
Loại: transient  
Thuộc tính: _description=Approval Support Change Data Wizard Line

## Số liệu

- Trường: 17 (Xboss 17, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 17, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hotfix_approval_support_change_data | Tùy chỉnh Xboss | define | wizard/approval_support_change_data_wizard.py:102 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Wizard | `wizard_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | approval.support.change.data.wizard | hotfix_approval_support_change_data:106 | - |
| Expense | `expense_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.expense | hotfix_approval_support_change_data:107 | - |
| Expense Advance Line | `expense_advance_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.expense.advance.line | hotfix_approval_support_change_data:108 | - |
| Expense Name | `expense_name` | Char | Tùy chỉnh Xboss | - | True | - | compute `_compute_line_data` | - | hotfix_approval_support_change_data:109 | - |
| Sheet Code | `sheet_code` | Char | Tùy chỉnh Xboss | - | True | - | compute `_compute_line_data` | - | hotfix_approval_support_change_data:110 | - |
| Move Line | `move_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.move.line | hotfix_approval_support_change_data:111 | - |
| New Line | `new_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.move.line | hotfix_approval_support_change_data:112 | - |
| M2M Lines | `move_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.move.line | hotfix_approval_support_change_data:114 | - |
| M2M New Lines | `new_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.move.line | hotfix_approval_support_change_data:117 | - |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `move_line_id.partner_id` | res.partner | hotfix_approval_support_change_data:120 | - |
| Account | `account_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `move_line_id.account_id` | account.account | hotfix_approval_support_change_data:121 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `move_line_id.currency_id` | res.currency | hotfix_approval_support_change_data:122 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `move_line_id.company_id` | res.company | hotfix_approval_support_change_data:123 | - |
| Date | `date` | Date | Tùy chỉnh Xboss | - | True | - | related `move_line_id.date` | - | hotfix_approval_support_change_data:124 | - |
| Analytic Distribution | `analytic_distribution` | Json | Tùy chỉnh Xboss | - | True | - | related `move_line_id.analytic_distribution` | - | hotfix_approval_support_change_data:125 | - |
| Is Debit | `is_debit` | Boolean | Tùy chỉnh Xboss | - | True | - | compute `compute_is_debit` | - | hotfix_approval_support_change_data:126 | - |
| Diff Amount | `diff_amount` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_diff_amount` | `equal` = Equal; `greater` = Greater; `less` = Less | hotfix_approval_support_change_data:128 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_id` | related | move_line_id.account_id | - |
| `analytic_distribution` | related | move_line_id.analytic_distribution | - |
| `company_id` | related | move_line_id.company_id | - |
| `currency_id` | related | move_line_id.currency_id | - |
| `date` | related | move_line_id.date | - |
| `diff_amount` | compute | ['move_line_id', 'new_line_id'] | hotfix_approval_support_change_data |
| `expense_name` | compute | ['expense_id', 'expense_advance_line_id'] | hotfix_approval_support_change_data |
| `is_debit` | compute | ['move_line_id'] | hotfix_approval_support_change_data |
| `partner_id` | related | move_line_id.partner_id | - |
| `sheet_code` | compute | ['expense_id', 'expense_advance_line_id'] | hotfix_approval_support_change_data |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `expense_name` | `_compute_line_data` | Không | expense_id, expense_advance_line_id | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:160 |
| `sheet_code` | `_compute_line_data` | Không | expense_id, expense_advance_line_id | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:160 |
| `is_debit` | `compute_is_debit` | Không | move_line_id | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:135 |
| `diff_amount` | `_compute_diff_amount` | Không | move_line_id, new_line_id | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:140 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_diff_amount`
Decorator: `api.depends('move_line_id', 'new_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_approval_support_change_data | Tùy chỉnh Xboss | wizard/approval_support_change_data_wizard.py:140 | Không | - | diff_amount | - | - | - | - | - |

### `_compute_line_data`
Decorator: `api.depends('expense_id', 'expense_advance_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_approval_support_change_data | Tùy chỉnh Xboss | wizard/approval_support_change_data_wizard.py:160 | Không | - | expense_name, sheet_code | - | - | - | - | - |

### `compute_is_debit`
Decorator: `api.depends('move_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_approval_support_change_data | Tùy chỉnh Xboss | wizard/approval_support_change_data_wizard.py:135 | Không | - | is_debit | - | - | - | - | - |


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
| `hotfix_approval_support_change_data.approval_support_change_data` | RWCD | hotfix_approval_support_change_data |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `hotfix_approval_support_change_data.approval_support_change_data` | Approval Support Change Data | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:106 | Trường wizard_id không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:107 | Trường expense_id không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:108 | Trường expense_advance_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:109 | Trường expense_name không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:110 | Trường sheet_code không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:111 | Trường move_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:112 | Trường new_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:114 | Trường move_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:117 | Trường new_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:120 | Trường partner_id không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:121 | Trường account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:122 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:123 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:124 | Trường date không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:125 | Trường analytic_distribution không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:126 | Trường is_debit không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_approval_support_change_data/wizard/approval_support_change_data_wizard.py:128 | Trường diff_amount không có trên view nào đã quét |
