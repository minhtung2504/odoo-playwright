# Hồ sơ kỹ thuật: `account.chart.template`

Loại: abstract  

## Số liệu

- Trường: 4 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 33 (ghi đè hàm chuẩn 1, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 2, 'Trung bình': 6, 'Thấp': 4, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | extend | models/template_generic_coa.py:6 |
| l10n_vn_xb_vat_tags | Tùy chỉnh Xboss | extend | models/account_chart_template.py:8 |
| stock_account | Chuẩn Odoo | extend | models/account_chart_template.py:8 |
| xb_account_base | Tùy chỉnh Xboss | extend | models/account_chart_template.py:4 |
| l10n_vn | Chuẩn Odoo | extend | models/template_vn.py:6 |
| xb_account | Tùy chỉnh Xboss | extend | models/chart_template.py:170 |
| xb_currency_conversion_diff | Tùy chỉnh Xboss | extend | models/account_chart_template.py:5 |
| xb_vat_counterpart | Tùy chỉnh Xboss | extend | models/account_chart_template.py:4 |
| l10n_vn_xb | Tùy chỉnh Xboss | extend | models/account_chart_template.py:5 |
| l10n_vn_xb | Tùy chỉnh Xboss | extend | models/template_vn.py:5 |
| l10n_vn_xb | Tùy chỉnh Xboss | extend | models/template_vn_c133.py:5 |
| xb_account_auto_transfer | Tùy chỉnh Xboss | extend | models/account_chart_template.py:4 |
| xb_hr_expense | Tùy chỉnh Xboss | extend | models/account_chart_template.py:5 |
| xb_loan_management | Tùy chỉnh Xboss | extend | models/account_chart_template.py:5 |
| l10n_vn_xb_account_auto_transfer | Tùy chỉnh Xboss | extend | models/chart_template.py:4 |
| l10n_vn_xb_loan_management | Tùy chỉnh Xboss | extend | models/account_chart_template.py:4 |
| xb_account_asset | Tùy chỉnh Xboss | extend | models/account_chart_template.py:5 |
| xb_foreign_trade | Tùy chỉnh Xboss | extend | models/account_chart_template.py:5 |
| xb_hr_employee_advance | Tùy chỉnh Xboss | extend | models/account_chart_template.py:5 |
| xb_hr_payroll_account | Tùy chỉnh Xboss | extend | models/account_chart_template.py:5 |
| l10n_vn_xb_foreign_trade | Tùy chỉnh Xboss | extend | models/template_vn.py:5 |
| l10n_vn_xb_hr_payroll_account | Tùy chỉnh Xboss | extend | models/account_chart_template.py:4 |
| l10n_vn_xb_hr_payroll_account_overtime | Tùy chỉnh Xboss | extend | models/account_chart_template.py:4 |
| xb_account_ipc | Tùy chỉnh Xboss | extend | models/chart_template.py:6 |
| l10n_vn_xb_account_reports | Tùy chỉnh Xboss | extend | models/account_chart_template.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Account Report Print PDF Template | `af_report_render_print_template` | Char | Tùy chỉnh Xboss | - | - | l10n_vn_xb_account_reports.main_template_print_vn | - | - | l10n_vn_xb_account_reports:7 | - |
| Trial Balance Report Print PDF Template | `coa_report_print_template` | Char | Tùy chỉnh Xboss | - | - | l10n_vn_xb_account_reports.template_coa_report_print_vn | - | - | l10n_vn_xb_account_reports:9 | - |
| Account Report Print PDF Header Layout | `af_report_header_layout` | Char | Tùy chỉnh Xboss | - | - | l10n_vn_xb_account_reports.header_template_print_vn | - | - | l10n_vn_xb_account_reports:10 | - |
| Account Report Print PDF Footer Layout | `af_report_footer_layout` | Char | Tùy chỉnh Xboss | - | - | l10n_vn_xb.accounting_external_footer_layout | - | - | l10n_vn_xb_account_reports:11 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `af_report_footer_layout` | field_default | l10n_vn_xb.accounting_external_footer_layout | l10n_vn_xb_account_reports |
| `af_report_header_layout` | field_default | l10n_vn_xb_account_reports.header_template_print_vn | l10n_vn_xb_account_reports |
| `af_report_render_print_template` | field_default | l10n_vn_xb_account_reports.main_template_print_vn | l10n_vn_xb_account_reports |
| `coa_report_print_template` | field_default | l10n_vn_xb_account_reports.template_coa_report_print_vn | l10n_vn_xb_account_reports |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_load`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_currency_conversion_diff | Tùy chỉnh Xboss | models/account_chart_template.py:8 | Có | 0/2 | - | - | - | - | - | - |
| 2 | xb_vat_counterpart | Tùy chỉnh Xboss | models/account_chart_template.py:7 | Có | 0/3 | - | - | - | - | - | - |
| 3 | l10n_vn_xb | Tùy chỉnh Xboss | models/account_chart_template.py:71 | Có | 1/1 | - | - | - | - | - | - |
| 4 | xb_account_auto_transfer | Tùy chỉnh Xboss | models/account_chart_template.py:7 | Có | 2/0 | - | - | - | 1 | - | - |
| 5 | xb_loan_management | Tùy chỉnh Xboss | models/account_chart_template.py:15 | Có | 0/4 | - | - | - | - | - | - |
| 6 | l10n_vn_xb_account_auto_transfer | Tùy chỉnh Xboss | models/chart_template.py:7 | Có | 1/1 | - | - | - | - | - | - |
| 7 | l10n_vn_xb_loan_management | Tùy chỉnh Xboss | models/account_chart_template.py:7 | Có | 0/1 | - | - | - | - | - | - |
| 8 | xb_foreign_trade | Tùy chỉnh Xboss | models/account_chart_template.py:8 | Có | 0/3 | - | - | - | - | - | - |
| 9 | l10n_vn_xb_hr_payroll_account | Tùy chỉnh Xboss | models/account_chart_template.py:7 | Có | 0/1 | - | - | - | - | - | - |
| 10 | l10n_vn_xb_hr_payroll_account_overtime | Tùy chỉnh Xboss | models/account_chart_template.py:7 | Có | 0/1 | - | - | - | - | - | - |

### `_post_load_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/account_chart_template.py:11 | Có | 0/5 | - | - | - | 1 | - | gọi ref |
| 2 | xb_hr_expense | Tùy chỉnh Xboss | models/account_chart_template.py:8 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi ref |

### `_prepare_property_account_to_generate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/account_chart_template.py:7 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb | Tùy chỉnh Xboss | models/account_chart_template.py:8 | Có | 0/2 | - | - | - | - | - | - |

### `_get_account_account`
Decorator: `template(model='account.account')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/account_chart_template.py:22 | Có | 0/2 | xb_acc_key | - | - | - | - | - |

### `_get_account_analytic_account`
Decorator: `template(model='account.analytic.account')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_vat_tags | Tùy chỉnh Xboss | models/account_chart_template.py:12 | Không | - | - | - | - | - | - | ref l10n_vn_xb_vat_tags.analytic_plan_prepaid_expenses,l10n_vn_xb_vat_tags.analytic_plan_prepaid_expenses,l10n_vn_xb_vat_tags.analytic_plan_fixed_assets,l10n_vn_xb_vat_tags.analytic_plan_fixed_assets, |

### `_get_account_journal`
Decorator: `template(model='account.journal')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/chart_template.py:10 | Có | 0/2 | final_settlement, warranty | - | - | - | - | - |

### `_get_account_tax`
Decorator: `template(model='account.tax')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/account_chart_template.py:47 | Có | 0/2 | xb_tax_key | - | - | - | - | - |

### `_get_account_tax_group`
Decorator: `template(model='account.tax.group')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/account_chart_template.py:34 | Có | 0/2 | xb_tax_key | - | - | - | - | - |

### `_get_asset_account_journal`
Decorator: `template(model='account.journal')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_chart_template.py:9 | Không | - | - | - | - | - | - | - |

### `_get_conversion_diff_account_journal`
Decorator: `template(model='account.journal')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_currency_conversion_diff | Tùy chỉnh Xboss | models/account_chart_template.py:15 | Không | - | - | - | - | - | - | - |

### `_get_employee_advance_account_journal`
Decorator: `template(model='account.journal')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/account_chart_template.py:9 | Không | - | - | - | - | - | - | - |

### `_get_expense_account_journal`
Decorator: `template(model='account.journal')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/account_chart_template.py:18 | Không | - | - | - | - | - | - | - |

### `_get_generic_coa_res_company`
Decorator: `template('generic_coa', 'res.company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/template_generic_coa.py:33 | Không | - | - | - | - | - | - | - |

### `_get_generic_coa_template_data`
Decorator: `template('generic_coa')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/template_generic_coa.py:10 | Không | - | - | - | - | - | - | - |

### `_get_imex_landed_cost_journal_data`
Decorator: `template(model='account.journal')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/account_chart_template.py:28 | Không | - | - | - | - | - | - | - |

### `_get_imex_tax_journal_data`
Decorator: `template(model='account.journal')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/account_chart_template.py:17 | Không | - | - | - | - | - | - | - |

### `_get_installed_vietnam_coa_templates`
Decorator: `tools.ormcache()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/account_chart_template.py:14 | Không | - | - | - | - | - | - | - |

### `_get_loan_journals`
Decorator: `template(model='account.journal')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/account_chart_template.py:9 | Không | - | - | - | - | - | - | - |

### `_get_payment_term_vn_company`
Decorator: `template(template='vn', model='res.company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_foreign_trade | Tùy chỉnh Xboss | models/template_vn.py:9 | Có | 0/2 | export_tax_payment_term_id, import_tax_payment_term_id | - | - | - | - | ref l10n_vn_xb_foreign_trade.account_payment_term_275_net_days,l10n_vn_xb_foreign_trade.account_payment_term_275_net_days |

### `_get_payroll_account_journal`
Decorator: `template(model='account.journal')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/account_chart_template.py:9 | Không | - | - | - | - | - | - | - |

### `_get_stock_account_journal`
Decorator: `template(model='account.journal')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/account_chart_template.py:29 | Không | - | - | - | - | - | - | - |

### `_get_stock_template_data`
Decorator: `template()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/account_chart_template.py:41 | Không | - | - | - | - | - | - | - |

### `_get_vn_account_group`
Decorator: `template(template='vn', model='account.group')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/account_chart_template.py:18 | Không | - | - | - | - | - | - | - |

### `_get_vn_additional_properties`
Decorator: `template(template='vn', model='template_data')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/account_chart_template.py:60 | Không | - | - | - | - | - | - | gọi _prepare_property_account_to_generate |

### `_get_vn_c133_additional_properties`
Decorator: `template(template='vn_c133', model='template_data')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/account_chart_template.py:66 | Không | - | - | - | - | - | - | gọi _prepare_property_account_to_generate |

### `_get_vn_c133_res_company`
Decorator: `template(template='vn_c133', model='res.company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/template_vn_c133.py:26 | Không | - | - | - | - | - | - | - |

### `_get_vn_c133_template_data`
Decorator: `template(template='vn_c133', model='template_data')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/template_vn_c133.py:9 | Không | - | - | - | - | - | - | - |

### `_get_vn_res_company`
Decorator: `template('vn', 'res.company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn | Chuẩn Odoo | models/template_vn.py:21 | Không | - | - | - | - | - | - | - |

### `_get_vn_template_data`
Decorator: `template('vn')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn | Chuẩn Odoo | models/template_vn.py:10 | Không | - | - | - | - | - | - | - |

### `_get_vn_xb_res_company`
Decorator: `template(template='vn', model='res.company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/template_vn.py:24 | Không | - | - | - | - | - | - | - |

### `_get_vn_xb_template_data`
Decorator: `template(template='vn', model='template_data')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/template_vn.py:9 | Không | - | - | - | - | - | - | - |

### `_setup_utility_bank_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/chart_template.py:173 | Có | 0/2 | account_type | - | - | - | - | - |

### `ref`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/chart_template.py:179 | Không | - | - | - | - | 1 | - | ref xmlid,f'account.{self.env.company.id}_{xmlid}',f'account.{self.sudo().env.company.parent_ids[0].id}_{xmlid}' |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_account | models/chart_template.py:166 | `ACTOrigin` | `_load` | `_load` | - |
| xb_account | models/chart_template.py:167 | `ACTOrigin` | `_post_load_data` | `_post_load_data` | - |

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
| monkey_patch | Cao | xb_account/models/chart_template.py:166 | Gán thay hàm ACTOrigin._load = _load: thay toàn bộ hàm, không theo thứ tự kế thừa (chưa xác định được model của class, cần kiểm tay) |
| monkey_patch | Cao | xb_account/models/chart_template.py:167 | Gán thay hàm ACTOrigin._post_load_data = _post_load_data: thay toàn bộ hàm, không theo thứ tự kế thừa (chưa xác định được model của class, cần kiểm tay) |
| env_ref | Trung bình | l10n_vn_xb_vat_tags/models/account_chart_template.py:12 _get_account_analytic_account | Tham chiếu cứng: l10n_vn_xb_vat_tags.analytic_plan_prepaid_expenses, l10n_vn_xb_vat_tags.analytic_plan_prepaid_expenses, l10n_vn_xb_vat_tags.analytic_plan_fixed_assets, l10n_vn_xb_vat_tags.analytic_pl |
| sudo | Trung bình | xb_account/models/chart_template.py:179 ref | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_account/models/chart_template.py:179 ref | Tham chiếu cứng: xmlid, f'account.{self.env.company.id}_{xmlid}', f'account.{self.sudo().env.company.parent_ids[0].id}_{xmlid}' |
| sudo | Trung bình | xb_account_auto_transfer/models/account_chart_template.py:7 _load | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | l10n_vn_xb_foreign_trade/models/template_vn.py:9 _get_payment_term_vn_company | Tham chiếu cứng: l10n_vn_xb_foreign_trade.account_payment_term_275_net_days, l10n_vn_xb_foreign_trade.account_payment_term_275_net_days |
| stacked_overrides | Trung bình | _load | 10 module Xboss lần lượt ghi đè hàm này (xb_currency_conversion_diff, xb_vat_counterpart, l10n_vn_xb, xb_account_auto_transfer, xb_loan_management, l10n_vn_xb_account_auto_transfer...); chỉ bản cuối v |
| field_not_on_view | Thấp | l10n_vn_xb_account_reports/models/account_chart_template.py:7 | Trường af_report_render_print_template không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_account_reports/models/account_chart_template.py:9 | Trường coa_report_print_template không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_account_reports/models/account_chart_template.py:10 | Trường af_report_header_layout không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_account_reports/models/account_chart_template.py:11 | Trường af_report_footer_layout không có trên view nào đã quét |
| overrides_core | Thông tin | xb_hr_expense/models/account_chart_template.py:8 _post_load_data | Ghi đè hàm chuẩn Odoo |
