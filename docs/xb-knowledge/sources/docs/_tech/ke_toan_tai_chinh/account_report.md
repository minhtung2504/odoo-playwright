# Hồ sơ kỹ thuật: `account.report`

Mô tả: Accounting Report  
Loại: model  
Thuộc tính: _description=Accounting Report, _order=sequence, id

## Số liệu

- Trường: 55 (Xboss 22, chuẩn bị sửa 0)
- Hàm: 567 (ghi đè hàm chuẩn 0, ghi đè không gọi super 19)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 66, 'Trung bình': 63, 'Thấp': 8, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/account_report.py:24 |
| xb_account_reports | Tùy chỉnh Xboss | extend | models/account_report.py:30 |
| xb_account_reports | Tùy chỉnh Xboss | extend | models/aged_balance_report.py:8 |
| xb_account_reports | Tùy chỉnh Xboss | extend | models/executive_summary_report.py:5 |
| xb_account_reports | Tùy chỉnh Xboss | extend | models/general_ledger_report.py:7 |
| xb_account_reports | Tùy chỉnh Xboss | extend | models/generic_tax_report.py:7 |
| xb_account_reports | Tùy chỉnh Xboss | extend | models/partner_ledger_report.py:10 |
| xb_account_reports | Tùy chỉnh Xboss | extend | models/trial_balance_report.py:13 |
| hotfix_xb_account_reports_6 | Tùy chỉnh Xboss | extend | models/trial_balance_report.py:13 |
| xb_account_report_filter_account | Tùy chỉnh Xboss | extend | models/account_report.py:5 |
| xb_account_report_format_zero_dash_currency | Tùy chỉnh Xboss | extend | models/account_report.py:5 |
| xb_account_reports_export_ods | Tùy chỉnh Xboss | extend | models/account_report.py:23 |
| xb_account_reports_filter_apply | Tùy chỉnh Xboss | extend | models/account_report.py:4 |
| xb_account_reports_report_off | Tùy chỉnh Xboss | extend | models/account_report.py:4 |
| hotfix_xb_account_reports_11 | Tùy chỉnh Xboss | extend | models/account_report.py:10 |
| xb_account_partner_ledger_by_project_report | Tùy chỉnh Xboss | extend | models/account_report.py:5 |
| xb_account_partner_ledger_by_project_report | Tùy chỉnh Xboss | extend | models/partner_ledger_report.py:10 |
| xb_account_report_filter_account_tag | Tùy chỉnh Xboss | extend | models/account_report.py:7 |
| hrr4_frm | Tùy chỉnh Xboss | extend | models/trial_balance_report.py:5 |
| l10n_vn_xb_account_reports | Tùy chỉnh Xboss | extend | models/account_bank_book_s08dn.py:4 |
| l10n_vn_xb_account_reports | Tùy chỉnh Xboss | extend | models/account_c119_01gtgt.py:6 |
| l10n_vn_xb_account_reports | Tùy chỉnh Xboss | extend | models/account_c119_02gtgt.py:7 |
| l10n_vn_xb_account_reports | Tùy chỉnh Xboss | extend | models/account_report.py:4 |
| l10n_vn_xb_account_reports | Tùy chỉnh Xboss | extend | models/aged_balance_report.py:10 |
| l10n_vn_xb_account_reports | Tùy chỉnh Xboss | extend | models/general_journal_s03adn.py:6 |
| l10n_vn_xb_account_reports | Tùy chỉnh Xboss | extend | models/ledger_s03bdn.py:5 |
| l10n_vn_xb_account_reports | Tùy chỉnh Xboss | extend | models/partner_ledger_report.py:7 |
| cc1_account_tax_report | Tùy chỉnh Xboss | extend | models/account_c119_01gtgt.py:4 |
| cc1_account_tax_report | Tùy chỉnh Xboss | extend | models/account_c119_02gtgt.py:5 |
| l10n_vn_cc1_account_reports_s03a_dn | Tùy chỉnh Xboss | extend | models/account_report.py:9 |
| l10n_vn_xb_account_reports_analytic | Tùy chỉnh Xboss | extend | models/partner_ledger_analytic_report.py:10 |
| l10n_vn_xb_account_reports_s38_dn | Tùy chỉnh Xboss | extend | models/account_report.py:4 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_bang_tinh_phan_bo_khau_hao_tai_san_co_dinh.py:7 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_ccdc_allocation.py:20 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_common.py:17 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s02adn_chung_tu_ghi_so.py:7 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s02bdn_so_dang_ky_chung_tu_ghi_so.py:6 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s02c1dn_so_cai.py:7 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s03a1dn_so_nhat_ky_thu_tien.py:6 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s03a2dn_so_nhat_ky_chi_tien.py:7 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s03a3dn_so_nhat_ky_mua_hang.py:10 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s03a4dn_so_nhat_ky_ban_hang.py:6 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s05dn_so_cai_theo_hinh_thuc_nhat_ky_chung_tu.py:7 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s07adn_so_chi_tiet_quy_tien_mat.py:9 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s21dn_fixed_assets_book.py:8 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s23dn_fixed_asset_card.py:15 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s32dn_so_chi_tiet_thanh_toan_voi_nguoi_mua_nguoi_ban_bang_ngoai_te.py:9 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s33dn_so_theo_doi_thanh_toan_bang_ngoai_te.py:5 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s34dn_so_chi_tiet_tien_vay.py:9 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s35dn_so_chi_tiet_ban_hang.py:6 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s51dn_so_theo_doi_chi_tiet_nguon_von_kinh_doanh.py:5 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s61dn_so_theo_doi_thue_gtgt.py:9 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s62dn_so_chi_tiet_thue_gtgt_duoc_hoan_lai.py:4 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_s63dn_so_theo_doi_thue_gtgt_duoc_mien_giam.py:6 |
| l10n_vn_xb_account_reports_tt99 | Tùy chỉnh Xboss | extend | models/account_report.py:6 |
| l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/account_report_cc1_format.py:5 |
| l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/account_report_column_cc1.py:16 |
| l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/account_report_profit_loss_cc1.py:68 |
| l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/account_report_s07dn_cc1.py:16 |
| l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/account_report_s38dn_cc1.py:10 |
| l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/account_report_trial_balance_cc1.py:9 |
| l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/advance_payment_liability_summary_report.py:8 |
| l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/ccdc_monthly_allocation_report.py:8 |
| l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/ccdc_yearly_allocation_report.py:7 |
| l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/invoice_payment_detail_report.py:15 |
| l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/invoice_payment_fx_difference_report.py:16 |
| l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/overdue_debt_tracking_report.py:13 |
| l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/partner_ledger_by_account_report.py:17 |
| l10n_vn_cc1_account_reports_s38_dn | Tùy chỉnh Xboss | extend | models/account_report.py:7 |
| hotfix_l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/advance_payment_liability_summary_report.py:6 |
| hotfix_l10n_vn_cc1_account_reports_2 | Tùy chỉnh Xboss | extend | models/account_report.py:4 |
| hotfix_l10n_vn_cc1_account_reports_3 | Tùy chỉnh Xboss | extend | models/account_report.py:8 |
| hrr4_account_reports | Tùy chỉnh Xboss | extend | models/account_report_trial_balance_cc1.py:4 |
| hrr4_account_reports | Tùy chỉnh Xboss | extend | models/partner_ledger_by_account_report.py:5 |
| xb_account_reports_custom | Tùy chỉnh Xboss | extend | models/account_counterpart_statement_report.py:5 |
| xb_account_reports_custom | Tùy chỉnh Xboss | extend | models/account_counterpart_summary_report.py:16 |
| xb_account_reports_custom | Tùy chỉnh Xboss | extend | models/analytic_plan_balance_report.py:3 |
| xb_account_reports_custom | Tùy chỉnh Xboss | extend | models/balance_detail_report.py:9 |
| xb_account_reports_custom | Tùy chỉnh Xboss | extend | models/contract_detail_report.py:7 |
| xb_account_reports_custom | Tùy chỉnh Xboss | extend | models/customer_account_detail_ledger_report.py:9 |
| xb_account_reports_custom | Tùy chỉnh Xboss | extend | models/partner_debt_balance_report.py:5 |
| xb_account_reports_custom | Tùy chỉnh Xboss | extend | models/partner_ledger_detail_report.py:5 |
| xb_account_reports_custom | Tùy chỉnh Xboss | extend | models/project_balance_report.py:16 |
| xb_account_reports_custom | Tùy chỉnh Xboss | extend | models/statement_contract_report.py:8 |
| xb_account_reports_custom | Tùy chỉnh Xboss | extend | models/statement_report.py:21 |
| xb_account_reports_custom | Tùy chỉnh Xboss | extend | models/t_account_summary_report.py:5 |
| hotfix_hrr4_account_reports | Tùy chỉnh Xboss | extend | models/account_report.py:3 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Chuẩn Odoo | True | - | - | - | - | account:31 | - |
| Sequence | `sequence` | Integer | Chuẩn Odoo | - | - | - | - | - | account:32 | - |
| Active | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | account:33 | - |
| Lines | `line_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.report.line | account:34 | - |
| Columns | `column_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.report.column | account:35 | - |
| Root Report | `root_report_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.report | account:36 | - |
| Variants | `variant_report_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.report | account:37 | - |
| Sections | `section_report_ids` | Many2many | Chuẩn Odoo | - | - | - | - | account.report | account:38 | - |
| Section Of | `section_main_report_ids` | Many2many | Chuẩn Odoo | - | - | - | - | account.report | account:39 | - |
| Composite Report | `use_sections` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_use_sections` (lưu) | - | account:40 | - |
| Chart of Accounts | `chart_template` | Selection | Chuẩn Odoo | - | - | - | - | `lambda self: self.env['account.chart.template']._select_chart_template()` | account:45 | - |
| Country | `country_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.country | account:46 | - |
| Only Tax Exigible Lines | `only_tax_exigible` | Boolean | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('only_tax_exigible')` (lưu) | - | account:47 | - |
| Availability | `availability_condition` | Selection | Chuẩn Odoo | - | False | - | compute `_compute_default_availability_condition` (lưu) | `country` = Country Matches; `coa` = Chart of Accounts Matches; `always` = Always | account:51 | - |
| Load More Limit | `load_more_limit` | Integer | Chuẩn Odoo | - | - | - | - | - | account:56 | - |
| Search Bar | `search_bar` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:57 | - |
| Prefix Groups Threshold | `prefix_groups_threshold` | Integer | Chuẩn Odoo | - | - | - | - | - | account:58 | - |
| Default Opening | `default_opening_date_filter` | Selection | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('default_opening_date_filter', 'last_month')` (lưu) | `this_year` = This Year; `this_quarter` = This Quarter; `this_month` = This Month; `today` = Today; `last_month` = Last Month; `last_quarter` = Last Quarter; `last_year` = Last Year; `this_tax_period` | account:60 | - |
| Multi-Company | `filter_multi_company` | Selection | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('filter_multi_company', 'disabled')` (lưu) | `disabled` = Disabled; `selector` = Use Company Selector; `tax_units` = Use Tax Units | account:80 | - |
| Date Range | `filter_date_range` | Boolean | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('filter_date_range', True)` (lưu) | - | account:85 | - |
| Draft Entries | `filter_show_draft` | Boolean | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('filter_show_draft', True)` (lưu) | - | account:89 | - |
| Unreconciled Entries | `filter_unreconciled` | Boolean | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('filter_unreconciled', False)` (lưu) | - | account:93 | - |
| Unfold All | `filter_unfold_all` | Boolean | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('filter_unfold_all')` (lưu) | - | account:97 | - |
| Hide lines at 0 | `filter_hide_0_lines` | Selection | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('filter_hide_0_lines', 'optional')` (lưu) | `by_default` = Enabled by Default; `optional` = Optional; `never` = Never | account:101 | - |
| Period Comparison | `filter_period_comparison` | Boolean | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('filter_period_comparison', True)` (lưu) | - | account:106 | - |
| Growth Comparison | `filter_growth_comparison` | Boolean | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('filter_growth_comparison', True)` (lưu) | - | account:110 | - |
| Journals | `filter_journals` | Boolean | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('filter_journals')` (lưu) | - | account:114 | - |
| Analytic Filter | `filter_analytic` | Boolean | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('filter_analytic')` (lưu) | - | account:118 | - |
| Account Groups | `filter_hierarchy` | Selection | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('filter_hierarchy', 'optional')` (lưu) | `by_default` = Enabled by Default; `optional` = Optional; `never` = Never | account:122 | - |
| Account Types | `filter_account_type` | Selection | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('filter_account_type', 'disabled')` (lưu) | `both` = Payable and receivable; `payable` = Payable; `receivable` = Receivable; `disabled` = Disabled | account:127 | - |
| Partners | `filter_partner` | Boolean | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('filter_partner')` (lưu) | - | account:132 | - |
| Filter Multivat | `filter_fiscal_position` | Boolean | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('filter_fiscal_position')` (lưu) | - | account:136 | - |
| Favorite Filters | `filter_aml_ir_filters` | Boolean | Chuẩn Odoo | - | False | - | compute `lambda x: x._compute_report_option_filter('filter_aml_ir_filters')` (lưu) | - | account:140 | - |
| Rounding Unit Filter | `filter_rounding_unit` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_account_reports:33 | - |
| Show Line Code | `show_line_code` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports:37 | - |
| Show Line Explanation | `show_line_explanation` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports:39 | - |
| Search Filter | `use_filter_search` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports:41 | - |
| Python Function Suffix for Customs Lines | `custom_line_python_function_suffix` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports:42 | - |
| Template for Custom Line Name | `custom_line_name_template` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports:47 | - |
| Custom Report Header Template | `custom_report_header_template` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports:49 | - |
| Custom Report Body Template | `custom_report_body_template` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports:52 | - |
| Custom Report Footer Template | `custom_report_footer_template` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports:55 | - |
| Reference | `template_ref` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports:58 | - |
| Filter Accounts | `filter_accounts` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_report_filter_account:8 | - |
| Filter Accounts Domain | `filter_accounts_domain` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_report_filter_account:9 | - |
| File Template | `file_template` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports_export_ods:26 | - |
| File Name | `file_template_filename` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports_export_ods:27 | - |
| Advanced Filter | `filter_require_apply` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_reports_filter_apply:7 | - |
| Filter Projects | `filter_projects` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_partner_ledger_by_project_report:8 | - |
| Filter Account Level | `filter_account_level` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_report_filter_account_tag:10 | - |
| Hide Subheaders | `hide_subheaders` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_xb_account_reports:7 | - |
| Filter By Analytic Plan | `filter_by_analytic_plan_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.plan | l10n_vn_xb_account_reports_analytic:13 | - |
| Filter Assets | `filter_assets` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | l10n_vn_xb_account_reports_tt200:20 | - |
| Filter Asset Categories | `filter_asset_categories` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | l10n_vn_xb_account_reports_tt200:21 | - |
| Filter Products | `filter_products` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | l10n_vn_xb_account_reports_tt200:22 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | account |
| `availability_condition` | compute | ['root_report_id', 'country_id'] | account |
| `country_id` | onchange | ['availability_condition'] | account _onchange_availability_condition |
| `filter_account_level` | field_default | - | xb_account_report_filter_account_tag |
| `filter_accounts` | field_default | - | xb_account_report_filter_account |
| `filter_asset_categories` | field_default | - | l10n_vn_xb_account_reports_tt200 |
| `filter_assets` | field_default | - | l10n_vn_xb_account_reports_tt200 |
| `filter_products` | field_default | - | l10n_vn_xb_account_reports_tt200 |
| `filter_projects` | field_default | - | xb_account_partner_ledger_by_project_report |
| `filter_require_apply` | field_default | - | xb_account_reports_filter_apply |
| `filter_rounding_unit` | field_default | True | xb_account_reports |
| `use_sections` | compute | ['section_report_ids'] | account |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_availability_condition` | availability_condition | country_id | account/models/account_report.py:206 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `use_sections` | `_compute_use_sections` | Có | section_report_ids | account/models/account_report.py:173 |
| `availability_condition` | `_compute_default_availability_condition` | Có | root_report_id, country_id | account/models/account_report.py:165 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_validate_root_report_id` | root_report_id | Only a report without a root report of its own can be selected as root report. | account/models/account_report.py:178 |
| `_validate_parent_sequence` | line_ids | Line "%s" defines line "%s" as its parent, but appears before it in the report. The parent must always come first. | account/models/account_report.py:184 |
| `_validate_section_report_ids` | section_report_ids | The sections defined on a report cannot have sections themselves. | account/models/account_report.py:194 |
| `_validate_availability_condition` | availability_condition, country_id | The Availability is set to 'Country Matches' but the field Country is not set. | account/models/account_report.py:200 |
| `_unlink_if_no_variant` | - | You can't delete a report that has variants. | account/models/account_report.py:269 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `init_filter_options`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:91 | Không | - | - | - | - | - | - | gọi _get_account_type,_get_comparison,_get_display_account_type |
| 2 | xb_account_report_filter_account | Tùy chỉnh Xboss | models/account_report.py:12 | Có | 0/5 | - | - | - | - | - | - |
| 3 | xb_account_reports_report_off | Tùy chỉnh Xboss | models/account_report.py:8 | Có | 0/2 | - | - | - | - | - | - |
| 4 | hotfix_xb_account_reports_11 | Tùy chỉnh Xboss | models/account_report.py:14 | Có | 0/10 | - | - | - | - | - | - |
| 5 | xb_account_partner_ledger_by_project_report | Tùy chỉnh Xboss | models/account_report.py:11 | Có | 0/4 | - | - | - | - | - | - |
| 6 | xb_account_report_filter_account_tag | Tùy chỉnh Xboss | models/account_report.py:13 | Có | 0/4 | - | - | - | - | - | - |
| 7 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_bank_book_s08dn.py:8 | Có | 0/3 | - | - | - | - | - | - |
| 8 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_01gtgt.py:10 | Có | 0/3 | - | - | - | - | - | - |
| 9 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/aged_balance_report.py:14 | Có | 0/9 | - | - | - | - | - | - |
| 10 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/ledger_s03bdn.py:9 | Có | 0/3 | - | - | - | - | - | - |
| 11 | l10n_vn_cc1_account_reports_s03a_dn | Tùy chỉnh Xboss | models/account_report.py:13 | Có | 0/2 | - | - | - | - | - | - |
| 12 | l10n_vn_xb_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:8 | Có | 0/8 | account_ids, analytic_account_ids, analytic_plan_ids, check_split_counterpart_line, filter_period_comparison, include_analytic_distribution, include_extra_info, include_partner, include_unposted_entry | - | - | - | - | - |
| 13 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_common.py:91 | Có | 0/7 | - | - | - | - | - | - |
| 14 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s07adn_so_chi_tiet_quy_tien_mat.py:17 | Có | 0/2 | - | - | - | - | - | - |
| 15 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:20 | Có | 0/8 | - | - | - | - | - | - |
| 16 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:14 | Có | 0/10 | - | - | - | - | - | - |
| 17 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:12 | Có | 0/6 | - | - | - | - | - | - |
| 18 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_monthly_allocation_report.py:12 | Có | 0/6 | - | - | - | - | - | - |
| 19 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_yearly_allocation_report.py:13 | Có | 0/6 | - | - | - | - | - | - |
| 20 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_detail_report.py:92 | Có | 0/5 | - | - | - | - | - | - |
| 21 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:20 | Có | 0/5 | - | - | - | - | - | - |
| 22 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:21 | Có | 0/5 | - | - | - | - | - | - |
| 23 | l10n_vn_cc1_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:11 | Có | 0/6 | account_ids, analytic_account_ids, analytic_plan_ids, check_split_counterpart_line, ctp_account_ids, filter_period_comparison, include_analytic_distribution, include_extra_info, include_partner, inclu | - | - | - | - | - |
| 24 | xb_account_reports_custom | Tùy chỉnh Xboss | models/project_balance_report.py:20 | Có | 0/5 | - | - | - | - | - | - |

### `action_open_auditable`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:900 | Không | - | - | - | - | - | - | gọi _build_domain_from_options,_get_audit_action_dict,_get_comparison_option,_resolve_audit_action |
| 2 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_bank_book_s08dn.py:189 | Có | 2/0 | - | - | - | - | - | mở account.move,account.move |
| 3 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_01gtgt.py:252 | Có | 2/0 | - | - | - | - | - | mở account.move,account.move |
| 4 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_02gtgt.py:262 | Có | 2/0 | - | - | - | - | - | mở account.move,account.move |
| 5 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/general_journal_s03adn.py:75 | Có | 2/0 | - | - | - | - | - | mở account.move |
| 6 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/ledger_s03bdn.py:158 | Có | 2/0 | - | - | - | - | - | mở account.move,account.move |
| 7 | l10n_vn_xb_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:269 | Có | 2/0 | - | - | - | - | - | mở account.move; nuốt lỗi |
| 8 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:627 | Có | 1/0 | - | - | - | - | - | - |
| 9 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:809 | Có | 2/0 | - | - | - | - | - | - |
| 10 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:200 | Có | 2/12 | - | - | - | - | - | gọi _get_audit_action_dict |
| 11 | l10n_vn_cc1_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:244 | Có | 2/0 | - | - | - | - | - | gọi _s38dn_cc1_detail_move_action |
| 12 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_statement_report.py:401 | Có | 2/0 | - | - | - | - | - | - |
| 13 | xb_account_reports_custom | Tùy chỉnh Xboss | models/analytic_plan_balance_report.py:236 | Có | 2/1 | - | - | - | - | - | gọi _resolve_audit_action |
| 14 | xb_account_reports_custom | Tùy chỉnh Xboss | models/balance_detail_report.py:295 | Có | 2/14 | - | - | - | - | - | gọi _get_audit_action_dict |
| 15 | xb_account_reports_custom | Tùy chỉnh Xboss | models/contract_detail_report.py:11 | Có | 2/1 | - | - | - | - | - | - |
| 16 | xb_account_reports_custom | Tùy chỉnh Xboss | models/partner_debt_balance_report.py:226 | Có | 2/12 | - | - | - | - | - | gọi _get_audit_action_dict |
| 17 | xb_account_reports_custom | Tùy chỉnh Xboss | models/partner_ledger_detail_report.py:372 | Có | 2/0 | - | - | - | - | - | mở account.move |
| 18 | xb_account_reports_custom | Tùy chỉnh Xboss | models/project_balance_report.py:230 | Có | 1/23 | - | - | - | 1 | - | gọi _get_audit_action_dict |
| 19 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_report.py:439 | Có | 2/0 | - | - | - | - | - | mở account.move |
| 20 | xb_account_reports_custom | Tùy chỉnh Xboss | models/t_account_summary_report.py:503 | Có | 2/0 | - | - | - | - | - | gọi _resolve_audit_action |

### `get_export_templates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1318 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_01gtgt.py:279 | Có | 0/2 | body_template, footer_template, header_template | - | - | - | - | - |
| 3 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_02gtgt.py:289 | Có | 0/2 | body_template, footer_template, header_template | - | - | - | - | - |
| 4 | cc1_account_tax_report | Tùy chỉnh Xboss | models/account_c119_01gtgt.py:144 | Có | 0/2 | body_template, footer_template, header_template | - | - | - | - | - |
| 5 | cc1_account_tax_report | Tùy chỉnh Xboss | models/account_c119_02gtgt.py:154 | Có | 0/2 | body_template, footer_template, header_template | - | - | - | - | - |
| 6 | l10n_vn_xb_account_reports_tt99 | Tùy chỉnh Xboss | models/account_report.py:39 | Có | 0/4 | body_template, footer_template, header_template | - | - | - | - | gọi _is_balance_sheet_tt99,_is_pnl_tt99,get_circular_code |
| 7 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:551 | Có | 0/2 | body_template | - | - | - | - | - |
| 8 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:257 | Có | 0/2 | body_template, footer_template | - | - | - | - | - |
| 9 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_statement_report.py:176 | Có | 0/2 | body_template | - | - | - | - | - |
| 10 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_summary_report.py:248 | Có | 0/2 | body_template | - | - | - | - | - |
| 11 | xb_account_reports_custom | Tùy chỉnh Xboss | models/analytic_plan_balance_report.py:247 | Có | 0/2 | body_template | - | - | - | - | - |
| 12 | xb_account_reports_custom | Tùy chỉnh Xboss | models/balance_detail_report.py:359 | Có | 0/2 | body_template, footer_template | - | - | - | - | - |
| 13 | xb_account_reports_custom | Tùy chỉnh Xboss | models/contract_detail_report.py:342 | Có | 0/2 | body_template | - | - | - | - | - |
| 14 | xb_account_reports_custom | Tùy chỉnh Xboss | models/customer_account_detail_ledger_report.py:225 | Có | 0/2 | body_template | - | - | - | - | - |
| 15 | xb_account_reports_custom | Tùy chỉnh Xboss | models/partner_debt_balance_report.py:287 | Có | 0/2 | body_template | - | - | - | - | - |
| 16 | xb_account_reports_custom | Tùy chỉnh Xboss | models/partner_ledger_detail_report.py:8 | Có | 0/2 | body_template, footer_template | - | - | - | - | - |
| 17 | xb_account_reports_custom | Tùy chỉnh Xboss | models/project_balance_report.py:30 | Có | 0/2 | body_template, footer_template | - | - | - | - | - |
| 18 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_contract_report.py:332 | Có | 0/2 | body_template, footer_template | - | - | - | - | - |
| 19 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_report.py:214 | Có | 0/2 | body_template | - | - | - | - | - |
| 20 | xb_account_reports_custom | Tùy chỉnh Xboss | models/t_account_summary_report.py:362 | Có | 0/2 | body_template, footer_template | - | - | - | - | - |

### `_get_pdf_description_column_and_start_row`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_bang_tinh_phan_bo_khau_hao_tai_san_co_dinh.py:223 | Có | 0/0 | - | - | - | - | - | - |
| 2 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:23 | Có | 0/0 | - | - | - | - | - | - |
| 3 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_common.py:303 | Không | - | - | - | - | - | - | **ghi đè không super** |
| 4 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02adn_chung_tu_ghi_so.py:195 | Có | 0/0 | - | - | - | - | - | - |
| 5 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02bdn_so_dang_ky_chung_tu_ghi_so.py:177 | Có | 0/0 | - | - | - | - | - | - |
| 6 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s07adn_so_chi_tiet_quy_tien_mat.py:534 | Có | 0/0 | - | - | - | - | - | - |
| 7 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s21dn_fixed_assets_book.py:292 | Có | 0/0 | - | - | - | - | - | - |
| 8 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s23dn_fixed_asset_card.py:177 | Có | 0/0 | - | - | - | - | - | - |
| 9 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s33dn_so_theo_doi_thanh_toan_bang_ngoai_te.py:359 | Có | 0/0 | - | - | - | - | - | - |
| 10 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s34dn_so_chi_tiet_tien_vay.py:199 | Có | 0/0 | - | - | - | - | - | - |
| 11 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s51dn_so_theo_doi_chi_tiet_nguon_von_kinh_doanh.py:388 | Có | 0/0 | - | - | - | - | - | - |
| 12 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s61dn_so_theo_doi_thue_gtgt.py:255 | Có | 0/0 | - | - | - | - | - | - |
| 13 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s62dn_so_chi_tiet_thue_gtgt_duoc_hoan_lai.py:332 | Có | 0/0 | - | - | - | - | - | - |
| 14 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:596 | Có | 1/0 | - | - | - | - | - | - |
| 15 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_detail_report.py:451 | Có | 1/0 | - | - | - | - | - | - |
| 16 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:151 | Có | 1/0 | - | - | - | - | - | - |
| 17 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/overdue_debt_tracking_report.py:330 | Có | 1/0 | - | - | - | - | - | - |
| 18 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:283 | Có | 1/0 | - | - | - | - | - | gọi _partner_ledger_by_account_cc1_layout |

### `_render_xlsx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1696 | Không | - | - | - | - | - | - | gọi _prepare_xlsx_values,_write_xlsx_body,_write_xlsx_footer,_write_xlsx_header |
| 2 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_common.py:74 | Có | 2/0 | - | - | - | - | - | gọi _render_xlsx_template_based |
| 3 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:528 | Có | 0/1 | - | - | - | - | - | gọi _pl_cc1_render_xlsx |
| 4 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:557 | Có | 1/0 | - | - | - | - | - | gọi _custom_s38dn_cc1_render_xlsx |
| 5 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:363 | Có | 2/0 | - | - | - | - | - | ref l10n_vn_cc1_account_reports.cc1_trial_balance_report; gọi _render_xlsx_trial_balance_cc1 |
| 6 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:285 | Có | 1/0 | - | - | - | - | - | gọi _custom_advance_payment_liability_summary_render_xlsx |
| 7 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_statement_report.py:182 | Có | 1/0 | - | - | - | - | - | gọi _custom_counterpart_render_xlsx |
| 8 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_summary_report.py:254 | Có | 1/0 | - | - | - | - | - | gọi _custom_counterpart_summary_render_xlsx |
| 9 | xb_account_reports_custom | Tùy chỉnh Xboss | models/analytic_plan_balance_report.py:253 | Có | 1/0 | - | - | - | - | - | gọi _custom_analytic_plan_render_xlsx |
| 10 | xb_account_reports_custom | Tùy chỉnh Xboss | models/balance_detail_report.py:416 | Có | 1/0 | - | - | - | - | - | gọi _bdr_export_data,_custom_balance_detail_render_xlsx |
| 11 | xb_account_reports_custom | Tùy chỉnh Xboss | models/contract_detail_report.py:354 | Có | 1/0 | - | - | - | - | - | gọi _contract_detail_report_cc1_render_xlsx |
| 12 | xb_account_reports_custom | Tùy chỉnh Xboss | models/customer_account_detail_ledger_report.py:231 | Có | 1/0 | - | - | - | - | - | gọi _customer_account_detail_ledger_render_xlsx |
| 13 | xb_account_reports_custom | Tùy chỉnh Xboss | models/partner_debt_balance_report.py:293 | Có | 1/0 | - | - | - | - | - | gọi _custom_partner_debt_render_xlsx |
| 14 | xb_account_reports_custom | Tùy chỉnh Xboss | models/partner_ledger_detail_report.py:15 | Có | 1/0 | - | - | - | - | - | gọi _get_xlsx_report_content_for_workbook |
| 15 | xb_account_reports_custom | Tùy chỉnh Xboss | models/project_balance_report.py:291 | Có | 1/0 | - | - | - | - | - | gọi _custom_project_balance_render_xlsx |
| 16 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_contract_report.py:339 | Có | 1/0 | - | - | - | - | - | gọi _statement_contract_render_xlsx |
| 17 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_report.py:249 | Có | 1/0 | - | - | - | - | - | gọi _custom_statement_render_xlsx |
| 18 | xb_account_reports_custom | Tùy chỉnh Xboss | models/t_account_summary_report.py:369 | Có | 1/0 | - | - | - | - | - | gọi _custom_t_account_render_xlsx |

### `_prepare_wkhtmltopdf_options`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1346 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_01gtgt.py:321 | Có | 0/2 | - | - | - | - | - | - |
| 3 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_02gtgt.py:336 | Có | 0/2 | - | - | - | - | - | - |
| 4 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:22 | Có | 0/2 | data-report-header-spacing, data-report-margin-top | - | - | - | - | - |
| 5 | l10n_vn_xb_account_reports_tt99 | Tùy chỉnh Xboss | models/account_report.py:32 | Có | 0/2 | - | - | - | - | - | gọi get_circular_code |
| 6 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:274 | Có | 0/2 | - | - | - | - | - | - |
| 7 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:802 | Có | 0/2 | - | - | - | - | - | - |
| 8 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:273 | Có | 0/2 | - | - | - | - | - | - |
| 9 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_statement_report.py:394 | Có | 0/2 | - | - | - | - | - | - |
| 10 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_summary_report.py:401 | Có | 0/2 | landscape, specific_paperformat_args | - | - | - | - | - |
| 11 | xb_account_reports_custom | Tùy chỉnh Xboss | models/contract_detail_report.py:348 | Có | 0/2 | - | - | - | - | - | - |
| 12 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_report.py:427 | Có | 0/2 | data-report-header-spacing, data-report-margin-bottom, data-report-margin-top | - | - | - | - | - |
| 13 | hotfix_hrr4_account_reports | Tùy chỉnh Xboss | models/account_report.py:6 | Có | 0/3 | - | - | - | - | - | ref xb_account_reports.balance_sheet_report |

### `action_export_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1299 | Không | - | - | - | - | - | - | mở ir.actions.client |
| 2 | xb_account_reports_export_ods | Tùy chỉnh Xboss | models/account_report.py:111 | Có | 5/0 | - | - | - | - | - | gọi _get_py3o_template_file,_prepare_ods_export_action |
| 3 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_bank_book_s08dn.py:217 | Có | 2/0 | - | tạo l10n_vn.s08dn | - | - | Date From, Date To and Account/Journal are required. | gọi _bank_book_s08dn_get_wizard_values |
| 4 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_01gtgt.py:306 | Có | 2/0 | - | tạo l10n_vn.c119.01gtgt | - | - | Date From and Date To are required. | mở ir.actions.act_url; gọi _c119_01gtgt_get_wizard_values |
| 5 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_02gtgt.py:321 | Có | 2/0 | - | tạo l10n_vn.c119.02gtgt | - | - | Date From and Date To are required. | mở ir.actions.act_url; gọi _c119_02gtgt_get_wizard_values |
| 6 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/general_journal_s03adn.py:91 | Có | 2/0 | - | tạo l10n_vn.s03adn | - | - | Date From, Date To are required. | gọi _general_journal_s03adn_get_wizard_values |
| 7 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/ledger_s03bdn.py:186 | Có | 2/0 | - | tạo l10n_vn.s03bdn | - | - | Date From, Date To and Account/Journal are required. | gọi _ledger_s03bdn_get_wizard_values |
| 8 | l10n_vn_cc1_account_reports_s03a_dn | Tùy chỉnh Xboss | models/account_report.py:88 | Có | 1/0 | - | - | - | - | - | - |
| 9 | l10n_vn_xb_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:250 | Có | 2/0 | - | tạo l10n_vn.s38dn | - | - | Date From and Date To are required. | gọi _s38dn_hrr4_get_wizard_values |
| 10 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:348 | Có | 3/0 | - | - | - | - | - | ref l10n_vn_cc1_account_reports.cc1_trial_balance_report |
| 11 | l10n_vn_cc1_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:232 | Có | 2/0 | - | tạo l10n_vn.s38dn | - | - | Date From and Date To are required. | gọi _s38dn_cc1_detail_wizard_values |
| 12 | xb_account_reports_custom | Tùy chỉnh Xboss | models/balance_detail_report.py:373 | Có | 1/0 | bdr_company_ids | - | - | - | - | - |
| 13 | hotfix_hrr4_account_reports | Tùy chỉnh Xboss | models/account_report.py:49 | Có | 4/0 | - | - | - | - | - | gọi _prepare_ods_export_action |

### `_generate_columns`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:667 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_bank_book_s08dn.py:21 | Có | 0/4 | - | - | - | - | - | - |
| 3 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:65 | Có | 0/2 | - | - | - | - | - | - |
| 4 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/ledger_s03bdn.py:18 | Có | 0/6 | - | - | - | - | - | - |
| 5 | l10n_vn_cc1_account_reports_s03a_dn | Tùy chỉnh Xboss | models/account_report.py:26 | Có | 0/4 | - | - | - | - | - | gọi _s03adn_plans |
| 6 | l10n_vn_xb_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:38 | Có | 0/6 | - | - | - | - | - | - |
| 7 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:340 | Có | 1/18 | - | - | - | - | - | gọi _cc1_line_code_column_records,_cc1_period_column_records,_cc1_resolved_column_title,_cc1_statement_column_records |
| 8 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:29 | Có | 0/10 | - | - | - | - | - | - |
| 9 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:54 | Có | 2/10 | - | - | - | - | - | gọi _get_customs_columns_header_trial_balance_cc1,_trial_balance_cc1_name_column_records,_trial_balance_cc1_period_column_records |
| 10 | l10n_vn_cc1_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:38 | Có | 0/10 | - | - | - | - | - | - |
| 11 | hrr4_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:33 | Có | 2/10 | - | - | - | - | - | gọi _get_customs_columns_header_trial_balance_cc1,_trial_balance_cc1_name_column_records,_trial_balance_cc1_period_column_records |
| 12 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_summary_report.py:19 | Có | 0/10 | - | - | - | - | - | - |

### `generate_report_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:456 | Không | - | analytic_account_names, columns, columns_header, filter_options, formula_info_map, lines, partner_names, show_line_code, show_line_explanation | - | - | - | - | gọi _apply_search_filter,_format_date_string,_get_analytic_names,_get_comparison,_get_partner_names,_unfold_all_report_data_lines |
| 2 | xb_account_reports | Tùy chỉnh Xboss | models/aged_balance_report.py:417 | Có | 0/10 | aged_name_column_header, columns, columns_header, line_code_column_first, line_code_table_column, line_code_table_header | - | - | - | - | - |
| 3 | xb_account_report_filter_account | Tùy chỉnh Xboss | models/account_report.py:42 | Có | 0/5 | account_names | - | - | - | - | gọi _get_account_names |
| 4 | hotfix_xb_account_reports_11 | Tùy chỉnh Xboss | models/account_report.py:107 | Có | 0/10 | aged_name_column_header, columns, columns_header, line_code_column_first, line_code_table_column, line_code_table_header | - | - | - | - | - |
| 5 | xb_account_partner_ledger_by_project_report | Tùy chỉnh Xboss | models/account_report.py:35 | Có | 0/4 | project_names | - | - | - | - | gọi _get_project_names |
| 6 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:106 | Có | 0/4 | hide_subheaders, show_column_indexes | - | - | - | - | - |
| 7 | l10n_vn_cc1_account_reports_s03a_dn | Tùy chỉnh Xboss | models/account_report.py:81 | Có | 0/2 | export_rebuilds_lines | - | - | - | - | - |
| 8 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:135 | Có | 0/17 | cc1_name_column_header, columns, columns_header, line_code_column_first, line_code_table_column, line_code_table_header | - | - | - | - | - |
| 9 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:39 | Có | 0/3 | columns, plba_cc1 | - | - | - | - | - |
| 10 | hrr4_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:9 | Có | 0/10 | columns, partner_ref_column_first, partner_ref_table_column, partner_ref_table_header | - | - | - | - | - |
| 11 | xb_account_reports_custom | Tùy chỉnh Xboss | models/balance_detail_report.py:367 | Có | 0/2 | export_rebuilds_lines | - | - | - | - | - |

### `_prepare_pdf_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1330 | Không | - | - | - | - | 2 | - | gọi _clean_content_html_for_pdf |
| 2 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:197 | Có | 0/2 | print_title | - | - | - | - | - |
| 3 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:214 | Có | 0/4 | body_html, report_title | - | - | - | - | gọi _pl_cc1_pdf_remove_statement_subheader_th |
| 4 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:618 | Có | 0/3 | is_s07dn_cc1 | - | - | - | - | - |
| 5 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:264 | Có | 0/5 | - | - | - | - | - | - |
| 6 | xb_account_reports_custom | Tùy chỉnh Xboss | models/partner_ledger_detail_report.py:31 | Có | 0/6 | - | - | - | - | - | - |
| 7 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_contract_report.py:307 | Có | 0/2 | current_date, current_date_time, current_time, formatted_date_from, formatted_date_to, label_from_date, label_page, label_title, label_to | - | - | - | - | - |
| 8 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_report.py:240 | Có | 0/2 | - | - | - | - | - | gọi _get_statement_report_pdf_column_widths |
| 9 | xb_account_reports_custom | Tùy chỉnh Xboss | models/t_account_summary_report.py:333 | Có | 0/17 | - | - | - | - | - | gọi _get_account_label,_get_init_balance |

### `render_xlsx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1720 | Không | - | - | - | - | - | - | gọi _render_xlsx |
| 2 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_common.py:45 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _render_xlsx,_render_xlsx_from_template |
| 3 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s23dn_fixed_asset_card.py:371 | Có | 0/6 | - | - | - | - | - | gọi _get_ods_template_path_s23dn,_prepare_ods_data_s23dn |
| 4 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:679 | Có | 0/61 | - | - | - | - | - | nuốt lỗi |
| 5 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:45 | Có | 2/0 | - | - | - | - | - | gọi _get_xlsx_template_s07dn_cc1,_render_xlsx_from_template_s07dn_cc1 |
| 6 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_detail_report.py:102 | Có | 2/0 | - | - | - | - | - | gọi _get_xlsx_template_invoice_payment_detail,_render_xlsx_from_template_invoice_payment_detail |
| 7 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:54 | Có | 2/0 | - | - | - | - | - | gọi _get_xlsx_template_invoice_payment_fx_difference,_render_xlsx_from_template_invoice_payment_fx_difference |
| 8 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/overdue_debt_tracking_report.py:246 | Có | 2/0 | - | - | - | - | - | gọi _get_xlsx_template_overdue_debt_tracking,_render_xlsx_from_template_overdue_debt_tracking |
| 9 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:61 | Có | 2/0 | - | - | - | - | - | gọi _get_xlsx_template_partner_ledger_by_account,get_xlsx_template_path |

### `_build_custom_line_columns`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1148 | Không | - | column['key'] | - | - | - | - | gọi _format_value,_get_line_column_css_class,_update_comparison_percent_column |
| 2 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_cc1_format.py:8 | Có | 0/4 | - | - | - | - | - | - |
| 3 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_column_cc1.py:20 | Có | 0/3 | - | - | - | - | - | - |
| 4 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:31 | Có | 0/6 | - | - | - | - | - | gọi _format_value |
| 5 | xb_account_reports_custom | Tùy chỉnh Xboss | models/balance_detail_report.py:257 | Có | 0/2 | - | - | - | - | - | - |
| 6 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_contract_report.py:88 | Có | 0/2 | - | - | - | - | - | - |
| 7 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_report.py:63 | Có | 0/2 | - | - | - | - | - | - |

### `_process_excel_for_pdf`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:304 | Có | 1/0 | - | - | - | - | - | - |
| 2 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_common.py:315 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _bold_table_headers,_get_pdf_description_column_and_start_row |
| 3 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:601 | Có | 0/8 | - | - | - | - | - | gọi _s07dn_cc1_estimate_row_height |
| 4 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_detail_report.py:456 | Có | 0/18 | - | - | - | - | - | - |
| 5 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:156 | Có | 0/16 | - | - | - | - | - | - |
| 6 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/overdue_debt_tracking_report.py:335 | Có | 0/16 | - | - | - | - | - | - |
| 7 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:340 | Có | 0/7 | - | - | - | - | - | gọi _partner_ledger_by_account_cc1_layout,_partner_ledger_by_account_fit_rows |

### `_render_pdf`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1364 | Không | - | - | - | - | - | - | gọi _prepare_pdf_context,_prepare_wkhtmltopdf_options,get_export_templates |
| 2 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_common.py:280 | Có | 4/1 | - | - | - | - | - | gọi _process_excel_for_pdf,render_xlsx |
| 3 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s23dn_fixed_asset_card.py:407 | Có | 0/4 | - | - | - | - | - | gọi _get_ods_template_path_s23dn,_prepare_ods_data_s23dn |
| 4 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:897 | Có | 0/2 | - | - | - | - | - | gọi _profit_and_loss_cc1_prepare_excel_for_pdf,render_xlsx |
| 5 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:80 | Có | 1/0 | - | - | - | - | - | - |
| 6 | xb_account_reports_custom | Tùy chỉnh Xboss | models/balance_detail_report.py:390 | Có | 0/9 | - | - | - | - | - | gọi _bdr_export_data,_prepare_pdf_context,_prepare_wkhtmltopdf_options,get_export_templates |
| 7 | xb_account_reports_custom | Tùy chỉnh Xboss | models/partner_ledger_detail_report.py:21 | Có | 1/0 | - | - | - | - | - | gọi _get_report_data_from_options |

### `_format_value`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1101 | Không | - | - | - | - | - | - | gọi _get_rounding_unit_scale |
| 2 | xb_account_report_format_zero_dash_currency | Tùy chỉnh Xboss | models/account_report.py:9 | Có | 0/3 | - | - | - | - | - | gọi _get_rounding_unit_scale |
| 3 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/general_journal_s03adn.py:66 | Có | 1/0 | - | - | - | - | - | - |
| 4 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:191 | Có | 0/1 | - | - | - | - | - | - |
| 5 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_summary_report.py:381 | Có | 1/0 | - | - | - | - | - | gọi _get_rounding_unit_scale |
| 6 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_contract_report.py:55 | Có | 0/3 | - | - | - | - | - | gọi _get_rounding_unit_scale |

### `_get_py3o_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_export_ods | Tùy chỉnh Xboss | models/account_report.py:201 | Không | - | - | - | - | - | - | gọi _prepare_py3o_options |
| 2 | xb_account_report_filter_account_tag | Tùy chỉnh Xboss | models/account_report.py:97 | Có | 0/3 | report_data, report_lines | - | - | - | - | - |
| 3 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:115 | Có | 2/21 | - | - | - | - | This report only supports comparison. | - |
| 4 | l10n_vn_xb_account_reports_tt99 | Tùy chỉnh Xboss | models/account_report.py:62 | Có | 2/0 | - | - | - | - | This report only supports comparison. | gọi _is_balance_sheet_tt99 |
| 5 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_cc1_format.py:32 | Có | 3/0 | - | - | - | - | This report only supports comparison. | ref l10n_vn_cc1_account_reports.balance_sheet_c200_report_cc1 |
| 6 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:547 | Có | 0/4 | current_date_time | - | - | - | - | gọi _parse_line_id |

### `_build_domain_from_options`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:998 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_report_filter_account | Tùy chỉnh Xboss | models/account_report.py:37 | Có | 0/1 | - | - | - | - | - | gọi _get_options_account_id_domain |
| 3 | xb_account_reports_report_off | Tùy chỉnh Xboss | models/account_report.py:18 | Có | 0/2 | - | - | - | - | - | - |
| 4 | xb_account_partner_ledger_by_project_report | Tùy chỉnh Xboss | models/account_report.py:30 | Có | 0/1 | - | - | - | - | - | gọi _get_options_project_id_domain |
| 5 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:71 | Có | 0/2 | - | - | - | - | - | gọi _get_dates_period |

### `get_control_panel_buttons`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:75 | Không | - | - | - | - | - | - | gọi _get_supported_printing_formats |
| 2 | xb_account_reports_export_ods | Tùy chỉnh Xboss | models/account_report.py:45 | Có | 0/6 | - | - | - | - | - | gọi _get_py3o_template_file |
| 3 | l10n_vn_cc1_account_reports_s03a_dn | Tùy chỉnh Xboss | models/account_report.py:59 | Có | 0/2 | - | - | - | - | - | - |
| 4 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:330 | Có | 0/3 | - | - | - | - | - | ref l10n_vn_cc1_account_reports.cc1_trial_balance_report |
| 5 | hotfix_hrr4_account_reports | Tùy chỉnh Xboss | models/account_report.py:18 | Có | 0/4 | - | - | - | - | - | gọi _get_py3o_template_file |

### `_create_hierarchy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/trial_balance_report.py:466 | Không | - | action_dict, column.get('key'), id, level, parent_id | - | - | - | - | gọi _build_custom_line_columns,_build_domain_from_options,_build_parent_line_id,_get_generic_line_id,_get_journal_items_action_dict,_parse_line_id |
| 2 | hotfix_xb_account_reports_6 | Tùy chỉnh Xboss | models/trial_balance_report.py:31 | Không | - | column.get('key'), id, level, parent_id | - | - | - | - | **ghi đè không super**; gọi _build_custom_line_columns,_build_parent_line_id,_get_generic_line_id,_parse_line_id,_trial_balance_hierarchy_should_netoff |
| 3 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:139 | Có | 0/8 | credit_key, debit_key | - | - | - | - | ref l10n_vn_cc1_account_reports.cc1_trial_balance_report; gọi _build_custom_line_columns,_parse_line_id,_trial_balance_cc1_account_group_code,_trial_balance_cc1_account_name_column_keys,_trial_balance |
| 4 | hotfix_l10n_vn_cc1_account_reports_3 | Tùy chỉnh Xboss | models/account_report.py:89 | Có | 0/10 | credit_key, debit_key | - | - | - | - | ref l10n_vn_cc1_account_reports.cc1_trial_balance_report; gọi _build_custom_line_columns,_parse_line_id,_trial_balance_cc1_account_name_column_keys,_trial_balance_cc1_netoff_parent_partners |

### `_get_analytic_plan_label_map`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/contract_detail_report.py:20 | Không | - | column.expression_label | - | - | - | - | - |
| 2 | xb_account_reports_custom | Tùy chỉnh Xboss | models/customer_account_detail_ledger_report.py:16 | Không | - | column.expression_label | - | - | - | - | **ghi đè không super** |
| 3 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_contract_report.py:15 | Không | - | column.expression_label | - | - | - | - | **ghi đè không super** |
| 4 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_report.py:28 | Không | - | column.expression_label | - | - | - | - | **ghi đè không super** |

### `_get_customs_lines_trial_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/trial_balance_report.py:36 | Không | - | end_balance_credit, end_balance_debit, initial_balance_credit, initial_balance_debit | - | - | - | - | gọi _create_hierarchy,_filter_trial_balance_results,_get_customs_lines_trial_balance_ending,_get_customs_lines_trial_balance_in_period,_get_customs_lines_trial_balance_initial,_merge_data |
| 2 | xb_account_report_filter_account_tag | Tùy chỉnh Xboss | models/account_report.py:83 | Có | 0/3 | - | - | - | - | - | gọi _apply_account_level_tag_filter |
| 3 | hrr4_frm | Tùy chỉnh Xboss | models/trial_balance_report.py:8 | Có | 0/2 | formatted_value | - | - | - | - | - |
| 4 | hotfix_l10n_vn_cc1_account_reports_3 | Tùy chỉnh Xboss | models/account_report.py:11 | Có | 1/16 | end_balance_credit, end_balance_debit, initial_balance_credit, initial_balance_debit | - | - | - | - | ref l10n_vn_cc1_account_reports.cc1_trial_balance_report; gọi _create_hierarchy,_filter_trial_balance_results,_get_customs_lines_trial_balance_ending,_get_customs_lines_trial_balance_in_period,_get_cu |

### `get_export_filename`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1325 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_02gtgt.py:297 | Có | 1/0 | - | - | - | - | - | - |
| 3 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:56 | Có | 1/0 | - | - | - | - | - | gọi _normalize_search_text |
| 4 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:279 | Có | 1/0 | - | - | - | - | - | gọi _normalize_search_text |

### `_filter_trial_balance_results`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/trial_balance_report.py:118 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:109 | Có | 0/5 | _cc1_hierarchy_placeholder | - | - | - | - | ref l10n_vn_cc1_account_reports.cc1_trial_balance_report |
| 3 | hotfix_l10n_vn_cc1_account_reports_3 | Tùy chỉnh Xboss | models/account_report.py:68 | Không | - | _cc1_hierarchy_placeholder | - | - | - | - | **ghi đè không super**; ref l10n_vn_cc1_account_reports.cc1_trial_balance_report |

### `_get_report_columns_for_excel`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1393 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_reports | Tùy chỉnh Xboss | models/aged_balance_report.py:435 | Có | 0/2 | - | - | - | - | - | - |
| 3 | hotfix_xb_account_reports_11 | Tùy chỉnh Xboss | models/account_report.py:124 | Có | 0/2 | - | - | - | - | - | - |

### `_parse_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/contract_detail_report.py:27 | Không | - | column | - | - | - | - | gọi _get_analytic_plan_label_map |
| 2 | xb_account_reports_custom | Tùy chỉnh Xboss | models/customer_account_detail_ledger_report.py:24 | Không | - | column | - | - | - | - | **ghi đè không super**; gọi _get_analytic_plan_label_map |
| 3 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_contract_report.py:23 | Không | - | column | - | - | - | - | **ghi đè không super**; gọi _get_analytic_plan_label_map |

### `_prepare_customs_line_trial_balance_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/trial_balance_report.py:293 | Không | - | action_dict | - | - | 1 | - | gọi _build_custom_line_columns,_build_domain_from_options,_get_journal_items_action_dict |
| 2 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:120 | Có | 3/3 | _cc1_hierarchy_placeholder, account_name, name | - | - | - | - | gọi _trial_balance_cc1_account_name_column_keys |
| 3 | hotfix_l10n_vn_cc1_account_reports_3 | Tùy chỉnh Xboss | models/account_report.py:83 | Có | 0/2 | _cc1_hierarchy_placeholder | - | - | - | - | - |

### `_prepare_xlsx_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1422 | Không | - | - | - | - | - | - | gọi _get_report_columns_for_excel,_get_xlsx_font_name |
| 2 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:203 | Có | 0/2 | print_title | - | - | - | - | - |
| 3 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:451 | Có | 0/2 | - | - | - | - | - | - |

### `_write_xlsx_header`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1521 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:33 | Có | 0/3 | - | - | - | - | - | gọi get_circular_code |
| 3 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:497 | Có | 0/0 | - | - | - | - | - | - |

### `get_circular_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1315 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:12 | Có | 0/2 | - | - | - | - | - | - |
| 3 | l10n_vn_xb_account_reports_tt99 | Tùy chỉnh Xboss | models/account_report.py:16 | Có | 3/0 | - | - | - | - | - | - |

### `_build_aged_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/aged_balance_report.py:171 | Không | - | line_code, partner_id, partner_name, period0, period1, period2, period3, period4, period5, total | - | - | - | - | gọi _build_aged_total_line_columns,_build_custom_line_columns |
| 2 | hotfix_xb_account_reports_11 | Tùy chỉnh Xboss | models/account_report.py:40 | Có | 0/10 | period, total | - | - | - | - | gọi _build_custom_line_columns,_set_aged_customer_id |

### `_general_journal_s03adn_get_wizard_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/general_journal_s03adn.py:110 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_cc1_account_reports_s03a_dn | Tùy chỉnh Xboss | models/account_report.py:96 | Có | 0/2 | analytic_plan_ids, include_analytic_distribution, s03adn_pdf_template | - | - | - | - | - |

### `_get_available_reports`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:163 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:97 | Có | 2/5 | - | - | - | - | - | - |

### `_get_customs_columns_header_trial_balance_cc1`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:31 | Không | - | - | - | - | - | - | gọi _trial_balance_cc1_period_column_records |
| 2 | hrr4_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:8 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _trial_balance_cc1_period_column_records |

### `_get_customs_expanded_lines_aged_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/aged_balance_report.py:291 | Không | - | - | - | 1 | - | - | ref account.view_move_form,account.view_move_form; gọi _build_aged_period_table_cte,_build_aged_periods,_build_custom_line_columns,_build_period_query_select,_get_sql |
| 2 | hotfix_xb_account_reports_11 | Tùy chỉnh Xboss | models/account_report.py:98 | Có | 0/2 | - | - | - | - | - | - |

### `_get_customs_expanded_lines_partner_ledger`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/partner_ledger_report.py:102 | Không | - | - | - | - | - | - | gọi _format_value,_get_line_column_css_class,_get_partner_ledger_initial_balance,_get_partner_ledger_strict_date |
| 2 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/partner_ledger_report.py:10 | Có | 0/2 | - | - | - | - | - | gọi _get_partner_ledger_incurrence |

### `_get_customs_expanded_lines_statement_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_contract_report.py:302 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_report.py:210 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_customs_lines_advance_payment_liability_summary`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:23 | Không | - | - | - | - | - | - | gọi _advance_payment_liability_summary_get_account_ids,_advance_payment_liability_summary_opening_map,_advance_payment_liability_summary_period_map,_advance_payment_liability_summary_split_balance,_bu |
| 2 | hotfix_l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:9 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _advance_payment_liability_summary_get_account_ids,_advance_payment_liability_summary_opening_map,_advance_payment_liability_summary_period_map,_advance_payment_liability_s |

### `_get_customs_lines_general_ledger`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/general_ledger_report.py:10 | Không | - | - | - | 1 | - | - | gọi _get_sql,_prepare_customs_line_general_ledger_vals |
| 2 | xb_account_report_filter_account_tag | Tùy chỉnh Xboss | models/account_report.py:90 | Có | 0/3 | - | - | - | - | - | gọi _apply_account_level_tag_filter |

### `_get_supported_printing_formats`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:86 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_reports_export_ods | Tùy chỉnh Xboss | models/account_report.py:38 | Có | 1/2 | - | - | - | - | - | gọi _get_py3o_template_file |

### `_get_xlsx_font_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1419 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:446 | Có | 1/0 | - | - | - | - | - | - |

### `_get_xlsx_template_partner_ledger_by_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:263 | Không | - | - | - | - | - | - | - |
| 2 | hrr4_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:37 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_partner_ledger_by_account_cc1_layout`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:34 | Không | - | - | - | - | - | - | - |
| 2 | hrr4_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:41 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_pl_cc1_period_label`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:164 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_l10n_vn_cc1_account_reports_2 | Tùy chỉnh Xboss | models/account_report.py:15 | Có | 0/0 | - | - | - | - | - | gọi _pl_cc1_normalize_period |

### `_pl_cc1_render_xlsx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:533 | Không | - | - | - | - | - | - | gọi _prepare_xlsx_values |
| 2 | hotfix_l10n_vn_cc1_account_reports_2 | Tùy chỉnh Xboss | models/account_report.py:18 | Có | 2/0 | - | - | - | - | - | gọi _pl_cc1_normalize_period |

### `_prepare_ods_export_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_export_ods | Tùy chỉnh Xboss | models/account_report.py:96 | Không | - | - | - | - | - | Filter options are required to export ODS. | - |
| 2 | hotfix_hrr4_account_reports | Tùy chỉnh Xboss | models/account_report.py:67 | Có | 0/2 | - | - | - | - | - | - |

### `_prepare_trial_balance_line_total`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/trial_balance_report.py:323 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns |
| 2 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:321 | Có | 0/2 | - | - | - | - | - | gọi _trial_balance_cc1_account_name_column_keys |

### `_render_xlsx_from_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:273 | Có | 0/1 | - | - | - | - | - | - |
| 2 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_common.py:117 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _bold_table_headers,_write_xlsx_footer_signatures |

### `_s03adn_build_customs_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/general_journal_s03adn.py:24 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns |
| 2 | l10n_vn_cc1_account_reports_s03a_dn | Tùy chỉnh Xboss | models/account_report.py:42 | Có | 0/3 | columns | - | - | - | - | gọi _build_custom_line_columns,_format_value |

### `_trial_balance_cc1_netoff_parent_partners`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:232 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns,_get_initial_balance_option,_parse_line_id,_trial_balance_cc1_partner_balances |
| 2 | hotfix_l10n_vn_cc1_account_reports_3 | Tùy chỉnh Xboss | models/account_report.py:155 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _build_custom_line_columns,_get_initial_balance_option,_parse_line_id,_trial_balance_cc1_partner_balances |

### `_trial_balance_cc1_partner_balances`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:208 | Không | - | - | - | 1 | - | - | gọi _get_sql |
| 2 | hotfix_l10n_vn_cc1_account_reports_3 | Tùy chỉnh Xboss | models/account_report.py:131 | Không | - | - | - | 1 | - | - | **ghi đè không super**; gọi _get_sql |

### `_update_current_report_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:208 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_reports_filter_apply | Tùy chỉnh Xboss | models/account_report.py:10 | Có | 0/2 | - | - | - | - | - | - |

### `_write_xlsx_body`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1530 | Không | - | - | - | - | - | - | gọi _get_line_name_width_default |
| 2 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:503 | Có | 1/2 | - | - | - | - | - | - |

### `_write_xlsx_footer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1661 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:422 | Có | 1/0 | - | - | - | - | - | - |

### `_write_xlsx_footer_signatures`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:342 | Có | 0/8 | - | - | - | - | - | gọi _ccdc_wrapped_line_count,_ccdc_xlsx_labels |
| 2 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_common.py:228 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `get_xlsx_template_path`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:55 | Không | - | - | - | - | - | - | - |
| 2 | hrr4_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:27 | Có | 0/2 | - | - | - | - | - | - |

### `open_line_action`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:955 | Không | - | params | - | - | 2 | - | gọi _resolve_audit_action |
| 2 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_summary_report.py:205 | Có | 2/0 | - | - | - | - | - | - |

### `_advance_payment_liability_summary_aggregate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:169 | Không | - | - | - | 1 | - | - | - |

### `_advance_payment_liability_summary_get_account_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:144 | Không | - | - | - | - | - | - | gọi _get_accounts_with_children |

### `_advance_payment_liability_summary_opening_map`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:154 | Không | - | - | - | - | - | - | gọi _advance_payment_liability_summary_aggregate,_get_partner_ledger_initial_balance_options,_get_sql |

### `_advance_payment_liability_summary_period_map`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:165 | Không | - | - | - | - | - | - | gọi _advance_payment_liability_summary_aggregate,_get_sql |

### `_advance_payment_liability_summary_split_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:189 | Không | - | - | - | - | - | - | - |

### `_apply_account_level_tag_filter`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_report_filter_account_tag | Tùy chỉnh Xboss | models/account_report.py:30 | Không | - | - | - | - | - | - | gọi _safe_parse_line_id |

### `_apply_comparison_percent_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1217 | Không | - | - | - | - | - | - | gọi _format_value |

### `_apply_search_filter`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:544 | Không | - | - | - | - | - | - | gọi _normalize_search_text,_search_token_matches |

### `_bank_book_s08dn_get_wizard_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_bank_book_s08dn.py:236 | Không | - | - | - | - | - | - | - |

### `_bdr_export_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/balance_detail_report.py:380 | Không | - | - | - | - | - | - | - |

### `_bold_invoice_payment_detail_xlsx_row`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_detail_report.py:444 | Không | - | - | - | - | - | - | - |

### `_bold_invoice_payment_fx_difference_xlsx_row`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:144 | Không | - | - | - | - | - | - | - |

### `_bold_overdue_debt_tracking_xlsx_row`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/overdue_debt_tracking_report.py:323 | Không | - | - | - | - | - | - | - |

### `_bold_table_headers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_common.py:208 | Không | - | - | - | - | - | - | - |

### `_build_aged_period_table_cte`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/aged_balance_report.py:132 | Không | - | - | - | - | - | - | - |

### `_build_aged_periods`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/aged_balance_report.py:96 | Không | - | - | - | - | - | - | - |

### `_build_aged_total_line_columns`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/aged_balance_report.py:252 | Không | - | column['key'] | - | - | - | - | gọi _format_value,_get_line_column_css_class |

### `_build_line_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/trial_balance_report.py:394 | Không | - | - | - | - | - | - | - |

### `_build_parent_line_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/trial_balance_report.py:448 | Không | - | - | - | - | - | - | gọi _build_line_id |

### `_build_period_query_select`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/aged_balance_report.py:152 | Không | - | - | - | - | - | - | - |

### `_c119_01gtgt_build_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_01gtgt.py:120 | Không | - | - | - | - | - | - | gọi _c119_01gtgt_prepare_summary_line |

### `_c119_01gtgt_cc1_build_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_tax_report | Tùy chỉnh Xboss | models/account_c119_01gtgt.py:84 | Không | - | accounting_date, customer, goods, id, invoice_form, invoice_no, note, sequence, serial_no, tax_id, taxes, untaxed_amount | - | - | - | - | gọi _c119_01gtgt_prepare_summary_line |

### `_c119_01gtgt_cc1_get_export_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_tax_report | Tùy chỉnh Xboss | models/account_c119_01gtgt.py:152 | Không | - | - | - | - | - | - | - |

### `_c119_01gtgt_cc1_normalize_row`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_tax_report | Tùy chỉnh Xboss | models/account_c119_01gtgt.py:69 | Không | - | - | - | - | - | - | - |

### `_c119_01gtgt_get_export_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_01gtgt.py:287 | Không | - | - | - | - | - | - | - |

### `_c119_01gtgt_get_wizard_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_01gtgt.py:328 | Không | - | - | - | - | - | - | - |

### `_c119_01gtgt_prepare_summary_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_01gtgt.py:216 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns |

### `_c119_02gtgt_build_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_02gtgt.py:135 | Không | - | - | - | - | - | - | gọi _c119_02gtgt_prepare_summary_line |

### `_c119_02gtgt_cc1_build_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_tax_report | Tùy chỉnh Xboss | models/account_c119_02gtgt.py:89 | Không | - | accounting_date, goods, id, invoice_form, invoice_no, note, sequence, serial_no, tax_id, tax_rate, taxes, untaxed_amount, vendor | - | - | - | - | gọi _c119_02gtgt_prepare_summary_line |

### `_c119_02gtgt_cc1_get_export_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_tax_report | Tùy chỉnh Xboss | models/account_c119_02gtgt.py:168 | Không | - | - | - | - | - | - | - |

### `_c119_02gtgt_cc1_normalize_row`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_tax_report | Tùy chỉnh Xboss | models/account_c119_02gtgt.py:64 | Không | - | - | - | - | - | - | - |

### `_c119_02gtgt_get_export_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_02gtgt.py:302 | Không | - | - | - | - | - | - | - |

### `_c119_02gtgt_get_wizard_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_02gtgt.py:343 | Không | - | - | - | - | - | - | - |

### `_c119_02gtgt_normalize_row`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_02gtgt.py:101 | Không | - | - | - | - | - | - | - |

### `_c119_02gtgt_prepare_summary_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_02gtgt.py:226 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns |

### `_calculate_allocation_ccdc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:134 | Không | - | - | - | - | - | - | gọi _ccdc_board_lines |

### `_calculate_annual_depreciation_s23dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s23dn_fixed_asset_card.py:196 | Không | - | - | - | - | - | - | - |

### `_cc1_line_code_column_records`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:318 | Không | - | - | - | - | - | - | - |

### `_cc1_period_column_records`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:324 | Không | - | - | - | - | - | - | gọi _cc1_line_code_column_records,_cc1_statement_column_records |

### `_cc1_resolved_column_title`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:107 | Không | - | - | - | - | - | - | - |

### `_cc1_statement_column_records`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:321 | Không | - | - | - | - | - | - | - |

### `_ccdc_analytic_codes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:122 | Không | - | - | - | - | - | - | - |

### `_ccdc_board_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:129 | Không | - | - | - | - | - | - | - |

### `_ccdc_fit_xlsx_row_height`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:331 | Không | - | - | - | - | - | - | gọi _ccdc_wrapped_line_count |

### `_ccdc_monthly_build_asset_row`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_monthly_allocation_report.py:399 | Không | - | - | - | - | - | - | gọi _ccdc_monthly_category_accounts,_ccdc_monthly_invoice_info,_ccdc_monthly_job_expense_codes,_ccdc_monthly_posted_depreciation_lines |

### `_ccdc_monthly_category_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_monthly_allocation_report.py:383 | Không | - | - | - | - | - | - | - |

### `_ccdc_monthly_department_analytic`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_monthly_allocation_report.py:286 | Không | - | - | - | - | - | - | nuốt lỗi |

### `_ccdc_monthly_department_group_key`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_monthly_allocation_report.py:277 | Không | - | - | - | - | - | - | - |

### `_ccdc_monthly_dept_subtotal_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_monthly_allocation_report.py:197 | Không | - | - | - | - | - | - | - |

### `_ccdc_monthly_invoice_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_monthly_allocation_report.py:336 | Không | - | - | - | - | - | - | - |

### `_ccdc_monthly_job_expense_codes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_monthly_allocation_report.py:347 | Không | - | - | - | - | - | - | nuốt lỗi |

### `_ccdc_monthly_posted_depreciation_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_monthly_allocation_report.py:331 | Không | - | - | - | - | - | - | - |

### `_ccdc_monthly_sum_row_dicts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_monthly_allocation_report.py:251 | Không | - | - | - | - | - | - | - |

### `_ccdc_monthly_total_line_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_monthly_allocation_report.py:224 | Không | - | - | - | - | - | - | - |

### `_ccdc_wrap_text_xlsx_cell`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:293 | Không | - | - | - | - | - | - | - |

### `_ccdc_wrapped_line_count`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:314 | Không | - | - | - | - | - | - | - |

### `_ccdc_xlsx_labels`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:256 | Không | - | - | - | - | - | - | - |

### `_ccdc_yearly_build_asset_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_yearly_allocation_report.py:230 | Không | - | - | - | - | - | - | gọi _ccdc_yearly_job_expense_codes,_ccdc_yearly_posted_depreciation_lines |

### `_ccdc_yearly_department_analytic`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_yearly_allocation_report.py:180 | Không | - | - | - | - | - | - | nuốt lỗi |

### `_ccdc_yearly_department_group_key`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_yearly_allocation_report.py:171 | Không | - | - | - | - | - | - | - |

### `_ccdc_yearly_job_expense_codes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_yearly_allocation_report.py:297 | Không | - | - | - | - | - | - | nuốt lỗi |

### `_ccdc_yearly_posted_depreciation_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_yearly_allocation_report.py:225 | Không | - | - | - | - | - | - | - |

### `_ccdc_yearly_sum_details`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_yearly_allocation_report.py:332 | Không | - | - | - | - | - | - | - |

### `_ccdc_yearly_total_line_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_yearly_allocation_report.py:360 | Không | - | - | - | - | - | - | - |

### `_clean_content_html_for_pdf`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1357 | Không | - | name | - | - | - | - | - |

### `_compute_default_availability_condition`
Decorator: `api.depends('root_report_id', 'country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:165 | Không | - | availability_condition | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('name', 'country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:286 | Không | - | - | - | - | - | - | - |

### `_compute_report_option_filter`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:145 | Không | - | - | - | - | - | - | - |

### `_compute_use_sections`
Decorator: `api.depends('section_report_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:173 | Không | - | use_sections | - | - | - | - | - |

### `_contract_detail_report_cc1_render_xlsx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/contract_detail_report.py:359 | Không | - | - | - | - | - | - | - |

### `_counterpart_statement_build_customs_lines_one_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_statement_report.py:64 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns,_counterpart_statement_get_period_lines,_counterpart_statement_prepare_summary_line |

### `_counterpart_statement_format_date_dmy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_statement_report.py:188 | Không | - | - | - | - | - | - | - |

### `_counterpart_statement_get_export_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_statement_report.py:210 | Không | - | - | - | - | - | - | gọi _counterpart_statement_get_period_text |

### `_counterpart_statement_get_period_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_statement_report.py:133 | Không | - | - | - | - | - | - | gọi _build_domain_from_options |

### `_counterpart_statement_get_period_text`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_statement_report.py:197 | Không | - | - | - | - | - | - | gọi _counterpart_statement_format_date_dmy |

### `_counterpart_statement_get_xlsx_cell_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_statement_report.py:227 | Không | - | - | - | - | - | - | - |

### `_counterpart_statement_prepare_summary_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_statement_report.py:147 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns |

### `_counterpart_summary_s38dn_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_summary_report.py:214 | Không | - | - | - | - | 1 | - | ref l10n_vn_xb_account_reports_s38_dn.s38dn_report,l10n_vn_cc1_account_reports_s38_dn.s38dn_col_partner_name,l10n_vn_xb_account_reports_s38_dn.s38dn_client_action; mở ir.actions.client; gọi init_filte |

### `_custom_advance_payment_liability_summary_render_xlsx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:290 | Không | - | - | - | - | - | - | - |

### `_custom_analytic_plan_render_xlsx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/analytic_plan_balance_report.py:258 | Không | - | - | - | - | - | - | - |

### `_custom_balance_detail_render_xlsx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/balance_detail_report.py:421 | Không | - | - | - | - | - | - | mở ir.actions.act_url; gọi _get_lines |

### `_custom_counterpart_render_xlsx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_statement_report.py:233 | Không | - | - | - | - | - | - | gọi _counterpart_statement_format_date_dmy,_counterpart_statement_get_export_context,_counterpart_statement_get_xlsx_cell_value |

### `_custom_counterpart_summary_render_xlsx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_summary_report.py:260 | Không | - | - | - | - | - | - | - |

### `_custom_partner_debt_render_xlsx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/partner_debt_balance_report.py:298 | Không | - | - | - | - | - | - | - |

### `_custom_project_balance_render_xlsx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/project_balance_report.py:296 | Không | - | - | - | - | - | - | - |

### `_custom_s38dn_cc1_render_xlsx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:598 | Không | - | - | - | - | - | - | gọi _s38dn_cc1_format_date_dmy,_s38dn_cc1_get_export_context,_s38dn_cc1_get_xlsx_cell_value,_s38dn_cc1_get_xlsx_detail_columns |

### `_custom_statement_render_xlsx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_report.py:254 | Không | - | - | - | - | - | - | - |

### `_custom_t_account_render_xlsx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/t_account_summary_report.py:374 | Không | - | - | - | - | - | - | gọi _get_account_label |

### `_customer_account_detail_ledger_render_xlsx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/customer_account_detail_ledger_report.py:236 | Không | - | - | - | - | - | - | gọi _get_sql |

### `_fill_xlsx_header_info_overdue_debt_tracking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/overdue_debt_tracking_report.py:285 | Không | - | - | - | - | - | - | - |

### `_format_custom_column`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_common.py:25 | Không | - | - | - | - | - | - | - |

### `_format_date_string`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:353 | Không | - | - | - | - | - | - | - |

### `_format_pnl_columns`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:84 | Không | - | - | - | - | - | - | - |

### `_get_account_label`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/t_account_summary_report.py:329 | Không | - | - | - | - | - | - | - |

### `_get_account_names`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_report_filter_account | Tùy chỉnh Xboss | models/account_report.py:51 | Không | - | - | - | - | - | - | - |

### `_get_account_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:247 | Không | - | - | - | - | - | - | - |

### `_get_accounts_with_children`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:128 | Không | - | - | - | - | - | - | - |

### `_get_analytic_names`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:656 | Không | - | - | - | - | - | - | - |

### `_get_audit_action_dict`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:893 | Không | - | - | - | - | - | - | gọi _get_journal_items_action_dict,_resolve_audit_action |

### `_get_btpbkh_tscd_asset_account_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_bang_tinh_phan_bo_khau_hao_tai_san_co_dinh.py:10 | Không | - | - | - | - | - | - | - |

### `_get_btpbkh_tscd_depreciation_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_bang_tinh_phan_bo_khau_hao_tai_san_co_dinh.py:18 | Không | - | - | - | - | - | - | - |

### `_get_comparison`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:377 | Không | - | - | - | - | - | - | gọi _format_date_string |

### `_get_comparison_option`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1293 | Không | - | - | - | - | - | - | - |

### `_get_copied_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:273 | Không | - | - | - | - | - | - | - |

### `_get_customs_columns_header_partner_ledger_by_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:49 | Không | - | - | - | - | - | - | gọi _partner_ledger_by_account_cc1_layout |

### `_get_customs_columns_header_trial_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/trial_balance_report.py:16 | Không | - | - | - | - | - | - | - |

### `_get_customs_expanded_lines`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:813 | Không | - | - | - | - | - | - | - |

### `_get_customs_expanded_lines_account_counterpart_statement_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_statement_report.py:173 | Không | - | - | - | - | - | - | - |

### `_get_customs_expanded_lines_account_counterpart_summary_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_summary_report.py:201 | Không | - | - | - | - | - | - | - |

### `_get_customs_expanded_lines_advance_payment_liability_summary`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/advance_payment_liability_summary_report.py:196 | Không | - | - | - | - | - | - | - |

### `_get_customs_expanded_lines_aged_payable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/aged_balance_report.py:288 | Không | - | - | - | - | - | - | gọi _get_customs_expanded_lines_aged_balance |

### `_get_customs_expanded_lines_aged_receivable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/aged_balance_report.py:285 | Không | - | - | - | - | - | - | gọi _get_customs_expanded_lines_aged_balance |

### `_get_customs_expanded_lines_analytic_plan_balance_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/analytic_plan_balance_report.py:244 | Không | - | - | - | - | - | - | - |

### `_get_customs_expanded_lines_balance_detail_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/balance_detail_report.py:291 | Không | - | - | - | - | - | - | - |

### `_get_customs_expanded_lines_contract_detail_report_cc1`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/contract_detail_report.py:339 | Không | - | - | - | - | - | - | - |

### `_get_customs_expanded_lines_customer_account_detail_ledger_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/customer_account_detail_ledger_report.py:221 | Không | - | - | - | - | - | - | - |

### `_get_customs_expanded_lines_general_ledger`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/general_ledger_report.py:94 | Không | - | - | - | - | - | - | gọi _format_value,_get_general_ledger_initial_balance,_get_general_ledger_strict_date,_get_line_column_css_class |

### `_get_customs_expanded_lines_partner_debt_balance_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/partner_debt_balance_report.py:222 | Không | - | - | - | - | - | - | - |

### `_get_customs_expanded_lines_partner_ledger_analytic`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_analytic | Tùy chỉnh Xboss | models/partner_ledger_analytic_report.py:86 | Không | - | - | - | - | - | - | gọi _format_value,_get_line_column_css_class,_get_partner_ledger_incurrence |

### `_get_customs_expanded_lines_partner_ledger_by_business_plan`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_partner_ledger_by_project_report | Tùy chỉnh Xboss | models/partner_ledger_report.py:143 | Không | - | - | - | - | - | - | gọi _format_value,_get_line_column_css_class,_get_partner_ledger_by_business_plan_incurrence,_get_partner_ledger_by_business_plan_initial_balance,_get_partner_ledger_by_business_plan_strict_date |

### `_get_customs_expanded_lines_partner_ledger_detail_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/partner_ledger_detail_report.py:368 | Không | - | - | - | - | - | - | - |

### `_get_customs_expanded_lines_project_balance_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/project_balance_report.py:40 | Không | - | - | - | 1 | 1 | From Date must be less than or equal to To Date. | gọi _build_custom_line_columns |

### `_get_customs_expanded_lines_t_account_summary_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/t_account_summary_report.py:359 | Không | - | - | - | - | - | - | - |

### `_get_customs_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:795 | Không | - | - | - | - | - | - | - |

### `_get_customs_lines_account_counterpart_statement_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_statement_report.py:8 | Không | - | - | - | - | - | - | gọi _build_domain_from_options,_counterpart_statement_build_customs_lines_one_account,_counterpart_statement_prepare_summary_line |

### `_get_customs_lines_account_counterpart_summary_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/account_counterpart_summary_report.py:38 | Không | - | - | - | - | - | - | ref account.view_move_tree,account.view_move_form; gọi _build_custom_line_columns,_build_domain_from_options |

### `_get_customs_lines_aged_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/aged_balance_report.py:17 | Không | - | - | - | 1 | - | - | gọi _build_aged_lines,_build_aged_period_table_cte,_build_aged_periods,_build_period_query_select,_get_sql |

### `_get_customs_lines_aged_payable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/aged_balance_report.py:14 | Không | - | - | - | - | - | - | gọi _get_customs_lines_aged_balance |

### `_get_customs_lines_aged_receivable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/aged_balance_report.py:11 | Không | - | - | - | - | - | - | gọi _get_customs_lines_aged_balance |

### `_get_customs_lines_analytic_plan_balance_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/analytic_plan_balance_report.py:6 | Không | - | f'{label}_name', label | - | 2 | 1 | - | gọi _build_custom_line_columns,_get_journal_items_action_dict |

### `_get_customs_lines_balance_detail_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/balance_detail_report.py:16 | Không | - | - | - | 1 | 1 | From Date must be less than or equal to To Date. | gọi _build_custom_line_columns,_get_analytic_plan_label_map |

### `_get_customs_lines_bank_book_s08dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_bank_book_s08dn.py:33 | Không | - | - | tạo l10n_vn.s08dn | - | - | - | gọi _bank_book_s08dn_get_wizard_values,_s08dn_build_customs_lines |

### `_get_customs_lines_btpbkh_tscd`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_bang_tinh_phan_bo_khau_hao_tai_san_co_dinh.py:40 | Không | - | - | - | - | - | - | gọi _get_btpbkh_tscd_asset_account_ids,_get_btpbkh_tscd_depreciation_value,_prepare_customs_line_btpbkh_tscd_vals |

### `_get_customs_lines_c119_01gtgt`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_01gtgt.py:17 | Không | - | - | tạo l10n_vn.c119.01gtgt | - | - | - | gọi _c119_01gtgt_build_line,_c119_01gtgt_get_wizard_values |

### `_get_customs_lines_c119_01gtgt_cc1`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_tax_report | Tùy chỉnh Xboss | models/account_c119_01gtgt.py:7 | Không | - | - | - | - | - | - | gọi _c119_01gtgt_cc1_build_line,_c119_01gtgt_cc1_normalize_row |

### `_get_customs_lines_c119_02gtgt`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_c119_02gtgt.py:10 | Không | - | - | tạo l10n_vn.c119.02gtgt | - | - | - | gọi _c119_02gtgt_build_line,_c119_02gtgt_get_wizard_values,_c119_02gtgt_normalize_row |

### `_get_customs_lines_c119_02gtgt_cc1`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_account_tax_report | Tùy chỉnh Xboss | models/account_c119_02gtgt.py:8 | Không | - | - | - | - | - | - | gọi _c119_02gtgt_cc1_build_line,_c119_02gtgt_cc1_normalize_row |

### `_get_customs_lines_ccdc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:30 | Không | - | - | - | - | 2 | - | gọi _calculate_allocation_ccdc,_ccdc_analytic_codes,_prepare_customs_line_ccdc_vals |

### `_get_customs_lines_ccdc_monthly_allocation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_monthly_allocation_report.py:73 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns,_ccdc_monthly_build_asset_row,_ccdc_monthly_department_analytic,_ccdc_monthly_department_group_key,_ccdc_monthly_dept_subtotal_dict,_ccdc_monthly_sum_row_dicts |

### `_get_customs_lines_ccdc_yearly_allocation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/ccdc_yearly_allocation_report.py:41 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns,_ccdc_yearly_build_asset_values,_ccdc_yearly_department_analytic,_ccdc_yearly_department_group_key,_ccdc_yearly_sum_details,_ccdc_yearly_total_line_dict |

### `_get_customs_lines_contract_detail_report_cc1`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/contract_detail_report.py:49 | Có | 24/1 | contract_code, credit, date, debit, doc_number, invoice_date, narration, offset_account, partner_name, partner_ref, phase_code, project_code, serial_no | - | 2 | - | - | ref account.view_move_form; gọi _build_custom_line_columns,_get_analytic_plan_label_map,_get_sql,_parse_analytic_distribution |

### `_get_customs_lines_customer_account_detail_ledger_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/customer_account_detail_ledger_report.py:55 | Không | - | confirm_number, counterpart_account | - | 1 | - | - | ref account.view_move_form; gọi _build_custom_line_columns,_build_domain_from_options,_get_analytic_plan_label_map,_get_sql,_parse_analytic_distribution |

### `_get_customs_lines_data_exemption_tax`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/generic_tax_report.py:110 | Không | - | - | - | 1 | - | - | gọi _get_sql |

### `_get_customs_lines_data_generic_tax`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/generic_tax_report.py:87 | Không | - | - | - | 1 | - | - | gọi _get_sql |

### `_get_customs_lines_general_journal_s03adn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/general_journal_s03adn.py:9 | Không | - | - | tạo l10n_vn.s03adn | - | - | - | gọi _general_journal_s03adn_get_wizard_values,_s03adn_build_customs_lines |

### `_get_customs_lines_generic_tax`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/generic_tax_report.py:10 | Không | - | - | - | - | - | - | gọi _get_customs_lines_generic_tax_balance |

### `_get_customs_lines_generic_tax_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/generic_tax_report.py:19 | Không | - | - | - | - | - | - | gọi _get_customs_lines_data_exemption_tax,_get_customs_lines_data_generic_tax,_get_customs_lines_generic_tax_report_grouping_key_func,_prepare_customs_line_tax_report_vals |

### `_get_customs_lines_generic_tax_report_account_tax`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/generic_tax_report.py:13 | Không | - | - | - | - | - | - | gọi _get_customs_lines_generic_tax_balance |

### `_get_customs_lines_generic_tax_report_grouping_key_func`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/generic_tax_report.py:80 | Không | - | - | - | - | - | - | - |

### `_get_customs_lines_generic_tax_report_tax_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/generic_tax_report.py:16 | Không | - | - | - | - | - | - | gọi _get_customs_lines_generic_tax_balance |

### `_get_customs_lines_invoice_payment_detail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_detail_report.py:113 | Không | - | - | - | 1 | - | - | gọi _build_custom_line_columns,_build_domain_from_options,_get_journal_items_action_dict,_get_move_action_dict,_invoice_payment_detail_merged_analytic_distribution,_invoice_payment_detail_parse_analyt |

### `_get_customs_lines_invoice_payment_fx_difference`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:390 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns,_build_domain_from_options,_invoice_payment_detail_merged_analytic_distribution,_invoice_payment_detail_parse_analytic_distribution,_invoice_payment_fx_difference_collec |

### `_get_customs_lines_ledger_s03bdn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/ledger_s03bdn.py:34 | Không | - | - | tạo l10n_vn.s03bdn | - | - | - | gọi _ledger_s03bdn_get_wizard_values,_s03bdn_build_customs_lines |

### `_get_customs_lines_overdue_debt_tracking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/overdue_debt_tracking_report.py:16 | Không | - | - | - | 1 | - | - | gọi _build_custom_line_columns,_get_move_action_dict,_get_sql,_overdue_debt_tracking_init_totals,_overdue_debt_tracking_prepare_line_values |

### `_get_customs_lines_partner_debt_balance_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/partner_debt_balance_report.py:8 | Không | - | open_credit, open_debit | - | 2 | - | - | gọi _build_custom_line_columns |

### `_get_customs_lines_partner_ledger`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/partner_ledger_report.py:13 | Không | - | - | - | 1 | - | - | gọi _build_custom_line_columns,_get_sql,_prepare_customs_line_partner_ledger_vals |

### `_get_customs_lines_partner_ledger_analytic`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_analytic | Tùy chỉnh Xboss | models/partner_ledger_analytic_report.py:15 | Không | - | - | - | 1 | - | - | gọi _build_custom_line_columns,_get_sql,_prepare_customs_line_partner_ledger_vals |

### `_get_customs_lines_partner_ledger_by_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:85 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns,_build_domain_from_options,_get_journal_items_action_dict,_partner_ledger_by_account_cc1_layout,_partner_ledger_by_account_opening_map,_partner_ledger_by_account_period_ |

### `_get_customs_lines_partner_ledger_by_business_plan`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_partner_ledger_by_project_report | Tùy chỉnh Xboss | models/partner_ledger_report.py:13 | Không | - | - | - | 1 | - | - | gọi _build_custom_line_columns,_get_sql,_prepare_customs_line_partner_ledger_by_business_plan_vals,_prepare_customs_line_partner_ledger_by_partner_vals |

### `_get_customs_lines_partner_ledger_detail_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/partner_ledger_detail_report.py:309 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns,_get_report_data_from_options |

### `_get_customs_lines_project_balance_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/project_balance_report.py:37 | Không | - | - | - | - | - | - | gọi _get_customs_expanded_lines_project_balance_report |

### `_get_customs_lines_s02adn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02adn_chung_tu_ghi_so.py:10 | Không | - | - | - | 1 | - | - | gọi _get_sql,_prepare_customs_line_s02adn_vals |

### `_get_customs_lines_s02bdn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02bdn_so_dang_ky_chung_tu_ghi_so.py:9 | Không | - | - | - | 1 | - | - | gọi _get_sql,_prepare_customs_line_s02bdn_vals |

### `_get_customs_lines_s02c1dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02c1dn_so_cai.py:10 | Không | - | - | - | - | - | - | gọi _prepare_customs_line_s02c1dn_vals |

### `_get_customs_lines_s03a1dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a1dn_so_nhat_ky_thu_tien.py:9 | Không | - | - | - | 1 | - | - | gọi _get_sql,_prepare_customs_line_s03a1dn_vals |

### `_get_customs_lines_s03a2dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a2dn_so_nhat_ky_chi_tien.py:10 | Không | - | - | - | 1 | - | - | gọi _get_sql,_prepare_customs_line_s03a2dn_vals |

### `_get_customs_lines_s03a3dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a3dn_so_nhat_ky_mua_hang.py:13 | Không | - | - | - | 1 | - | - | gọi _get_sql,_prepare_customs_line_s03a3dn_vals |

### `_get_customs_lines_s03a4dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a4dn_so_nhat_ky_ban_hang.py:9 | Không | - | - | - | 1 | - | - | gọi _get_sql,_prepare_customs_line_s03a4dn_vals |

### `_get_customs_lines_s05dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s05dn_so_cai_theo_hinh_thuc_nhat_ky_chung_tu.py:10 | Không | - | - | - | 2 | - | - | gọi _get_sql,_prepare_customs_line_s05dn_vals |

### `_get_customs_lines_s07adn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s07adn_so_chi_tiet_quy_tien_mat.py:30 | Không | - | - | - | 1 | - | - | gọi _get_sql,_prepare_customs_line_s07adn_vals |

### `_get_customs_lines_s07dn_cc1`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:106 | Không | - | - | - | - | - | - | gọi _s07dn_cc1_get_day_lines,_s07dn_cc1_get_period_lines |

### `_get_customs_lines_s21dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s21dn_fixed_assets_book.py:30 | Không | - | - | - | - | - | - | gọi _prepare_customs_line_s21dn_vals,_s21dn_value_residual_at_date |

### `_get_customs_lines_s23dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s23dn_fixed_asset_card.py:18 | Không | - | - | - | - | - | - | gọi _prepare_customs_line_s23dn_vals |

### `_get_customs_lines_s32dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s32dn_so_chi_tiet_thanh_toan_voi_nguoi_mua_nguoi_ban_bang_ngoai_te.py:12 | Không | - | - | - | - | - | - | gọi _prepare_customs_line_s32dn_vals |

### `_get_customs_lines_s33dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s33dn_so_theo_doi_thanh_toan_bang_ngoai_te.py:8 | Không | - | - | - | - | - | - | gọi _prepare_customs_line_s33dn_vals |

### `_get_customs_lines_s34dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s34dn_so_chi_tiet_tien_vay.py:12 | Không | - | - | - | 1 | - | - | gọi _get_loan_account_ids,_get_loan_due_dates,_get_sql,_prepare_customs_line_s34dn_vals |

### `_get_customs_lines_s35dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s35dn_so_chi_tiet_ban_hang.py:9 | Không | - | - | - | 1 | - | - | gọi _get_sql,_prepare_customs_line_s35dn_vals |

### `_get_customs_lines_s38dn_cc1`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:48 | Không | - | - | - | - | - | - | gọi _s38dn_cc1_build_customs_lines_one_account |

### `_get_customs_lines_s38dn_cc1_detail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:220 | Không | - | - | - | - | - | - | gọi _s38dn_cc1_detail_prepare_line,_s38dn_cc1_detail_report_data,_s38dn_cc1_detail_wizard_values |

### `_get_customs_lines_s38dn_hrr4`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:237 | Không | - | - | - | - | - | - | gọi _s38dn_hrr4_filter_options_to_data,_s38dn_hrr4_prepare_customs_line |

### `_get_customs_lines_s51dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s51dn_so_theo_doi_chi_tiet_nguon_von_kinh_doanh.py:8 | Không | - | - | - | - | - | - | gọi _prepare_customs_line_s51dn_vals |

### `_get_customs_lines_s61dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s61dn_so_theo_doi_thue_gtgt.py:12 | Không | - | - | - | 1 | - | - | gọi _get_sql,_prepare_customs_line_s61dn_vals |

### `_get_customs_lines_s62dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s62dn_so_chi_tiet_thue_gtgt_duoc_hoan_lai.py:7 | Không | - | 112_debit, 133_credit, 133_debit, 3331_credit, 3331_debit, date | - | - | - | - | gọi _prepare_customs_line_s62dn_vals |

### `_get_customs_lines_s63dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s63dn_so_theo_doi_thue_gtgt_duoc_mien_giam.py:9 | Không | - | - | - | - | - | - | gọi _prepare_customs_line_s63dn_vals |

### `_get_customs_lines_statement_contract_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_contract_report.py:101 | Không | - | account, account_credit, account_debit, contract_code, create_date, create_uid, credit, date, debit, offset_account, partner_ref, phase_code, project_code, serial_no | - | 1 | - | - | ref account.view_move_form; gọi _build_custom_line_columns,_get_analytic_plan_label_map,_get_sql,_parse_analytic_distribution |

### `_get_customs_lines_statement_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_report.py:81 | Không | - | account_credit, account_debit, confirm_number, create_uid, parent_state, partner_ref | - | 1 | - | - | gọi _build_custom_line_columns,_get_analytic_plan_label_map,_get_sql,_parse_analytic_distribution_statement_report |

### `_get_customs_lines_t_account_summary_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/t_account_summary_report.py:39 | Không | - | - | - | - | - | Start Date must be less than or equal to End Date. | nuốt lỗi; gọi _build_custom_line_columns,_get_init_balance,_get_journal_items_action_dict |

### `_get_customs_lines_trial_balance_ending`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/trial_balance_report.py:230 | Không | - | - | - | 1 | - | - | gọi _get_comparison_option,_get_sql |

### `_get_customs_lines_trial_balance_in_period`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/trial_balance_report.py:195 | Không | - | - | - | 1 | - | - | gọi _get_comparison_option,_get_sql |

### `_get_customs_lines_trial_balance_initial`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/trial_balance_report.py:126 | Không | - | - | - | 1 | - | - | gọi _get_comparison_option,_get_initial_balance_option,_get_sql,_recompute_trial_balance_initial |

### `_get_date_range`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:277 | Không | - | - | - | - | - | - | gọi _format_date_string |

### `_get_dates_period`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:120 | Có | 4/0 | - | - | - | - | - | - |

### `_get_display_account_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:264 | Không | - | - | - | - | - | - | - |

### `_get_formula_info_map`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:609 | Không | - | - | - | - | - | - | nuốt lỗi |

### `_get_general_ledger_initial_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/general_ledger_report.py:133 | Không | - | - | - | 1 | - | - | gọi _build_custom_line_columns,_get_initial_balance_option,_get_sql |

### `_get_general_ledger_strict_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/general_ledger_report.py:183 | Không | - | - | - | 1 | - | - | gọi _build_custom_line_columns,_get_move_action_dict,_get_sql |

### `_get_generic_line_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/trial_balance_report.py:403 | Không | - | - | - | - | - | - | gọi _build_line_id,_parse_line_id |

### `_get_init_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/t_account_summary_report.py:8 | Không | - | - | - | - | - | - | - |

### `_get_initial_balance_option`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1278 | Không | - | - | - | - | - | - | - |

### `_get_invoice_payment_detail_customer_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_detail_report.py:430 | Không | - | - | - | - | - | - | - |

### `_get_invoice_payment_detail_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_detail_report.py:435 | Không | - | - | - | - | - | - | - |

### `_get_invoice_payment_detail_xlsx_cell_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_detail_report.py:424 | Không | - | - | - | - | - | - | - |

### `_get_journal_items_action_dict`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:853 | Không | - | - | - | - | - | - | ref account.view_move_line_tree |

### `_get_journals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:229 | Không | - | - | - | - | - | - | - |

### `_get_line_column_css_class`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1208 | Không | - | - | - | - | - | - | - |

### `_get_line_name_width_default`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1527 | Không | - | - | - | - | - | - | - |

### `_get_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:718 | Không | - | - | - | - | - | - | gọi _get_comparison_option,_get_customs_lines |

### `_get_loan_account_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s34dn_so_chi_tiet_tien_vay.py:242 | Không | - | - | - | - | - | - | - |

### `_get_loan_due_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s34dn_so_chi_tiet_tien_vay.py:247 | Không | - | - | - | - | - | - | - |

### `_get_move_action_dict`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:848 | Không | - | - | - | - | - | - | gọi _get_record_action_dict |

### `_get_move_line_view_query`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_analytic | Tùy chỉnh Xboss | models/partner_ledger_analytic_report.py:338 | Không | - | - | - | - | - | - | - |

### `_get_ods_template_path_s23dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s23dn_fixed_asset_card.py:184 | Không | - | - | - | - | - | Template file "%s" not found at path: %s | - |

### `_get_options_account_id_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_report_filter_account | Tùy chỉnh Xboss | models/account_report.py:24 | Không | - | - | - | - | - | - | - |

### `_get_options_project_id_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_partner_ledger_by_project_report | Tùy chỉnh Xboss | models/account_report.py:22 | Không | - | - | - | - | - | - | - |

### `_get_partner_ledger_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_analytic | Tùy chỉnh Xboss | models/partner_ledger_analytic_report.py:139 | Không | - | - | - | 1 | - | - | gọi _build_custom_line_columns,_get_move_line_view_query,_get_sql |

### `_get_partner_ledger_analytic_initial_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_analytic | Tùy chỉnh Xboss | models/partner_ledger_analytic_report.py:203 | Không | - | - | - | 1 | - | - | gọi _build_custom_line_columns,_get_move_line_view_query,_get_partner_ledger_initial_balance_options,_get_sql |

### `_get_partner_ledger_analytic_strict_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_analytic | Tùy chỉnh Xboss | models/partner_ledger_analytic_report.py:257 | Không | - | - | - | 1 | - | - | ref account.view_move_form,account.view_move_form; gọi _build_custom_line_columns,_get_move_line_view_query,_get_sql |

### `_get_partner_ledger_by_business_plan_incurrence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_partner_ledger_by_project_report | Tùy chỉnh Xboss | models/partner_ledger_report.py:322 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns |

### `_get_partner_ledger_by_business_plan_initial_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_partner_ledger_by_project_report | Tùy chỉnh Xboss | models/partner_ledger_report.py:188 | Không | - | - | - | 1 | - | - | gọi _build_custom_line_columns,_get_partner_ledger_by_business_plan_initial_balance_options,_get_sql |

### `_get_partner_ledger_by_business_plan_initial_balance_options`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_partner_ledger_by_project_report | Tùy chỉnh Xboss | models/partner_ledger_report.py:312 | Không | - | - | - | - | - | - | - |

### `_get_partner_ledger_by_business_plan_strict_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_partner_ledger_by_project_report | Tùy chỉnh Xboss | models/partner_ledger_report.py:242 | Không | - | - | - | 1 | - | - | gọi _build_custom_line_columns,_get_move_action_dict,_get_sql |

### `_get_partner_ledger_incurrence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/partner_ledger_report.py:21 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns |

### `_get_partner_ledger_initial_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/partner_ledger_report.py:138 | Không | - | - | - | 1 | - | - | gọi _build_custom_line_columns,_get_partner_ledger_initial_balance_options,_get_sql |

### `_get_partner_ledger_initial_balance_options`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/partner_ledger_report.py:267 | Không | - | - | - | - | - | - | - |

### `_get_partner_ledger_strict_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/partner_ledger_report.py:193 | Không | - | - | - | 1 | - | - | gọi _build_custom_line_columns,_get_move_action_dict,_get_sql |

### `_get_partner_names`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:643 | Không | - | - | - | - | - | - | - |

### `_get_project_names`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_partner_ledger_by_project_report | Tùy chỉnh Xboss | models/account_report.py:43 | Không | - | - | - | - | - | - | - |

### `_get_py3o_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_export_ods | Tùy chỉnh Xboss | models/account_report.py:151 | Không | - | - | - | - | - | Missing py3o report template.; Wrong py3o report template. | gọi _get_py3o_template_file |

### `_get_py3o_template_file`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_export_ods | Tùy chỉnh Xboss | models/account_report.py:34 | Không | - | - | - | - | - | - | - |

### `_get_record_action_dict`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:835 | Không | - | - | - | - | - | - | mở res_model |

### `_get_report_data_from_options`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/partner_ledger_detail_report.py:41 | Không | - | - | - | - | 4 | - | - |

### `_get_rounding_unit_scale`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1082 | Không | - | - | - | - | - | - | - |

### `_get_sql`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:977 | Không | - | - | - | - | - | - | gọi _build_domain_from_options |

### `_get_statement_report_pdf_column_widths`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_report.py:221 | Không | - | - | - | - | - | - | - |

### `_get_supported_type_tax_use`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/generic_tax_report.py:134 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_btpbkh_tscd`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_bang_tinh_phan_bo_khau_hao_tai_san_co_dinh.py:183 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_ccdc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:285 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_partner_ledger_by_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:280 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s02adn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02adn_chung_tu_ghi_so.py:191 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s02bdn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02bdn_so_dang_ky_chung_tu_ghi_so.py:169 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s02c1dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02c1dn_so_cai.py:379 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s03a1dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a1dn_so_nhat_ky_thu_tien.py:268 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s03a2dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a2dn_so_nhat_ky_chi_tien.py:273 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s03a3dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a3dn_so_nhat_ky_mua_hang.py:264 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s03a4dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a4dn_so_nhat_ky_ban_hang.py:289 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s05dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s05dn_so_cai_theo_hinh_thuc_nhat_ky_chung_tu.py:297 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s07adn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s07adn_so_chi_tiet_quy_tien_mat.py:419 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s21dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s21dn_fixed_assets_book.py:219 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s32dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s32dn_so_chi_tiet_thanh_toan_voi_nguoi_mua_nguoi_ban_bang_ngoai_te.py:390 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s33dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s33dn_so_theo_doi_thanh_toan_bang_ngoai_te.py:343 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s34dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s34dn_so_chi_tiet_tien_vay.py:183 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s35dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s35dn_so_chi_tiet_ban_hang.py:390 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s51dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s51dn_so_theo_doi_chi_tiet_nguon_von_kinh_doanh.py:376 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s61dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s61dn_so_theo_doi_thue_gtgt.py:244 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s62dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s62dn_so_chi_tiet_thue_gtgt_duoc_hoan_lai.py:327 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_col_range_s63dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s63dn_so_theo_doi_thue_gtgt_duoc_mien_giam.py:304 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_date_row_btpbkh_tscd`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_bang_tinh_phan_bo_khau_hao_tai_san_co_dinh.py:177 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_date_row_partner_ledger_by_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:268 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_date_row_s02c1dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02c1dn_so_cai.py:383 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_date_row_s05dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s05dn_so_cai_theo_hinh_thuc_nhat_ky_chung_tu.py:219 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_date_row_s07adn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s07adn_so_chi_tiet_quy_tien_mat.py:427 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_date_row_s32dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s32dn_so_chi_tiet_thanh_toan_voi_nguoi_mua_nguoi_ban_bang_ngoai_te.py:208 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_date_row_s33dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s33dn_so_theo_doi_thanh_toan_bang_ngoai_te.py:347 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_date_row_s34dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s34dn_so_chi_tiet_tien_vay.py:187 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_date_row_s51dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s51dn_so_theo_doi_chi_tiet_nguon_von_kinh_doanh.py:384 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_open_date_row_btpbkh_tscd`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_bang_tinh_phan_bo_khau_hao_tai_san_co_dinh.py:180 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_open_date_row_ccdc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:289 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_open_date_row_partner_ledger_by_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:271 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_open_date_row_s02bdn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02bdn_so_dang_ky_chung_tu_ghi_so.py:173 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_open_date_row_s02c1dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02c1dn_so_cai.py:387 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_open_date_row_s07adn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s07adn_so_chi_tiet_quy_tien_mat.py:432 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_open_date_row_s21dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s21dn_fixed_assets_book.py:224 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_open_date_row_s32dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s32dn_so_chi_tiet_thanh_toan_voi_nguoi_mua_nguoi_ban_bang_ngoai_te.py:212 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_open_date_row_s33dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s33dn_so_theo_doi_thanh_toan_bang_ngoai_te.py:351 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_open_date_row_s34dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s34dn_so_chi_tiet_tien_vay.py:191 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_open_date_row_s35dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s35dn_so_chi_tiet_ban_hang.py:394 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_open_date_row_s51dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s51dn_so_theo_doi_chi_tiet_nguon_von_kinh_doanh.py:380 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_open_date_row_s61dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s61dn_so_theo_doi_thue_gtgt.py:252 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_ref_row_btpbkh_tscd`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_bang_tinh_phan_bo_khau_hao_tai_san_co_dinh.py:174 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_ref_row_ccdc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:281 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_ref_row_partner_ledger_by_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:274 | Không | - | - | - | - | - | - | gọi _partner_ledger_by_account_cc1_layout |

### `_get_xlsx_ref_row_s02c1dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02c1dn_so_cai.py:391 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_ref_row_s07adn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s07adn_so_chi_tiet_quy_tien_mat.py:423 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_ref_row_s21dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s21dn_fixed_assets_book.py:228 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_ref_row_s32dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s32dn_so_chi_tiet_thanh_toan_voi_nguoi_mua_nguoi_ban_bang_ngoai_te.py:216 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_ref_row_s33dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s33dn_so_theo_doi_thanh_toan_bang_ngoai_te.py:355 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_ref_row_s34dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s34dn_so_chi_tiet_tien_vay.py:195 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_ref_row_s51dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s51dn_so_theo_doi_chi_tiet_nguon_von_kinh_doanh.py:394 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_ref_row_s61dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s61dn_so_theo_doi_thue_gtgt.py:248 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_report_content_for_workbook`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/partner_ledger_detail_report.py:228 | Không | - | - | - | - | - | - | gọi _get_report_data_from_options |

### `_get_xlsx_template_btpbkh_tscd`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_bang_tinh_phan_bo_khau_hao_tai_san_co_dinh.py:171 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_ccdc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:252 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_invoice_payment_detail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_detail_report.py:364 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_invoice_payment_fx_difference`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:65 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_overdue_debt_tracking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/overdue_debt_tracking_report.py:257 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s02adn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02adn_chung_tu_ghi_so.py:241 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s02bdn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02bdn_so_dang_ky_chung_tu_ghi_so.py:207 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s02c1dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02c1dn_so_cai.py:473 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s03a1dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a1dn_so_nhat_ky_thu_tien.py:346 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s03a2dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a2dn_so_nhat_ky_chi_tien.py:351 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s03a3dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a3dn_so_nhat_ky_mua_hang.py:344 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s03a4dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a4dn_so_nhat_ky_ban_hang.py:355 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s05dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s05dn_so_cai_theo_hinh_thuc_nhat_ky_chung_tu.py:321 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s07adn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s07adn_so_chi_tiet_quy_tien_mat.py:530 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s07dn_cc1`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:421 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s21dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s21dn_fixed_assets_book.py:288 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s32dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s32dn_so_chi_tiet_thanh_toan_voi_nguoi_mua_nguoi_ban_bang_ngoai_te.py:502 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s33dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s33dn_so_theo_doi_thanh_toan_bang_ngoai_te.py:446 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s34dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s34dn_so_chi_tiet_tien_vay.py:290 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s35dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s35dn_so_chi_tiet_ban_hang.py:470 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s51dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s51dn_so_theo_doi_chi_tiet_nguon_von_kinh_doanh.py:485 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s61dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s61dn_so_theo_doi_thue_gtgt.py:315 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s62dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s62dn_so_chi_tiet_thue_gtgt_duoc_hoan_lai.py:366 | Không | - | - | - | - | - | - | - |

### `_get_xlsx_template_s63dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s63dn_so_theo_doi_thue_gtgt_duoc_mien_giam.py:360 | Không | - | - | - | - | - | - | - |

### `_invoice_payment_detail_merged_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_detail_report.py:18 | Không | - | - | - | - | - | - | - |

### `_invoice_payment_detail_parse_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_detail_report.py:29 | Không | - | - | - | - | - | - | nuốt lỗi |

### `_invoice_payment_fx_difference_collected_fc_by_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:308 | Không | - | - | - | 1 | - | - | gọi _invoice_payment_fx_difference_collected_fc_from_partial,_invoice_payment_fx_difference_counterpart_is_payment_side,_invoice_payment_fx_difference_partial_has_fc_amounts |

### `_invoice_payment_fx_difference_collected_fc_from_partial`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:273 | Không | - | - | - | - | - | - | gọi _invoice_payment_fx_difference_partial_has_fc_amounts |

### `_invoice_payment_fx_difference_counterpart_is_payment_side`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:299 | Không | - | - | - | - | - | - | - |

### `_invoice_payment_fx_difference_exchange_journal_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:217 | Không | - | - | - | - | - | - | - |

### `_invoice_payment_fx_difference_invoice_doc_number`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:237 | Không | - | - | - | - | - | - | - |

### `_invoice_payment_fx_difference_invoice_fc_signed_total`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:227 | Không | - | - | - | - | - | - | - |

### `_invoice_payment_fx_difference_invoice_receivable_account_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:233 | Không | - | - | - | - | - | - | - |

### `_invoice_payment_fx_difference_is_xlsx_bold_row`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:141 | Không | - | - | - | - | - | - | - |

### `_invoice_payment_fx_difference_partial_has_fc_amounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:270 | Không | - | - | - | - | - | - | - |

### `_invoice_payment_fx_difference_payment_doc_number`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:246 | Không | - | - | - | - | - | - | - |

### `_invoice_payment_fx_difference_payment_narration`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:254 | Không | - | - | - | - | - | - | - |

### `_invoice_payment_fx_difference_xlsx_cell_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:120 | Không | - | - | - | - | - | - | - |

### `_invoice_payment_fx_difference_xlsx_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:136 | Không | - | - | - | - | - | - | - |

### `_invoice_payment_fx_difference_xlsx_monetary_display`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:126 | Không | - | - | - | - | - | - | - |

### `_is_balance_sheet_tt99`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt99 | Tùy chỉnh Xboss | models/account_report.py:10 | Không | - | - | - | - | - | - | - |

### `_is_invoice_payment_detail_xlsx_bold_row`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_detail_report.py:440 | Không | - | - | - | - | - | - | - |

### `_is_pnl_tt99`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt99 | Tùy chỉnh Xboss | models/account_report.py:13 | Không | - | - | - | - | - | - | - |

### `_ledger_s03bdn_get_wizard_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/ledger_s03bdn.py:205 | Không | - | - | - | - | - | - | - |

### `_merge_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/trial_balance_report.py:373 | Không | - | k | - | - | - | - | - |

### `_normalize_search_text`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:530 | Không | - | - | - | - | - | - | - |

### `_onchange_availability_condition`
Decorator: `api.onchange('availability_condition')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:206 | Không | - | country_id | - | - | - | - | - |

### `_overdue_debt_tracking_bucket_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/overdue_debt_tracking_report.py:204 | Không | - | current_amount, overdue_151_180, overdue_181_365, overdue_1_30, overdue_31_60, overdue_61_90, overdue_91_150, overdue_over_365 | - | - | - | - | gọi _overdue_debt_tracking_init_totals |

### `_overdue_debt_tracking_init_totals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/overdue_debt_tracking_report.py:226 | Không | - | - | - | - | - | - | - |

### `_overdue_debt_tracking_optional_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/overdue_debt_tracking_report.py:243 | Không | - | - | - | - | - | - | - |

### `_overdue_debt_tracking_prepare_line_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/overdue_debt_tracking_report.py:168 | Không | - | - | - | - | - | - | gọi _overdue_debt_tracking_bucket_values,_overdue_debt_tracking_optional_value |

### `_overdue_debt_tracking_xlsx_cell_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/overdue_debt_tracking_report.py:317 | Không | - | - | - | - | - | - | - |

### `_parse_analytic_distribution_statement_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_report.py:36 | Không | - | column | - | - | - | - | gọi _get_analytic_plan_label_map |

### `_parse_line_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/trial_balance_report.py:432 | Không | - | - | - | - | - | - | - |

### `_partner_ledger_by_account_aggregate_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:244 | Không | - | - | - | 1 | - | - | - |

### `_partner_ledger_by_account_fit_rows`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:319 | Không | - | - | - | - | - | - | - |

### `_partner_ledger_by_account_init_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:383 | Không | - | - | - | - | - | - | gọi _get_xlsx_date_row_partner_ledger_by_account,_partner_ledger_by_account_translate_labels |

### `_partner_ledger_by_account_opening_map`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:222 | Không | - | - | - | - | - | - | gọi _get_partner_ledger_initial_balance_options,_get_sql,_partner_ledger_by_account_aggregate_partner |

### `_partner_ledger_by_account_period_map`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:236 | Không | - | - | - | - | - | - | gọi _get_sql,_partner_ledger_by_account_aggregate_partner |

### `_partner_ledger_by_account_split_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:215 | Không | - | - | - | - | - | - | - |

### `_partner_ledger_by_account_translate_labels`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:353 | Không | - | (Signature, full name), (Signature, full name, seal), BOOKKEEPER, CHIEF ACCOUNTANT, CREDIT, CUSTOMER'S NAME, Closing Balance, Credit, Customer Code, Customer name, DEBIT, Debit, GENERAL DIRECTOR, Incu | - | - | - | - | - |

### `_pl_cc1_adjust_report_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:171 | Không | - | columns, columns_header, hide_subheaders, pl_cc1_code_header, pl_cc1_items_header, pl_cc1_notes_header, show_line_code, show_line_explanation | - | - | - | - | gọi _pl_cc1_period_label |

### `_pl_cc1_normalize_period`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_l10n_vn_cc1_account_reports_2 | Tùy chỉnh Xboss | models/account_report.py:7 | Không | - | - | - | - | - | - | - |

### `_pl_cc1_pdf_remove_statement_subheader_th`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:283 | Không | - | - | - | - | - | - | - |

### `_post_process_columns_balancesheet99`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:81 | Không | - | - | - | - | - | - | gọi _format_pnl_columns |

### `_post_process_columns_profitloss200`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:75 | Không | - | - | - | - | - | - | gọi _format_pnl_columns |

### `_post_process_columns_profitloss99`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:78 | Không | - | - | - | - | - | - | gọi _format_pnl_columns |

### `_prepare_customs_line_btpbkh_tscd_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_bang_tinh_phan_bo_khau_hao_tai_san_co_dinh.py:86 | Không | - | - | - | - | - | - | gọi _format_custom_column |

### `_prepare_customs_line_ccdc_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:163 | Không | - | - | - | - | - | - | gọi _format_custom_column,_get_record_action_dict |

### `_prepare_customs_line_detail_account_vals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/generic_tax_report.py:190 | Không | - | action_dict | - | - | - | - | gọi _build_custom_line_columns,_get_journal_items_action_dict |

### `_prepare_customs_line_detail_tax_vals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/generic_tax_report.py:164 | Không | - | action_dict | - | - | - | - | gọi _build_custom_line_columns,_get_journal_items_action_dict |

### `_prepare_customs_line_general_ledger_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/general_ledger_report.py:67 | Không | - | action_dict | - | - | - | - | gọi _build_custom_line_columns,_build_domain_from_options,_get_journal_items_action_dict |

### `_prepare_customs_line_partner_ledger_by_business_plan_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_partner_ledger_by_project_report | Tùy chỉnh Xboss | models/partner_ledger_report.py:102 | Không | - | action_dict | - | - | - | - | gọi _build_custom_line_columns,_build_domain_from_options,_get_journal_items_action_dict |

### `_prepare_customs_line_partner_ledger_by_partner_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_partner_ledger_by_project_report | Tùy chỉnh Xboss | models/partner_ledger_report.py:125 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns |

### `_prepare_customs_line_partner_ledger_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/partner_ledger_report.py:79 | Không | - | action_dict | - | - | - | - | gọi _build_custom_line_columns,_build_domain_from_options,_get_journal_items_action_dict |

### `_prepare_customs_line_s02adn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02adn_chung_tu_ghi_so.py:124 | Không | - | - | - | - | - | - | gọi _format_custom_column,_get_move_action_dict |

### `_prepare_customs_line_s02bdn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02bdn_so_dang_ky_chung_tu_ghi_so.py:108 | Không | - | - | - | - | - | - | gọi _format_custom_column,_get_move_action_dict |

### `_prepare_customs_line_s02c1dn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02c1dn_so_cai.py:178 | Không | - | - | - | - | - | - | gọi _format_custom_column,_get_move_action_dict |

### `_prepare_customs_line_s03a1dn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a1dn_so_nhat_ky_thu_tien.py:182 | Không | - | - | - | - | - | - | gọi _format_custom_column,_get_move_action_dict |

### `_prepare_customs_line_s03a2dn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a2dn_so_nhat_ky_chi_tien.py:186 | Không | - | - | - | - | - | - | gọi _format_custom_column,_get_move_action_dict |

### `_prepare_customs_line_s03a3dn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a3dn_so_nhat_ky_mua_hang.py:180 | Không | - | - | - | - | - | - | gọi _format_custom_column,_get_move_action_dict |

### `_prepare_customs_line_s03a4dn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a4dn_so_nhat_ky_ban_hang.py:208 | Không | - | - | - | - | - | - | gọi _format_custom_column,_get_move_action_dict |

### `_prepare_customs_line_s05dn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s05dn_so_cai_theo_hinh_thuc_nhat_ky_chung_tu.py:223 | Không | - | - | - | - | - | - | gọi _format_custom_column |

### `_prepare_customs_line_s07adn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s07adn_so_chi_tiet_quy_tien_mat.py:282 | Không | - | - | - | - | - | - | gọi _format_custom_column,_get_move_action_dict |

### `_prepare_customs_line_s21dn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s21dn_fixed_assets_book.py:123 | Không | - | - | - | - | - | - | gọi _format_custom_column |

### `_prepare_customs_line_s23dn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s23dn_fixed_asset_card.py:99 | Không | - | - | - | - | - | - | gọi _format_custom_column |

### `_prepare_customs_line_s32dn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s32dn_so_chi_tiet_thanh_toan_voi_nguoi_mua_nguoi_ban_bang_ngoai_te.py:220 | Không | - | - | - | - | - | - | gọi _format_custom_column,_get_move_action_dict |

### `_prepare_customs_line_s33dn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s33dn_so_theo_doi_thanh_toan_bang_ngoai_te.py:177 | Không | - | - | - | - | - | - | gọi _format_custom_column,_get_move_action_dict |

### `_prepare_customs_line_s34dn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s34dn_so_chi_tiet_tien_vay.py:114 | Không | - | - | - | - | - | - | gọi _format_custom_column,_get_move_action_dict |

### `_prepare_customs_line_s35dn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s35dn_so_chi_tiet_ban_hang.py:282 | Không | - | - | - | - | - | - | gọi _format_custom_column |

### `_prepare_customs_line_s51dn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s51dn_so_theo_doi_chi_tiet_nguon_von_kinh_doanh.py:185 | Không | - | - | - | - | - | - | gọi _format_custom_column |

### `_prepare_customs_line_s61dn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s61dn_so_theo_doi_thue_gtgt.py:158 | Không | - | - | - | - | - | - | gọi _format_custom_column,_get_move_action_dict |

### `_prepare_customs_line_s62dn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s62dn_so_chi_tiet_thue_gtgt_duoc_hoan_lai.py:152 | Không | - | - | - | - | - | - | gọi _format_custom_column |

### `_prepare_customs_line_s63dn_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s63dn_so_theo_doi_thue_gtgt_duoc_mien_giam.py:162 | Không | - | - | - | - | - | - | gọi _format_custom_column,_get_move_action_dict |

### `_prepare_customs_line_tax_report_vals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/generic_tax_report.py:141 | Không | - | action_dict | - | - | - | - | gọi _build_custom_line_columns,_get_journal_items_action_dict,_get_supported_type_tax_use |

### `_prepare_ods_data_s23dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s23dn_fixed_asset_card.py:267 | Không | - | - | - | - | - | - | nuốt lỗi; gọi _calculate_annual_depreciation_s23dn |

### `_prepare_py3o_options`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_export_ods | Tùy chỉnh Xboss | models/account_report.py:169 | Không | - | - | - | - | - | - | - |

### `_profit_and_loss_cc1_line_code_column_records`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:331 | Không | - | - | - | - | - | - | gọi _cc1_line_code_column_records |

### `_profit_and_loss_cc1_period_column_records`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:337 | Không | - | - | - | - | - | - | gọi _cc1_period_column_records |

### `_profit_and_loss_cc1_prepare_excel_for_pdf`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:862 | Không | - | - | - | - | - | - | - |

### `_profit_and_loss_cc1_statement_column_records`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:334 | Không | - | - | - | - | - | - | gọi _cc1_statement_column_records |

### `_recompute_trial_balance_initial`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/trial_balance_report.py:350 | Không | - | - | - | - | - | - | - |

### `_render_xlsx_data_rows_btpbkh_tscd`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_bang_tinh_phan_bo_khau_hao_tai_san_co_dinh.py:186 | Không | - | - | - | - | - | - | - |

### `_render_xlsx_data_rows_ccdc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_ccdc_allocation.py:366 | Không | - | - | - | - | - | - | gọi _ccdc_fit_xlsx_row_height,_ccdc_wrap_text_xlsx_cell |

### `_render_xlsx_data_rows_invoice_payment_detail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_detail_report.py:390 | Không | - | - | - | - | - | - | gọi _bold_invoice_payment_detail_xlsx_row,_get_invoice_payment_detail_customer_name,_get_invoice_payment_detail_description,_get_invoice_payment_detail_xlsx_cell_value,_is_invoice_payment_detail_xlsx_ |

### `_render_xlsx_data_rows_invoice_payment_fx_difference`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:91 | Không | - | - | - | - | - | - | gọi _bold_invoice_payment_fx_difference_xlsx_row,_invoice_payment_fx_difference_is_xlsx_bold_row,_invoice_payment_fx_difference_xlsx_description,_invoice_payment_fx_difference_xlsx_monetary_display |

### `_render_xlsx_data_rows_overdue_debt_tracking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/overdue_debt_tracking_report.py:291 | Không | - | - | - | - | - | - | gọi _bold_overdue_debt_tracking_xlsx_row,_overdue_debt_tracking_xlsx_cell_value |

### `_render_xlsx_data_rows_partner_ledger_by_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:289 | Không | - | - | - | - | - | - | gọi _partner_ledger_by_account_cc1_layout,_render_xlsx_data_rows_partner_ledger_by_account_cc1 |

### `_render_xlsx_data_rows_partner_ledger_by_account_cc1`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:415 | Không | - | - | - | - | - | - | gọi _partner_ledger_by_account_fit_rows,_partner_ledger_by_account_init_sheet |

### `_render_xlsx_data_rows_s02adn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02adn_chung_tu_ghi_so.py:211 | Không | - | - | - | - | - | - | gọi _s02adn_wrap_text_xlsx_cell |

### `_render_xlsx_data_rows_s02bdn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02bdn_so_dang_ky_chung_tu_ghi_so.py:183 | Không | - | - | - | - | - | - | - |

### `_render_xlsx_data_rows_s02c1dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02c1dn_so_cai.py:395 | Không | - | - | - | - | - | - | gọi _s02c1dn_wrap_text_xlsx_cell |

### `_render_xlsx_data_rows_s03a1dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a1dn_so_nhat_ky_thu_tien.py:272 | Không | - | - | - | - | - | - | - |

### `_render_xlsx_data_rows_s03a2dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a2dn_so_nhat_ky_chi_tien.py:277 | Không | - | - | - | - | - | - | - |

### `_render_xlsx_data_rows_s03a3dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a3dn_so_nhat_ky_mua_hang.py:277 | Không | - | - | - | - | - | - | gọi _s03a3dn_wrap_text_xlsx_cell |

### `_render_xlsx_data_rows_s03a4dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a4dn_so_nhat_ky_ban_hang.py:293 | Không | - | - | - | - | - | - | - |

### `_render_xlsx_data_rows_s05dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s05dn_so_cai_theo_hinh_thuc_nhat_ky_chung_tu.py:301 | Không | - | - | - | - | - | - | - |

### `_render_xlsx_data_rows_s07adn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s07adn_so_chi_tiet_quy_tien_mat.py:445 | Không | - | - | - | - | - | - | gọi _s07adn_wrap_text_xlsx_cell |

### `_render_xlsx_data_rows_s07dn_cc1`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:531 | Không | - | - | - | - | - | - | gọi _s07dn_cc1_bold_xlsx_row,_s07dn_cc1_estimate_row_height,_s07dn_cc1_get_xlsx_cell_value,_s07dn_cc1_is_summary_line,_s07dn_cc1_wrap_text_xlsx_cell |

### `_render_xlsx_data_rows_s21dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s21dn_fixed_assets_book.py:232 | Không | - | - | - | - | - | - | - |

### `_render_xlsx_data_rows_s32dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s32dn_so_chi_tiet_thanh_toan_voi_nguoi_mua_nguoi_ban_bang_ngoai_te.py:394 | Không | - | - | - | - | - | - | - |

### `_render_xlsx_data_rows_s33dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s33dn_so_theo_doi_thanh_toan_bang_ngoai_te.py:365 | Không | - | - | - | - | - | - | - |

### `_render_xlsx_data_rows_s34dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s34dn_so_chi_tiet_tien_vay.py:205 | Không | - | - | - | - | - | - | - |

### `_render_xlsx_data_rows_s35dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s35dn_so_chi_tiet_ban_hang.py:399 | Không | - | - | - | - | - | - | - |

### `_render_xlsx_data_rows_s51dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s51dn_so_theo_doi_chi_tiet_nguon_von_kinh_doanh.py:398 | Không | - | - | - | - | - | - | - |

### `_render_xlsx_data_rows_s61dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s61dn_so_theo_doi_thue_gtgt.py:270 | Không | - | - | - | - | - | - | gọi _s61dn_wrap_text_xlsx_cell |

### `_render_xlsx_data_rows_s62dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s62dn_so_chi_tiet_thue_gtgt_duoc_hoan_lai.py:338 | Không | - | - | - | - | - | - | - |

### `_render_xlsx_data_rows_s63dn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s63dn_so_theo_doi_thue_gtgt_duoc_mien_giam.py:317 | Không | - | - | - | - | - | - | gọi _s63dn_wrap_text_xlsx_cell |

### `_render_xlsx_from_template_invoice_payment_detail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_detail_report.py:367 | Không | - | - | - | - | - | - | gọi _render_xlsx_data_rows_invoice_payment_detail |

### `_render_xlsx_from_template_invoice_payment_fx_difference`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/invoice_payment_fx_difference_report.py:68 | Không | - | - | - | - | - | - | gọi _render_xlsx_data_rows_invoice_payment_fx_difference |

### `_render_xlsx_from_template_overdue_debt_tracking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/overdue_debt_tracking_report.py:260 | Không | - | - | - | - | - | - | gọi _fill_xlsx_header_info_overdue_debt_tracking,_render_xlsx_data_rows_overdue_debt_tracking |

### `_render_xlsx_from_template_s07dn_cc1`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:424 | Không | - | - | - | - | - | - | gọi _render_xlsx_data_rows_s07dn_cc1 |

### `_render_xlsx_template_based`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_common.py:85 | Không | - | - | - | - | - | - | - |

### `_render_xlsx_trial_balance_cc1`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:370 | Không | - | - | - | - | - | - | gọi _parse_line_id |

### `_report_custom_executive_summary_ndays`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/executive_summary_report.py:8 | Không | - | - | - | - | - | - | - |

### `_resolve_audit_action`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:875 | Không | - | - | - | - | - | - | gọi _get_move_action_dict |

### `_s02adn_wrap_text_xlsx_cell`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02adn_chung_tu_ghi_so.py:202 | Không | - | - | - | - | - | - | - |

### `_s02c1dn_wrap_text_xlsx_cell`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s02c1dn_so_cai.py:464 | Không | - | - | - | - | - | - | - |

### `_s03a3dn_wrap_text_xlsx_cell`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s03a3dn_so_nhat_ky_mua_hang.py:268 | Không | - | - | - | - | - | - | - |

### `_s03adn_plans`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports_s03a_dn | Tùy chỉnh Xboss | models/account_report.py:21 | Không | - | - | - | - | - | - | - |

### `_s03bdn_build_customs_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/ledger_s03bdn.py:52 | Không | - | - | - | - | - | - | gọi _s03bdn_prepare_summary_line |

### `_s03bdn_prepare_summary_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/ledger_s03bdn.py:123 | Không | - | formatted_value | - | - | - | - | gọi _build_custom_line_columns |

### `_s07adn_wrap_text_xlsx_cell`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s07adn_so_chi_tiet_quy_tien_mat.py:436 | Không | - | - | - | - | - | - | - |

### `_s07dn_cc1_bold_xlsx_row`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:589 | Không | - | - | - | - | - | - | - |

### `_s07dn_cc1_build_columns_with_wrap`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:398 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns |

### `_s07dn_cc1_build_detail_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:304 | Không | - | - | - | - | - | - | gọi _s07dn_cc1_build_columns_with_wrap |

### `_s07dn_cc1_build_detail_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:236 | Không | - | - | - | - | - | - | gọi _invoice_payment_detail_parse_analytic_distribution |

### `_s07dn_cc1_count_wrapped_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:499 | Không | - | - | - | - | - | - | - |

### `_s07dn_cc1_estimate_row_height`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:515 | Không | - | - | - | - | - | - | gọi _s07dn_cc1_count_wrapped_lines |

### `_s07dn_cc1_get_counterpart`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:411 | Không | - | - | - | - | - | - | - |

### `_s07dn_cc1_get_day_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:115 | Không | - | balance | - | - | 1 | - | gọi _s07dn_cc1_build_detail_line,_s07dn_cc1_build_detail_vals,_s07dn_cc1_prepare_period_data,_s07dn_cc1_prepare_summary_line,_s07dn_cc1_prepare_total_line |

### `_s07dn_cc1_get_period_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:179 | Không | - | balance | - | - | 1 | - | gọi _s07dn_cc1_build_detail_line,_s07dn_cc1_build_detail_vals,_s07dn_cc1_prepare_period_data,_s07dn_cc1_prepare_summary_line,_s07dn_cc1_prepare_total_line |

### `_s07dn_cc1_get_xlsx_cell_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:579 | Không | - | - | - | - | - | - | - |

### `_s07dn_cc1_is_summary_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:585 | Không | - | - | - | - | - | - | - |

### `_s07dn_cc1_prepare_period_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:62 | Không | - | - | - | - | - | From Date cannot be greater than To Date. | gọi _build_domain_from_options |

### `_s07dn_cc1_prepare_summary_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:364 | Không | - | - | - | - | - | - | gọi _invoice_payment_detail_parse_analytic_distribution,_s07dn_cc1_build_columns_with_wrap |

### `_s07dn_cc1_prepare_total_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:332 | Không | - | - | - | - | - | - | gọi _invoice_payment_detail_parse_analytic_distribution,_s07dn_cc1_build_columns_with_wrap |

### `_s07dn_cc1_wrap_text_xlsx_cell`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s07dn_cc1.py:490 | Không | - | - | - | - | - | - | - |

### `_s08dn_build_customs_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_bank_book_s08dn.py:54 | Không | - | - | - | - | - | - | gọi _s08dn_normalize_val,_s08dn_prepare_summary_line |

### `_s08dn_normalize_val`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_bank_book_s08dn.py:49 | Không | - | - | - | - | - | - | - |

### `_s08dn_prepare_summary_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_bank_book_s08dn.py:149 | Không | - | formatted_value | - | - | - | - | gọi _build_custom_line_columns |

### `_s21dn_accumulated_depreciation_to_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s21dn_fixed_assets_book.py:11 | Không | - | - | - | - | - | - | - |

### `_s21dn_value_residual_at_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s21dn_fixed_assets_book.py:25 | Không | - | - | - | - | - | - | gọi _s21dn_accumulated_depreciation_to_date |

### `_s38dn_cc1_build_customs_lines_one_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:160 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns,_s38dn_cc1_data_counterpart_display,_s38dn_cc1_get_analytic_filter_account_ids,_s38dn_cc1_get_analytic_filter_map,_s38dn_cc1_get_case_code_by_plan,_s38dn_cc1_get_case_co |

### `_s38dn_cc1_compute_xlsx_summary_amounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:461 | Không | - | - | - | - | - | - | gọi _s38dn_cc1_get_analytic_filter_account_ids,_s38dn_cc1_get_case_code_display,_s38dn_cc1_get_opening_balance,_s38dn_cc1_get_period_lines |

### `_s38dn_cc1_data_counterpart_display`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:366 | Không | - | - | - | - | - | - | - |

### `_s38dn_cc1_detail_column_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:106 | Không | - | 'analytic_%s' % plan_id, balance_credit, balance_debit, counterpart_account, credit, date, debit, description, indirect_counterpart, move_id, partner_name, ref_date, ref_indirect, ref_name, ref_partne | - | - | - | - | - |

### `_s38dn_cc1_detail_move_action`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:210 | Không | - | - | - | - | - | - | mở account.move |

### `_s38dn_cc1_detail_prepare_line`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:153 | Không | - | action_dict, class, id, level, name | - | - | - | - | gọi _build_custom_line_columns,_format_value,_s38dn_cc1_detail_column_values,_s38dn_cc1_detail_move_action |

### `_s38dn_cc1_detail_report_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:96 | Không | - | - | - | - | - | - | - |

### `_s38dn_cc1_detail_wizard_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:71 | Không | - | - | - | - | - | - | - |

### `_s38dn_cc1_format_date_dmy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:452 | Không | - | - | - | - | - | - | - |

### `_s38dn_cc1_get_account_label`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:499 | Không | - | - | - | - | - | - | - |

### `_s38dn_cc1_get_analytic_filter_account_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:68 | Không | - | - | - | - | - | - | - |

### `_s38dn_cc1_get_analytic_filter_map`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:91 | Không | - | plan_id | - | - | - | - | - |

### `_s38dn_cc1_get_case_code_by_plan`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:112 | Không | - | - | - | - | - | - | - |

### `_s38dn_cc1_get_case_code_display`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:132 | Không | - | - | - | - | - | - | - |

### `_s38dn_cc1_get_company_address`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:441 | Không | - | - | - | - | - | - | - |

### `_s38dn_cc1_get_data_rows`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:521 | Không | - | - | - | - | - | - | gọi _s38dn_cc1_is_summary_line |

### `_s38dn_cc1_get_export_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:531 | Không | - | - | - | - | - | - | gọi _s38dn_cc1_compute_xlsx_summary_amounts,_s38dn_cc1_get_account_label,_s38dn_cc1_get_company_address,_s38dn_cc1_get_data_rows,_s38dn_cc1_get_period_text |

### `_s38dn_cc1_get_initial_balance_options`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:425 | Không | - | - | - | - | - | - | - |

### `_s38dn_cc1_get_opening_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:299 | Không | - | - | - | 1 | - | - | gọi _get_sql,_s38dn_cc1_get_analytic_filter_account_ids,_s38dn_cc1_get_initial_balance_options |

### `_s38dn_cc1_get_period_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:333 | Không | - | - | - | - | - | - | gọi _build_domain_from_options |

### `_s38dn_cc1_get_period_text`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:508 | Không | - | - | - | - | - | - | gọi _s38dn_cc1_format_date_dmy |

### `_s38dn_cc1_get_voucher_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:152 | Không | - | - | - | - | - | - | - |

### `_s38dn_cc1_get_xlsx_cell_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:525 | Không | - | - | - | - | - | - | - |

### `_s38dn_cc1_get_xlsx_detail_columns`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:562 | Không | - | - | - | - | - | - | - |

### `_s38dn_cc1_is_summary_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:435 | Không | - | - | - | - | - | - | - |

### `_s38dn_cc1_partner_display`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:357 | Không | - | - | - | - | - | - | - |

### `_s38dn_cc1_prepare_summary_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_s38dn_cc1.py:272 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns |

### `_s38dn_hrr4_filter_options_to_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:89 | Không | - | - | - | - | - | - | gọi _s38dn_hrr4_get_wizard_values |

### `_s38dn_hrr4_get_wizard_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:60 | Không | - | - | - | - | - | - | - |

### `_s38dn_hrr4_prepare_customs_line`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:173 | Không | - | action_dict, auditable, column_class, move_id, text_wrap, title | - | - | - | - | gọi _build_custom_line_columns,_s38dn_hrr4_qweb_line_to_column_values |

### `_s38dn_hrr4_qweb_line_to_column_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:121 | Không | - | 'analytic_%s' % plan_id, balance_credit, balance_debit, counterpart_account, credit, date, debit, description, indirect_counterpart, invoice_no, move_id, partner_name, ref_date, ref_indirect, ref_name | - | - | - | - | gọi _s38dn_hrr4_split_balance |

### `_s38dn_hrr4_split_balance`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_s38_dn | Tùy chỉnh Xboss | models/account_report.py:112 | Không | - | - | - | - | - | - | - |

### `_s61dn_wrap_text_xlsx_cell`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s61dn_so_theo_doi_thue_gtgt.py:261 | Không | - | - | - | - | - | - | - |

### `_s63dn_wrap_text_xlsx_cell`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | models/account_report_s63dn_so_theo_doi_thue_gtgt_duoc_mien_giam.py:308 | Không | - | - | - | - | - | - | - |

### `_safe_parse_line_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_report_filter_account_tag | Tùy chỉnh Xboss | models/account_report.py:23 | Không | - | - | - | - | - | - | gọi _parse_line_id |

### `_search_token_matches`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:537 | Không | - | - | - | - | - | - | - |

### `_set_aged_customer_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_account_reports_11 | Tùy chỉnh Xboss | models/account_report.py:87 | Không | - | - | - | - | - | - | gọi _build_custom_line_columns |

### `_statement_contract_render_xlsx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_custom | Tùy chỉnh Xboss | models/statement_contract_report.py:344 | Không | - | - | - | - | - | - | nuốt lỗi |

### `_trial_balance_cc1_account_group_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:12 | Không | - | - | - | - | - | - | - |

### `_trial_balance_cc1_account_name_column_keys`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:94 | Không | - | - | - | - | - | - | - |

### `_trial_balance_cc1_name_column_records`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:22 | Không | - | - | - | - | - | - | - |

### `_trial_balance_cc1_period_column_records`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_trial_balance_cc1.py:26 | Không | - | - | - | - | - | - | gọi _trial_balance_cc1_name_column_records |

### `_trial_balance_hierarchy_should_netoff`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_account_reports_6 | Tùy chỉnh Xboss | models/trial_balance_report.py:16 | Không | - | - | - | - | - | - | - |

### `_unfold_all_report_data_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:585 | Không | - | - | - | - | - | - | gọi _get_customs_expanded_lines |

### `_unlink_if_no_variant`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:269 | Không | - | - | - | - | - | You can't delete a report that has variants. | - |

### `_update_comparison_percent_column`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:1249 | Không | - | - | - | - | - | - | gọi _apply_comparison_percent_values |

### `_validate_availability_condition`
Decorator: `api.constrains('availability_condition', 'country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:200 | Không | - | - | - | - | - | The Availability is set to 'Country Matches' but the field Country is not set. | - |

### `_validate_parent_sequence`
Decorator: `api.constrains('line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:184 | Không | - | - | - | - | - | Line "%s" defines line "%s" as its parent, but appears before it in the report. The parent must always come first. | - |

### `_validate_root_report_id`
Decorator: `api.constrains('root_report_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:178 | Không | - | - | - | - | - | Only a report without a root report of its own can be selected as root report. | - |

### `_validate_section_report_ids`
Decorator: `api.constrains('section_report_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:194 | Không | - | - | - | - | - | The sections defined on a report cannot have sections themselves. | - |

### `action_partner_ledger_by_account_open_s38`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/partner_ledger_by_account_report.py:197 | Không | - | - | tạo l10n_vn.s38dn | - | - | - | - |

### `copy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:234 | Có | 3/5 | - | - | - | - | - | gọi _get_copied_name |

### `get_report_data_for_ods_export`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_export_ods | Tùy chỉnh Xboss | models/account_report.py:91 | Không | - | - | - | - | - | - | - |

### `get_template_by_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt99 | Tùy chỉnh Xboss | models/account_report.py:53 | Không | - | - | - | - | - | - | - |

### `init_report_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report.py:61 | Không | - | - | - | - | - | - | gọi _get_available_reports |

### `is_zero`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/trial_balance_report.py:457 | Không | - | - | - | - | - | - | - |

### `render_ods`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_export_ods | Tùy chỉnh Xboss | models/account_report.py:136 | Không | - | - | - | - | - | py3o.template is not installed. Please install py3o.template to export ODS reports. | gọi _get_py3o_context,_get_py3o_template,get_report_data_for_ods_export |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:210 | Có | 1/0 | country_id | tạo account.account.tag | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| account_report_action | Accounting Reports | tree,form | - | - | xb_account_reports |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| account_report_menu | - | account.account_management_menu | base.group_no_one | xb_account_reports |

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
| override_without_super | Cao | l10n_vn_xb_account_reports_tt200/models/account_report_common.py:45 render_xlsx | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_account_reports/models/aged_balance_report.py:17 _get_customs_lines_aged_balance | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports/models/aged_balance_report.py:291 _get_customs_expanded_lines_aged_balance | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports/models/general_ledger_report.py:10 _get_customs_lines_general_ledger | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports/models/general_ledger_report.py:133 _get_general_ledger_initial_balance | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports/models/general_ledger_report.py:183 _get_general_ledger_strict_date | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports/models/generic_tax_report.py:87 _get_customs_lines_data_generic_tax | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports/models/generic_tax_report.py:110 _get_customs_lines_data_exemption_tax | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports/models/partner_ledger_report.py:13 _get_customs_lines_partner_ledger | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports/models/partner_ledger_report.py:138 _get_partner_ledger_initial_balance | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports/models/partner_ledger_report.py:193 _get_partner_ledger_strict_date | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | hotfix_l10n_vn_cc1_account_reports_3/models/account_report.py:68 _filter_trial_balance_results | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_account_reports/models/trial_balance_report.py:126 _get_customs_lines_trial_balance_initial | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports/models/trial_balance_report.py:195 _get_customs_lines_trial_balance_in_period | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports/models/trial_balance_report.py:230 _get_customs_lines_trial_balance_ending | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | hotfix_xb_account_reports_6/models/trial_balance_report.py:31 _create_hierarchy | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_account_partner_ledger_by_project_report/models/partner_ledger_report.py:13 _get_customs_lines_partner_ledger_by_business_plan | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_partner_ledger_by_project_report/models/partner_ledger_report.py:188 _get_partner_ledger_by_business_plan_initial_balance | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_partner_ledger_by_project_report/models/partner_ledger_report.py:242 _get_partner_ledger_by_business_plan_strict_date | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_xb_account_reports_analytic/models/partner_ledger_analytic_report.py:15 _get_customs_lines_partner_ledger_analytic | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_xb_account_reports_analytic/models/partner_ledger_analytic_report.py:139 _get_partner_ledger_analytic_distribution | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_xb_account_reports_analytic/models/partner_ledger_analytic_report.py:203 _get_partner_ledger_analytic_initial_balance | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_xb_account_reports_analytic/models/partner_ledger_analytic_report.py:257 _get_partner_ledger_analytic_strict_date | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | l10n_vn_xb_account_reports_tt200/models/account_report_common.py:303 _get_pdf_description_column_and_start_row | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | l10n_vn_xb_account_reports_tt200/models/account_report_common.py:117 _render_xlsx_from_template | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | l10n_vn_xb_account_reports_tt200/models/account_report_common.py:315 _process_excel_for_pdf | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | l10n_vn_xb_account_reports_tt200/models/account_report_common.py:228 _write_xlsx_footer_signatures | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | l10n_vn_xb_account_reports_tt200/models/account_report_s02adn_chung_tu_ghi_so.py:10 _get_customs_lines_s02adn | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_xb_account_reports_tt200/models/account_report_s02bdn_so_dang_ky_chung_tu_ghi_so.py:9 _get_customs_lines_s02bdn | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_xb_account_reports_tt200/models/account_report_s03a1dn_so_nhat_ky_thu_tien.py:9 _get_customs_lines_s03a1dn | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_xb_account_reports_tt200/models/account_report_s03a2dn_so_nhat_ky_chi_tien.py:10 _get_customs_lines_s03a2dn | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_xb_account_reports_tt200/models/account_report_s03a3dn_so_nhat_ky_mua_hang.py:13 _get_customs_lines_s03a3dn | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_xb_account_reports_tt200/models/account_report_s03a4dn_so_nhat_ky_ban_hang.py:9 _get_customs_lines_s03a4dn | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_xb_account_reports_tt200/models/account_report_s05dn_so_cai_theo_hinh_thuc_nhat_ky_chung_tu.py:10 _get_customs_lines_s05dn | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_xb_account_reports_tt200/models/account_report_s07adn_so_chi_tiet_quy_tien_mat.py:30 _get_customs_lines_s07adn | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_xb_account_reports_tt200/models/account_report_s34dn_so_chi_tiet_tien_vay.py:12 _get_customs_lines_s34dn | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_xb_account_reports_tt200/models/account_report_s35dn_so_chi_tiet_ban_hang.py:9 _get_customs_lines_s35dn | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_xb_account_reports_tt200/models/account_report_s61dn_so_theo_doi_thue_gtgt.py:12 _get_customs_lines_s61dn | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_cc1_account_reports/models/account_report_s38dn_cc1.py:299 _s38dn_cc1_get_opening_balance | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | hrr4_account_reports/models/account_report_trial_balance_cc1.py:8 _get_customs_columns_header_trial_balance_cc1 | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | l10n_vn_cc1_account_reports/models/account_report_trial_balance_cc1.py:208 _trial_balance_cc1_partner_balances | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | hotfix_l10n_vn_cc1_account_reports_3/models/account_report.py:131 _trial_balance_cc1_partner_balances | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | hotfix_l10n_vn_cc1_account_reports_3/models/account_report.py:131 _trial_balance_cc1_partner_balances | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | hotfix_l10n_vn_cc1_account_reports_3/models/account_report.py:155 _trial_balance_cc1_netoff_parent_partners | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_l10n_vn_cc1_account_reports/models/advance_payment_liability_summary_report.py:9 _get_customs_lines_advance_payment_liability_summary | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | l10n_vn_cc1_account_reports/models/advance_payment_liability_summary_report.py:169 _advance_payment_liability_summary_aggregate | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_cc1_account_reports/models/invoice_payment_detail_report.py:113 _get_customs_lines_invoice_payment_detail | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_cc1_account_reports/models/invoice_payment_fx_difference_report.py:308 _invoice_payment_fx_difference_collected_fc_by_invoice | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_cc1_account_reports/models/overdue_debt_tracking_report.py:16 _get_customs_lines_overdue_debt_tracking | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | hrr4_account_reports/models/partner_ledger_by_account_report.py:41 _partner_ledger_by_account_cc1_layout | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | l10n_vn_cc1_account_reports/models/partner_ledger_by_account_report.py:244 _partner_ledger_by_account_aggregate_partner | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | hrr4_account_reports/models/partner_ledger_by_account_report.py:37 _get_xlsx_template_partner_ledger_by_account | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_account_reports_custom/models/analytic_plan_balance_report.py:6 _get_customs_lines_analytic_plan_balance_report | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports_custom/models/balance_detail_report.py:16 _get_customs_lines_balance_detail_report | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | xb_account_reports_custom/models/customer_account_detail_ledger_report.py:16 _get_analytic_plan_label_map | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_account_reports_custom/models/statement_contract_report.py:15 _get_analytic_plan_label_map | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_account_reports_custom/models/statement_report.py:28 _get_analytic_plan_label_map | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_account_reports_custom/models/customer_account_detail_ledger_report.py:24 _parse_analytic_distribution | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_account_reports_custom/models/statement_contract_report.py:23 _parse_analytic_distribution | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_account_reports_custom/models/contract_detail_report.py:49 _get_customs_lines_contract_detail_report_cc1 | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports_custom/models/customer_account_detail_ledger_report.py:55 _get_customs_lines_customer_account_detail_ledger_report | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports_custom/models/partner_debt_balance_report.py:8 _get_customs_lines_partner_debt_balance_report | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports_custom/models/project_balance_report.py:40 _get_customs_expanded_lines_project_balance_report | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports_custom/models/statement_contract_report.py:101 _get_customs_lines_statement_contract_report | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | xb_account_reports_custom/models/statement_report.py:210 _get_customs_expanded_lines_statement_report | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_account_reports_custom/models/statement_report.py:81 _get_customs_lines_statement_report | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| env_ref | Trung bình | l10n_vn_cc1_account_reports/models/account_report_trial_balance_cc1.py:330 get_control_panel_buttons | Tham chiếu cứng: l10n_vn_cc1_account_reports.cc1_trial_balance_report |
| silent_except | Trung bình | xb_account_reports/models/account_report.py:609 _get_formula_info_map | Bắt lỗi rồi bỏ qua im lặng |
| env_ref | Trung bình | xb_account_reports/models/account_report.py:853 _get_journal_items_action_dict | Tham chiếu cứng: account.view_move_line_tree |
| silent_except | Trung bình | l10n_vn_xb_account_reports_s38_dn/models/account_report.py:269 action_open_auditable | Bắt lỗi rồi bỏ qua im lặng |
| sudo | Trung bình | xb_account_reports_custom/models/project_balance_report.py:230 action_open_auditable | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_reports/models/account_report.py:955 open_line_action | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | l10n_vn_cc1_account_reports/models/account_report_trial_balance_cc1.py:348 action_export_report | Tham chiếu cứng: l10n_vn_cc1_account_reports.cc1_trial_balance_report |
| sudo | Trung bình | xb_account_reports/models/account_report.py:1330 _prepare_pdf_context | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | hotfix_hrr4_account_reports/models/account_report.py:6 _prepare_wkhtmltopdf_options | Tham chiếu cứng: xb_account_reports.balance_sheet_report |
| env_ref | Trung bình | l10n_vn_cc1_account_reports/models/account_report_trial_balance_cc1.py:363 _render_xlsx | Tham chiếu cứng: l10n_vn_cc1_account_reports.cc1_trial_balance_report |
| silent_except | Trung bình | l10n_vn_cc1_account_reports/models/account_report_profit_loss_cc1.py:679 render_xlsx | Bắt lỗi rồi bỏ qua im lặng |
| env_ref | Trung bình | xb_account_reports/models/aged_balance_report.py:291 _get_customs_expanded_lines_aged_balance | Tham chiếu cứng: account.view_move_form, account.view_move_form |
| env_ref | Trung bình | hotfix_l10n_vn_cc1_account_reports_3/models/account_report.py:11 _get_customs_lines_trial_balance | Tham chiếu cứng: l10n_vn_cc1_account_reports.cc1_trial_balance_report |
| env_ref | Trung bình | l10n_vn_cc1_account_reports/models/account_report_trial_balance_cc1.py:109 _filter_trial_balance_results | Tham chiếu cứng: l10n_vn_cc1_account_reports.cc1_trial_balance_report |
| env_ref | Trung bình | hotfix_l10n_vn_cc1_account_reports_3/models/account_report.py:68 _filter_trial_balance_results | Tham chiếu cứng: l10n_vn_cc1_account_reports.cc1_trial_balance_report |
| sudo | Trung bình | xb_account_reports/models/trial_balance_report.py:293 _prepare_customs_line_trial_balance_vals | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | l10n_vn_cc1_account_reports/models/account_report_trial_balance_cc1.py:139 _create_hierarchy | Tham chiếu cứng: l10n_vn_cc1_account_reports.cc1_trial_balance_report |
| env_ref | Trung bình | hotfix_l10n_vn_cc1_account_reports_3/models/account_report.py:89 _create_hierarchy | Tham chiếu cứng: l10n_vn_cc1_account_reports.cc1_trial_balance_report |
| env_ref | Trung bình | l10n_vn_cc1_account_reports/models/account_report_cc1_format.py:32 _get_py3o_context | Tham chiếu cứng: l10n_vn_cc1_account_reports.balance_sheet_c200_report_cc1 |
| env_ref | Trung bình | l10n_vn_xb_account_reports_analytic/models/partner_ledger_analytic_report.py:257 _get_partner_ledger_analytic_strict_date | Tham chiếu cứng: account.view_move_form, account.view_move_form |
| sudo | Trung bình | l10n_vn_xb_account_reports_tt200/models/account_report_ccdc_allocation.py:30 _get_customs_lines_ccdc | Chạy quyền hệ thống (2 chỗ) |
| silent_except | Trung bình | l10n_vn_xb_account_reports_tt200/models/account_report_s23dn_fixed_asset_card.py:267 _prepare_ods_data_s23dn | Bắt lỗi rồi bỏ qua im lặng |
| sudo | Trung bình | l10n_vn_cc1_account_reports/models/account_report_s07dn_cc1.py:115 _s07dn_cc1_get_day_lines | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | l10n_vn_cc1_account_reports/models/account_report_s07dn_cc1.py:179 _s07dn_cc1_get_period_lines | Chạy quyền hệ thống (1 chỗ) |
| silent_except | Trung bình | l10n_vn_cc1_account_reports/models/ccdc_monthly_allocation_report.py:286 _ccdc_monthly_department_analytic | Bắt lỗi rồi bỏ qua im lặng |
| silent_except | Trung bình | l10n_vn_cc1_account_reports/models/ccdc_monthly_allocation_report.py:347 _ccdc_monthly_job_expense_codes | Bắt lỗi rồi bỏ qua im lặng |
| silent_except | Trung bình | l10n_vn_cc1_account_reports/models/ccdc_yearly_allocation_report.py:180 _ccdc_yearly_department_analytic | Bắt lỗi rồi bỏ qua im lặng |
| silent_except | Trung bình | l10n_vn_cc1_account_reports/models/ccdc_yearly_allocation_report.py:297 _ccdc_yearly_job_expense_codes | Bắt lỗi rồi bỏ qua im lặng |
| silent_except | Trung bình | l10n_vn_cc1_account_reports/models/invoice_payment_detail_report.py:29 _invoice_payment_detail_parse_analytic_distribution | Bắt lỗi rồi bỏ qua im lặng |
| env_ref | Trung bình | xb_account_reports_custom/models/account_counterpart_summary_report.py:38 _get_customs_lines_account_counterpart_summary_report | Tham chiếu cứng: account.view_move_tree, account.view_move_form |
| sudo | Trung bình | xb_account_reports_custom/models/account_counterpart_summary_report.py:214 _counterpart_summary_s38dn_action | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_account_reports_custom/models/account_counterpart_summary_report.py:214 _counterpart_summary_s38dn_action | Tham chiếu cứng: l10n_vn_xb_account_reports_s38_dn.s38dn_report, l10n_vn_cc1_account_reports_s38_dn.s38dn_col_partner_name, l10n_vn_xb_account_reports_s38_dn.s38dn_client_action |
| sudo | Trung bình | xb_account_reports_custom/models/analytic_plan_balance_report.py:6 _get_customs_lines_analytic_plan_balance_report | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_reports_custom/models/balance_detail_report.py:16 _get_customs_lines_balance_detail_report | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_account_reports_custom/models/contract_detail_report.py:49 _get_customs_lines_contract_detail_report_cc1 | Tham chiếu cứng: account.view_move_form |
| env_ref | Trung bình | xb_account_reports_custom/models/customer_account_detail_ledger_report.py:55 _get_customs_lines_customer_account_detail_ledger_report | Tham chiếu cứng: account.view_move_form |
| sudo | Trung bình | xb_account_reports_custom/models/partner_ledger_detail_report.py:41 _get_report_data_from_options | Chạy quyền hệ thống (4 chỗ) |
| sudo | Trung bình | xb_account_reports_custom/models/project_balance_report.py:40 _get_customs_expanded_lines_project_balance_report | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_account_reports_custom/models/statement_contract_report.py:101 _get_customs_lines_statement_contract_report | Tham chiếu cứng: account.view_move_form |
| silent_except | Trung bình | xb_account_reports_custom/models/statement_contract_report.py:344 _statement_contract_render_xlsx | Bắt lỗi rồi bỏ qua im lặng |
| silent_except | Trung bình | xb_account_reports_custom/models/t_account_summary_report.py:39 _get_customs_lines_t_account_summary_report | Bắt lỗi rồi bỏ qua im lặng |
| stacked_overrides | Trung bình | get_control_panel_buttons | 5 module Xboss lần lượt ghi đè hàm này (xb_account_reports, xb_account_reports_export_ods, l10n_vn_cc1_account_reports_s03a_dn, l10n_vn_cc1_account_reports, hotfix_hrr4_account_reports); chỉ bản cuối  |
| stacked_overrides | Trung bình | init_filter_options | 24 module Xboss lần lượt ghi đè hàm này (xb_account_reports, xb_account_report_filter_account, xb_account_reports_report_off, hotfix_xb_account_reports_11, xb_account_partner_ledger_by_project_report, |
| stacked_overrides | Trung bình | generate_report_data | 11 module Xboss lần lượt ghi đè hàm này (xb_account_reports, xb_account_reports, xb_account_report_filter_account, hotfix_xb_account_reports_11, xb_account_partner_ledger_by_project_report, l10n_vn_xb |
| stacked_overrides | Trung bình | _generate_columns | 12 module Xboss lần lượt ghi đè hàm này (xb_account_reports, l10n_vn_xb_account_reports, l10n_vn_xb_account_reports, l10n_vn_xb_account_reports, l10n_vn_cc1_account_reports_s03a_dn, l10n_vn_xb_account |
| stacked_overrides | Trung bình | action_open_auditable | 20 module Xboss lần lượt ghi đè hàm này (xb_account_reports, l10n_vn_xb_account_reports, l10n_vn_xb_account_reports, l10n_vn_xb_account_reports, l10n_vn_xb_account_reports, l10n_vn_xb_account_reports. |
| stacked_overrides | Trung bình | _build_domain_from_options | 5 module Xboss lần lượt ghi đè hàm này (xb_account_reports, xb_account_report_filter_account, xb_account_reports_report_off, xb_account_partner_ledger_by_project_report, l10n_vn_cc1_account_reports);  |
| stacked_overrides | Trung bình | _format_value | 6 module Xboss lần lượt ghi đè hàm này (xb_account_reports, xb_account_report_format_zero_dash_currency, l10n_vn_xb_account_reports, l10n_vn_cc1_account_reports, xb_account_reports_custom, xb_account_ |
| stacked_overrides | Trung bình | _build_custom_line_columns | 7 module Xboss lần lượt ghi đè hàm này (xb_account_reports, l10n_vn_cc1_account_reports, l10n_vn_cc1_account_reports, l10n_vn_cc1_account_reports, xb_account_reports_custom, xb_account_reports_custom. |
| stacked_overrides | Trung bình | action_export_report | 13 module Xboss lần lượt ghi đè hàm này (xb_account_reports, xb_account_reports_export_ods, l10n_vn_xb_account_reports, l10n_vn_xb_account_reports, l10n_vn_xb_account_reports, l10n_vn_xb_account_repor |
| stacked_overrides | Trung bình | get_export_templates | 20 module Xboss lần lượt ghi đè hàm này (xb_account_reports, l10n_vn_xb_account_reports, l10n_vn_xb_account_reports, cc1_account_tax_report, cc1_account_tax_report, l10n_vn_xb_account_reports_tt99...) |
| stacked_overrides | Trung bình | get_export_filename | 4 module Xboss lần lượt ghi đè hàm này (xb_account_reports, l10n_vn_xb_account_reports, l10n_vn_cc1_account_reports, l10n_vn_cc1_account_reports); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _prepare_pdf_context | 9 module Xboss lần lượt ghi đè hàm này (xb_account_reports, l10n_vn_xb_account_reports, l10n_vn_cc1_account_reports, l10n_vn_cc1_account_reports, l10n_vn_cc1_account_reports, xb_account_reports_custom |
| stacked_overrides | Trung bình | _prepare_wkhtmltopdf_options | 13 module Xboss lần lượt ghi đè hàm này (xb_account_reports, l10n_vn_xb_account_reports, l10n_vn_xb_account_reports, l10n_vn_xb_account_reports, l10n_vn_xb_account_reports_tt99, l10n_vn_cc1_account_re |
| stacked_overrides | Trung bình | _render_pdf | 7 module Xboss lần lượt ghi đè hàm này (xb_account_reports, l10n_vn_xb_account_reports_tt200, l10n_vn_xb_account_reports_tt200, l10n_vn_cc1_account_reports, l10n_vn_cc1_account_reports, xb_account_rep |
| stacked_overrides | Trung bình | _render_xlsx | 18 module Xboss lần lượt ghi đè hàm này (xb_account_reports, l10n_vn_xb_account_reports_tt200, l10n_vn_cc1_account_reports, l10n_vn_cc1_account_reports, l10n_vn_cc1_account_reports, l10n_vn_cc1_accoun |
| stacked_overrides | Trung bình | render_xlsx | 9 module Xboss lần lượt ghi đè hàm này (xb_account_reports, l10n_vn_xb_account_reports_tt200, l10n_vn_xb_account_reports_tt200, l10n_vn_cc1_account_reports, l10n_vn_cc1_account_reports, l10n_vn_cc1_ac |
| stacked_overrides | Trung bình | _get_customs_lines_trial_balance | 4 module Xboss lần lượt ghi đè hàm này (xb_account_reports, xb_account_report_filter_account_tag, hrr4_frm, hotfix_l10n_vn_cc1_account_reports_3); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _create_hierarchy | 4 module Xboss lần lượt ghi đè hàm này (xb_account_reports, hotfix_xb_account_reports_6, l10n_vn_cc1_account_reports, hotfix_l10n_vn_cc1_account_reports_3); chỉ bản cuối và các tầng nó gọi super mới c |
| stacked_overrides | Trung bình | _get_py3o_context | 6 module Xboss lần lượt ghi đè hàm này (xb_account_reports_export_ods, xb_account_report_filter_account_tag, l10n_vn_xb_account_reports, l10n_vn_xb_account_reports_tt99, l10n_vn_cc1_account_reports, l |
| stacked_overrides | Trung bình | _get_pdf_description_column_and_start_row | 18 module Xboss lần lượt ghi đè hàm này (l10n_vn_xb_account_reports_tt200, l10n_vn_xb_account_reports_tt200, l10n_vn_xb_account_reports_tt200, l10n_vn_xb_account_reports_tt200, l10n_vn_xb_account_repo |
| stacked_overrides | Trung bình | _process_excel_for_pdf | 7 module Xboss lần lượt ghi đè hàm này (l10n_vn_xb_account_reports_tt200, l10n_vn_xb_account_reports_tt200, l10n_vn_cc1_account_reports, l10n_vn_cc1_account_reports, l10n_vn_cc1_account_reports, l10n_ |
| stacked_overrides | Trung bình | _get_analytic_plan_label_map | 4 module Xboss lần lượt ghi đè hàm này (xb_account_reports_custom, xb_account_reports_custom, xb_account_reports_custom, xb_account_reports_custom); chỉ bản cuối và các tầng nó gọi super mới có hiệu l |
| todo_debug | Thấp | xb_account_reports/models/general_ledger_report.py:10 _get_customs_lines_general_ledger | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_account_reports/models/account_report.py:42 | Trường custom_line_python_function_suffix không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reports/models/account_report.py:47 | Trường custom_line_name_template không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reports/models/account_report.py:49 | Trường custom_report_header_template không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reports/models/account_report.py:52 | Trường custom_report_body_template không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reports/models/account_report.py:55 | Trường custom_report_footer_template không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reports/models/account_report.py:58 | Trường template_ref không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_partner_ledger_by_project_report/models/account_report.py:8 | Trường filter_projects không có trên view nào đã quét |
