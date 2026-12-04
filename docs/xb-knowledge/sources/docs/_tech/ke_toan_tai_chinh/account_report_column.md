# Hồ sơ kỹ thuật: `account.report.column`

Mô tả: Accounting Report Column  
Loại: model  
Thuộc tính: _description=Accounting Report Column, _order=sequence, id

## Số liệu

- Trường: 11 (Xboss 3, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/account_report.py:848 |
| xb_account_reports | Tùy chỉnh Xboss | extend | models/account_report_columns.py:4 |
| xb_account_report_account_analytic | Tùy chỉnh Xboss | extend | models/account_report_columns.py:4 |
| l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/account_report_column_cc1.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Chuẩn Odoo | True | - | - | - | - | account:853 | - |
| Expression Label | `expression_label` | Char | Chuẩn Odoo | True | - | - | - | - | account:854 | - |
| Sequence | `sequence` | Integer | Chuẩn Odoo | - | - | - | - | - | account:855 | - |
| Report | `report_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.report | account:856 | - |
| Sortable | `sortable` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:857 | - |
| Figure Type | `figure_type` | Selection | Chuẩn Odoo | True | - | monetary | - | `FIGURE_TYPE_SELECTION_VALUES` | account:858 | - |
| Blank if Zero | `blank_if_zero` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:859 | - |
| Custom Audit Action | `custom_audit_action_id` | Many2one | Chuẩn Odoo | - | - | - | - | ir.actions.act_window | account:860 | - |
| Print Mode | `print_mode` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_reports:7 | - |
| Account Analytic Plan | `account_analytic_plan_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.analytic.plan | xb_account_report_account_analytic:7 | - |
| Max column width (px) | `column_max_width_px` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_cc1_account_reports:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `expression_label` | onchange | ['account_analytic_plan_ids'] | xb_account_report_account_analytic _onchange_account_analytic_plan_ids |
| `figure_type` | field_default | monetary | account |
| `print_mode` | field_default | - | xb_account_reports |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_account_analytic_plan_ids` | account_analytic_plan_ids | expression_label | xb_account_report_account_analytic/models/account_report_columns.py:10 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_column_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_columns.py:22 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_column_cc1.py:9 | Có | 0/2 | column_max_width_px | - | - | - | - | - |

### `_onchange_account_analytic_plan_ids`
Decorator: `api.onchange('account_analytic_plan_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_report_account_analytic | Tùy chỉnh Xboss | models/account_report_columns.py:10 | Không | - | expression_label | - | - | - | - | - |

### `_prepare_column_vals_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_columns.py:9 | Không | - | - | - | - | - | - | gọi _prepare_column_vals |

### `_prepare_print_column_vals_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_columns.py:16 | Không | - | - | - | - | - | - | gọi _prepare_column_vals |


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
| `account.group_account_readonly` | R--- | account |
| `account.group_account_manager` | RWCD | account |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |
| `xb_account_asset.account.group_account_manager` | - | group_asset_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_account_reports/models/account_report_columns.py:7 | Trường print_mode không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_report_account_analytic/models/account_report_columns.py:7 | Trường account_analytic_plan_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_cc1_account_reports/models/account_report_column_cc1.py:7 | Trường column_max_width_px không có trên view nào đã quét |
