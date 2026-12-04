# Hồ sơ kỹ thuật: `account_report.import.wizard`

Mô tả: Account Report Import  
Loại: transient  
Thuộc tính: _description=Account Report Import

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 18 (ghi đè hàm chuẩn 0, ghi đè không gọi super 2)
- Nút: 2 (Xboss 2); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 2, 'Trung bình': 7, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| cc1_account_report | Tùy chỉnh Xboss | extend | reports/import_report_export_customer_invoice.py:5 |
| cc1_account_report | Tùy chỉnh Xboss | extend | reports/import_report_export_journal_entries.py:5 |
| cc1_account_report | Tùy chỉnh Xboss | extend | reports/import_report_export_journal_items.py:5 |
| cc1_account_report | Tùy chỉnh Xboss | extend | reports/import_report_export_vendor_bill.py:5 |
| cc1_account_report | Tùy chỉnh Xboss | extend | reports/import_report_phieu_ke_toan_tong_hop.py:5 |
| cc1_account_report | Tùy chỉnh Xboss | define | wizard/account_report_import_wizard.py:15 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| File | `file` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | cc1_account_report:28 | - |
| File Name | `file_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_account_report:32 | - |
| Model | `res_model` | Char | Tùy chỉnh Xboss | True | True | - | - | - | cc1_account_report:33 | - |
| Record IDs | `res_ids` | Text | Tùy chỉnh Xboss | True | True | - | - | - | cc1_account_report:34 | - |
| Report | `report_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.actions.report | cc1_account_report:35 | - |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_model_support` | res_model | Model %s not supported. | cc1_account_report/wizard/account_report_import_wizard.py:42 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Export Template | `action_download_template` | object | - | - | - | cc1_account_report |
| Import | `action_import` | object | not file | - | - | cc1_account_report |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_key_columns`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | reports/import_report_export_customer_invoice.py:11 | Có | 0/2 | export_customer_invoice | - | - | - | - | - |
| 2 | cc1_account_report | Tùy chỉnh Xboss | reports/import_report_export_journal_entries.py:11 | Có | 0/2 | export_journal_entries | - | - | - | - | - |
| 3 | cc1_account_report | Tùy chỉnh Xboss | reports/import_report_export_journal_items.py:11 | Có | 0/2 | export_journal_items | - | - | - | - | - |
| 4 | cc1_account_report | Tùy chỉnh Xboss | reports/import_report_export_vendor_bill.py:11 | Có | 0/2 | export_vendor_bill | - | - | - | - | - |
| 5 | cc1_account_report | Tùy chỉnh Xboss | reports/import_report_phieu_ke_toan_tong_hop.py:11 | Có | 0/2 | phieu_ke_toan_tong_hop | - | - | - | - | - |
| 6 | cc1_account_report | Tùy chỉnh Xboss | wizard/account_report_import_wizard.py:25 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_templates_support`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | reports/import_report_export_customer_invoice.py:8 | Có | 0/0 | - | - | - | - | - | - |
| 2 | cc1_account_report | Tùy chỉnh Xboss | reports/import_report_export_journal_entries.py:8 | Có | 0/0 | - | - | - | - | - | - |
| 3 | cc1_account_report | Tùy chỉnh Xboss | reports/import_report_export_journal_items.py:8 | Có | 0/0 | - | - | - | - | - | - |
| 4 | cc1_account_report | Tùy chỉnh Xboss | reports/import_report_export_vendor_bill.py:8 | Có | 0/0 | - | - | - | - | - | - |
| 5 | cc1_account_report | Tùy chỉnh Xboss | reports/import_report_phieu_ke_toan_tong_hop.py:8 | Có | 0/0 | - | - | - | - | - | - |
| 6 | cc1_account_report | Tùy chỉnh Xboss | wizard/account_report_import_wizard.py:22 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_check_model_support`
Decorator: `api.constrains('res_model')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | wizard/account_report_import_wizard.py:42 | Không | - | - | - | - | - | Model %s not supported. | gọi _get_models_support |

### `_get_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | wizard/account_report_import_wizard.py:68 | Không | - | - | - | - | - | - | gọi _get_accounts |

### `_get_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | wizard/account_report_import_wizard.py:61 | Không | - | - | - | - | - | - | - |

### `_get_cell_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | wizard/account_report_import_wizard.py:132 | Không | - | - | - | - | - | - | nuốt lỗi |

### `_get_models_support`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | wizard/account_report_import_wizard.py:19 | Không | - | - | - | - | - | - | - |

### `_get_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | wizard/account_report_import_wizard.py:58 | Không | - | - | - | - | - | - | gọi _get_partners |

### `_get_partners`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | wizard/account_report_import_wizard.py:47 | Không | - | - | - | - | - | Partner reference or name are required. | - |

### `_get_records`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | wizard/account_report_import_wizard.py:71 | Không | - | - | - | - | - | Could not find record(s). | - |

### `action_download_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | wizard/account_report_import_wizard.py:78 | Không | - | - | - | - | - | - | gọi _get_records |

### `action_import`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | wizard/account_report_import_wizard.py:154 | Không | - | - | - | - | - | No file uploaded.; Unsupported file format. Only *.xlsx file format is supported.; Error importing file: %s; Import function for template %s not found. | gọi read_excel_file |

### `import_export_customer_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | reports/import_report_export_customer_invoice.py:16 | Không | - | account_id, analytic_distribution, credit, debit, line_ids, name, partner_id | - | - | 4 | There are %s data rows that are incorrect, please check again: %s | mở ir.actions.client; gọi _get_accounts,_get_partners |

### `import_export_journal_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | reports/import_report_export_journal_entries.py:16 | Không | - | account_id, analytic_distribution, credit, debit, invoice_date, line_ids, name, partner_id, serial_no | - | - | 5 | There are %s data rows that are incorrect, please check again: %s | mở ir.actions.client; gọi _get_accounts,_get_partners |

### `import_export_journal_items`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | reports/import_report_export_journal_items.py:16 | Không | - | - | - | - | - | - | gọi import_export_journal_entries |

### `import_export_vendor_bill`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | reports/import_report_export_vendor_bill.py:16 | Không | - | account_id, analytic_distribution, credit, debit, line_ids, name, partner_id | - | - | 4 | There are %s data rows that are incorrect, please check again: %s | mở ir.actions.client; gọi _get_accounts,_get_partners |

### `import_phieu_ke_toan_tong_hop`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | reports/import_report_phieu_ke_toan_tong_hop.py:16 | Không | - | account_id, analytic_distribution, credit, debit, line_ids, name, partner_id | tạo ? | - | 1 | Only one record is supported.; Model %s not supported.; The record is not in draft state.; Some rows not found: %s | mở ir.actions.client; gọi _get_account,_get_partner,_get_records |

### `read_excel_file`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_report | Tùy chỉnh Xboss | wizard/account_report_import_wizard.py:82 | Không | - | - | - | - | - | Please use template file from report to import.; Invalid column: %s; Error reading Excel file: %s | gọi _get_cell_value,_get_key_columns,_get_templates_support |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_account_report_import_wizard | Import Account | form | - | - | cc1_account_report |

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
| `account.group_account_user` | RWCD | cc1_account_report |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | cc1_account_report/wizard/account_report_import_wizard.py:22 _get_templates_support | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | cc1_account_report/wizard/account_report_import_wizard.py:25 _get_key_columns | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sudo | Trung bình | cc1_account_report/reports/import_report_export_customer_invoice.py:16 import_export_customer_invoice | Chạy quyền hệ thống (4 chỗ) |
| sudo | Trung bình | cc1_account_report/reports/import_report_export_journal_entries.py:16 import_export_journal_entries | Chạy quyền hệ thống (5 chỗ) |
| sudo | Trung bình | cc1_account_report/reports/import_report_export_vendor_bill.py:16 import_export_vendor_bill | Chạy quyền hệ thống (4 chỗ) |
| sudo | Trung bình | cc1_account_report/reports/import_report_phieu_ke_toan_tong_hop.py:16 import_phieu_ke_toan_tong_hop | Chạy quyền hệ thống (1 chỗ) |
| silent_except | Trung bình | cc1_account_report/wizard/account_report_import_wizard.py:132 _get_cell_value | Bắt lỗi rồi bỏ qua im lặng |
| stacked_overrides | Trung bình | _get_templates_support | 6 module Xboss lần lượt ghi đè hàm này (cc1_account_report, cc1_account_report, cc1_account_report, cc1_account_report, cc1_account_report, cc1_account_report); chỉ bản cuối và các tầng nó gọi super m |
| stacked_overrides | Trung bình | _get_key_columns | 6 module Xboss lần lượt ghi đè hàm này (cc1_account_report, cc1_account_report, cc1_account_report, cc1_account_report, cc1_account_report, cc1_account_report); chỉ bản cuối và các tầng nó gọi super m |
| todo_debug | Thấp | cc1_account_report/reports/import_report_export_customer_invoice.py:16 import_export_customer_invoice | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | cc1_account_report/reports/import_report_export_journal_entries.py:16 import_export_journal_entries | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | cc1_account_report/reports/import_report_export_vendor_bill.py:16 import_export_vendor_bill | Có TODO/FIXME hoặc lệnh print |
