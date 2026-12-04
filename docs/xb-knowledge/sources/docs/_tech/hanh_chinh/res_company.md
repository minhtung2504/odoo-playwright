# Hồ sơ kỹ thuật: `res.company`

Mô tả: Companies  
Loại: model  
Kế thừa: `format.address.mixin`, `mail.thread`  
Thuộc tính: _description=Companies, _order=sequence, name, _parent_store=True, _check_company_auto=True

## Số liệu

- Trường: 357 (Xboss 196, chuẩn bị sửa 4)
- Hàm: 290 (ghi đè hàm chuẩn 7, ghi đè không gọi super 1)
- Nút: 2 (Xboss 0); báo cáo 6; cron 2; record rule 4
- Phát hiện: {'Cao': 9, 'Trung bình': 117, 'Thấp': 179, 'Thông tin': 28}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| base | Chuẩn Odoo | define | models/res_company.py:15 |
| base | Chuẩn Odoo | extend | populate/res_company.py:10 |
| social_media | Chuẩn Odoo | extend | models/res_company.py:7 |
| web | Chuẩn Odoo | extend | models/models.py:1162 |
| xb_base | Tùy chỉnh Xboss | extend | models/res_company.py:5 |
| xb_company_property | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_users | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| barcodes | Chuẩn Odoo | extend | models/res_company.py:6 |
| onboarding | Chuẩn Odoo | extend | models/res_company.py:7 |
| resource | Chuẩn Odoo | extend | models/res_company.py:7 |
| xb_report_fonts | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| mail | Chuẩn Odoo | extend | models/res_company.py:7 |
| muk_web_appsbar | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_features_activate_inter_company | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_token_expiration | Tùy chỉnh Xboss | extend | models/res_company.py:6 |
| product | Chuẩn Odoo | extend | models/res_company.py:6 |
| sh_backmate_theme_adv | Tùy chỉnh Xboss | extend | models/back_theme_config_model.py:8 |
| sh_backmate_theme_adv | Tùy chỉnh Xboss | extend | models/global_search.py:8 |
| sh_backmate_theme_adv | Tùy chỉnh Xboss | extend | models/push_notification.py:12 |
| xb_inter_company_base | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| hr | Chuẩn Odoo | extend | models/res_company.py:7 |
| muk_web_theme | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| sms | Chuẩn Odoo | extend | models/res_company.py:6 |
| udoo_om_ux | Tùy chỉnh Xboss | extend | models/res_company.py:7 |
| xb_partner | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_qweb_templates | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| cc1_report | Tùy chỉnh Xboss | extend | models/res_company.py:9 |
| hr_attendance | Chuẩn Odoo | extend | models/res_company.py:10 |
| hr_contract | Chuẩn Odoo | extend | models/res_company.py:7 |
| payment | Chuẩn Odoo | extend | models/res_company.py:6 |
| xb_approval_document | Tùy chỉnh Xboss | extend | models/res_company.py:28 |
| xb_approvals | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_document_base | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_appraisal | Tùy chỉnh Xboss | extend | models/res_company.py:7 |
| xb_partner_type | Tùy chỉnh Xboss | extend | models/res_company.py:3 |
| xb_sign | Tùy chỉnh Xboss | extend | models/res_company.py:7 |
| account | Chuẩn Odoo | extend | models/company.py:52 |
| account | Chuẩn Odoo | extend | populate/res_company.py:13 |
| cc1_hr_department | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| sh_activities_management_basic | Tùy chỉnh Xboss | extend | models/activity_config_setting.py:7 |
| stock | Chuẩn Odoo | extend | models/res_company.py:7 |
| website | Chuẩn Odoo | extend | models/res_company.py:8 |
| xb_document_storage | Tùy chỉnh Xboss | extend | models/res_company.py:12 |
| xb_helpdesk | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_appraisal_survey | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_meal | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_planning | Tùy chỉnh Xboss | extend | models/res_company.py:7 |
| account_move_name_sequence | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| account_spread_cost_revenue | Tùy chỉnh Xboss | extend | models/res_company.py:5 |
| hr_expense | Chuẩn Odoo | extend | models/res_company.py:6 |
| hr_timesheet | Chuẩn Odoo | extend | models/res_company.py:8 |
| product_lot_sequence | Tùy chỉnh Xboss | extend | models/res_company.py:7 |
| project_role | Tùy chỉnh Xboss | extend | models/res_company.py:7 |
| purchase | Chuẩn Odoo | extend | models/res_company.py:6 |
| purchase | Chuẩn Odoo | extend | populate/purchase.py:14 |
| sh_web_push_notifications | Tùy chỉnh Xboss | extend | models/push_notification.py:12 |
| xb_account_accountant | Tùy chỉnh Xboss | extend | models/res_company.py:7 |
| xb_account_base | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_account_reconciliation | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_bank_currency_rate | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_maintenance_approval | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_material_requisition | Tùy chỉnh Xboss | extend | models/res_company.py:3 |
| xb_project_issue | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_theme_customize | Tùy chỉnh Xboss | extend | models/res_company.py:13 |
| xb_vehicle_booking_approval | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| cc1_account_accountant | Tùy chỉnh Xboss | extend | models/res_company.py:56 |
| cc1_hr_attendance_validation | Tùy chỉnh Xboss | extend | models/res_company.py:5 |
| hotfix_account_move_name_sequence | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| project_timesheet_holidays | Chuẩn Odoo | extend | models/res_company.py:7 |
| purchase_stock | Chuẩn Odoo | extend | models/res_company.py:7 |
| sale | Chuẩn Odoo | extend | models/res_company.py:7 |
| xb_account | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_currency_conversion_diff | Tùy chỉnh Xboss | extend | models/company.py:4 |
| xb_equipment_allocation_approval | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_account | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_contract_salary_holidays | Tùy chỉnh Xboss | extend | models/res_company.py:7 |
| xb_hr_overtime | Tùy chỉnh Xboss | extend | models/res_company.py:6 |
| xb_hr_recruitment_extract | Tùy chỉnh Xboss | extend | models/res_company.py:17 |
| xb_material_requisition_approval | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| cc1_planning | Tùy chỉnh Xboss | extend | models/res_company.py:7 |
| cc1_scm | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| hotfix_cc1_scm | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| l10n_vn_xb | Tùy chỉnh Xboss | extend | models/res_company.py:5 |
| sale_management | Chuẩn Odoo | extend | models/res_company.py:7 |
| sale_stock | Chuẩn Odoo | extend | models/res_company.py:7 |
| setu_cash_flow_forecasting | Tùy chỉnh Xboss | extend | models/res_company.py:11 |
| stock_landed_costs | Chuẩn Odoo | extend | models/res_company.py:7 |
| xb_account_lock_date | Tùy chỉnh Xboss | extend | models/res_company.py:3 |
| xb_attendance_device_face | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_expense | Tùy chỉnh Xboss | extend | models/res_company.py:5 |
| xb_hr_overtime_attendance | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_overtime_timesheet | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_payroll | Tùy chỉnh Xboss | extend | models/res_company.py:13 |
| xb_hr_recruitment_approval | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_timesheet_approval | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_loan_management | Tùy chỉnh Xboss | extend | models/res_company.py:9 |
| xb_purchase_requisition | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| gt_secondary_uom | Tùy chỉnh Xboss | extend | models/res_company.py:6 |
| l10n_vn_xb_account_auto_transfer | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| l10n_vn_xb_hr_account | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| l10n_vn_xb_hr_payroll | Tùy chỉnh Xboss | extend | models/res_company.py:37 |
| l10n_vn_xb_loan_management | Tùy chỉnh Xboss | extend | models/res_company.py:5 |
| l10n_vn_xb_vat_counterpart | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| sh_register_payment_so_po | Tùy chỉnh Xboss | extend | models/res_config_settings.py:5 |
| xb_account_asset | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_account_budget_job_costing | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_account_reports | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_foreign_trade | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_employee_advance | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_overtime_payroll | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_overtime_timesheet_attendance | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_payroll_account | Tùy chỉnh Xboss | extend | models/res_company.py:5 |
| xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_payroll_meal | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_timesheet_payroll | Tùy chỉnh Xboss | extend | models/res_company.py:6 |
| xb_inter_company_sale_purchase | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_loan_extend | Tùy chỉnh Xboss | extend | models/res_company.py:5 |
| xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | extend | models/res_company.py:8 |
| xb_sale_subscription | Tùy chỉnh Xboss | extend | models/res_company.py:7 |
| xb_stock_inter_transfer | Tùy chỉnh Xboss | extend | models/res_company.py:9 |
| cc1_project | Tùy chỉnh Xboss | extend | models/res_company.py:5 |
| hotfix_xb_account_asset | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| hotfix_xb_account_reports_4 | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| l10n_vn_xb_hr_payroll_account | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| l10n_vn_xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_account_reports_export_ods | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_expense_payroll | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_manual_attendance_planning_approvals | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_payroll_account_entry_analytic | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_inter_company_sale_purchase_stock | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| cc1_project_operation | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| l10n_vn_xb_hr_payroll_account_overtime | Tùy chỉnh Xboss | extend | models/res_company.py:11 |
| xb_account_reconciliation_extract | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| hrr4_documentary | Tùy chỉnh Xboss | extend | models/hr_birthday_notify.py:4 |
| cc1_hcm_recruitment | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| hotfix_cc1_project_operation | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| cc1_hcm_recruitment_staffing_plan | Tùy chỉnh Xboss | extend | models/company.py:3 |
| cc1_pa | Tùy chỉnh Xboss | extend | models/res_company.py:7 |
| xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_hr_expense_advance_opening | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_account_approval_loan | Tùy chỉnh Xboss | extend | models/res_company.py:5 |
| hotfix_xb_account_approval_loan | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_inter_company_sale_purchase_contract | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| deliverable_payment_plan | Tùy chỉnh Xboss | extend | models/res_company.py:3 |
| xb_account_unique_ref | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| l10n_vn_xb_edi | Tùy chỉnh Xboss | extend | models/res_company.py:7 |
| xb_purchase_warning_date | Tùy chỉnh Xboss | extend | models/res_company.py:10 |
| xb_sale_warning_date | Tùy chỉnh Xboss | extend | models/res_company.py:10 |
| xb_stock_costprice | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| hrr4_frm | Tùy chỉnh Xboss | extend | models/res_company.py:4 |
| l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | extend | models/res_company.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Company Name | `name` | Char | Chuẩn Odoo | True | False | - | related `partner_id.name` | - | base:31 | - |
| - | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | base:32 | - |
| - | `sequence` | Integer | Chuẩn Odoo | - | - | 10 | - | - | base:33 | - |
| Parent Company | `parent_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.company | base:34 | - |
| Branches | `child_ids` | One2many | Chuẩn Odoo | - | - | - | - | res.company | base:35 | - |
| - | `all_child_ids` | One2many | Chuẩn Odoo | - | - | - | - | res.company | base:36 | - |
| - | `parent_path` | Char | Chuẩn Odoo | - | - | - | - | - | base:37 | - |
| - | `parent_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_parent_ids` | res.company | base:38 | - |
| - | `root_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_parent_ids` | res.company | base:39 | - |
| Partner | `partner_id` | Many2one | Chuẩn Odoo | True | - | - | - | res.partner | base:40 | - |
| Company Tagline | `report_header` | Html | Chuẩn Odoo | - | - | - | - | - | base:41 | - |
| Report Footer | `report_footer` | Html | Chuẩn Odoo | - | - | - | - | - | base:42 | - |
| Company Details | `company_details` | Html | Chuẩn Odoo | - | - | - | - | - | base:43 | - |
| - | `is_company_details_empty` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_empty_company_details` | - | base:44 | - |
| Company Logo | `logo` | Binary | Chuẩn Odoo | - | False | _get_logo | related `partner_id.image_1920` | - | base:45 | - |
| - | `logo_web` | Binary | Chuẩn Odoo | - | - | - | compute `_compute_logo_web` (lưu) | - | base:48 | - |
| - | `uses_default_logo` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_uses_default_logo` (lưu) | - | base:49 | - |
| Currency | `currency_id` | Many2one | Chuẩn Odoo | True | - | lambda self: self._default_currency_id() | - | res.currency | base:50 | - |
| Accepted Users | `user_ids` | Many2many | Chuẩn Odoo | - | - | - | - | res.users | base:51 | - |
| - | `street` | Char | Chuẩn Odoo | - | - | - | compute `_compute_address` | - | base:52 | - |
| - | `street2` | Char | Chuẩn Odoo | - | - | - | compute `_compute_address` | - | base:53 | - |
| - | `zip` | Char | Chuẩn Odoo | - | - | - | compute `_compute_address` | - | base:54 | - |
| - | `city` | Char | Chuẩn Odoo | - | - | - | compute `_compute_address` | - | base:55 | - |
| State/Province | `state_id` | Many2one | Chuẩn bị ghi đè | - | - | - | compute `_compute_address` | res.country.state | base:56 | xb_partner |
| - | `bank_ids` | One2many | Chuẩn Odoo | - | False | - | related `partner_id.bank_ids` | - | base:60 | - |
| Country | `country_id` | Many2one | Chuẩn bị ghi đè | - | - | - | compute `_compute_address` | res.country | base:61 | xb_partner |
| - | `email` | Char | Chuẩn Odoo | - | False | - | related `partner_id.email` | - | base:62 | - |
| - | `phone` | Char | Chuẩn Odoo | - | False | - | related `partner_id.phone` | - | base:63 | - |
| - | `mobile` | Char | Chuẩn Odoo | - | False | - | related `partner_id.mobile` | - | base:64 | - |
| - | `website` | Char | Chuẩn Odoo | - | False | - | related `partner_id.website` | - | base:65 | - |
| Tax ID | `vat` | Char | Chuẩn Odoo | - | False | - | related `partner_id.vat` | - | base:66 | - |
| Company ID | `company_registry` | Char | Chuẩn Odoo | - | False | - | related `partner_id.company_registry` | - | base:67 | - |
| Paper format | `paperformat_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.ref('base.paperformat_euro', raise_if_not_found=False) | - | report.paperformat | base:68 | - |
| Document Template | `external_report_layout_id` | Many2one | Chuẩn Odoo | - | - | - | - | ir.ui.view | base:69 | - |
| - | `font` | Selection | Chuẩn bị ghi đè | - | - | Lato | - | `Lato` = Lato; `Roboto` = Roboto; `Open_Sans` = Open Sans; `Montserrat` = Montserrat; `Oswald` = Oswald; `Raleway` = Raleway; `Tajawal` = Tajawal | base:70 | xb_report_fonts |
| - | `primary_color` | Char | Chuẩn Odoo | - | - | - | - | - | base:71 | - |
| - | `secondary_color` | Char | Chuẩn Odoo | - | - | - | - | - | base:72 | - |
| - | `color` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_color` | - | base:73 | - |
| - | `layout_background` | Selection | Chuẩn Odoo | True | - | Blank | - | `Blank` = Blank; `Geometric` = Geometric; `Custom` = Custom | base:74 | - |
| Background Image | `layout_background_image` | Binary | Chuẩn Odoo | - | - | - | - | - | base:75 | - |
| Twitter Account | `social_twitter` | Char | Chuẩn Odoo | - | - | - | - | - | social_media:10 | - |
| Facebook Account | `social_facebook` | Char | Chuẩn Odoo | - | - | - | - | - | social_media:11 | - |
| GitHub Account | `social_github` | Char | Chuẩn Odoo | - | - | - | - | - | social_media:12 | - |
| LinkedIn Account | `social_linkedin` | Char | Chuẩn Odoo | - | - | - | - | - | social_media:13 | - |
| Youtube Account | `social_youtube` | Char | Chuẩn Odoo | - | - | - | - | - | social_media:14 | - |
| Instagram Account | `social_instagram` | Char | Chuẩn Odoo | - | - | - | - | - | social_media:15 | - |
| TikTok Account | `social_tiktok` | Char | Chuẩn Odoo | - | - | - | - | - | social_media:16 | - |
| Code | `code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_base:8 | - |
| Company Property | `property_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | company.property | xb_company_property:8 | - |
| Nomenclature | `nomenclature_id` | Many2one | Chuẩn Odoo | - | - | _get_default_nomenclature | - | barcode.nomenclature | barcodes:12 | - |
| Working Hours | `resource_calendar_ids` | One2many | Chuẩn Odoo | - | - | - | - | resource.calendar | resource:10 | - |
| Default Working Hours | `resource_calendar_id` | Many2one | Chuẩn Odoo | - | - | - | - | resource.calendar | resource:12 | - |
| Email Domain | `alias_domain_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self._default_alias_domain_id() | - | mail.alias.domain | mail:14 | - |
| Alias Domain Name | `alias_domain_name` | Char | Chuẩn Odoo | - | True | - | related `alias_domain_id.name` | - | mail:17 | - |
| Bounce Email | `bounce_email` | Char | Chuẩn Odoo | - | - | - | compute `_compute_bounce` | - | mail:18 | - |
| Bounce | `bounce_formatted` | Char | Chuẩn Odoo | - | - | - | compute `_compute_bounce` | - | mail:19 | - |
| Catchall Email | `catchall_email` | Char | Chuẩn Odoo | - | - | - | compute `_compute_catchall` | - | mail:20 | - |
| Catchall | `catchall_formatted` | Char | Chuẩn Odoo | - | - | - | compute `_compute_catchall` | - | mail:21 | - |
| Default From | `default_from_email` | Char | Chuẩn Odoo | - | True | - | related `alias_domain_id.default_from_email` | - | mail:22 | - |
| Formatted Email | `email_formatted` | Char | Chuẩn Odoo | - | - | - | compute `_compute_email_formatted` | - | mail:27 | - |
| Email Header Color | `email_primary_color` | Char | Chuẩn Odoo | - | False | - | compute `_compute_email_primary_color` (lưu) | - | mail:30 | - |
| Email Button Color | `email_secondary_color` | Char | Chuẩn Odoo | - | False | - | compute `_compute_email_secondary_color` (lưu) | - | mail:33 | - |
| Apps Menu Footer Image | `appbar_image` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | muk_web_appsbar:12 | - |
| Setup Inter-Company Base | `inter_company_base` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_features_activate_inter_company:7 | - |
| Default Token Lifetime | `rotating_token_life` | Float | Tùy chỉnh Xboss | - | - | 0.0 | - | - | xb_token_expiration:9 | - |
| Company Name Logo | `company_name_logo` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | sh_backmate_theme_adv:11 | - |
| Enable Menu Global Search | `enable_menu_search` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | sh_backmate_theme_adv:11 | - |
| Enable Web Push Notification | `enable_web_push_notification` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | sh_backmate_theme_adv:15 | sh_web_push_notifications |
| Api Key | `api_key` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sh_backmate_theme_adv:16 | sh_web_push_notifications |
| Vapid | `vapid` | Char | Tùy chỉnh Xboss | - | False | - | - | - | sh_backmate_theme_adv:17 | sh_web_push_notifications |
| Config Details | `config_details` | Text | Tùy chỉnh Xboss | - | - | - | - | - | sh_backmate_theme_adv:18 | sh_web_push_notifications |
| Inter-Company User | `intercompany_user_id` | Many2one | Tùy chỉnh Xboss | - | - | SUPERUSER_ID | - | res.users | xb_inter_company_base:7 | - |
| Inter-Company Purchase/Sale | `inter_company_sale_purchase` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_inter_company_base:12 | - |
| Inter-Company Invoice | `inter_company_invoice` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_inter_company_base:13 | - |
| Store Inter-Company Purchase/Sales Products | `inter_company_sale_purchase_stock` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_inter_company_base:14 | - |
| # emails to send | `hr_presence_control_email_amount` | Integer | Chuẩn Odoo | - | - | - | - | - | hr:10 | - |
| Valid IP addresses | `hr_presence_control_ip_list` | Char | Chuẩn Odoo | - | - | - | - | - | hr:11 | - |
| Employee Properties | `employee_properties_definition` | PropertiesDefinition | Chuẩn Odoo | - | - | - | - | - | hr:12 | - |
| Company Favicon | `favicon` | Binary | Tùy chỉnh Xboss | - | - | _get_default_favicon | - | - | muk_web_theme:12 | xb_theme_customize |
| Apps Menu Background Image | `background_image` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | muk_web_theme:17 | - |
| - | `menus_preset` | Many2many | Tùy chỉnh Xboss | - | - | - | - | ir.ui.menu | udoo_om_ux:10 | - |
| Street | `street_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.street | xb_partner:8 | - |
| District | `district_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.district | xb_partner:9 | - |
| Ward | `ward_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.ward | xb_partner:10 | - |
| Not Display Address | `not_display_address` | Char | Tùy chỉnh Xboss | - | - | - | related `country_id.not_display_address` | - | xb_partner:11 | xb_partner_type |
| Not Display Address | `display_address` | Char | Tùy chỉnh Xboss | - | - | - | related `country_id.display_address` | - | xb_partner:12 | - |
| Style | `style_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.ref('xb_qweb_templates.df_style_for_all_reports', False) | - | report.template.style | xb_qweb_templates:7 | - |
| Watermark PDF | `pdf_watermark` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | xb_qweb_templates:13 | - |
| Watermark Filename | `pdf_watermark_fname` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_qweb_templates:18 | - |
| Last Pages PDF | `pdf_last_page` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | xb_qweb_templates:19 | - |
| Last Pages Filename | `pdf_last_page_fname` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_qweb_templates:26 | - |
| ISO | `iso` | Binary | Tùy chỉnh Xboss | - | - | - | - | - | cc1_report:12 | - |
| Count Extra Hours | `hr_attendance_overtime` | Boolean | Chuẩn Odoo | - | - | - | - | - | hr_attendance:16 | - |
| Extra Hours Starting Date | `overtime_start_date` | Date | Chuẩn Odoo | - | - | - | - | - | hr_attendance:17 | - |
| Tolerance Time In Favor Of Company | `overtime_company_threshold` | Integer | Chuẩn Odoo | - | - | 0 | - | - | hr_attendance:18 | - |
| Tolerance Time In Favor Of Employee | `overtime_employee_threshold` | Integer | Chuẩn Odoo | - | - | 0 | - | - | hr_attendance:19 | - |
| Display Extra Hours | `hr_attendance_display_overtime` | Boolean | Chuẩn Odoo | - | - | - | - | - | hr_attendance:20 | - |
| Attendance Mode | `attendance_kiosk_mode` | Selection | Chuẩn Odoo | - | - | barcode_manual | - | `barcode` = Barcode / RFID; `barcode_manual` = Barcode / RFID and Manual Selection; `manual` = Manual Selection | hr_attendance:21 | - |
| Barcode Source | `attendance_barcode_source` | Selection | Chuẩn Odoo | - | - | front | - | `scanner` = Scanner; `front` = Front Camera; `back` = Back Camera | hr_attendance:26 | - |
| - | `attendance_kiosk_delay` | Integer | Chuẩn Odoo | - | - | 10 | - | - | hr_attendance:31 | - |
| - | `attendance_kiosk_key` | Char | Chuẩn Odoo | - | - | lambda s: uuid.uuid4().hex | - | - | hr_attendance:32 | - |
| - | `attendance_kiosk_url` | Char | Chuẩn Odoo | - | - | - | compute `_compute_attendance_kiosk_url` | - | hr_attendance:33 | - |
| Employee PIN Identification | `attendance_kiosk_use_pin` | Boolean | Chuẩn Odoo | - | - | - | - | - | hr_attendance:34 | - |
| Attendance From Systray | `attendance_from_systray` | Boolean | Chuẩn Odoo | - | - | True | - | - | hr_attendance:35 | - |
| Contract Expiry Notice Period | `contract_expiration_notice_period` | Integer | Chuẩn Odoo | - | - | 7 | - | - | hr_contract:10 | - |
| Work Permit Expiry Notice Period | `work_permit_expiration_notice_period` | Integer | Chuẩn Odoo | - | - | 60 | - | - | hr_contract:11 | - |
| Selected onboarding payment method | `payment_onboarding_payment_method` | Selection | Chuẩn Odoo | - | - | - | - | `paypal` = PayPal; `stripe` = Stripe; `manual` = Manual; `other` = Other | payment:9 | - |
| Unique Document Name | `unique_doc_name` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_document_base:7 | - |
| Automatically Generate Appraisals | `appraisal_plan` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_appraisal:19 | - |
| - | `assessment_note_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.appraisal.note | xb_hr_appraisal:20 | - |
| - | `appraisal_employee_feedback_template` | Html | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_appraisal:21 | - |
| - | `appraisal_manager_feedback_template` | Html | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_appraisal:22 | - |
| - | `appraisal_confirm_mail_template` | Many2one | Tùy chỉnh Xboss | - | - | _get_default_appraisal_confirm_mail_template | - | mail.template | xb_hr_appraisal:23 | - |
| Create an Appraisal after recruitment | `duration_after_recruitment` | Integer | Tùy chỉnh Xboss | - | - | 6 | - | - | xb_hr_appraisal:26 | - |
| Create a first Appraisal after | `duration_first_appraisal` | Integer | Tùy chỉnh Xboss | - | - | 6 | - | - | xb_hr_appraisal:27 | - |
| Create a second Appraisal after | `duration_next_appraisal` | Integer | Tùy chỉnh Xboss | - | - | 12 | - | - | xb_hr_appraisal:28 | - |
| Field Required | `field_required` | Char | Tùy chỉnh Xboss | - | - | - | related `partner_id.partner_type_id.field_required` | - | xb_partner_type:6 | - |
| Sign Default Terms and Conditions | `sign_terms` | Html | Tùy chỉnh Xboss | - | - | <h1 style="text-align: center; ">Terms &amp; Conditions</h1>         <p>Your conditions...</p> | - | - | xb_sign:10 | - |
| Sign Terms & Conditions format | `sign_terms_type` | Selection | Tùy chỉnh Xboss | - | - | plain | - | `plain` = Terms in Email; `html` = Terms as Web Page | xb_sign:13 | - |
| Sign Default Terms and Conditions as a Web page | `sign_terms_html` | Html | Tùy chỉnh Xboss | - | - | <h1 style="text-align: center; ">Terms &amp; Conditions</h1>         <p>Your conditions...</p> | - | - | xb_sign:17 | - |
| - | `fiscalyear_last_day` | Integer | Chuẩn Odoo | True | - | 31 | - | - | account:57 | - |
| - | `fiscalyear_last_month` | Selection | Chuẩn Odoo | True | - | 12 | - | `MONTH_SELECTION` | account:58 | - |
| Journals Entries Lock Date | `period_lock_date` | Date | Chuẩn Odoo | - | - | - | - | - | account:59 | - |
| All Users Lock Date | `fiscalyear_lock_date` | Date | Chuẩn Odoo | - | - | - | - | - | account:64 | - |
| Tax Return Lock Date | `tax_lock_date` | Date | Chuẩn Odoo | - | - | - | - | - | account:69 | - |
| - | `max_tax_lock_date` | Date | Chuẩn Odoo | - | - | - | compute `_compute_max_tax_lock_date` | - | account:73 | - |
| Inter-Banks Transfer Account | `transfer_account_id` | Many2one | Chuẩn bị ghi đè | - | - | - | - | account.account | account:74 | xb_account |
| Expects a Chart of Accounts | `expects_chart_of_accounts` | Boolean | Chuẩn Odoo | - | - | True | - | - | account:77 | - |
| - | `chart_template` | Selection | Chuẩn Odoo | - | - | - | - | `_chart_template_selection` | account:78 | - |
| Prefix of the bank accounts | `bank_account_code_prefix` | Char | Chuẩn Odoo | - | - | - | - | - | account:79 | - |
| Prefix of the cash accounts | `cash_account_code_prefix` | Char | Chuẩn Odoo | - | - | - | - | - | account:80 | - |
| Cash Difference Income | `default_cash_difference_income_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:81 | - |
| Cash Difference Expense | `default_cash_difference_expense_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:82 | - |
| Journal Suspense Account | `account_journal_suspense_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:83 | - |
| Journal Outstanding Receipts | `account_journal_payment_debit_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:84 | - |
| Journal Outstanding Payments | `account_journal_payment_credit_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:85 | - |
| Cash Discount Write-Off Gain Account | `account_journal_early_pay_discount_gain_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:86 | - |
| Cash Discount Write-Off Loss Account | `account_journal_early_pay_discount_loss_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:87 | - |
| Prefix of the transfer accounts | `transfer_account_code_prefix` | Char | Chuẩn Odoo | - | - | - | - | - | account:88 | - |
| Default Sale Tax | `account_sale_tax_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.tax | account:89 | - |
| Default Purchase Tax | `account_purchase_tax_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.tax | account:90 | - |
| Tax Calculation Rounding Method | `tax_calculation_rounding_method` | Selection | Chuẩn Odoo | - | - | round_per_line | - | `round_per_line` = Round per Line; `round_globally` = Round Globally | account:91 | - |
| Exchange Gain or Loss Journal | `currency_exchange_journal_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.journal | account:95 | - |
| Gain Exchange Rate Account | `income_currency_exchange_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:96 | - |
| Loss Exchange Rate Account | `expense_currency_exchange_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:102 | - |
| Use anglo-saxon accounting | `anglo_saxon_accounting` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:108 | - |
| Bank Journals | `bank_journal_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.journal | account:109 | - |
| Default incoterm | `incoterm_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.incoterms | account:110 | - |
| Display QR-code on invoices | `qr_code` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:113 | - |
| Email by default | `invoice_is_email` | Boolean | Chuẩn Odoo | - | - | True | - | - | account:115 | - |
| Download by default | `invoice_is_download` | Boolean | Chuẩn Odoo | - | - | True | - | - | account:116 | - |
| Total amount of invoice in letters | `display_invoice_amount_total_words` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:117 | - |
| Sales Credit Limit | `account_use_credit_limit` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:118 | - |
| Opening Journal Entry | `account_opening_move_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.move | account:122 | - |
| Opening Journal | `account_opening_journal_id` | Many2one | Chuẩn Odoo | - | False | - | related `account_opening_move_id.journal_id` | account.journal | account:123 | - |
| Opening Entry | `account_opening_date` | Date | Chuẩn Odoo | True | - | lambda self: fields.Date.context_today(self).replace(month=1, day=1) | - | - | account:124 | - |
| Default Terms and Conditions | `invoice_terms` | Html | Chuẩn Odoo | - | - | - | - | - | account:126 | - |
| Terms & Conditions format | `terms_type` | Selection | Chuẩn Odoo | - | - | plain | - | `plain` = Add a Note; `html` = Add a link to a Web Page | account:127 | - |
| Default Terms and Conditions as a Web page | `invoice_terms_html` | Html | Chuẩn Odoo | - | False | - | compute `_compute_invoice_terms_html` (lưu) | - | account:129 | - |
| Default PoS Receivable Account | `account_default_pos_receivable_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:134 | - |
| - | `expense_accrual_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:137 | - |
| - | `revenue_accrual_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:141 | - |
| - | `automatic_entry_default_journal_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.journal | account:145 | - |
| - | `country_code` | Char | Chuẩn Odoo | - | - | - | related `country_id.code` | - | account:153 | - |
| Fiscal Country | `account_fiscal_country_id` | Many2one | Chuẩn Odoo | - | False | - | compute `compute_account_tax_fiscal_country` (lưu) | res.country | account:156 | - |
| l10n-used countries | `account_enabled_tax_country_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_account_enabled_tax_country_ids` | res.country | account:164 | - |
| Use Cash Basis | `tax_exigibility` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:172 | - |
| Cash Basis Journal | `tax_cash_basis_journal_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.journal | account:173 | - |
| Base Tax Received Account | `account_cash_basis_base_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:177 | - |
| Storno accounting | `account_storno` | Boolean | Chuẩn Odoo | - | False | - | - | - | account:186 | - |
| - | `fiscal_position_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.fiscal.position | account:189 | - |
| Foreign VAT countries | `multi_vat_foreign_country_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_multi_vat_foreign_country` | res.country | account:190 | - |
| Quick encoding | `quick_edit_mode` | Selection | Chuẩn Odoo | - | - | - | - | `out_invoices` = Customer Invoices; `in_invoices` = Vendor Bills; `out_and_in_invoices` = Customer Invoices and Vendor Bills | account:198 | - |
| Separate account for income discount | `account_discount_income_allocation_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:206 | - |
| Separate account for expense discount | `account_discount_expense_allocation_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:207 | - |
| HR Management Department | `hr_department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.department | cc1_hr_department:13 | - |
| HR Department Legal Name | `hr_department_legal_name` | Char | Tùy chỉnh Xboss | - | - | lambda self: self._default_hr_department_legal_name() | - | - | cc1_hr_department:18 | - |
| HR Department Legal Name Abbreviation | `hr_department_legal_name_short` | Char | Tùy chỉnh Xboss | - | - | lambda self: self._default_hr_department_legal_name_short() | - | - | cc1_hr_department:23 | - |
| C&B Department Partner | `cnb_contact_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | cc1_hr_department:28 | - |
| - | `sh_planned_table` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | sh_activities_management_basic:10 | - |
| - | `sh_all_table` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | sh_activities_management_basic:11 | - |
| - | `sh_completed_table` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | sh_activities_management_basic:12 | - |
| - | `sh_due_table` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | sh_activities_management_basic:13 | - |
| - | `sh_cancel_table` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | sh_activities_management_basic:14 | - |
| - | `sh_display_multi_user` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | sh_activities_management_basic:15 | - |
| - | `sh_display_all_activities_counter` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | sh_activities_management_basic:16 | - |
| - | `sh_display_planned_activities_counter` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | sh_activities_management_basic:17 | - |
| - | `sh_display_completed_activities_counter` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | sh_activities_management_basic:18 | - |
| - | `sh_display_overdue_activities_counter` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | sh_activities_management_basic:19 | - |
| - | `sh_display_cancelled_activities_counter` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | sh_activities_management_basic:20 | - |
| - | `sh_display_all_activities_table` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | sh_activities_management_basic:21 | - |
| - | `sh_display_planned_activities_table` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | sh_activities_management_basic:22 | - |
| - | `sh_display_completed_activities_table` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | sh_activities_management_basic:23 | - |
| - | `sh_display_overdue_activities_table` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | sh_activities_management_basic:24 | - |
| - | `sh_display_cancelled_activities_table` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | sh_activities_management_basic:25 | - |
| Internal Transit Location | `internal_transit_location_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.location | stock:18 | - |
| Email Confirmation picking | `stock_move_email_validation` | Boolean | Chuẩn Odoo | - | - | False | - | - | stock:20 | - |
| Email Template confirmation picking | `stock_mail_confirmation_template_id` | Many2one | Chuẩn Odoo | - | - | _default_confirmation_mail_template | - | mail.template | stock:21 | - |
| Annual Inventory Month | `annual_inventory_month` | Selection | Chuẩn Odoo | - | - | 12 | - | `1` = January; `2` = February; `3` = March; `4` = April; `5` = May; `6` = June; `7` = July; `8` = August; `9` = September; `10` = October; `11` = November; `12` = December | stock:25 | - |
| Day of the month | `annual_inventory_day` | Integer | Chuẩn Odoo | - | - | 31 | - | - | stock:41 | - |
| - | `website_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_website_id` (lưu) | website | website:11 | - |
| Qr Tranfer Data Format | `document_qr_tranfer_data_format` | Text | Tùy chỉnh Xboss | - | - | QR_TRANFER_DATA_FORMAT | - | - | xb_document_storage:15 | - |
| Default Helpdesk Team | `default_helpdesk_team_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | helpdesk.team | xb_helpdesk:18 | - |
| Team Default Ticket Types | `team_default_ticket_type_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | helpdesk.ticket.type | xb_helpdesk:21 | - |
| - | `appraisal_survey_template_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | survey.survey | xb_hr_appraisal_survey:10 | - |
| Set Employee Price | `set_meal_employee_price` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_meal:7 | - |
| Employee Price | `meal_emp_price` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_meal:8 | - |
| Rate Of Shift Generation | `planning_generation_interval` | Integer | Tùy chỉnh Xboss | True | False | 6 | - | - | xb_planning:10 | - |
| Can Employee Un-Assign Themselves? | `planning_allow_self_unassign` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_planning:12 | - |
| Days before shift for unassignment | `planning_self_unassign_days_before` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_planning:14 | - |
| Bank Journal Entry Sequence | `bank_journal_sequence_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_bank_journal_sequence_id` (lưu) | ir.sequence | account_move_name_sequence:7 | hotfix_account_move_name_sequence |
| Cash Journal Entry Sequence | `cash_journal_sequence_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_cash_journal_sequence_id` (lưu) | ir.sequence | account_move_name_sequence:16 | hotfix_account_move_name_sequence |
| Revenue Spread Account | `default_spread_revenue_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | account_spread_cost_revenue:8 | - |
| Expense Spread Account | `default_spread_expense_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | account_spread_cost_revenue:12 | - |
| Revenue Spread Journal | `default_spread_revenue_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | account_spread_cost_revenue:16 | - |
| Expense Spread Journal | `default_spread_expense_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | account_spread_cost_revenue:20 | - |
| - | `allow_spread_planning` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | account_spread_cost_revenue:24 | - |
| Auto-post spread lines | `force_move_auto_post` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | account_spread_cost_revenue:29 | - |
| Auto-archive spread | `auto_archive_spread` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | account_spread_cost_revenue:34 | - |
| Default Expense Category | `expense_product_id` | Many2one | Chuẩn Odoo | - | - | - | - | product.product | hr_expense:9 | - |
| Default Expense Journal | `expense_journal_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.journal | hr_expense:15 | - |
| Payment methods available for expenses paid by company | `company_expense_allowed_payment_method_line_ids` | Many2many | Chuẩn Odoo | - | - | - | - | account.payment.method.line | hr_expense:22 | - |
| Project Time Unit | `project_time_mode_id` | Many2one | Chuẩn Odoo | - | - | _default_project_time_mode_id | - | uom.uom | hr_timesheet:31 | - |
| Timesheet Encoding Unit | `timesheet_encode_uom_id` | Many2one | Chuẩn Odoo | - | - | _default_timesheet_encode_uom_id | - | uom.uom | hr_timesheet:36 | - |
| Internal Project | `internal_project_id` | Many2one | Chuẩn Odoo | - | - | - | - | project.project | hr_timesheet:38 | - |
| Sequence Number of Digits | `lot_sequence_padding` | Integer | Tùy chỉnh Xboss | - | - | 7 | - | - | product_lot_sequence:10 | - |
| Projects Inherit Assignments | `project_inherit_assignments` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | project_role:10 | - |
| Limit Project Role to Assignments | `project_limit_role_to_assignments` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | project_role:14 | - |
| Purchase Lead Time | `po_lead` | Float | Chuẩn Odoo | True | - | 0.0 | - | - | purchase:9 | - |
| Purchase Order Modification | `po_lock` | Selection | Chuẩn Odoo | - | - | edit | - | `edit` = Allow to edit purchase orders; `lock` = Confirmed purchase orders are not editable | purchase:15 | - |
| Levels of Approvals | `po_double_validation` | Selection | Chuẩn Odoo | - | - | one_step | - | `one_step` = Confirm purchase orders in one step; `two_step` = Get 2 levels of approvals to confirm a purchase order | purchase:21 | - |
| Double validation amount | `po_double_validation_amount` | Monetary | Chuẩn Odoo | - | - | 5000 | - | - | purchase:27 | - |
| VAT Counterpart Account | `vat_ctp_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account_base:7 | - |
| General Employee Payable Account | `general_employee_payable_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account_base:8 | - |
| Employee Advance Account | `advance_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account_base:11 | - |
| Gain Currency Conversion Account | `currency_conversion_diff_income_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account_base:14 | - |
| Loss Currency Conversion Account | `currency_conversion_diff_expense_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account_base:17 | - |
| Importing VAT Counter Part Account | `import_vat_ctp_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account_base:19 | - |
| Exporting VAT Counter Part Account | `export_vat_ctp_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account_base:21 | - |
| Borrowing Loan Account | `borrowing_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account_base:23 | - |
| Lending Loan Account | `lending_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account_base:24 | - |
| Deferred Revenue Account | `deferred_revenue_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account_base:25 | - |
| Prepaid Expense Account | `prepaid_expense_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account_base:26 | - |
| Is Required Journal | `is_required_journal` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_base:27 | - |
| Main Bank | `main_currency_bank_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.bank | xb_bank_currency_rate:7 | - |
| Material Items CSV Template | `csv_template` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | xb_material_requisition:6 | - |
| Timesheets On Issues | `module_xb_project_issue_sheet` | Selection | Tùy chỉnh Xboss | - | - | - | - | `0` = Do not track working hours on issues; `1` = Activate timesheets on issues | xb_project_issue:7 | - |
| Check lock date by parent company | `is_check_lock_date_by_parent` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | cc1_account_accountant:59 | - |
| Working Schedules Without Attendance Check | `no_attendance_check_calendar_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | resource.calendar | cc1_hr_attendance_validation:8 | - |
| Time Off Task | `leave_timesheet_task_id` | Many2one | Chuẩn Odoo | - | - | - | - | project.task | project_timesheet_holidays:10 | - |
| Days to Purchase | `days_to_purchase` | Float | Chuẩn Odoo | - | - | - | - | - | purchase_stock:10 | - |
| Online Signature | `portal_confirmation_sign` | Boolean | Chuẩn Odoo | - | - | True | - | - | sale:18 | - |
| Online Payment | `portal_confirmation_pay` | Boolean | Chuẩn Odoo | - | - | - | - | - | sale:19 | - |
| Prepayment percentage | `prepayment_percent` | Float | Chuẩn Odoo | - | - | 1.0 | - | - | sale:20 | - |
| Default Quotation Validity | `quotation_validity_days` | Integer | Chuẩn Odoo | - | - | 30 | - | - | sale:24 | - |
| Discount Product | `sale_discount_product_id` | Many2one | Chuẩn Odoo | - | - | - | - | product.product | sale:30 | - |
| Deposit Product | `sale_down_payment_product_id` | Many2one | Chuẩn Odoo | - | - | - | - | product.product | sale:40 | - |
| Sale onboarding selected payment method | `sale_onboarding_payment_method` | Selection | Chuẩn Odoo | - | - | - | - | `digital_signature` = Sign online; `paypal` = PayPal; `stripe` = Stripe; `other` = Pay with another payment provider; `manual` = Manual Payment | sale:52 | - |
| One VAT Tax Only | `account_tax_one_vat` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:12 | - |
| Payment Order Seq No./Ref. | `payment_order_report_seq` | Selection | Tùy chỉnh Xboss | - | - | - | - | `[('name', _('Use Name')), ('comment', _('Use Internal Notes'))]` | xb_account:14 | hotfix_xb_account_reports_4 |
| Currency Conversion Difference Journal | `currency_conversion_diff_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_currency_conversion_diff:7 | - |
| Department - Analytic Plan | `department_analytic_plan_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.plan | xb_hr_account:7 | - |
| Extra Time Off Allocation on contract signature | `hr_contract_timeoff_auto_allocation` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_contract_salary_holidays:10 | - |
| Time Off Type | `hr_contract_timeoff_auto_allocation_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.leave.type | xb_hr_contract_salary_holidays:11 | - |
| Overtime Recognition Mode | `overtime_recognition_mode` | Selection | Tùy chỉnh Xboss | True | - | none | - | `OVERTIME_RECOGNITION_MODE` | xb_hr_overtime:9 | xb_hr_overtime_attendance, xb_hr_overtime_timesheet, xb_hr_overtime_timesheet_attendance |
| Send mode on applicant attachments | `recruitment_extract_by_ai_option_selection` | Selection | Tùy chỉnh Xboss | False | - | auto_send | - | `no_send` = Do not digitize; `manual_send` = Digitize on demand only; `auto_send` = Digitize automatically | xb_hr_recruitment_extract:20 | - |
| - | `recruitment_extract_prompt` | Text | Tùy chỉnh Xboss | - | - | prompt | - | - | xb_hr_recruitment_extract:28 | - |
| Resource Calendar | `planning_resource_calendar_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | resource.calendar | cc1_planning:10 | - |
| Manual Inventory Sequence | `manual_inventory_sequence` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | cc1_scm:7 | hotfix_cc1_scm |
| Circular Code | `circular_code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_xb:8 | - |
| Default Sale Template | `sale_order_template_id` | Many2one | Chuẩn Odoo | - | - | - | - | sale.order.template | sale_management:11 | - |
| Sales Safety Days | `security_lead` | Float | Chuẩn Odoo | True | - | 0.0 | - | - | sale_stock:10 | - |
| State of the Cash dashboard onboarding panel | `cash_dashboard_onboarding_state` | Selection | Tùy chỉnh Xboss | - | - | not_done | - | `DASHBOARD_ONBOARDING_STATES` | setu_cash_flow_forecasting:14 | - |
| State of the onboarding Fiscal Year data step | `fiscal_year_setup_data_state` | Selection | Tùy chỉnh Xboss | - | - | not_done | - | `ONBOARDING_STEP_STATES` | setu_cash_flow_forecasting:18 | - |
| State of the onboarding Forecast Category data step | `forecast_category_setup_data_state` | Selection | Tùy chỉnh Xboss | - | - | not_done | - | `ONBOARDING_STEP_STATES` | setu_cash_flow_forecasting:22 | - |
| State of the onboarding Forecast Type data step | `forecast_type_setup_data_state` | Selection | Tùy chỉnh Xboss | - | - | not_done | - | `ONBOARDING_STEP_STATES` | setu_cash_flow_forecasting:25 | - |
| - | `lc_journal_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.journal | stock_landed_costs:10 | - |
| _('Block post Journal Entry when have lock date') | `block_post_journal_entry` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_lock_date:6 | - |
| Attendance Face Collection | `attendance_face_collection_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | aws.rekognition.collection | xb_attendance_device_face:7 | - |
| Default Expense Bill Journal | `expense_bill_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_hr_expense:8 | - |
| Basic Wage Rule Category | `basic_wage_rule_categ_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.salary.rule.category | xb_hr_payroll:19 | - |
| Gross Salary Rule Category | `gross_salary_rule_categ_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.salary.rule.category | xb_hr_payroll:21 | - |
| Personal Tax Base Rule Category | `tax_base_rule_categ_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.salary.rule.category | xb_hr_payroll:23 | - |
| Net Salary Rule Category | `net_income_salary_rule_categ_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.salary.rule.category | xb_hr_payroll:25 | - |
| Payslips Auto-Generation | `payslips_auto_generation` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll:27 | - |
| Payslip Generation Mode | `payslips_auto_generation_mode` | Selection | Tùy chỉnh Xboss | True | - | contract_period | - | `batch_period` = Payslip Batch Period; `contract_period` = Contract Validity | xb_hr_payroll:30 | - |
| Generation Day | `payslips_auto_generation_day` | Integer | Tùy chỉnh Xboss | True | - | 1 | - | - | xb_hr_payroll:36 | - |
| Language | `payslips_auto_generation_lang` | Selection | Tùy chỉnh Xboss | - | - | lambda self: self.env.lang | - | `_lang_get` | xb_hr_payroll:39 | - |
| Salary Cycle | `salary_cycle_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self._default_salary_cycle() | - | hr.salary.cycle | xb_hr_payroll:43 | - |
| Borrowing Journal | `loan_borrowing_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_loan_management:12 | - |
| Lending Journal | `loan_lending_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_loan_management:13 | - |
| Requisition Journal | `requisition_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_purchase_requisition:7 | - |
| Enable Auto Paid Advance Payment (Blanket Order) | `auto_paid_adv_payment_pr` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_purchase_requisition:8 | - |
| - | `group_purchase_sec_uom` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | gt_secondary_uom:9 | - |
| - | `group_invoice_sec_uom` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | gt_secondary_uom:10 | - |
| - | `group_stock_sec_uom` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | gt_secondary_uom:11 | - |
| - | `group_sale_sec_uom` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | gt_secondary_uom:12 | - |
| - | `print_purchase_sec_uom` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | gt_secondary_uom:13 | - |
| - | `print_invoice_sec_uom` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | gt_secondary_uom:14 | - |
| - | `print_stock_sec_uom` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | gt_secondary_uom:15 | - |
| - | `print_sale_sec_uom` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | gt_secondary_uom:16 | - |
| Enable Auto Paid Advance Payment (Sale) | `auto_paid_adv_payment_so` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | sh_register_payment_so_po:8 | - |
| Enable Auto Paid Advance Payment (Purchase) | `auto_paid_adv_payment_po` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | sh_register_payment_so_po:9 | - |
| Prevent auto-post of asset depreciation lines | `force_asset_prevent_auto_post` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_asset:7 | hotfix_xb_account_asset |
| Default Job Cost Analytic Plan | `custom_job_cost_analytic_plan_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.plan | xb_account_budget_job_costing:7 | - |
| Default Job Cost Analytic Account | `custom_job_cost_analytic_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.account | xb_account_budget_job_costing:12 | - |
| Job Cost Show Plan | `custom_job_cost_show_plan_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.analytic.plan | xb_account_budget_job_costing:17 | - |
| Tax ID Issue Date | `vat_issue_date` | Date | Tùy chỉnh Xboss | - | False | - | related `partner_id.vat_issue_date` | - | xb_account_reports:7 | - |
| Default Import Tax Payment Term | `import_tax_payment_term_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_import_tax_payment_term_id` (lưu) | account.payment.term | xb_foreign_trade:7 | - |
| Default Export Tax Payment Term | `export_tax_payment_term_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_export_tax_payment_term_id` (lưu) | account.payment.term | xb_foreign_trade:14 | - |
| Default Customs Clearance Journal | `account_journal_custom_clearance_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_foreign_trade:21 | - |
| Landed Cost Journal | `landed_cost_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_foreign_trade:28 | - |
| Payslip Batch Journal Entry | `payslip_batch_journal_entry` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_payroll_account:8 | - |
| Salary Journal | `salary_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_hr_payroll_account:11 | - |
| General Overhead | `general_overhead` | Float | Tùy chỉnh Xboss | True | - | 1 | - | - | xb_hr_timesheet_payroll:9 | - |
| - | `applicable_on` | Selection | Tùy chỉnh Xboss | - | - | - | - | `sale` = Sale Order; `purchase` = Purchase Order; `sale_purchase` = Sale and Purchase Order | xb_inter_company_sale_purchase:7 | - |
| - | `so_po_auto_validation` | Selection | Tùy chỉnh Xboss | - | - | - | - | `draft` = Draft; `validated` = Validated | xb_inter_company_sale_purchase:9 | - |
| Inter-Company Sale Pricelist | `inter_sale_pricelist_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.pricelist | xb_inter_company_sale_purchase:10 | - |
| Auto-post payments from a bank debit advice | `loan_advice_auto_post_payment` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_loan_extend:8 | - |
| Manual Inverted Rate | `is_manual_inverted_rate` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_manual_currency_exchange_rate:11 | - |
| Default Payment Term For Subscription | `subscription_default_payment_term_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self._default_subscription_payment_term() | - | account.payment.term | xb_sale_subscription:14 | - |
| Days To Mark Renew Subscription | `days_to_mark_renew_subscription` | Integer | Tùy chỉnh Xboss | - | - | 5 | - | - | xb_sale_subscription:20 | - |
| Alert Days Before Close Subscription | `alert_days_before_close_subscription` | Char | Tùy chỉnh Xboss | - | - | 5,4,3,2,1 | - | - | xb_sale_subscription:23 | - |
| Inter-Warehouse Transfer | `int_wh_steps` | Selection | Tùy chỉnh Xboss | - | - | int_one_step | - | `INT_WH_STEP` | xb_stock_inter_transfer:12 | - |
| Generate Entries by Salary Rule | `payslip_rule_journal_entry` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_payroll_account_entry_analytic:7 | - |
| Group Journal Items By | `payslip_entry_group_by` | Selection | Tùy chỉnh Xboss | True | - | department | - | `company` = Company; `department` = Department; `employee` = Employee; `default` = Default | xb_hr_payroll_account_entry_analytic:12 | - |
| Warehouse | `inter_comp_warehouse_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.warehouse | xb_inter_company_sale_purchase_stock:7 | - |
| Resource Calendar For Project | `project_resource_calendar_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | resource.calendar | cc1_project_operation:7 | hotfix_cc1_project_operation |
| AI Provider | `reconciliation_ai_provider` | Selection | Tùy chỉnh Xboss | True | - | openai | - | `openai` = OpenAI | xb_account_reconciliation_extract:7 | - |
| Reconciliation AI Model | `reconciliation_extract_chatgpt_model_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | chatgpt.model | xb_account_reconciliation_extract:15 | - |
| Match threshold (%) | `reconciliation_extract_match_percent` | Float | Tùy chỉnh Xboss | - | - | 90.0 | - | - | xb_account_reconciliation_extract:20 | - |
| AI Request Timeout (seconds) | `reconciliation_extract_timeout` | Integer | Tùy chỉnh Xboss | - | - | 30 | - | - | xb_account_reconciliation_extract:25 | - |
| AI Company Notes | `reconciliation_extract_prompt` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reconciliation_extract:30 | - |
| Last Birthday Notification Date | `last_birthday_notify_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | hrr4_documentary:7 | - |
| Recruitment Base URL | `recruitment_base_url` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:7 | - |
| Recruitment Contact | `recruitment_contact_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | cc1_hcm_recruitment:8 | - |
| Staffing Plan Action | `staffing_plan_action` | Selection | Tùy chỉnh Xboss | - | - | warning | - | `none` = None; `warning` = Warning; `block` = Block | cc1_hcm_recruitment_staffing_plan:6 | - |
| - | `kpi_result_api_key` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:10 | - |
| - | `kpi_result_api_url` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:11 | - |
| Quick Create Payment | `apr_quick_create_payment` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_expense_employee_advance_request:7 | - |
| Employee Advance Accounts | `employee_advance_account_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_hr_expense_advance_opening:7 | - |
| Auto-create Outgoing Payment on new Disbursement | `auto_create_payment_on_loan_disburse` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_account_approval_loan:8 | hotfix_xb_account_approval_loan |
| - | `contract_applicable_on` | Selection | Tùy chỉnh Xboss | - | - | - | - | `sale` = Sale Contract; `purchase` = Purchase Contract; `sale_purchase` = Sale and Purchase Contract | xb_inter_company_sale_purchase_contract:7 | - |
| S-Curve Mode | `s_curve_mode` | Selection | Tùy chỉnh Xboss | - | - | month | - | `month` = Month; `week` = Week | deliverable_payment_plan:6 | - |
| Chart Amount Unit | `chart_amount_unit` | Selection | Tùy chỉnh Xboss | - | - | billion | - | `vnd` = VND; `million` = Million; `billion` = Billion | deliverable_payment_plan:11 | - |
| Duplicate Reference Policy | `ref_policy_account_duplication` | Selection | Tùy chỉnh Xboss | - | - | warning | - | `warning` = Warning; `bill` = Block in Vendor Bill; `bill_expense` = Block in Vendor Bill and Expenses; `bill_payment` = Block in Vendor Bill and Payments; `all` = Block in Vendor Bill, Expenses and P | xb_account_unique_ref:7 | - |
| KPI Board Amount Unit | `kpi_board_amount_unit` | Selection | Tùy chỉnh Xboss | - | - | billion | - | `million` = Million; `billion` = Billion | xb_website_cons_kpi_dashboard:7 | - |
| Lock Legal Number | `einvoice_lock_legal_number` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | l10n_vn_xb_edi:10 | - |
| Issue Earlier Invoice First | `einvoice_issue_earliest_invoice_first` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | l10n_vn_xb_edi:12 | - |
| _('Show Warning Validate/Post Purchase') | `show_warning_validate_post_purchase` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_purchase_warning_date:13 | - |
| _('Show Warning Validate/Post Sale') | `show_warning_validate_post_sale` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_sale_warning_date:13 | - |
| - | `period` | Selection | Tùy chỉnh Xboss | - | - | monthly | - | `monthly` = Monthly; `quarterly` = Quarterly | xb_stock_costprice:7 | - |
| Manager | `account_manager_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | hrr4_frm:7 | - |
| Chief Accountant | `account_chief_accountant_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | hrr4_frm:8 | - |
| Treasurer | `account_treasurer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | hrr4_frm:9 | - |
| Receiver | `account_receiver_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | hrr4_frm:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_enabled_tax_country_ids` | compute | ['account_fiscal_country_id'] | account |
| `account_fiscal_country_id` | compute | ['country_id'] | account |
| `account_opening_date` | field_default | lambda self: fields.Date.context_today(self).replace(month=1, day=1) | account |
| `account_opening_journal_id` | related | account_opening_move_id.journal_id | - |
| `active` | field_default | True | base |
| `alert_days_before_close_subscription` | field_default | 5,4,3,2,1 | xb_sale_subscription |
| `alias_domain_id` | field_default | lambda self: self._default_alias_domain_id() | mail |
| `alias_domain_name` | related | alias_domain_id.name | - |
| `allow_spread_planning` | field_default | True | account_spread_cost_revenue |
| `annual_inventory_day` | field_default | 31 | stock |
| `annual_inventory_month` | field_default | 12 | stock |
| `appraisal_confirm_mail_template` | field_default | _get_default_appraisal_confirm_mail_template | xb_hr_appraisal |
| `appraisal_employee_feedback_template` | create_override | - | xb_hr_appraisal |
| `appraisal_manager_feedback_template` | create_override | - | xb_hr_appraisal |
| `appraisal_plan` | field_default | - | xb_hr_appraisal |
| `apr_quick_create_payment` | field_default | - | xb_hr_expense_employee_advance_request |
| `assessment_note_ids` | create_override | - | xb_hr_appraisal |
| `attendance_barcode_source` | field_default | front | hr_attendance |
| `attendance_from_systray` | field_default | True | hr_attendance |
| `attendance_kiosk_delay` | field_default | 10 | hr_attendance |
| `attendance_kiosk_key` | field_default | lambda s: uuid.uuid4().hex | hr_attendance |
| `attendance_kiosk_mode` | field_default | barcode_manual | hr_attendance |
| `attendance_kiosk_url` | compute | ['attendance_kiosk_key'] | hr_attendance |
| `auto_create_payment_on_loan_disburse` | field_default | True | hotfix_xb_account_approval_loan |
| `bank_ids` | related | partner_id.bank_ids | - |
| `bank_journal_sequence_id` | compute | ['parent_id', 'parent_id.bank_journal_sequence_id', 'parent_id', 'parent_id.bank_journal_sequence_id'] | hotfix_account_move_name_sequence |
| `block_post_journal_entry` | field_default | - | xb_account_lock_date |
| `bounce_email` | compute | ['alias_domain_id', 'name'] | mail |
| `bounce_formatted` | compute | ['alias_domain_id', 'name'] | mail |
| `cash_dashboard_onboarding_state` | field_default | not_done | setu_cash_flow_forecasting |
| `cash_journal_sequence_id` | compute | ['parent_id', 'parent_id.cash_journal_sequence_id', 'parent_id', 'parent_id.cash_journal_sequence_id'] | hotfix_account_move_name_sequence |
| `catchall_email` | compute | ['alias_domain_id', 'name'] | mail |
| `catchall_formatted` | compute | ['alias_domain_id', 'name'] | mail |
| `chart_amount_unit` | field_default | billion | deliverable_payment_plan |
| `city` | compute | ["lambda self: [f'partner_id.{fname}' for fname in self._get_company_address_field_names()]"] | base |
| `color` | compute | ['root_id'] | base |
| `company_id` | create_override | - | xb_company_property |
| `company_ids` | create_override | - | base |
| `company_registry` | related | partner_id.company_registry | - |
| `contract_expiration_notice_period` | field_default | 7 | hr_contract |
| `country_code` | related | country_id.code | - |
| `country_id` | onchange | ['state_id'] | base _onchange_state |
| `country_id` | compute | ["lambda self: [f'partner_id.{fname}' for fname in self._get_company_address_field_names()]"] | base |
| `create_forecast_data_state` | field_default | not_done | setu_cash_flow_forecasting |
| `currency_id` | field_default | lambda self: self._default_currency_id() | base |
| `currency_id` | onchange | ['country_id'] | base _onchange_country_id |
| `days_to_mark_renew_subscription` | field_default | 5 | xb_sale_subscription |
| `default_from_email` | related | alias_domain_id.default_from_email | - |
| `department_analytic_plan_id` | create_override | - | xb_hr_account |
| `display_address` | related | country_id.display_address | - |
| `document_qr_tranfer_data_format` | field_default | QR_TRANFER_DATA_FORMAT | xb_document_storage |
| `duration_after_recruitment` | field_default | 6 | xb_hr_appraisal |
| `duration_first_appraisal` | field_default | 6 | xb_hr_appraisal |
| `duration_next_appraisal` | field_default | 12 | xb_hr_appraisal |
| `einvoice_issue_earliest_invoice_first` | field_default | True | l10n_vn_xb_edi |
| `einvoice_lock_legal_number` | field_default | True | l10n_vn_xb_edi |
| `email` | related | partner_id.email | - |
| `email_formatted` | compute | ['partner_id', 'catchall_formatted'] | mail |
| `email_primary_color` | compute | ['primary_color'] | mail |
| `email_secondary_color` | compute | ['secondary_color'] | mail |
| `enable_menu_search` | field_default | True | sh_backmate_theme_adv |
| `expects_chart_of_accounts` | field_default | True | account |
| `export_tax_payment_term_id` | compute | ['chart_template'] | xb_foreign_trade |
| `favicon` | field_default | _get_default_favicon | xb_theme_customize |
| `favicon` | create_override | - | xb_theme_customize |
| `field_required` | related | partner_id.partner_type_id.field_required | - |
| `fiscal_year_setup_data_state` | field_default | not_done | setu_cash_flow_forecasting |
| `fiscalyear_last_day` | field_default | 31 | account |
| `fiscalyear_last_month` | field_default | 12 | account |
| `fname` | create_override | - | base |
| `font` | field_default | Lato | xb_report_fonts |
| `force_asset_prevent_auto_post` | field_default | - | hotfix_xb_account_asset |
| `forecast_category_setup_data_state` | field_default | not_done | setu_cash_flow_forecasting |
| `forecast_type_setup_data_state` | field_default | not_done | setu_cash_flow_forecasting |
| `general_overhead` | field_default | 1 | xb_hr_timesheet_payroll |
| `hr_department_legal_name` | field_default | lambda self: self._default_hr_department_legal_name() | cc1_hr_department |
| `hr_department_legal_name_short` | field_default | lambda self: self._default_hr_department_legal_name_short() | cc1_hr_department |
| `import_tax_payment_term_id` | compute | ['chart_template'] | xb_foreign_trade |
| `int_wh_steps` | field_default | int_one_step | xb_stock_inter_transfer |
| `intercompany_user_id` | field_default | SUPERUSER_ID | xb_inter_company_base |
| `invoice_is_download` | field_default | True | account |
| `invoice_is_email` | field_default | True | account |
| `invoice_terms_html` | compute | ['terms_type'] | account |
| `is_company_details_empty` | compute | ['company_details'] | base |
| `is_manual_inverted_rate` | field_default | True | xb_manual_currency_exchange_rate |
| `is_required_journal` | field_default | - | xb_account_base |
| `kpi_board_amount_unit` | field_default | billion | xb_website_cons_kpi_dashboard |
| `layout_background` | field_default | Blank | base |
| `loan_advice_auto_post_payment` | field_default | - | xb_loan_extend |
| `logo` | field_default | _get_logo | base |
| `logo` | related | partner_id.image_1920 | - |
| `logo_web` | compute | ['partner_id.image_1920'] | base |
| `lot_sequence_padding` | field_default | 7 | product_lot_sequence |
| `manual_inventory_sequence` | field_default | - | hotfix_cc1_scm |
| `max_tax_lock_date` | compute | ['tax_lock_date', 'parent_id.max_tax_lock_date', 'is_check_lock_date_by_parent'] | cc1_account_accountant |
| `mobile` | related | partner_id.mobile | - |
| `multi_vat_foreign_country_ids` | compute | ['fiscal_position_ids.foreign_vat'] | account |
| `name` | related | partner_id.name | - |
| `nomenclature_id` | field_default | _get_default_nomenclature | barcodes |
| `not_display_address` | related | country_id.not_display_address | - |
| `overtime_company_threshold` | field_default | - | hr_attendance |
| `overtime_employee_threshold` | field_default | - | hr_attendance |
| `overtime_recognition_mode` | field_default | none | xb_hr_overtime_timesheet_attendance |
| `paperformat_id` | field_default | lambda self: self.env.ref('base.paperformat_euro', raise_if_not_found=False) | base |
| `parent_ids` | compute | ['parent_path'] | base |
| `partner_id` | create_override | - | base |
| `payslip_batch_journal_entry` | field_default | - | xb_hr_payroll_account |
| `payslip_batch_journal_entry` | onchange | ['payslip_rule_journal_entry'] | xb_hr_payroll_account_entry_analytic onchange_payslip_rule_journal_entry |
| `payslip_entry_group_by` | field_default | department | xb_hr_payroll_account_entry_analytic |
| `payslip_rule_journal_entry` | onchange | ['payslip_batch_journal_entry'] | xb_hr_payroll_account_entry_analytic onchange_payslip_batch_journal_entry |
| `payslips_auto_generation_day` | field_default | 1 | xb_hr_payroll |
| `payslips_auto_generation_lang` | field_default | lambda self: self.env.lang | xb_hr_payroll |
| `payslips_auto_generation_mode` | field_default | contract_period | xb_hr_payroll |
| `period` | field_default | monthly | xb_stock_costprice |
| `phone` | related | partner_id.phone | - |
| `planning_allow_self_unassign` | field_default | - | xb_planning |
| `planning_generation_interval` | field_default | 6 | xb_planning |
| `po_double_validation` | field_default | one_step | purchase |
| `po_double_validation_amount` | field_default | 5000 | purchase |
| `po_lead` | field_default | - | purchase |
| `po_lock` | field_default | edit | purchase |
| `portal_confirmation_sign` | field_default | True | sale |
| `prepayment_percent` | field_default | 1.0 | sale |
| `project_inherit_assignments` | field_default | True | project_role |
| `project_limit_role_to_assignments` | field_default | - | project_role |
| `project_time_mode_id` | field_default | _default_project_time_mode_id | hr_timesheet |
| `property_id` | create_override | - | xb_company_property |
| `quotation_validity_days` | field_default | 30 | sale |
| `reconciliation_ai_provider` | field_default | openai | xb_account_reconciliation_extract |
| `reconciliation_extract_match_percent` | field_default | 90.0 | xb_account_reconciliation_extract |
| `reconciliation_extract_timeout` | field_default | 30 | xb_account_reconciliation_extract |
| `recruitment_extract_by_ai_option_selection` | field_default | auto_send | xb_hr_recruitment_extract |
| `recruitment_extract_prompt` | field_default | prompt | xb_hr_recruitment_extract |
| `ref_policy_account_duplication` | field_default | warning | xb_account_unique_ref |
| `root_id` | compute | ['parent_path'] | base |
| `rotating_token_life` | field_default | - | xb_token_expiration |
| `s_curve_mode` | field_default | month | deliverable_payment_plan |
| `salary_cycle_id` | field_default | lambda self: self._default_salary_cycle() | xb_hr_payroll |
| `security_lead` | field_default | - | sale_stock |
| `sequence` | field_default | 10 | base |
| `sh_all_table` | field_default | 10 | sh_activities_management_basic |
| `sh_cancel_table` | field_default | 10 | sh_activities_management_basic |
| `sh_completed_table` | field_default | 10 | sh_activities_management_basic |
| `sh_display_all_activities_counter` | field_default | True | sh_activities_management_basic |
| `sh_display_all_activities_table` | field_default | True | sh_activities_management_basic |
| `sh_display_cancelled_activities_counter` | field_default | True | sh_activities_management_basic |
| `sh_display_cancelled_activities_table` | field_default | True | sh_activities_management_basic |
| `sh_display_completed_activities_counter` | field_default | True | sh_activities_management_basic |
| `sh_display_completed_activities_table` | field_default | True | sh_activities_management_basic |
| `sh_display_overdue_activities_counter` | field_default | True | sh_activities_management_basic |
| `sh_display_overdue_activities_table` | field_default | True | sh_activities_management_basic |
| `sh_display_planned_activities_counter` | field_default | True | sh_activities_management_basic |
| `sh_display_planned_activities_table` | field_default | True | sh_activities_management_basic |
| `sh_due_table` | field_default | 10 | sh_activities_management_basic |
| `sh_planned_table` | field_default | 10 | sh_activities_management_basic |
| `show_warning_validate_post_purchase` | field_default | - | xb_purchase_warning_date |
| `show_warning_validate_post_sale` | field_default | - | xb_sale_warning_date |
| `sign_terms` | field_default | <h1 style="text-align: center; ">Terms &amp; Conditions</h1>         <p>Your conditions...</p> | xb_sign |
| `sign_terms_html` | field_default | <h1 style="text-align: center; ">Terms &amp; Conditions</h1>         <p>Your conditions...</p> | xb_sign |
| `sign_terms_type` | field_default | plain | xb_sign |
| `staffing_plan_action` | field_default | warning | cc1_hcm_recruitment_staffing_plan |
| `state_id` | compute | ["lambda self: [f'partner_id.{fname}' for fname in self._get_company_address_field_names()]"] | base |
| `stock_mail_confirmation_template_id` | field_default | _default_confirmation_mail_template | stock |
| `stock_move_email_validation` | field_default | - | stock |
| `street` | compute | ["lambda self: [f'partner_id.{fname}' for fname in self._get_company_address_field_names()]"] | base |
| `street2` | compute | ["lambda self: [f'partner_id.{fname}' for fname in self._get_company_address_field_names()]"] | base |
| `style_id` | field_default | lambda self: self.env.ref('xb_qweb_templates.df_style_for_all_reports', False) | xb_qweb_templates |
| `subscription_default_payment_term_id` | field_default | lambda self: self._default_subscription_payment_term() | xb_sale_subscription |
| `tax_calculation_rounding_method` | field_default | round_per_line | account |
| `team_default_ticket_type_ids` | default_get | - | xb_helpdesk |
| `terms_type` | field_default | plain | account |
| `timesheet_encode_uom_id` | field_default | _default_timesheet_encode_uom_id | hr_timesheet |
| `uses_default_logo` | compute | ['partner_id.image_1920'] | base |
| `vat` | related | partner_id.vat | - |
| `vat_issue_date` | related | partner_id.vat_issue_date | - |
| `website` | related | partner_id.website | - |
| `website_id` | compute | - | website |
| `work_permit_expiration_notice_period` | field_default | 60 | hr_contract |
| `zip` | compute | ["lambda self: [f'partner_id.{fname}' for fname in self._get_company_address_field_names()]"] | base |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_state` | state_id | country_id | base/models/res_company.py:168 |
| `_onchange_country_id` | country_id | currency_id | base/models/res_company.py:173 |
| `_onchange_parent_id` | parent_id | - | base/models/res_company.py:178 |
| `onchange_payslip_rule_journal_entry` | payslip_rule_journal_entry | payslip_batch_journal_entry | xb_hr_payroll_account_entry_analytic/models/res_company.py:33 |
| `onchange_payslip_batch_journal_entry` | payslip_batch_journal_entry | payslip_rule_journal_entry | xb_hr_payroll_account_entry_analytic/models/res_company.py:38 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `parent_ids` | `_compute_parent_ids` | Không | parent_path | base/models/res_company.py:109 |
| `root_id` | `_compute_parent_ids` | Không | parent_path | base/models/res_company.py:109 |
| `is_company_details_empty` | `_compute_empty_company_details` | Không | company_details | base/models/res_company.py:224 |
| `logo_web` | `_compute_logo_web` | Có | partner_id.image_1920 | base/models/res_company.py:147 |
| `uses_default_logo` | `_compute_uses_default_logo` | Có | partner_id.image_1920 | base/models/res_company.py:153 |
| `street` | `_compute_address` | Không | lambda self: [f'partner_id.{fname}' for fname in self._get_company_address_field_names()] | base/models/res_company.py:115 |
| `street2` | `_compute_address` | Không | lambda self: [f'partner_id.{fname}' for fname in self._get_company_address_field_names()] | base/models/res_company.py:115 |
| `zip` | `_compute_address` | Không | lambda self: [f'partner_id.{fname}' for fname in self._get_company_address_field_names()] | base/models/res_company.py:115 |
| `city` | `_compute_address` | Không | lambda self: [f'partner_id.{fname}' for fname in self._get_company_address_field_names()] | base/models/res_company.py:115 |
| `state_id` | `_compute_address` | Không | lambda self: [f'partner_id.{fname}' for fname in self._get_company_address_field_names()] | base/models/res_company.py:115 |
| `country_id` | `_compute_address` | Không | lambda self: [f'partner_id.{fname}' for fname in self._get_company_address_field_names()] | base/models/res_company.py:115 |
| `color` | `_compute_color` | Không | root_id | base/models/res_company.py:159 |
| `bounce_email` | `_compute_bounce` | Không | alias_domain_id, name | mail/models/res_company.py:38 |
| `bounce_formatted` | `_compute_bounce` | Không | alias_domain_id, name | mail/models/res_company.py:38 |
| `catchall_email` | `_compute_catchall` | Không | alias_domain_id, name | mail/models/res_company.py:48 |
| `catchall_formatted` | `_compute_catchall` | Không | alias_domain_id, name | mail/models/res_company.py:48 |
| `email_formatted` | `_compute_email_formatted` | Không | partner_id, catchall_formatted | mail/models/res_company.py:58 |
| `email_primary_color` | `_compute_email_primary_color` | Có | primary_color | mail/models/res_company.py:68 |
| `email_secondary_color` | `_compute_email_secondary_color` | Có | secondary_color | mail/models/res_company.py:77 |
| `attendance_kiosk_url` | `_compute_attendance_kiosk_url` | Không | attendance_kiosk_key | hr_attendance/models/res_company.py:38 |
| `max_tax_lock_date` | `_compute_max_tax_lock_date` | Không | tax_lock_date, parent_id.max_tax_lock_date, is_check_lock_date_by_parent | cc1_account_accountant/models/res_company.py:65 |
| `invoice_terms_html` | `_compute_invoice_terms_html` | Có | terms_type | account/models/company.py:270 |
| `account_fiscal_country_id` | `compute_account_tax_fiscal_country` | Có | country_id | account/models/company.py:251 |
| `account_enabled_tax_country_ids` | `_compute_account_enabled_tax_country_ids` | Không | account_fiscal_country_id | account/models/company.py:257 |
| `multi_vat_foreign_country_ids` | `_compute_multi_vat_foreign_country` | Không | fiscal_position_ids.foreign_vat | account/models/company.py:235 |
| `website_id` | `_compute_website_id` | Có | - | website/models/res_company.py:13 |
| `bank_journal_sequence_id` | `_compute_bank_journal_sequence_id` | Có | parent_id, parent_id.bank_journal_sequence_id, parent_id, parent_id.bank_journal_sequence_id | hotfix_account_move_name_sequence/models/res_company.py:25 |
| `cash_journal_sequence_id` | `_compute_cash_journal_sequence_id` | Có | parent_id, parent_id.cash_journal_sequence_id, parent_id, parent_id.cash_journal_sequence_id | hotfix_account_move_name_sequence/models/res_company.py:32 |
| `import_tax_payment_term_id` | `_compute_import_tax_payment_term_id` | Có | chart_template | xb_foreign_trade/models/res_company.py:35 |
| `export_tax_payment_term_id` | `_compute_export_tax_payment_term_id` | Có | chart_template | xb_foreign_trade/models/res_company.py:39 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_unlink_if_company_has_no_children` | - | Companies that have associated branches cannot be deleted. Consider archiving them instead. | base/models/res_company.py:286 |
| `_check_active` | active | The company %(company_name)r cannot be archived because it has a linked website %(website_name)r. Change that website's company first. | website/models/res_company.py:24 |
| `_check_root_delegated_fields` | lambda self: self._get_company_root_delegated_field_names() + ['parent_id'] | The %s of a subsidiary must be the same as it's root company. | base/models/res_company.py:361 |
| `_check_code_unique` | code | The code must be unique. Please check across all companies, including archived companies. | xb_base/models/res_company.py:11 |
| `_unlink_onboarding_progress` | - | - | onboarding/models/res_company.py:11 |
| `_check_rotating_token_life` | rotating_token_life | Default Token Life must be greater than or equal to zero | xb_token_expiration/models/res_company.py:14 |
| `_check_fiscalyear_last_day` | account_opening_move_id, fiscalyear_last_day, fiscalyear_last_month | Invalid fiscal year last day | account/models/company.py:218 |
| `_check_internal_project_id_company` | internal_project_id | The Internal Project of a company should be in that company. | hr_timesheet/models/res_company.py:43 |
| `_check_prepayment_percent` | prepayment_percent | Prepayment percentage must be a valid percentage. | sale/models/res_company.py:63 |
| `_check_alert_days_before_close_subscription` | alert_days_before_close_subscription | The Alert Days Before Close Subscription value must be a comma-separated days. Example: 5,4,3,2,1 | xb_sale_subscription/models/res_company.py:27 |
| SQL `name_uniq` | unique (name) | The company name must be unique! | base/models/res_company.py:15 |
| SQL `property_unique` | UNIQUE(property_id) | Company Property must be unique! | xb_company_property/models/res_company.py:4 |
| SQL `positif_number_months` | CHECK(duration_after_recruitment > 0 AND duration_first_appraisal > 0 AND duration_next_appraisal > 0) | The duration time must be bigger or equal to 1 month. | xb_hr_appraisal/models/res_company.py:7 |
| SQL `planning_self_unassign_days_before_positive` | CHECK(planning_self_unassign_days_before >= 0) | The amount of days before unassignment must be positive or equal to zero. | xb_planning/models/res_company.py:7 |
| SQL `check_quotation_validity_days` | CHECK(quotation_validity_days >= 0) | You cannot set a negative number for the default quotation validity. Leave empty (or 0) to disable the automatic expiration of quotations. | sale/models/res_company.py:7 |
| SQL `auto_allocation` | CHECK(hr_contract_timeoff_auto_allocation = 'f' OR hr_contract_timeoff_auto_allocation_type_id IS NOT NULL) | A Time Off Type is required once the Extra Time Off automatic allocation is set. | xb_hr_contract_salary_holidays/models/res_company.py:7 |
| SQL `check_payslips_auto_generation_day` | CHECK(payslips_auto_generation_day >= 1) | Generation Day must be greater than or equal to 1 | xb_hr_payroll/models/res_company.py:13 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Branches | `action_all_company_branches` | object | not all_child_ids | - | - | base |
| Apply | `action_save_onboarding_sale_tax` | object | - | - | - | account |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:231 | Có | 4/3 | company_ids, fname, partner_id | tạo ?; tạo res.partner | - | 1 | - | gọi _get_company_root_delegated_field_names |
| 2 | web | Chuẩn Odoo | models/models.py:1166 | Có | 0/3 | - | tạo ? | - | - | - | gọi _update_asset_style |
| 3 | xb_company_property | Tùy chỉnh Xboss | models/res_company.py:19 | Có | 2/2 | company_id, property_id | tạo company.property; tạo ? | - | 1 | - | ghi đè chuẩn |
| 4 | resource | Chuẩn Odoo | models/res_company.py:36 | Có | 0/4 | - | tạo ? | - | 1 | - | - |
| 5 | product | Chuẩn Odoo | models/res_company.py:10 | Có | 0/2 | - | tạo ? | - | - | - | - |
| 6 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:322 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 7 | xb_approvals | Tùy chỉnh Xboss | models/res_company.py:36 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 8 | xb_hr_appraisal | Tùy chỉnh Xboss | models/res_company.py:46 | Có | 0/3 | appraisal_employee_feedback_template, appraisal_manager_feedback_template, assessment_note_ids | tạo ? | - | 1 | - | ghi đè chuẩn; gọi _get_default_assessment_note_ids,_get_default_employee_feedback_template,_get_default_manager_feedback_template |
| 9 | xb_partner_type | Tùy chỉnh Xboss | models/res_company.py:10 | Có | 2/0 | - | tạo ? | - | - | - | ghi đè chuẩn; ref xb_partner_type.partner_type_internal |
| 10 | account | Chuẩn Odoo | models/company.py:284 | Có | 0/2 | - | tạo ? | - | - | - | - |
| 11 | stock | Chuẩn Odoo | models/res_company.py:195 | Có | 0/3 | - | tạo ?; tạo stock.warehouse | - | 5 | - | - |
| 12 | xb_helpdesk | Tùy chỉnh Xboss | models/res_company.py:29 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 13 | hr_timesheet | Chuẩn Odoo | models/res_company.py:48 | Có | 0/2 | - | tạo ? | - | 1 | - | - |
| 14 | xb_theme_customize | Tùy chỉnh Xboss | models/res_company.py:55 | Có | 1/0 | favicon | tạo ? | - | - | - | ghi đè chuẩn; gọi _get_default_favicon |
| 15 | xb_hr_account | Tùy chỉnh Xboss | models/res_company.py:10 | Có | 0/2 | department_analytic_plan_id | tạo ? | - | - | - | ghi đè chuẩn; ref xb_hr_account.account_analytic_plan_department |
| 16 | xb_hr_overtime | Tùy chỉnh Xboss | models/res_company.py:16 | Có | 0/2 | - | tạo ? | - | 1 | - | ghi đè chuẩn |
| 17 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:723 | Có | 0/3 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 18 | xb_foreign_trade | Tùy chỉnh Xboss | models/res_company.py:43 | Có | 0/4 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 19 | cc1_project | Tùy chỉnh Xboss | models/res_company.py:10 | Có | 0/3 | name | tạo ? | - | 1 | - | ghi đè chuẩn; ref cc1_project.other_project |
| 20 | xb_inter_company_sale_purchase_stock | Tùy chỉnh Xboss | models/res_company.py:12 | Có | 0/4 | inter_comp_warehouse_id | tạo ? | - | - | - | ghi đè chuẩn |
| 21 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/res_company.py:58 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:299 | Có | 5/7 | active | - | - | 1 | The company hierarchy cannot be changed. | gọi _get_company_address_field_names,_get_company_root_delegated_field_names,cache_invalidation_fields |
| 2 | web | Chuẩn Odoo | models/models.py:1173 | Có | 0/3 | - | - | - | - | - | gọi _update_asset_style |
| 3 | product | Chuẩn Odoo | models/res_company.py:53 | Có | 0/4 | - | - | - | - | - | - |
| 4 | hr_attendance | Chuẩn Odoo | models/res_company.py:65 | Có | 7/3 | overtime_start_date | - | - | - | - | - |
| 5 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:327 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _xb_ensure_approval_request_sequence |
| 6 | account | Chuẩn Odoo | models/company.py:397 | Có | 2/0 | - | - | - | - | You cannot change the currency of the company since some journal items already exist | gọi _validate_fiscalyear_lock |
| 7 | l10n_vn_xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:145 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn; gọi _add_phone_allowance_to_tax_base_deduction_vietnam,_set_payroll_contrib_data |
| 8 | xb_account_budget_job_costing | Tùy chỉnh Xboss | models/res_company.py:22 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 9 | xb_foreign_trade | Tùy chỉnh Xboss | models/res_company.py:51 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _update_property_stock_customer |
| 10 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/res_company.py:14 | Có | 0/2 | active, int_wh_steps | - | - | 1 | - | ghi đè chuẩn |
| 11 | l10n_vn_xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/res_company.py:7 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn; gọi _l10n_vn_generate_admin_region_payroll_contrib |

### `_parepare_salary_rules_vals_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:268 | Không | - | - | - | - | - | - | gọi _get_contribution_register,_get_salary_rule_categ |
| 2 | l10n_vn_xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:118 | Có | 0/2 | amount_python_compute | - | - | - | - | ref base.vn |
| 3 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/res_company.py:76 | Có | 0/2 | - | - | - | - | - | gọi _prepare_overtime_salary_rules |
| 4 | xb_hr_payroll_meal | Tùy chỉnh Xboss | models/res_company.py:26 | Có | 0/2 | - | - | - | - | - | gọi _prepare_meal_order_salary_rules |
| 5 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/res_company.py:30 | Có | 0/2 | - | - | - | - | - | gọi _prepare_timesheet_salary_rules |
| 6 | l10n_vn_xb_hr_payroll_account | Tùy chỉnh Xboss | models/res_company.py:130 | Có | 1/3 | - | - | - | - | - | gọi _get_vietnam_salary_rule_map |
| 7 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/res_company.py:29 | Có | 0/2 | amount_python_compute | - | - | - | - | gọi _prepare_expense_salary_rules |
| 8 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/res_company.py:50 | Có | 1/2 | - | - | - | - | - | gọi _prepare_pow_timesheet_salary_rule_vals |
| 9 | l10n_vn_xb_hr_payroll_account_overtime | Tùy chỉnh Xboss | models/res_company.py:31 | Có | 1/3 | - | - | - | - | - | gọi _get_ot_salary_rule_map |

### `_prepare_approval_request_type_vals_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/res_company.py:21 | Không | - | - | - | - | 1 | - | gọi _prepare_approval_request_type_data |
| 2 | xb_maintenance_approval | Tùy chỉnh Xboss | models/res_company.py:21 | Có | 0/3 | - | - | - | 1 | - | gọi prepare_maintanence_request_type_data |
| 3 | xb_vehicle_booking_approval | Tùy chỉnh Xboss | models/res_company.py:21 | Có | 0/3 | - | - | - | 1 | - | gọi prepare_vehicle_request_type_data |
| 4 | xb_equipment_allocation_approval | Tùy chỉnh Xboss | models/res_company.py:21 | Có | 0/3 | - | - | - | 1 | - | - |
| 5 | xb_material_requisition_approval | Tùy chỉnh Xboss | models/res_company.py:22 | Có | 0/3 | - | - | - | 1 | - | - |
| 6 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/res_company.py:25 | Có | 0/2 | - | - | - | - | - | gọi _prepare_recruitment_approval_request_type_data |
| 7 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/res_company.py:17 | Có | 0/3 | - | - | - | 1 | - | gọi _prepare_timesheet_approval_request_type_data |
| 8 | xb_hr_manual_attendance_planning_approvals | Tùy chỉnh Xboss | models/res_company.py:30 | Có | 0/3 | - | - | - | 1 | - | gọi _prepare_manual_attendance_planning_approval_request_type_data |

### `_prepare_contribution_register_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:58 | Không | - | - | - | - | - | - | ref xb_hr_payroll.hr_contribution_register_wage_allowance,xb_hr_payroll.hr_contribution_category_insurance,xb_hr_payroll.hr_contribution_category_labor_union |
| 2 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/res_company.py:13 | Có | 0/3 | - | - | - | - | - | ref xb_hr_payroll.hr_contribution_register_wage_allowance |
| 3 | xb_hr_payroll_meal | Tùy chỉnh Xboss | models/res_company.py:7 | Có | 0/2 | - | - | - | - | - | ref xb_hr_payroll_meal.hr_contribution_category_deduction |
| 4 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/res_company.py:11 | Có | 0/2 | - | - | - | - | - | ref xb_hr_timesheet_payroll.hr_contribution_category_timesheet |
| 5 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/res_company.py:7 | Có | 0/2 | - | - | - | - | - | ref xb_hr_expense_payroll.hr_contribution_category_reimbursement |

### `_prepare_salary_rule_categories_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:195 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/res_company.py:24 | Có | 0/2 | - | - | - | - | - | - |
| 3 | xb_hr_payroll_meal | Tùy chỉnh Xboss | models/res_company.py:17 | Có | 0/2 | - | - | - | - | - | gọi _get_salary_rule_categ |
| 4 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/res_company.py:21 | Có | 0/2 | - | - | - | - | - | - |
| 5 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/res_company.py:20 | Có | 0/2 | - | - | - | - | - | - |

### `_get_fiscalyear_lock_statement_lines_redirect_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:312 | Không | - | domain, res_id, view_mode | - | - | - | - | - |
| 2 | xb_account_accountant | Tùy chỉnh Xboss | models/res_company.py:70 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; ref account.view_account_move_filter,account.view_move_tree,account.view_move_form; mở account.move |
| 3 | xb_account_reconciliation | Tùy chỉnh Xboss | models/res_company.py:7 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; ref xb_account_reconciliation.bank_statement_line_reconcile_view_kanban,xb_account_reconciliation.account_bank_statement_line_view_tree,xb_account_reconciliation.account_bank_statement_l |

### `_check_active`
Decorator: `api.constrains('active')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:344 | Không | - | - | - | - | - | The company %(company_name)s cannot be archived because it is still used as the default company of %(active_users)s users. | - |
| 2 | website | Chuẩn Odoo | models/res_company.py:24 | Có | 0/1 | - | - | - | - | The company %(company_name)r cannot be archived because it has a linked website %(website_name)r. Change that website's company first. | - |

### `_compute_bank_journal_sequence_id`
Decorator: `api.depends('parent_id', 'parent_id.bank_journal_sequence_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_move_name_sequence | Tùy chỉnh Xboss | models/res_company.py:27 | Không | - | bank_journal_sequence_id | - | - | - | - | - |
| 2 | hotfix_account_move_name_sequence | Tùy chỉnh Xboss | models/res_company.py:25 | Không | - | bank_journal_sequence_id | - | - | - | - | - |

### `_compute_cash_journal_sequence_id`
Decorator: `api.depends('parent_id', 'parent_id.cash_journal_sequence_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_move_name_sequence | Tùy chỉnh Xboss | models/res_company.py:34 | Không | - | cash_journal_sequence_id | - | - | - | - | - |
| 2 | hotfix_account_move_name_sequence | Tùy chỉnh Xboss | models/res_company.py:32 | Không | - | cash_journal_sequence_id | - | - | - | - | - |

### `_compute_max_tax_lock_date`
Decorator: `api.depends('is_check_lock_date_by_parent')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:279 | Không | - | max_tax_lock_date | - | - | 1 | - | - |
| 2 | cc1_account_accountant | Tùy chỉnh Xboss | models/res_company.py:65 | Có | 1/1 | max_tax_lock_date | - | - | - | - | ghi đè chuẩn |

### `_create_internal_project_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/res_company.py:56 | Không | - | internal_project_id | tạo project.project | - | - | - | ref hr_timesheet.internal_project_default_stage |
| 2 | project_timesheet_holidays | Chuẩn Odoo | models/res_company.py:14 | Có | 0/2 | leave_timesheet_task_id | tạo project.task | - | 1 | - | - |

### `_generate_admin_region_payroll_contrib`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/res_company.py:12 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/res_company.py:14 | Có | 0/3 | - | - | - | - | - | ref base.vn |

### `_generate_approval_request_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/res_company.py:30 | Không | - | - | tạo approval.request.type | - | 1 | - | gọi _prepare_approval_request_type_vals_list |
| 2 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/res_company.py:33 | Không | - | - | tạo approval.request.type | - | 1 | - | **ghi đè không super**; gọi _prepare_approval_request_type_vals_list |

### `_generate_payroll_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:719 | Không | - | - | - | - | - | - | gọi _generate_salary_structures |
| 2 | l10n_vn_xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:140 | Có | 0/2 | - | - | - | - | - | gọi _set_payroll_contrib_data |

### `_generate_salary_structures`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:681 | Không | - | - | tạo ?; tạo ? | - | 2 | - | gọi _generate_contribution_register,_generate_hr_advantage_templates,_generate_payrol_contribution_types,_generate_salary_rule_categories,_parepare_salary_rules_data,_prepare_salary_structure_data |
| 2 | xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/res_company.py:7 | Có | 0/2 | - | - | - | - | - | gọi _generate_admin_region_payroll_contrib |

### `_get_borrowing_account_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/res_company.py:45 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_loan_management | Tùy chỉnh Xboss | models/res_company.py:8 | Có | 0/3 | account_control_ids, default_account_id | - | - | - | - | - |

### `_get_company_root_delegated_field_names`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:89 | Không | - | - | - | - | - | - | - |
| 2 | account | Chuẩn Odoo | models/company.py:209 | Có | 0/0 | - | - | - | - | - | - |

### `_get_lending_account_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/res_company.py:52 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_loan_management | Tùy chỉnh Xboss | models/res_company.py:30 | Có | 0/3 | account_control_ids, default_account_id | - | - | - | - | - |

### `_get_view`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:185 | Có | 2/2 | - | - | - | - | - | gọi _get_company_root_delegated_field_names |
| 2 | xb_partner | Tùy chỉnh Xboss | models/res_company.py:26 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:200 | Có | 4/0 | - | - | - | 1 | - | - |
| 2 | xb_users | Tùy chỉnh Xboss | models/res_company.py:8 | Có | 4/0 | - | - | - | 1 | - | ghi đè chuẩn |

### `_populate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | populate/res_company.py:39 | Có | 0/2 | company_ids | - | - | - | - | ref base.user_admin |
| 2 | account | Chuẩn Odoo | populate/res_company.py:18 | Có | 1/2 | - | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | populate/res_company.py:19 | Không | - | - | - | - | - | - | ref base.USD,base.EUR |
| 2 | purchase | Chuẩn Odoo | populate/purchase.py:17 | Có | 0/0 | - | - | - | - | - | - |

### `_prepare_account_for_company_map_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/res_company.py:29 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb | Tùy chỉnh Xboss | models/res_company.py:133 | Có | 0/2 | account_default_pos_receivable_account_id, account_journal_early_pay_discount_gain_account_id, account_journal_early_pay_discount_loss_account_id, advance_account_id, currency_conversion_diff_expense_ | - | - | - | - | gọi _filter_vietnam_coa |

### `_prepare_einvoice_service_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/res_company.py:18 | Không | - | - | - | - | - | - | ref base.module_l10n_vn_xb_accounting_sinvoice,base.module_l10n_vn_xb_accounting_vninvoice,base.module_l10n_vn_xb_accounting_meinvoice |
| 2 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/res_company.py:7 | Có | 0/2 | provider | - | - | - | - | ref base.module_l10n_vn_xb_accounting_sinvoice |

### `_prepare_hr_advantage_templates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:168 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/res_company.py:7 | Có | 0/2 | overtime_base_factor | - | - | - | - | - |

### `_prepare_payrol_contribution_types_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:102 | Không | - | - | - | - | - | - | gọi _get_contribution_register |
| 2 | l10n_vn_xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:40 | Có | 0/2 | - | - | - | - | - | ref base.vn |

### `_prepare_payslip_batch_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:750 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/res_company.py:57 | Có | 1/2 | journal_id | - | - | - | - | - |

### `compute_fiscalyear_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:768 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_accountant | Tùy chỉnh Xboss | models/res_company.py:10 | Có | 11/1 | - | - | - | - | - | ghi đè chuẩn |

### `__accessible_branches`
Decorator: `ormcache('tuple(self.env.companies.ids)', 'self.id', 'self.env.uid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:395 | Không | - | - | - | - | 1 | - | - |

### `_accessible_branches`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:414 | Không | - | - | - | - | - | - | gọi __accessible_branches |

### `_action_check_hash_integrity`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:665 | Không | - | - | - | - | - | - | ref account.action_report_account_hash_integrity |

### `_action_open_kiosk_mode`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/res_company.py:119 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `_activate_or_create_pricelists`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/res_company.py:15 | Không | - | - | tạo ? | - | 1 | - | - |

### `_add_hr_expense_to_net_rule`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/res_company.py:80 | Không | - | amount_python_compute | - | - | - | - | gọi _get_salary_rules_by_code |

### `_add_phone_allowance_to_tax_base_deduction_vietnam`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:153 | Không | - | amount_python_compute | - | - | - | - | ref base.vn |

### `_all_branches_selected`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:417 | Không | - | - | - | - | 1 | - | - |

### `_auto_balance_opening_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:519 | Không | - | credit, debit | tạo account.move.line | - | - | - | gọi get_opening_move_differences,get_unaffected_earnings_account |

### `_chart_template_selection`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:661 | Không | - | - | - | - | - | - | - |

### `_check_alert_days_before_close_subscription`
Decorator: `api.constrains('alert_days_before_close_subscription')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/res_company.py:27 | Không | - | - | - | - | - | The Alert Days Before Close Subscription value must be a comma-separated days. Example: 5,4,3,2,1 | - |

### `_check_code_unique`
Decorator: `api.constrains('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_base | Tùy chỉnh Xboss | models/res_company.py:11 | Không | - | - | - | - | - | The code must be unique. Please check across all companies, including archived companies. | - |

### `_check_fiscalyear_last_day`
Decorator: `api.constrains('account_opening_move_id', 'fiscalyear_last_day', 'fiscalyear_last_month')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:218 | Không | - | - | - | - | - | Invalid fiscal year last day | - |

### `_check_hash_integrity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:668 | Không | - | first_hash, first_move_date, first_move_name, last_hash, last_move_date, last_move_name, msg_cover | - | - | 2 | Please contact your accountant to print the Hash integrity result. | - |

### `_check_internal_project_id_company`
Decorator: `api.constrains('internal_project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/res_company.py:43 | Không | - | - | - | - | 1 | The Internal Project of a company should be in that company. | - |

### `_check_prepayment_percent`
Decorator: `api.constrains('prepayment_percent')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/res_company.py:63 | Không | - | - | - | - | - | Prepayment percentage must be a valid percentage. | - |

### `_check_root_delegated_fields`
Decorator: `api.constrains(lambda self: self._get_company_root_delegated_field_names() + ['parent_id'])`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:361 | Không | - | - | - | - | - | The %s of a subsidiary must be the same as it's root company. | gọi _get_company_root_delegated_field_names |

### `_check_rotating_token_life`
Decorator: `api.constrains('rotating_token_life')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_token_expiration | Tùy chỉnh Xboss | models/res_company.py:14 | Không | - | - | - | - | - | Default Token Life must be greater than or equal to zero | - |

### `_company_default_get`
Decorator: `api.model`, `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:216 | Không | - | - | - | - | - | - | - |

### `_compute_account_enabled_tax_country_ids`
Decorator: `api.depends('account_fiscal_country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:257 | Không | - | account_enabled_tax_country_ids | - | - | - | - | - |

### `_compute_address`
Decorator: `api.depends(lambda self: [f'partner_id.{fname}' for fname in self._get_company_address_field_names()])`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:115 | Không | - | - | - | - | 2 | - | gọi _get_company_address_field_names |

### `_compute_attendance_kiosk_url`
Decorator: `api.depends('attendance_kiosk_key')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/res_company.py:38 | Không | - | attendance_kiosk_url | - | - | - | - | - |

### `_compute_bounce`
Decorator: `api.depends('alias_domain_id', 'name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_company.py:38 | Không | - | bounce_email, bounce_formatted | - | - | - | - | - |

### `_compute_catchall`
Decorator: `api.depends('alias_domain_id', 'name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_company.py:48 | Không | - | catchall_email, catchall_formatted | - | - | - | - | - |

### `_compute_color`
Decorator: `api.depends('root_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:159 | Không | - | color | - | - | - | - | - |

### `_compute_email_formatted`
Decorator: `api.depends('partner_id', 'catchall_formatted')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_company.py:58 | Không | - | email_formatted | - | - | - | - | - |

### `_compute_email_primary_color`
Decorator: `api.depends('primary_color')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_company.py:68 | Không | - | email_primary_color | - | - | - | - | - |

### `_compute_email_secondary_color`
Decorator: `api.depends('secondary_color')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_company.py:77 | Không | - | email_secondary_color | - | - | - | - | - |

### `_compute_empty_company_details`
Decorator: `api.depends('company_details')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:224 | Không | - | is_company_details_empty | - | - | - | - | - |

### `_compute_export_tax_payment_term_id`
Decorator: `api.depends('chart_template')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/res_company.py:39 | Không | - | export_tax_payment_term_id | - | - | - | - | ref account.account_payment_term_30days |

### `_compute_import_tax_payment_term_id`
Decorator: `api.depends('chart_template')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/res_company.py:35 | Không | - | import_tax_payment_term_id | - | - | - | - | ref account.account_payment_term_30days |

### `_compute_invoice_terms_html`
Decorator: `api.depends('terms_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:270 | Không | - | invoice_terms_html | - | - | - | - | - |

### `_compute_logo_web`
Decorator: `api.depends('partner_id.image_1920')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:147 | Không | - | logo_web | - | - | - | - | - |

### `_compute_multi_vat_foreign_country`
Decorator: `api.depends('fiscal_position_ids.foreign_vat')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:235 | Không | - | multi_vat_foreign_country_ids | - | - | - | - | - |

### `_compute_parent_ids`
Decorator: `api.depends('parent_path')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:109 | Không | - | parent_ids, root_id | - | - | - | - | - |

### `_compute_uses_default_logo`
Decorator: `api.depends('partner_id.image_1920')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:153 | Không | - | uses_default_logo | - | - | - | - | gọi _get_logo |

### `_compute_website_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | website | Chuẩn Odoo | models/res_company.py:13 | Không | - | website_id | - | - | - | - | - |

### `_create_einvoice_services_vn_company`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/res_company.py:63 | Không | - | - | tạo ? | - | 1 | - | gọi _prepare_einvoice_service_data |

### `_create_helpdesk_team_if_not_exits`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/res_company.py:43 | Không | - | default_helpdesk_team_id | tạo ? | - | 1 | - | gọi _prepare_helpdesk_team_vals |

### `_create_inventory_loss_location`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/res_company.py:68 | Không | - | - | tạo stock.location | - | - | - | ref stock.stock_location_locations_virtual |

### `_create_new_appraisal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/res_company.py:56 | Không | - | - | tạo hr.appraisal | - | 1 | - | - |

### `_create_per_company_locations`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/res_company.py:177 | Không | - | - | - | - | - | - | gọi _create_inventory_loss_location,_create_production_location,_create_scrap_location,_create_transit_location |

### `_create_per_company_picking_types`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/res_company.py:188 | Không | - | - | - | - | - | - | - |

### `_create_per_company_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/res_company.py:191 | Không | - | - | - | - | - | - | - |

### `_create_per_company_sequences`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/res_company.py:184 | Không | - | - | - | - | - | - | gọi _create_scrap_sequence |

### `_create_production_location`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/res_company.py:84 | Không | - | - | tạo stock.location | - | - | - | ref stock.stock_location_locations_virtual |

### `_create_resource_calendar`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/res_company.py:19 | Không | - | resource_calendar_id | tạo resource.calendar | - | - | - | - |

### `_create_scrap_location`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/res_company.py:100 | Không | - | - | tạo stock.location | - | - | - | ref stock.stock_location_locations_virtual |

### `_create_scrap_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/res_company.py:111 | Không | - | - | tạo ir.sequence | - | - | - | - |

### `_create_transit_location`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/res_company.py:46 | Không | - | internal_transit_location_id, property_stock_customer, property_stock_supplier | tạo stock.location | - | - | - | ref stock.stock_location_locations |

### `_cron_generate_payslips`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:767 | Không | - | - | tạo hr.payslip.run; tạo hr.payslip.employees | - | 2 | - | ref xb_hr_payroll.hr_salary_cycle_default |

### `_default_alias_domain_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mail | Chuẩn Odoo | models/res_company.py:11 | Không | - | - | - | - | - | - | - |

### `_default_company_token`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/res_company.py:13 | Không | - | - | - | - | - | - | - |

### `_default_confirmation_mail_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/res_company.py:11 | Không | - | - | - | - | - | - | ref stock.mail_template_data_delivery_confirmation |

### `_default_currency_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:28 | Không | - | - | - | - | - | - | - |

### `_default_hr_department_legal_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_department | Tùy chỉnh Xboss | models/res_company.py:7 | Không | - | - | - | - | 1 | - | - |

### `_default_hr_department_legal_name_short`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hr_department | Tùy chỉnh Xboss | models/res_company.py:10 | Không | - | - | - | - | 1 | - | - |

### `_default_project_time_mode_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/res_company.py:12 | Không | - | - | - | - | - | - | ref uom.product_uom_hour,uom.uom_categ_wtime |

### `_default_salary_cycle`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:16 | Không | - | - | - | - | - | - | ref xb_hr_payroll.hr_salary_cycle_default |

### `_default_subscription_payment_term`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/res_company.py:11 | Không | - | - | - | - | - | - | ref account.account_payment_term_15days |

### `_default_timesheet_encode_uom_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/res_company.py:22 | Không | - | - | - | - | - | - | ref uom.product_uom_hour,uom.uom_categ_wtime |

### `_existing_accounting`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:656 | Không | - | - | - | - | 1 | - | - |

### `_fill_journal_to_payslips`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/res_company.py:35 | Không | - | - | ghi hr.contract; ghi hr.payslip.run; ghi hr.payslip | - | 3 | - | - |

### `_filter_vietnam_coa`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/res_company.py:10 | Không | - | - | - | - | - | - | - |

### `_fix_vietnam_coa`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/res_company.py:33 | Không | - | account_journal_early_pay_discount_gain_account_id, account_journal_early_pay_discount_loss_account_id, account_type, loss_account_id, name, profit_account_id, reconcile | - | 2 | - | - | mã cứng 1131,635,515,711,811; ref xml; gọi _filter_vietnam_coa,_fix_vietnam_user_defined_sub_accounts_income_financial_income_deduction,_get_account_to_deprecated |

### `_fix_vietnam_user_defined_sub_accounts_income_financial_income_deduction`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/res_company.py:24 | Không | - | - | - | - | - | - | gọi _filter_vietnam_coa |

### `_generate_asset_journal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/res_company.py:24 | Không | - | - | tạo account.journal | - | - | - | gọi _prepare_asset_journal_data |

### `_generate_contribution_register`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:81 | Không | - | - | tạo ? | - | 2 | - | gọi _prepare_contribution_register_data |

### `_generate_custom_declaration_export_sequences`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/res_company.py:85 | Không | - | - | tạo ir.sequence | - | 1 | - | - |

### `_generate_custom_declaration_import_sequences`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/res_company.py:67 | Không | - | - | tạo ir.sequence | - | 1 | - | - |

### `_generate_employee_advance_account_journals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/res_company.py:19 | Không | - | is_advance_journal | tạo ? | - | 1 | - | - |

### `_generate_expense_salary_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/res_company.py:55 | Không | - | - | tạo ? | - | 3 | - | gọi _generate_contribution_register,_generate_salary_rule_categories,_prepare_expense_salary_rules |

### `_generate_hr_advantage_templates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:179 | Không | - | - | tạo ? | - | 1 | - | gọi _prepare_hr_advantage_templates |

### `_generate_meal_order_salary_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_meal | Tùy chỉnh Xboss | models/res_company.py:57 | Không | - | - | tạo ? | - | 2 | - | gọi _generate_contribution_register,_generate_salary_rule_categories,_prepare_meal_order_salary_rules_data |

### `_generate_overtime_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/res_company.py:127 | Không | - | - | tạo hr.overtime.rule | - | - | - | gọi _prepare_holiday_overtime_rule_vals_list,_prepare_overtime_rule_vals_list |

### `_generate_payrol_contribution_types`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:151 | Không | - | - | tạo ? | - | 1 | - | gọi _prepare_payrol_contribution_types_data |

### `_generate_personal_tax_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:129 | Không | - | - | tạo ?; ghi hr.contract | - | - | - | ref base.vn; gọi _generate_vietnam_personal_tax_rules_data |

### `_generate_pow_timesheet_salary_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/res_company.py:37 | Không | - | - | tạo hr.salary.rule | - | 2 | - | gọi _prepare_pow_timesheet_salary_rule_vals_if_not_exist |

### `_generate_salary_account_journals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/res_company.py:21 | Không | - | - | tạo account.journal | - | 1 | - | - |

### `_generate_salary_rule_categories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:226 | Không | - | - | tạo ? | - | 1 | - | gọi _prepare_salary_rule_categories_data,_update_salary_rule_categ_settings |

### `_generate_salary_slip_sequences`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:702 | Không | - | - | tạo ? | - | 1 | - | - |

### `_generate_timesheet_salary_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/res_company.py:81 | Không | - | - | tạo ? | - | 2 | - | gọi _generate_contribution_register,_generate_salary_rule_categories,_prepare_timesheet_salary_rules_data |

### `_generate_vietnam_personal_tax_rules_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:64 | Không | - | - | - | - | - | - | ref base.vn |

### `_get_account_334_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_hr_payroll_account | Tùy chỉnh Xboss | models/res_company.py:7 | Không | - | - | - | - | - | - | - |

### `_get_account_by_code_prefix`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_auto_transfer | Tùy chỉnh Xboss | models/res_company.py:7 | Không | - | - | - | - | - | - | - |

### `_get_account_to_deprecated`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/res_company.py:19 | Không | - | - | - | - | - | - | - |

### `_get_address_inline_country_comma`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_export_ods | Tùy chỉnh Xboss | models/res_company.py:20 | Không | - | - | - | - | - | - | - |

### `_get_asset_style_b64`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | web | Chuẩn Odoo | models/models.py:1180 | Không | - | - | - | - | 1 | - | - |

### `_get_automatic_entry_journal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/res_company.py:36 | Không | - | - | tạo account.journal | - | - | - | gọi _prepare_automatic_entry_journal_vals |

### `_get_base64_str_iso_for_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_report | Tùy chỉnh Xboss | models/res_company.py:18 | Không | - | - | - | - | - | - | - |

### `_get_base64_str_logo_for_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_report | Tùy chỉnh Xboss | models/res_company.py:14 | Không | - | - | - | - | - | - | - |

### `_get_batches_for_auto_payslip_generation_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:741 | Không | - | - | - | - | - | - | - |

### `_get_company_address_field_names`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:99 | Không | - | - | - | - | - | - | - |

### `_get_company_address_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:104 | Không | - | - | - | - | - | - | gọi _get_company_address_field_names |

### `_get_company_partner_ids`
Decorator: `ormcache()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:457 | Không | - | - | - | - | 1 | - | - |

### `_get_contracts_for_auto_payslip_generation_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:729 | Không | - | - | - | - | - | - | - |

### `_get_contribution_register`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:95 | Không | - | - | - | - | 1 | - | - |

### `_get_default_appraisal_confirm_mail_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/res_company.py:16 | Không | - | - | - | - | - | - | ref xb_hr_appraisal.mail_template_appraisal_confirm |

### `_get_default_appraisal_survey_template_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal_survey | Tùy chỉnh Xboss | models/res_company.py:7 | Không | - | - | - | - | - | - | ref xb_hr_appraisal_survey.appraisal_360_feedback_template |

### `_get_default_assessment_note_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/res_company.py:37 | Không | - | - | - | - | - | - | - |

### `_get_default_employee_feedback_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/res_company.py:10 | Không | - | - | - | - | - | - | - |

### `_get_default_favicon`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_theme_customize | Tùy chỉnh Xboss | models/res_company.py:16 | Không | - | - | - | - | - | - | - |

### `_get_default_manager_feedback_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/res_company.py:13 | Không | - | - | - | - | - | - | - |

### `_get_default_nomenclature`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | barcodes | Chuẩn Odoo | models/res_company.py:9 | Không | - | - | - | - | - | - | ref barcodes.default_barcode_nomenclature |

### `_get_default_opening_move_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:432 | Không | - | - | - | - | - | Please install a chart of accounts or create a miscellaneous journal before proceeding. | - |

### `_get_default_pricelist_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/res_company.py:36 | Không | - | company_id, currency_id, name, sequence | - | - | - | - | - |

### `_get_employee_start_date_field`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/res_company.py:70 | Không | - | - | - | - | - | - | - |

### `_get_favicon`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_theme_customize | Tùy chỉnh Xboss | models/res_company.py:64 | Không | - | - | - | - | 2 | - | - |

### `_get_html_company_details_for_cc1`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_report | Tùy chỉnh Xboss | models/res_company.py:26 | Không | - | - | - | - | 1 | - | - |

### `_get_job_positions`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:51 | Không | - | - | - | - | 1 | - | - |

### `_get_logo`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:24 | Không | - | - | - | - | - | - | - |

### `_get_main_company`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:386 | Không | - | - | - | - | 2 | - | ref base.main_company |

### `_get_main_currency_bank`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_currency_rate | Tùy chỉnh Xboss | models/res_company.py:12 | Không | - | - | - | - | 2 | - | - |

### `_get_ot_salary_rule_map`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_hr_payroll_account_overtime | Tùy chỉnh Xboss | models/res_company.py:14 | Không | - | code | - | - | 1 | - | gọi _get_account_334_code |

### `_get_public_user`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:440 | Không | - | - | - | - | 2 | - | ref base.group_public,base.public_user |

### `_get_recruitment_contact_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_hcm_recruitment | Tùy chỉnh Xboss | models/res_company.py:10 | Không | - | - | - | - | - | - | - |

### `_get_rules_data_preceding`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_auto_transfer | Tùy chỉnh Xboss | models/res_company.py:62 | Không | - | - | - | - | - | - | gọi _get_rules_data_transfer_c133,_get_rules_data_transfer_c200 |

### `_get_rules_data_transfer_c133`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_auto_transfer | Tùy chỉnh Xboss | models/res_company.py:38 | Không | - | - | - | - | - | - | - |

### `_get_rules_data_transfer_c200`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_auto_transfer | Tùy chỉnh Xboss | models/res_company.py:14 | Không | - | - | - | - | - | - | - |

### `_get_salary_rule_categ`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:261 | Không | - | - | - | - | 1 | - | - |

### `_get_salary_rules_by_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:660 | Không | - | - | - | - | 1 | - | - |

### `_get_sms_api_class`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sms | Chuẩn Odoo | models/res_company.py:9 | Không | - | - | - | - | - | - | - |

### `_get_str_company_address_for_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_report | Tùy chỉnh Xboss | models/res_company.py:22 | Không | - | - | - | - | - | - | - |

### `_get_user_fiscal_lock_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:370 | Không | - | - | - | - | 1 | - | - |

### `_get_vietnam_salary_rule_map`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_hr_payroll_account | Tùy chỉnh Xboss | models/res_company.py:80 | Không | - | CUEINS, EUEINS, code | - | - | 1 | - | gọi _get_account_334_code,_salary_rules_vietnam_account_map |

### `_get_view_cache_key`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_company.py:20 | Có | 0/1 | - | - | - | - | - | - |

### `_get_violated_lock_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:380 | Không | - | - | - | - | - | - | gọi _get_user_fiscal_lock_date |

### `_init_column`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/res_company.py:45 | Có | 0/0 | - | - | 1 | - | - | gọi _default_company_token |

### `_init_data_resource_calendar`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/res_company.py:16 | Không | - | - | - | - | - | - | - |

### `_install_modules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/res_company.py:49 | Không | - | - | - | - | 1 | - | - |

### `_inverse_city`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:134 | Không | - | - | - | - | - | - | - |

### `_inverse_color`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:163 | Không | - | - | - | - | - | - | - |

### `_inverse_country`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:142 | Không | - | - | - | - | - | - | - |

### `_inverse_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:138 | Không | - | - | - | - | - | - | - |

### `_inverse_street`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:122 | Không | - | - | - | - | - | - | - |

### `_inverse_street2`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:126 | Không | - | - | - | - | - | - | - |

### `_inverse_zip`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:130 | Không | - | - | - | - | - | - | - |

### `_is_timesheet_hour_uom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/res_company.py:78 | Không | - | - | - | - | - | - | ref uom.product_uom_hour |

### `_l10n_vn_generate_admin_region_payroll_contrib`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/res_company.py:21 | Không | - | max_contribution_base, max_contribution_employee | tạo admin.region.payroll.contrib | - | 4 | - | ref base.vn; gọi write |

### `_l10n_vn_update_departments_expense_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_hr_account | Tùy chỉnh Xboss | models/res_company.py:7 | Không | - | account_expense_id | - | - | 1 | - | gọi _filter_vietnam_coa |

### `_onchange_country_id`
Decorator: `api.onchange('country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:173 | Không | - | currency_id | - | - | - | - | - |

### `_onchange_parent_id`
Decorator: `api.onchange('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:178 | Không | - | - | - | - | - | - | gọi _get_company_root_delegated_field_names |

### `_onchange_state`
Decorator: `api.onchange('state_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:168 | Không | - | country_id | - | - | - | - | - |

### `_parepare_salary_rules_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:663 | Không | - | - | - | - | 1 | - | gọi _parepare_salary_rules_vals_list |

### `_prepare_approval_request_type_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approvals | Tùy chỉnh Xboss | models/res_company.py:7 | Không | - | - | - | - | - | - | ref base.user_admin |

### `_prepare_asset_journal_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/res_company.py:13 | Không | - | - | - | - | - | - | - |

### `_prepare_automatic_entry_journal_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/res_company.py:59 | Không | - | - | - | - | - | - | - |

### `_prepare_borrowing_loan_journal_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/res_company.py:16 | Không | - | - | - | - | - | - | - |

### `_prepare_employee_advance_journal_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/res_company.py:7 | Không | - | - | - | - | - | - | - |

### `_prepare_expense_salary_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/res_company.py:38 | Không | - | - | - | - | - | - | gọi _get_contribution_register,_get_salary_rule_categ |

### `_prepare_helpdesk_team_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/res_company.py:34 | Không | - | - | - | - | - | - | ref base.user_admin |

### `_prepare_holiday_overtime_rule_vals_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/res_company.py:74 | Không | - | - | - | - | - | - | ref xb_hr_overtime.rule_code_othol0006,xb_hr_overtime.rule_code_othol0618,xb_hr_overtime.rule_code_othol1822,xb_hr_overtime.rule_code_othol2224,xb_hr_overtime.rule_code_othol0006,xb_hr_overtime.rule_c |

### `_prepare_lending_loan_journal_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/res_company.py:26 | Không | - | - | - | - | - | - | - |

### `_prepare_manual_attendance_planning_approval_request_type_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_manual_attendance_planning_approvals | Tùy chỉnh Xboss | models/res_company.py:7 | Không | - | - | - | - | 1 | - | ref base.user_admin |

### `_prepare_meal_order_salary_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_meal | Tùy chỉnh Xboss | models/res_company.py:31 | Không | - | - | - | - | - | - | gọi _get_contribution_register,_get_salary_rule_categ |

### `_prepare_meal_order_salary_rules_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_meal | Tùy chỉnh Xboss | models/res_company.py:48 | Không | - | - | - | - | 1 | - | gọi _prepare_meal_order_salary_rules |

### `_prepare_overtime_rule_vals_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime | Tùy chỉnh Xboss | models/res_company.py:21 | Không | - | - | - | - | - | - | ref xb_hr_overtime.rule_code_ot0006,xb_hr_overtime.rule_code_ot0618,xb_hr_overtime.rule_code_ot1822,xb_hr_overtime.rule_code_ot2224,xb_hr_overtime.rule_code_ot0006,xb_hr_overtime.rule_code_ot0618,xb_h |

### `_prepare_overtime_salary_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_overtime_payroll | Tùy chỉnh Xboss | models/res_company.py:37 | Không | - | - | - | - | - | - | gọi _get_contribution_register,_get_salary_rule_categ |

### `_prepare_pow_timesheet_salary_rule_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/res_company.py:7 | Không | - | - | - | - | - | - | gọi _get_contribution_register,_get_salary_rule_categ |

### `_prepare_pow_timesheet_salary_rule_vals_if_not_exist`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_timesheet_wfh | Tùy chỉnh Xboss | models/res_company.py:27 | Không | - | - | - | - | 1 | - | gọi _prepare_pow_timesheet_salary_rule_vals |

### `_prepare_recruitment_approval_request_type_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_recruitment_approval | Tùy chỉnh Xboss | models/res_company.py:7 | Không | - | - | - | - | 1 | - | - |

### `_prepare_resource_calendar_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | resource | Chuẩn Odoo | models/res_company.py:28 | Không | - | - | - | - | - | - | - |

### `_prepare_salary_journal_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account | Tùy chỉnh Xboss | models/res_company.py:13 | Không | - | - | - | - | - | - | - |

### `_prepare_salary_structure_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:672 | Không | - | - | - | - | - | - | - |

### `_prepare_timesheet_approval_request_type_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_approval | Tùy chỉnh Xboss | models/res_company.py:7 | Không | - | - | - | - | - | - | - |

### `_prepare_timesheet_salary_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/res_company.py:35 | Không | - | - | - | - | - | - | gọi _get_contribution_register,_get_salary_rule_categ |

### `_prepare_timesheet_salary_rules_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/res_company.py:72 | Không | - | - | - | - | 1 | - | gọi _prepare_timesheet_salary_rules |

### `_prepare_transfer_destination_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_auto_transfer | Tùy chỉnh Xboss | models/res_company.py:83 | Không | - | - | - | - | - | - | gọi _get_account_by_code_prefix |

### `_prepare_transfer_rules_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_auto_transfer | Tùy chỉnh Xboss | models/res_company.py:94 | Không | - | - | tạo ?; tạo ? | - | - | - | gọi _get_rules_data_preceding,_prepare_transfer_destination_line,_prepare_transfer_source_line |

### `_prepare_transfer_source_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_auto_transfer | Tùy chỉnh Xboss | models/res_company.py:71 | Không | - | - | - | - | - | - | gọi _get_account_by_code_prefix |

### `_regenerate_attendance_kiosk_key`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_attendance | Chuẩn Odoo | models/res_company.py:113 | Không | - | attendance_kiosk_key | - | - | - | - | gọi write |

### `_run_employee_appraisal_plans`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/res_company.py:75 | Không | - | last_appraisal_date, last_appraisal_id | - | - | 1 | - | gọi _create_new_appraisal |

### `_run_payment_onboarding_step`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | payment | Chuẩn Odoo | models/res_company.py:18 | Không | - | - | - | - | 1 | - | ref payment.payment_provider_stripe; gọi _install_modules |

### `_salary_rules_vietnam_account_map`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_hr_payroll_account | Tùy chỉnh Xboss | models/res_company.py:15 | Không | - | - | - | - | - | - | gọi _get_account_334_code |

### `_searchable_res_country`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_partner | Tùy chỉnh Xboss | models/res_company.py:34 | Không | - | - | - | - | - | - | - |

### `_set_payroll_contrib_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:49 | Không | - | company_contrib_rate, computation_method, employee_contrib_rate, max_unpaid_days | - | - | 2 | - | ref base.vn |

### `_sync_contract_payslips_auto_generation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:759 | Không | - | - | - | - | - | - | - |

### `_timesheet_uom_text`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_timesheet | Chuẩn Odoo | models/res_company.py:81 | Không | - | - | - | - | - | - | gọi _is_timesheet_hour_uom |

### `_unlink_if_company_has_no_children`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:286 | Không | - | - | - | - | - | Companies that have associated branches cannot be deleted. Consider archiving them instead. | - |

### `_unlink_onboarding_progress`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | onboarding | Chuẩn Odoo | models/res_company.py:11 | Không | - | - | - | - | 1 | - | - |

### `_update_account_borrowing_journal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/res_company.py:35 | Không | - | - | - | - | - | - | gọi _get_borrowing_account_vals |

### `_update_account_lending_journal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/res_company.py:40 | Không | - | - | - | - | - | - | gọi _get_lending_account_vals |

### `_update_asset_style`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | web | Chuẩn Odoo | models/models.py:1189 | Không | - | datas | - | - | 1 | - | ref web.asset_styles_company_report; gọi _get_asset_style_b64 |

### `_update_company_loan_journals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/res_company.py:60 | Không | - | company_id, loan_borrowing_journal_id, loan_lending_journal_id | tạo ?; tạo ? | - | - | - | gọi _prepare_borrowing_loan_journal_data,_prepare_lending_loan_journal_data |

### `_update_employee_hourly_cost_from_payslips`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_timesheet_payroll | Tùy chỉnh Xboss | models/res_company.py:100 | Không | - | - | - | 1 | 2 | - | - |

### `_update_opening_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:555 | Không | - | account_opening_move_id | tạo account.move; tạo ? | - | - | You cannot import the "openning_balance" if the opening move (%s) is already posted.                 If you are absolutely sure you want to modify the opening balance of your accounts, reset the move  | gọi _get_default_opening_move_values,get_unaffected_earnings_account |

### `_update_ot_salary_rules_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_hr_payroll_account_overtime | Tùy chỉnh Xboss | models/res_company.py:42 | Không | - | - | - | - | 1 | - | gọi _filter_vietnam_coa,_get_ot_salary_rule_map |

### `_update_property_stock_customer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/res_company.py:57 | Không | - | - | - | - | 1 | - | - |

### `_update_salary_rule_categ_settings`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/res_company.py:251 | Không | - | - | - | - | 1 | - | gọi write |

### `_update_show_both_dr_and_cr_trial_balance_vas`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/res_company.py:160 | Không | - | show_both_dr_and_cr_trial_balance | - | - | - | - | - |

### `_update_vat_counterpart_account_for_localization`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_vat_counterpart | Tùy chỉnh Xboss | models/res_company.py:8 | Không | - | vat_ctp_account_id | - | - | - | - | - |

### `_update_vietnam_salary_rules_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_hr_payroll_account | Tùy chỉnh Xboss | models/res_company.py:141 | Không | - | - | - | - | 1 | - | gọi _filter_vietnam_coa,_get_vietnam_salary_rule_map |

### `_update_vn_account_product_categ`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_loan_management | Tùy chỉnh Xboss | models/res_company.py:72 | Không | - | - | tạo ir.property; tạo ir.property | - | 2 | - | ref xb_loan_management.product_category_loan_interest; gọi _filter_vietnam_coa |

### `_update_vn_params_journal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_loan_management | Tùy chỉnh Xboss | models/res_company.py:56 | Không | - | - | - | - | - | - | gọi _filter_vietnam_coa |

### `_validate_fiscalyear_lock`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:338 | Không | - | - | - | - | - | -; - | ref account.view_account_move_filter,account.view_move_tree,account.view_move_form; gọi _get_fiscalyear_lock_statement_lines_redirect_action |

### `_with_locked_records`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:755 | Không | - | - | - | 1 | - | Some documents are being sent by another process already. | - |

### `_xb_abbr_from_sequence_prefix`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:38 | Không | - | - | - | - | - | - | - |

### `_xb_approval_request_sequence_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:147 | Không | - | - | - | - | - | - | gọi _xb_resolve_approval_sequence_abbr |

### `_xb_approval_request_sequence_prefix`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:105 | Không | - | - | - | - | - | - | gọi _xb_resolve_approval_sequence_abbr |

### `_xb_approval_sequence_needs_upgrade`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:221 | Không | - | - | - | - | - | - | - |

### `_xb_collect_used_approval_abbrs`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:49 | Không | - | - | - | - | 1 | - | gọi _xb_abbr_from_sequence_prefix |

### `_xb_company_master_code_abbr`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:75 | Không | - | - | - | - | - | - | - |

### `_xb_deactivate_legacy_shared_approval_sequences`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:231 | Không | - | active | - | - | 1 | - | - |

### `_xb_ensure_approval_request_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:243 | Không | - | active | tạo ? | - | 2 | - | gọi _xb_deactivate_legacy_shared_approval_sequences,_xb_ensure_postgres_sequences |

### `_xb_ensure_date_range_postgres_sequences`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:203 | Không | - | - | - | 1 | - | - | - |

### `_xb_ensure_monthly_date_range`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:123 | Không | - | - | tạo ? | - | 1 | - | gọi _xb_ensure_date_range_postgres_sequences,_xb_month_bounds |

### `_xb_ensure_postgres_sequences`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:186 | Không | - | - | - | 1 | - | - | gọi _xb_ensure_date_range_postgres_sequences |

### `_xb_find_approval_request_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:168 | Không | - | - | - | - | - | - | gọi _xb_find_approval_request_sequence_row |

### `_xb_find_approval_request_sequence_row`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:152 | Không | - | - | - | - | 1 | - | - |

### `_xb_month_bounds`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:115 | Không | - | - | - | - | - | - | - |

### `_xb_next_approval_request_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:305 | Không | - | - | - | - | - | - | gọi _xb_ensure_monthly_date_range,_xb_ensure_postgres_sequences,_xb_find_approval_request_sequence |

### `_xb_pick_unique_random_approval_abbr`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:62 | Không | - | - | - | - | - | Could not allocate a unique approval numbering abbreviation. Set a company Code or try again. | gọi _xb_collect_used_approval_abbrs,_xb_random_approval_abbr |

### `_xb_postgres_sequence_exists`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:176 | Không | - | - | - | 1 | - | - | - |

### `_xb_random_approval_abbr`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:32 | Không | - | - | - | - | - | - | - |

### `_xb_resolve_approval_sequence_abbr`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:94 | Không | - | - | - | - | - | - | gọi _xb_company_master_code_abbr,_xb_pick_unique_random_approval_abbr,_xb_stored_sequence_abbr |

### `_xb_stored_sequence_abbr`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_approval_document | Tùy chỉnh Xboss | models/res_company.py:86 | Không | - | - | - | - | - | - | gọi _xb_abbr_from_sequence_prefix,_xb_find_approval_request_sequence_row |

### `action_all_company_branches`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:426 | Không | - | - | - | - | - | - | mở res.company |

### `action_close_cash_forecasting_onboarding`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | setu_cash_flow_forecasting | Tùy chỉnh Xboss | models/res_company.py:51 | Không | - | - | - | - | - | - | - |

### `action_demo_auto_install_l10n`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/res_company.py:102 | Không | - | - | - | - | - | - | - |

### `action_open_website_theme_selector`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | website | Chuẩn Odoo | models/res_company.py:18 | Không | - | - | - | - | - | - | - |

### `action_save_onboarding_sale_tax`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:642 | Không | - | - | - | - | - | - | - |

### `cache_invalidation_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:278 | Không | - | - | - | - | - | - | - |

### `cash_setting_init_create_forecast_action`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | setu_cash_flow_forecasting | Tùy chỉnh Xboss | models/res_company.py:93 | Không | - | - | - | - | - | - | ref setu_cash_flow_forecasting.form_create_update_cash_forecast; mở create.update.cash.forecast |

### `cash_setting_init_fiscal_year_action`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | setu_cash_flow_forecasting | Tùy chỉnh Xboss | models/res_company.py:55 | Không | - | - | - | - | - | - | ref setu_cash_flow_forecasting.form_cash_forecast_fiscal_year; mở cash.forecast.fiscal.year |

### `cash_setting_init_forecast_categories_action`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | setu_cash_flow_forecasting | Tùy chỉnh Xboss | models/res_company.py:71 | Không | - | - | - | - | - | - | ref setu_cash_flow_forecasting.form_setu_cash_forecast_categories; mở setu.cash.forecast.categories |

### `cash_setting_init_forecast_type_action`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | setu_cash_flow_forecasting | Tùy chỉnh Xboss | models/res_company.py:82 | Không | - | - | - | - | - | - | ref setu_cash_flow_forecasting.form_setu_cash_forecast_type; mở setu.cash.forecast.type |

### `compute_account_tax_fiscal_country`
Decorator: `api.depends('country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:251 | Không | - | account_fiscal_country_id | - | - | - | - | - |

### `copy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:21 | Không | - | - | - | - | - | Duplicating a company is not allowed. Please create a new company instead. | **ghi đè không super** |

### `create_missing_inventory_loss_location`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/res_company.py:148 | Không | - | - | - | - | 1 | - | - |

### `create_missing_production_location`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/res_company.py:156 | Không | - | - | - | - | 1 | - | - |

### `create_missing_scrap_location`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/res_company.py:164 | Không | - | - | - | - | - | - | - |

### `create_missing_scrap_sequence`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/res_company.py:171 | Không | - | - | - | - | - | - | - |

### `create_missing_transit_location`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/res_company.py:143 | Không | - | - | - | - | - | - | - |

### `create_missing_warehouse`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/res_company.py:127 | Không | - | - | tạo stock.warehouse | - | - | - | - |

### `create_op_move_if_non_existant`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:456 | Không | - | account_opening_move_id | tạo account.move | - | - | - | gọi _get_default_opening_move_values |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_helpdesk | Tùy chỉnh Xboss | models/res_company.py:8 | Có | 0/3 | team_default_ticket_type_ids | - | - | - | - | ref xb_helpdesk.helpdesk_ticket_type_issue,xb_helpdesk.helpdesk_ticket_type_question |

### `generate_vietnam_transfer_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_auto_transfer | Tùy chỉnh Xboss | models/res_company.py:122 | Không | - | - | tạo account.auto.transfer.model | - | 1 | - | gọi _filter_vietnam_coa,_prepare_transfer_rules_data |

### `get_and_update_cash_dashboard_onboarding_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | setu_cash_flow_forecasting | Tùy chỉnh Xboss | models/res_company.py:33 | Không | - | - | - | - | - | - | gọi get_cash_dashboard_onboarding_steps_states_names |

### `get_cash_dashboard_onboarding_steps_states_names`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | setu_cash_flow_forecasting | Tùy chỉnh Xboss | models/res_company.py:41 | Không | - | - | - | - | - | - | - |

### `get_chart_of_accounts_or_fail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:646 | Không | - | - | - | - | - | - | ref account.action_account_config |

### `get_company_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports_export_ods | Tùy chỉnh Xboss | models/res_company.py:7 | Không | - | - | - | - | - | - | - |

### `get_menus_preset`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | udoo_om_ux | Tùy chỉnh Xboss | models/res_company.py:12 | Không | - | - | - | - | - | - | - |

### `get_new_account_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:297 | Không | - | - | - | - | - | - | - |

### `get_opening_move_differences`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:502 | Không | - | - | - | - | - | - | gọi get_unaffected_earnings_account |

### `get_unaffected_earnings_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:470 | Không | - | - | - | - | - | - | - |

### `google_map_img`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | website | Chuẩn Odoo | models/res_company.py:35 | Không | - | - | - | - | 1 | - | - |

### `google_map_link`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | website | Chuẩn Odoo | models/res_company.py:39 | Không | - | - | - | - | 1 | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:80 | Có | 1/1 | paperformat_id | - | - | - | - | ref base.paperformat_euro |

### `onchange_payslip_batch_journal_entry`
Decorator: `api.onchange('payslip_batch_journal_entry')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account_entry_analytic | Tùy chỉnh Xboss | models/res_company.py:38 | Không | - | payslip_rule_journal_entry | - | - | - | - | - |

### `onchange_payslip_rule_journal_entry`
Decorator: `api.onchange('payslip_rule_journal_entry')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll_account_entry_analytic | Tùy chỉnh Xboss | models/res_company.py:33 | Không | - | payslip_batch_journal_entry | - | - | - | - | - |

### `open_company_edit_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:369 | Không | - | - | - | - | - | - | - |

### `opening_move_posted`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:466 | Không | - | - | - | - | - | - | - |

### `prepare_equipment_allocation_request_type_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_equipment_allocation_approval | Tùy chỉnh Xboss | models/res_company.py:7 | Không | - | - | - | - | - | - | ref base.user_admin |

### `prepare_maintanence_request_type_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_maintenance_approval | Tùy chỉnh Xboss | models/res_company.py:7 | Không | - | - | - | - | - | - | ref base.user_admin |

### `prepare_material_requisition_request_type_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_material_requisition_approval | Tùy chỉnh Xboss | models/res_company.py:7 | Không | - | - | - | - | - | - | ref base.user_admin |

### `prepare_vehicle_request_type_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_vehicle_booking_approval | Tùy chỉnh Xboss | models/res_company.py:7 | Không | - | - | - | - | - | - | ref base.user_admin |

### `read`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_users | Tùy chỉnh Xboss | models/res_company.py:22 | Có | 5/0 | - | - | - | 1 | - | - |

### `reflect_code_prefix_change`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:301 | Không | - | code | - | - | - | - | gọi get_new_account_code |

### `setting_init_bank_account_action`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/company.py:419 | Không | - | - | - | - | - | - | ref account.setup_bank_account_wizard; mở account.setup.bank.manual.config |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:290 | Có | 0/2 | - | - | - | - | - | - |

### `write_company_and_print_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | base | Chuẩn Odoo | models/res_company.py:374 | Không | - | - | - | - | - | - | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| cc1_account_accountant | models/res_company.py:52 | `AccountResCompanyBase` | `_validate_fiscalyear_lock` | `_validate_fiscalyear_lock` | res.company |
| cc1_account_accountant | models/res_company.py:53 | `AccountResCompanyBase` | `_get_user_fiscal_lock_date` | `_get_user_fiscal_lock_date` | res.company |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_res_company_form | Companies | tree,kanban,form | [('parent_id', '=', False)] | - | base |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_res_company_form | - | base.menu_users | - | base |
| menu_action_res_company_form | - | menu_orgchart_root | hr.group_hr_user | organization_chart |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_internalpreview | Preview Internal Report | qweb-pdf | web.preview_internalreport | - | web |
| action_report_externalpreview | Preview External Report | qweb-pdf | web.preview_externalreport | - | web |
| action_report_layout_preview | Report Layout Preview | qweb-pdf | web.preview_layout_report | - | web |
| action_report_account_hash_integrity | Hash integrity result PDF | qweb-pdf | account.report_hash_integrity | - | account |
| report_accounting_circular_external_preview_action | Preview Standard Vietnam Circular Accounting External Report | qweb-pdf | l10n_vn_xb.preview_accounting_circular_external_report_standard | - | l10n_vn_xb |
| report_accounting_external_preview_action | Preview Standard Vietnam Accounting External Report | qweb-pdf | l10n_vn_xb.preview_accounting_external_report_standard | - | l10n_vn_xb |

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_scheduler_appraisal | Appraisal: Run employee appraisal | 1 days | True | model.with_context(from_cron=True)._run_employee_appraisal_plans() | xb_hr_appraisal |
| ir_cron_generate_payslips | Generate HR Payslips | 1 days | - | model._cron_generate_payslips() | xb_hr_payroll |

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| open_kiosk_url | Open Kiosk Url | code | hr_attendance.model_res_company | hr_attendance |
| action_check_hash_integrity | Data Inalterability Check | code | - | account |
| action_new_bank_setting | Add a Bank Account | code | - | account |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| mail_template_sinvoice_failure_alert | S-Invoice: Alert Unsuccessful E-Invoices | [Cảnh báo E-Invoice] Phát hiện hóa đơn chưa phát hành thành công | - | - | l10n_vn_xb_accounting_sinvoice |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| res_company_rule_portal | company rule portal | [('id','in', company_ids)] | ['base.group_portal'] | - | base |
| res_company_rule_employee | company rule employee | [('id','in', company_ids)] | ['base.group_user'] | - | base |
| res_company_rule_public | company rule public | [('id','in', company_ids)] | ['base.group_public'] | - | base |
| res_company_rule_erp_manager | company rule erp manager | [(1,'=',1)] | ['base.group_erp_manager'] | - | base |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_erp_manager` | RWCD | base |
| `base.group_public` | R--- | base |
| `base.group_portal` | R--- | base |
| `base.group_user` | R--- | base |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_erp_manager` | Access Rights | group_user |
| `base.group_user` | - | group_no_one |
| `base.group_portal` | Portal | - |
| `base.group_public` | Public | - |
| `base.base.group_portal` | - | - |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `project.base.group_user` | - | group_project_milestone |
| `project.base.group_portal` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `stock.base.group_portal` | - | stock.group_production_lot |
| `website.base.group_public` | - | website.website_page_controller_expose |
| `website.base.group_portal` | - | website.website_page_controller_expose |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_approval_document/models/res_company.py:176 _xb_postgres_sequence_exists | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_approval_document/models/res_company.py:186 _xb_ensure_postgres_sequences | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_approval_document/models/res_company.py:203 _xb_ensure_date_range_postgres_sequences | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | xb_hr_recruitment_approval/models/res_company.py:33 _generate_approval_request_type | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | l10n_vn_xb/models/res_company.py:33 _fix_vietnam_coa | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| hardcoded_account_code | Cao | l10n_vn_xb/models/res_company.py:33 _fix_vietnam_coa | Mã cứng: 1131, 635, 515, 711, 811 |
| raw_sql | Cao | xb_hr_timesheet_payroll/models/res_company.py:100 _update_employee_hourly_cost_from_payslips | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| monkey_patch | Cao | cc1_account_accountant/models/res_company.py:52 | Gán thay hàm AccountResCompanyBase._validate_fiscalyear_lock = _validate_fiscalyear_lock: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | cc1_account_accountant/models/res_company.py:53 | Gán thay hàm AccountResCompanyBase._get_user_fiscal_lock_date = _get_user_fiscal_lock_date: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | xb_users/models/res_company.py:8 _name_search | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_company_property/models/res_company.py:19 create | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_appraisal/models/res_company.py:46 create | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_partner_type/models/res_company.py:10 create | Tham chiếu cứng: xb_partner_type.partner_type_internal |
| env_ref | Trung bình | xb_hr_account/models/res_company.py:10 create | Tham chiếu cứng: xb_hr_account.account_analytic_plan_department |
| sudo | Trung bình | xb_hr_overtime/models/res_company.py:16 create | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_project/models/res_company.py:10 create | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | cc1_project/models/res_company.py:10 create | Tham chiếu cứng: cc1_project.other_project |
| sudo | Trung bình | xb_stock_inter_transfer/models/res_company.py:14 write | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_users/models/res_company.py:22 read | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_report/models/res_company.py:26 _get_html_company_details_for_cc1 | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/res_company.py:49 _xb_collect_used_approval_abbrs | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/res_company.py:123 _xb_ensure_monthly_date_range | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/res_company.py:152 _xb_find_approval_request_sequence_row | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/res_company.py:231 _xb_deactivate_legacy_shared_approval_sequences | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approval_document/models/res_company.py:243 _xb_ensure_approval_request_sequence | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_approvals/models/res_company.py:7 _prepare_approval_request_type_data | Tham chiếu cứng: base.user_admin |
| sudo | Trung bình | xb_approvals/models/res_company.py:21 _prepare_approval_request_type_vals_list | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_maintenance_approval/models/res_company.py:21 _prepare_approval_request_type_vals_list | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_vehicle_booking_approval/models/res_company.py:21 _prepare_approval_request_type_vals_list | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_equipment_allocation_approval/models/res_company.py:21 _prepare_approval_request_type_vals_list | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_material_requisition_approval/models/res_company.py:22 _prepare_approval_request_type_vals_list | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_timesheet_approval/models/res_company.py:17 _prepare_approval_request_type_vals_list | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_manual_attendance_planning_approvals/models/res_company.py:30 _prepare_approval_request_type_vals_list | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_approvals/models/res_company.py:30 _generate_approval_request_type | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_recruitment_approval/models/res_company.py:33 _generate_approval_request_type | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_appraisal/models/res_company.py:16 _get_default_appraisal_confirm_mail_template | Tham chiếu cứng: xb_hr_appraisal.mail_template_appraisal_confirm |
| sudo | Trung bình | xb_hr_appraisal/models/res_company.py:56 _create_new_appraisal | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_appraisal/models/res_company.py:75 _run_employee_appraisal_plans | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_account_accountant/models/res_company.py:70 _get_fiscalyear_lock_statement_lines_redirect_action | Tham chiếu cứng: account.view_account_move_filter, account.view_move_tree, account.view_move_form |
| env_ref | Trung bình | xb_account_reconciliation/models/res_company.py:7 _get_fiscalyear_lock_statement_lines_redirect_action | Tham chiếu cứng: xb_account_reconciliation.bank_statement_line_reconcile_view_kanban, xb_account_reconciliation.account_bank_statement_line_view_tree, xb_account_reconciliation.account_bank_statement_ |
| sudo | Trung bình | cc1_hr_department/models/res_company.py:7 _default_hr_department_legal_name | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_hr_department/models/res_company.py:10 _default_hr_department_legal_name_short | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_helpdesk/models/res_company.py:8 default_get | Tham chiếu cứng: xb_helpdesk.helpdesk_ticket_type_issue, xb_helpdesk.helpdesk_ticket_type_question |
| env_ref | Trung bình | xb_helpdesk/models/res_company.py:34 _prepare_helpdesk_team_vals | Tham chiếu cứng: base.user_admin |
| sudo | Trung bình | xb_helpdesk/models/res_company.py:43 _create_helpdesk_team_if_not_exits | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_appraisal_survey/models/res_company.py:7 _get_default_appraisal_survey_template_id | Tham chiếu cứng: xb_hr_appraisal_survey.appraisal_360_feedback_template |
| sudo | Trung bình | xb_bank_currency_rate/models/res_company.py:12 _get_main_currency_bank | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_maintenance_approval/models/res_company.py:7 prepare_maintanence_request_type_data | Tham chiếu cứng: base.user_admin |
| sudo | Trung bình | xb_theme_customize/models/res_company.py:64 _get_favicon | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_vehicle_booking_approval/models/res_company.py:7 prepare_vehicle_request_type_data | Tham chiếu cứng: base.user_admin |
| env_ref | Trung bình | xb_equipment_allocation_approval/models/res_company.py:7 prepare_equipment_allocation_request_type_data | Tham chiếu cứng: base.user_admin |
| env_ref | Trung bình | xb_hr_overtime/models/res_company.py:21 _prepare_overtime_rule_vals_list | Tham chiếu cứng: xb_hr_overtime.rule_code_ot0006, xb_hr_overtime.rule_code_ot0618, xb_hr_overtime.rule_code_ot1822, xb_hr_overtime.rule_code_ot2224, xb_hr_overtime.rule_code_ot0006, xb_hr_overtime.rul |
| env_ref | Trung bình | xb_hr_overtime/models/res_company.py:74 _prepare_holiday_overtime_rule_vals_list | Tham chiếu cứng: xb_hr_overtime.rule_code_othol0006, xb_hr_overtime.rule_code_othol0618, xb_hr_overtime.rule_code_othol1822, xb_hr_overtime.rule_code_othol2224, xb_hr_overtime.rule_code_othol0006, xb_ |
| env_ref | Trung bình | xb_material_requisition_approval/models/res_company.py:7 prepare_material_requisition_request_type_data | Tham chiếu cứng: base.user_admin |
| env_ref | Trung bình | l10n_vn_xb/models/res_company.py:33 _fix_vietnam_coa | Tham chiếu cứng: xml |
| env_ref | Trung bình | setu_cash_flow_forecasting/models/res_company.py:55 cash_setting_init_fiscal_year_action | Tham chiếu cứng: setu_cash_flow_forecasting.form_cash_forecast_fiscal_year |
| env_ref | Trung bình | setu_cash_flow_forecasting/models/res_company.py:71 cash_setting_init_forecast_categories_action | Tham chiếu cứng: setu_cash_flow_forecasting.form_setu_cash_forecast_categories |
| env_ref | Trung bình | setu_cash_flow_forecasting/models/res_company.py:82 cash_setting_init_forecast_type_action | Tham chiếu cứng: setu_cash_flow_forecasting.form_setu_cash_forecast_type |
| env_ref | Trung bình | setu_cash_flow_forecasting/models/res_company.py:93 cash_setting_init_create_forecast_action | Tham chiếu cứng: setu_cash_flow_forecasting.form_create_update_cash_forecast |
| env_ref | Trung bình | xb_hr_payroll/models/res_company.py:16 _default_salary_cycle | Tham chiếu cứng: xb_hr_payroll.hr_salary_cycle_default |
| sudo | Trung bình | xb_hr_payroll/models/res_company.py:51 _get_job_positions | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_payroll/models/res_company.py:58 _prepare_contribution_register_data | Tham chiếu cứng: xb_hr_payroll.hr_contribution_register_wage_allowance, xb_hr_payroll.hr_contribution_category_insurance, xb_hr_payroll.hr_contribution_category_labor_union |
| env_ref | Trung bình | xb_hr_overtime_payroll/models/res_company.py:13 _prepare_contribution_register_data | Tham chiếu cứng: xb_hr_payroll.hr_contribution_register_wage_allowance |
| env_ref | Trung bình | xb_hr_payroll_meal/models/res_company.py:7 _prepare_contribution_register_data | Tham chiếu cứng: xb_hr_payroll_meal.hr_contribution_category_deduction |
| env_ref | Trung bình | xb_hr_timesheet_payroll/models/res_company.py:11 _prepare_contribution_register_data | Tham chiếu cứng: xb_hr_timesheet_payroll.hr_contribution_category_timesheet |
| env_ref | Trung bình | xb_hr_expense_payroll/models/res_company.py:7 _prepare_contribution_register_data | Tham chiếu cứng: xb_hr_expense_payroll.hr_contribution_category_reimbursement |
| sudo | Trung bình | xb_hr_payroll/models/res_company.py:81 _generate_contribution_register | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_payroll/models/res_company.py:95 _get_contribution_register | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | l10n_vn_xb_hr_payroll/models/res_company.py:40 _prepare_payrol_contribution_types_data | Tham chiếu cứng: base.vn |
| sudo | Trung bình | xb_hr_payroll/models/res_company.py:151 _generate_payrol_contribution_types | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll/models/res_company.py:179 _generate_hr_advantage_templates | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll/models/res_company.py:226 _generate_salary_rule_categories | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll/models/res_company.py:251 _update_salary_rule_categ_settings | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll/models/res_company.py:261 _get_salary_rule_categ | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | l10n_vn_xb_hr_payroll/models/res_company.py:118 _parepare_salary_rules_vals_list | Tham chiếu cứng: base.vn |
| sudo | Trung bình | xb_hr_payroll/models/res_company.py:660 _get_salary_rules_by_code | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll/models/res_company.py:663 _parepare_salary_rules_data | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll/models/res_company.py:681 _generate_salary_structures | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_payroll/models/res_company.py:702 _generate_salary_slip_sequences | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll/models/res_company.py:767 _cron_generate_payslips | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_hr_payroll/models/res_company.py:767 _cron_generate_payslips | Tham chiếu cứng: xb_hr_payroll.hr_salary_cycle_default |
| sudo | Trung bình | xb_hr_recruitment_approval/models/res_company.py:7 _prepare_recruitment_approval_request_type_data | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | l10n_vn_xb_account_auto_transfer/models/res_company.py:122 generate_vietnam_transfer_rules | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | l10n_vn_xb_hr_account/models/res_company.py:7 _l10n_vn_update_departments_expense_account | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | l10n_vn_xb_hr_payroll/models/res_company.py:49 _set_payroll_contrib_data | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | l10n_vn_xb_hr_payroll/models/res_company.py:49 _set_payroll_contrib_data | Tham chiếu cứng: base.vn |
| env_ref | Trung bình | l10n_vn_xb_hr_payroll/models/res_company.py:64 _generate_vietnam_personal_tax_rules_data | Tham chiếu cứng: base.vn |
| env_ref | Trung bình | l10n_vn_xb_hr_payroll/models/res_company.py:129 _generate_personal_tax_rules | Tham chiếu cứng: base.vn |
| env_ref | Trung bình | l10n_vn_xb_hr_payroll/models/res_company.py:153 _add_phone_allowance_to_tax_base_deduction_vietnam | Tham chiếu cứng: base.vn |
| sudo | Trung bình | l10n_vn_xb_loan_management/models/res_company.py:72 _update_vn_account_product_categ | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | l10n_vn_xb_loan_management/models/res_company.py:72 _update_vn_account_product_categ | Tham chiếu cứng: xb_loan_management.product_category_loan_interest |
| env_ref | Trung bình | xb_foreign_trade/models/res_company.py:35 _compute_import_tax_payment_term_id | Tham chiếu cứng: account.account_payment_term_30days |
| env_ref | Trung bình | xb_foreign_trade/models/res_company.py:39 _compute_export_tax_payment_term_id | Tham chiếu cứng: account.account_payment_term_30days |
| sudo | Trung bình | xb_foreign_trade/models/res_company.py:57 _update_property_stock_customer | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_foreign_trade/models/res_company.py:67 _generate_custom_declaration_import_sequences | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_foreign_trade/models/res_company.py:85 _generate_custom_declaration_export_sequences | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_employee_advance/models/res_company.py:19 _generate_employee_advance_account_journals | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll_account/models/res_company.py:21 _generate_salary_account_journals | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll_account/models/res_company.py:35 _fill_journal_to_payslips | Chạy quyền hệ thống (3 chỗ) |
| env_ref | Trung bình | l10n_vn_xb_hr_payroll_administrative_region/models/res_company.py:14 _generate_admin_region_payroll_contrib | Tham chiếu cứng: base.vn |
| sudo | Trung bình | xb_hr_payroll_meal/models/res_company.py:48 _prepare_meal_order_salary_rules_data | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll_meal/models/res_company.py:57 _generate_meal_order_salary_rules | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_timesheet_payroll/models/res_company.py:72 _prepare_timesheet_salary_rules_data | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_timesheet_payroll/models/res_company.py:81 _generate_timesheet_salary_rules | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_timesheet_payroll/models/res_company.py:100 _update_employee_hourly_cost_from_payslips | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_sale_subscription/models/res_company.py:11 _default_subscription_payment_term | Tham chiếu cứng: account.account_payment_term_15days |
| sudo | Trung bình | l10n_vn_xb_hr_payroll_account/models/res_company.py:80 _get_vietnam_salary_rule_map | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | l10n_vn_xb_hr_payroll_account/models/res_company.py:141 _update_vietnam_salary_rules_accounts | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | l10n_vn_xb_hr_payroll_administrative_region/models/res_company.py:21 _l10n_vn_generate_admin_region_payroll_contrib | Chạy quyền hệ thống (4 chỗ) |
| env_ref | Trung bình | l10n_vn_xb_hr_payroll_administrative_region/models/res_company.py:21 _l10n_vn_generate_admin_region_payroll_contrib | Tham chiếu cứng: base.vn |
| sudo | Trung bình | xb_hr_expense_payroll/models/res_company.py:55 _generate_expense_salary_rules | Chạy quyền hệ thống (3 chỗ) |
| sudo | Trung bình | xb_hr_manual_attendance_planning_approvals/models/res_company.py:7 _prepare_manual_attendance_planning_approval_request_type_data | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_manual_attendance_planning_approvals/models/res_company.py:7 _prepare_manual_attendance_planning_approval_request_type_data | Tham chiếu cứng: base.user_admin |
| sudo | Trung bình | xb_hr_payroll_timesheet_wfh/models/res_company.py:27 _prepare_pow_timesheet_salary_rule_vals_if_not_exist | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_payroll_timesheet_wfh/models/res_company.py:37 _generate_pow_timesheet_salary_rules | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | l10n_vn_xb_hr_payroll_account_overtime/models/res_company.py:14 _get_ot_salary_rule_map | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | l10n_vn_xb_hr_payroll_account_overtime/models/res_company.py:42 _update_ot_salary_rules_accounts | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | l10n_vn_xb_edi/models/res_company.py:18 _prepare_einvoice_service_data | Tham chiếu cứng: base.module_l10n_vn_xb_accounting_sinvoice, base.module_l10n_vn_xb_accounting_vninvoice, base.module_l10n_vn_xb_accounting_meinvoice |
| env_ref | Trung bình | l10n_vn_xb_accounting_sinvoice/models/res_company.py:7 _prepare_einvoice_service_data | Tham chiếu cứng: base.module_l10n_vn_xb_accounting_sinvoice |
| sudo | Trung bình | l10n_vn_xb_edi/models/res_company.py:63 _create_einvoice_services_vn_company | Chạy quyền hệ thống (1 chỗ) |
| stacked_overrides | Trung bình | create | 14 module Xboss lần lượt ghi đè hàm này (xb_company_property, xb_approval_document, xb_approvals, xb_hr_appraisal, xb_partner_type, xb_helpdesk...); chỉ bản cuối và các tầng nó gọi super mới có hiệu l |
| stacked_overrides | Trung bình | write | 6 module Xboss lần lượt ghi đè hàm này (xb_approval_document, l10n_vn_xb_hr_payroll, xb_account_budget_job_costing, xb_foreign_trade, xb_stock_inter_transfer, l10n_vn_xb_hr_payroll_administrative_regi |
| stacked_overrides | Trung bình | _prepare_approval_request_type_vals_list | 8 module Xboss lần lượt ghi đè hàm này (xb_approvals, xb_maintenance_approval, xb_vehicle_booking_approval, xb_equipment_allocation_approval, xb_material_requisition_approval, xb_hr_recruitment_approv |
| stacked_overrides | Trung bình | _prepare_contribution_register_data | 5 module Xboss lần lượt ghi đè hàm này (xb_hr_payroll, xb_hr_overtime_payroll, xb_hr_payroll_meal, xb_hr_timesheet_payroll, xb_hr_expense_payroll); chỉ bản cuối và các tầng nó gọi super mới có hiệu lự |
| stacked_overrides | Trung bình | _prepare_salary_rule_categories_data | 5 module Xboss lần lượt ghi đè hàm này (xb_hr_payroll, xb_hr_overtime_payroll, xb_hr_payroll_meal, xb_hr_timesheet_payroll, xb_hr_expense_payroll); chỉ bản cuối và các tầng nó gọi super mới có hiệu lự |
| stacked_overrides | Trung bình | _parepare_salary_rules_vals_list | 9 module Xboss lần lượt ghi đè hàm này (xb_hr_payroll, l10n_vn_xb_hr_payroll, xb_hr_overtime_payroll, xb_hr_payroll_meal, xb_hr_timesheet_payroll, l10n_vn_xb_hr_payroll_account...); chỉ bản cuối và cá |
| todo_debug | Thấp | xb_account_reconciliation/models/res_company.py:7 _get_fiscalyear_lock_statement_lines_redirect_action | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_company_property/models/res_company.py:8 | Trường property_id không có trên view nào đã quét |
| field_not_on_view | Thấp | muk_web_appsbar/models/res_company.py:12 | Trường appbar_image không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_features_activate_inter_company/models/res_company.py:7 | Trường inter_company_base không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_token_expiration/models/res_company.py:9 | Trường rotating_token_life không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_backmate_theme_adv/models/global_search.py:11 | Trường enable_menu_search không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_backmate_theme_adv/models/push_notification.py:15 | Trường enable_web_push_notification không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_backmate_theme_adv/models/push_notification.py:16 | Trường api_key không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_backmate_theme_adv/models/push_notification.py:17 | Trường vapid không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_backmate_theme_adv/models/push_notification.py:18 | Trường config_details không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_inter_company_base/models/res_company.py:12 | Trường inter_company_sale_purchase không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_inter_company_base/models/res_company.py:13 | Trường inter_company_invoice không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_inter_company_base/models/res_company.py:14 | Trường inter_company_sale_purchase_stock không có trên view nào đã quét |
| field_not_on_view | Thấp | muk_web_theme/models/res_company.py:17 | Trường background_image không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner/models/res_company.py:8 | Trường street_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner/models/res_company.py:9 | Trường district_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner/models/res_company.py:10 | Trường ward_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner/models/res_company.py:11 | Trường not_display_address không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner/models/res_company.py:12 | Trường display_address không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_qweb_templates/models/res_company.py:13 | Trường pdf_watermark không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_qweb_templates/models/res_company.py:18 | Trường pdf_watermark_fname không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_qweb_templates/models/res_company.py:19 | Trường pdf_last_page không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_qweb_templates/models/res_company.py:26 | Trường pdf_last_page_fname không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_report/models/res_company.py:12 | Trường iso không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_base/models/res_company.py:7 | Trường unique_doc_name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal/models/res_company.py:19 | Trường appraisal_plan không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal/models/res_company.py:20 | Trường assessment_note_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal/models/res_company.py:21 | Trường appraisal_employee_feedback_template không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal/models/res_company.py:22 | Trường appraisal_manager_feedback_template không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal/models/res_company.py:23 | Trường appraisal_confirm_mail_template không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal/models/res_company.py:26 | Trường duration_after_recruitment không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal/models/res_company.py:27 | Trường duration_first_appraisal không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal/models/res_company.py:28 | Trường duration_next_appraisal không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_partner_type/models/res_company.py:6 | Trường field_required không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/res_company.py:10 | Trường sign_terms không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/res_company.py:13 | Trường sign_terms_type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sign/models/res_company.py:17 | Trường sign_terms_html không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_department/models/res_company.py:13 | Trường hr_department_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_department/models/res_company.py:18 | Trường hr_department_legal_name không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_department/models/res_company.py:23 | Trường hr_department_legal_name_short không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_department/models/res_company.py:28 | Trường cnb_contact_id không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_activities_management_basic/models/activity_config_setting.py:10 | Trường sh_planned_table không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_activities_management_basic/models/activity_config_setting.py:11 | Trường sh_all_table không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_activities_management_basic/models/activity_config_setting.py:12 | Trường sh_completed_table không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_activities_management_basic/models/activity_config_setting.py:13 | Trường sh_due_table không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_activities_management_basic/models/activity_config_setting.py:14 | Trường sh_cancel_table không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_activities_management_basic/models/activity_config_setting.py:15 | Trường sh_display_multi_user không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_activities_management_basic/models/activity_config_setting.py:16 | Trường sh_display_all_activities_counter không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_activities_management_basic/models/activity_config_setting.py:17 | Trường sh_display_planned_activities_counter không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_activities_management_basic/models/activity_config_setting.py:18 | Trường sh_display_completed_activities_counter không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_activities_management_basic/models/activity_config_setting.py:19 | Trường sh_display_overdue_activities_counter không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_activities_management_basic/models/activity_config_setting.py:20 | Trường sh_display_cancelled_activities_counter không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_activities_management_basic/models/activity_config_setting.py:21 | Trường sh_display_all_activities_table không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_activities_management_basic/models/activity_config_setting.py:22 | Trường sh_display_planned_activities_table không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_activities_management_basic/models/activity_config_setting.py:23 | Trường sh_display_completed_activities_table không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_activities_management_basic/models/activity_config_setting.py:24 | Trường sh_display_overdue_activities_table không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_activities_management_basic/models/activity_config_setting.py:25 | Trường sh_display_cancelled_activities_table không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_document_storage/models/res_company.py:15 | Trường document_qr_tranfer_data_format không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_helpdesk/models/res_company.py:18 | Trường default_helpdesk_team_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_helpdesk/models/res_company.py:21 | Trường team_default_ticket_type_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_appraisal_survey/models/res_company.py:10 | Trường appraisal_survey_template_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_meal/models/res_company.py:7 | Trường set_meal_employee_price không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_meal/models/res_company.py:8 | Trường meal_emp_price không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_planning/models/res_company.py:10 | Trường planning_generation_interval không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_planning/models/res_company.py:12 | Trường planning_allow_self_unassign không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_planning/models/res_company.py:14 | Trường planning_self_unassign_days_before không có trên view nào đã quét |
| field_not_on_view | Thấp | account_move_name_sequence/models/res_company.py:7 | Trường bank_journal_sequence_id không có trên view nào đã quét |
| field_not_on_view | Thấp | account_move_name_sequence/models/res_company.py:16 | Trường cash_journal_sequence_id không có trên view nào đã quét |
| field_not_on_view | Thấp | product_lot_sequence/models/res_company.py:10 | Trường lot_sequence_padding không có trên view nào đã quét |
| field_not_on_view | Thấp | project_role/models/res_company.py:10 | Trường project_inherit_assignments không có trên view nào đã quét |
| field_not_on_view | Thấp | project_role/models/res_company.py:14 | Trường project_limit_role_to_assignments không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/res_company.py:7 | Trường vat_ctp_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/res_company.py:8 | Trường general_employee_payable_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/res_company.py:11 | Trường advance_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/res_company.py:14 | Trường currency_conversion_diff_income_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/res_company.py:17 | Trường currency_conversion_diff_expense_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/res_company.py:19 | Trường import_vat_ctp_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/res_company.py:21 | Trường export_vat_ctp_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/res_company.py:23 | Trường borrowing_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/res_company.py:24 | Trường lending_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/res_company.py:25 | Trường deferred_revenue_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/res_company.py:26 | Trường prepaid_expense_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/res_company.py:27 | Trường is_required_journal không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_currency_rate/models/res_company.py:7 | Trường main_currency_bank_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_project_issue/models/res_company.py:7 | Trường module_xb_project_issue_sheet không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_account_accountant/models/res_company.py:59 | Trường is_check_lock_date_by_parent không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hr_attendance_validation/models/res_company.py:8 | Trường no_attendance_check_calendar_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/res_company.py:12 | Trường account_tax_one_vat không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/res_company.py:14 | Trường payment_order_report_seq không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_currency_conversion_diff/models/company.py:7 | Trường currency_conversion_diff_journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_account/models/res_company.py:7 | Trường department_analytic_plan_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_contract_salary_holidays/models/res_company.py:10 | Trường hr_contract_timeoff_auto_allocation không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_contract_salary_holidays/models/res_company.py:11 | Trường hr_contract_timeoff_auto_allocation_type_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_overtime/models/res_company.py:9 | Trường overtime_recognition_mode không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_extract/models/res_company.py:20 | Trường recruitment_extract_by_ai_option_selection không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_recruitment_extract/models/res_company.py:28 | Trường recruitment_extract_prompt không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_planning/models/res_company.py:10 | Trường planning_resource_calendar_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_scm/models/res_company.py:7 | Trường manual_inventory_sequence không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb/models/res_company.py:8 | Trường circular_code không có trên view nào đã quét |
| field_not_on_view | Thấp | setu_cash_flow_forecasting/models/res_company.py:14 | Trường cash_dashboard_onboarding_state không có trên view nào đã quét |
| field_not_on_view | Thấp | setu_cash_flow_forecasting/models/res_company.py:18 | Trường fiscal_year_setup_data_state không có trên view nào đã quét |
| field_not_on_view | Thấp | setu_cash_flow_forecasting/models/res_company.py:22 | Trường forecast_category_setup_data_state không có trên view nào đã quét |
| field_not_on_view | Thấp | setu_cash_flow_forecasting/models/res_company.py:25 | Trường forecast_type_setup_data_state không có trên view nào đã quét |
| field_not_on_view | Thấp | setu_cash_flow_forecasting/models/res_company.py:28 | Trường create_forecast_data_state không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_lock_date/models/res_company.py:6 | Trường block_post_journal_entry không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_attendance_device_face/models/res_company.py:7 | Trường attendance_face_collection_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense/models/res_company.py:8 | Trường expense_bill_journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/res_company.py:19 | Trường basic_wage_rule_categ_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/res_company.py:21 | Trường gross_salary_rule_categ_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/res_company.py:23 | Trường tax_base_rule_categ_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/res_company.py:25 | Trường net_income_salary_rule_categ_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/res_company.py:27 | Trường payslips_auto_generation không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/res_company.py:30 | Trường payslips_auto_generation_mode không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/res_company.py:36 | Trường payslips_auto_generation_day không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/res_company.py:39 | Trường payslips_auto_generation_lang không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/res_company.py:43 | Trường salary_cycle_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/res_company.py:12 | Trường loan_borrowing_journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/res_company.py:13 | Trường loan_lending_journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition/models/res_company.py:7 | Trường requisition_journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition/models/res_company.py:8 | Trường auto_paid_adv_payment_pr không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/res_company.py:9 | Trường group_purchase_sec_uom không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/res_company.py:10 | Trường group_invoice_sec_uom không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/res_company.py:11 | Trường group_stock_sec_uom không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/res_company.py:12 | Trường group_sale_sec_uom không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/res_company.py:13 | Trường print_purchase_sec_uom không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/res_company.py:14 | Trường print_invoice_sec_uom không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/res_company.py:15 | Trường print_stock_sec_uom không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/res_company.py:16 | Trường print_sale_sec_uom không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_register_payment_so_po/models/res_config_settings.py:8 | Trường auto_paid_adv_payment_so không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_register_payment_so_po/models/res_config_settings.py:9 | Trường auto_paid_adv_payment_po không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/models/res_company.py:7 | Trường force_asset_prevent_auto_post không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_budget_job_costing/models/res_company.py:7 | Trường custom_job_cost_analytic_plan_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_budget_job_costing/models/res_company.py:12 | Trường custom_job_cost_analytic_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_budget_job_costing/models/res_company.py:17 | Trường custom_job_cost_show_plan_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_foreign_trade/models/res_company.py:7 | Trường import_tax_payment_term_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_foreign_trade/models/res_company.py:14 | Trường export_tax_payment_term_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_foreign_trade/models/res_company.py:21 | Trường account_journal_custom_clearance_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_foreign_trade/models/res_company.py:28 | Trường landed_cost_journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll_account/models/res_company.py:8 | Trường payslip_batch_journal_entry không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll_account/models/res_company.py:11 | Trường salary_journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_timesheet_payroll/models/res_company.py:9 | Trường general_overhead không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_inter_company_sale_purchase/models/res_company.py:7 | Trường applicable_on không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_inter_company_sale_purchase/models/res_company.py:9 | Trường so_po_auto_validation không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_inter_company_sale_purchase/models/res_company.py:10 | Trường inter_sale_pricelist_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_extend/models/res_company.py:8 | Trường loan_advice_auto_post_payment không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_manual_currency_exchange_rate/models/res_company.py:11 | Trường is_manual_inverted_rate không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_subscription/models/res_company.py:14 | Trường subscription_default_payment_term_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_subscription/models/res_company.py:20 | Trường days_to_mark_renew_subscription không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_subscription/models/res_company.py:23 | Trường alert_days_before_close_subscription không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_inter_transfer/models/res_company.py:12 | Trường int_wh_steps không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll_account_entry_analytic/models/res_company.py:7 | Trường payslip_rule_journal_entry không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll_account_entry_analytic/models/res_company.py:12 | Trường payslip_entry_group_by không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_inter_company_sale_purchase_stock/models/res_company.py:7 | Trường inter_comp_warehouse_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_project_operation/models/res_company.py:7 | Trường project_resource_calendar_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation_extract/models/res_company.py:7 | Trường reconciliation_ai_provider không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation_extract/models/res_company.py:15 | Trường reconciliation_extract_chatgpt_model_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation_extract/models/res_company.py:20 | Trường reconciliation_extract_match_percent không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation_extract/models/res_company.py:25 | Trường reconciliation_extract_timeout không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation_extract/models/res_company.py:30 | Trường reconciliation_extract_prompt không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_documentary/models/hr_birthday_notify.py:7 | Trường last_birthday_notify_date không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/res_company.py:7 | Trường recruitment_base_url không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment/models/res_company.py:8 | Trường recruitment_contact_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_hcm_recruitment_staffing_plan/models/company.py:6 | Trường staffing_plan_action không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_pa/models/res_company.py:10 | Trường kpi_result_api_key không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_pa/models/res_company.py:11 | Trường kpi_result_api_url không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/res_company.py:7 | Trường apr_quick_create_payment không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_advance_opening/models/res_company.py:7 | Trường employee_advance_account_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_approval_loan/models/res_company.py:8 | Trường auto_create_payment_on_loan_disburse không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_inter_company_sale_purchase_contract/models/res_company.py:7 | Trường contract_applicable_on không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_unique_ref/models/res_company.py:7 | Trường ref_policy_account_duplication không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/res_company.py:10 | Trường einvoice_lock_legal_number không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/res_company.py:12 | Trường einvoice_issue_earliest_invoice_first không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_warning_date/models/res_company.py:13 | Trường show_warning_validate_post_purchase không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_warning_date/models/res_company.py:13 | Trường show_warning_validate_post_sale không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_costprice/models/res_company.py:7 | Trường period không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_frm/models/res_company.py:7 | Trường account_manager_id không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_frm/models/res_company.py:8 | Trường account_chief_accountant_id không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_frm/models/res_company.py:9 | Trường account_treasurer_id không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_frm/models/res_company.py:10 | Trường account_receiver_id không có trên view nào đã quét |
| overrides_core | Thông tin | xb_partner/models/res_company.py:26 _get_view | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_users/models/res_company.py:8 _name_search | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_company_property/models/res_company.py:19 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_approval_document/models/res_company.py:322 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_approvals/models/res_company.py:36 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_appraisal/models/res_company.py:46 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner_type/models/res_company.py:10 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_helpdesk/models/res_company.py:29 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_theme_customize/models/res_company.py:55 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_account/models/res_company.py:10 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_overtime/models/res_company.py:16 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_payroll/models/res_company.py:723 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/res_company.py:43 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_project/models/res_company.py:10 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_inter_company_sale_purchase_stock/models/res_company.py:12 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_edi/models/res_company.py:58 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_approval_document/models/res_company.py:327 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_hr_payroll/models/res_company.py:145 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_budget_job_costing/models/res_company.py:22 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/res_company.py:51 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_inter_transfer/models/res_company.py:14 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_hr_payroll_administrative_region/models/res_company.py:7 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_account_accountant/models/res_company.py:65 _compute_max_tax_lock_date | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_accountant/models/res_company.py:70 _get_fiscalyear_lock_statement_lines_redirect_action | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_reconciliation/models/res_company.py:7 _get_fiscalyear_lock_statement_lines_redirect_action | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_accountant/models/res_company.py:10 compute_fiscalyear_dates | Ghi đè hàm chuẩn Odoo |
| cron | Thông tin | xb_hr_appraisal/data/hr_appraisal_data.xml | Cron Appraisal: Run employee appraisal (1 days) |
| cron | Thông tin | xb_hr_payroll/data/scheduler_data.xml | Cron Generate HR Payslips (1 days) |

## Cần xác nhận kỹ thuật

- Module trùng tên trong source (bản Xboss được chọn nếu có): {"base_view_inheritance_extension": ["/Users/macmini/Documents/Code/xboss-odoo/pms-scm-frm/base_view_inheritance_extension", "/Users/macmini/Documents/Code/xboss-odoo/xboss/core/base_view_inheritance_extension"]}
- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: re_loan, re_loan_account, re_loan_dossier

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. base (models/res_company.py:231), Chuẩn Odoo, gọi super
  2. web (models/models.py:1166), Chuẩn Odoo, gọi super
  3. xb_company_property (models/res_company.py:19), Tùy chỉnh Xboss, gọi super
  4. resource (models/res_company.py:36), Chuẩn Odoo, gọi super
  5. product (models/res_company.py:10), Chuẩn Odoo, gọi super
  6. xb_approval_document (models/res_company.py:322), Tùy chỉnh Xboss, gọi super
  7. xb_approvals (models/res_company.py:36), Tùy chỉnh Xboss, gọi super
  8. xb_hr_appraisal (models/res_company.py:46), Tùy chỉnh Xboss, gọi super
  9. xb_partner_type (models/res_company.py:10), Tùy chỉnh Xboss, gọi super
  10. account (models/company.py:284), Chuẩn Odoo, gọi super
  11. stock (models/res_company.py:195), Chuẩn Odoo, gọi super
  12. xb_helpdesk (models/res_company.py:29), Tùy chỉnh Xboss, gọi super
  13. hr_timesheet (models/res_company.py:48), Chuẩn Odoo, gọi super
  14. xb_theme_customize (models/res_company.py:55), Tùy chỉnh Xboss, gọi super
  15. xb_hr_account (models/res_company.py:10), Tùy chỉnh Xboss, gọi super
  16. xb_hr_overtime (models/res_company.py:16), Tùy chỉnh Xboss, gọi super
  17. xb_hr_payroll (models/res_company.py:723), Tùy chỉnh Xboss, gọi super
  18. xb_foreign_trade (models/res_company.py:43), Tùy chỉnh Xboss, gọi super
  19. cc1_project (models/res_company.py:10), Tùy chỉnh Xboss, gọi super
  20. xb_inter_company_sale_purchase_stock (models/res_company.py:12), Tùy chỉnh Xboss, gọi super
  21. l10n_vn_xb_edi (models/res_company.py:58), Tùy chỉnh Xboss, gọi super
- Trường được gán: name; inter_comp_warehouse_id
- Tạo bản ghi: res.partner; company.property; stock.warehouse
- Hàm phụ được gọi: _get_company_root_delegated_field_names; _update_asset_style; _get_default_assessment_note_ids; _get_default_employee_feedback_template; _get_default_manager_feedback_template; _get_default_favicon
- Chạy quyền hệ thống (sudo) ở: base:231, xb_company_property:19, resource:36, xb_hr_appraisal:46, stock:195, hr_timesheet:48, xb_hr_overtime:16, cc1_project:10
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Apply

- Điểm vào: Apply (hàm action_save_onboarding_sale_tax)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account (models/company.py:642), Chuẩn Odoo, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Branches

- Điểm vào: Branches (hàm action_all_company_branches)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. base (models/res_company.py:426), Chuẩn Odoo, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
