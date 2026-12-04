# Hồ sơ kỹ thuật: `account.move`

Mô tả: Journal Entry  
Loại: model  
Kế thừa: `portal.mixin`, `mail.thread.main.attachment`, `mail.activity.mixin`, `sequence.mixin`, `workflow.dynamic.shift.mixin`, `utm.mixin`, `analytic.mixin`, `global.analytic.distribution.mixin`, `workflow.mixin`  
Thuộc tính: _description=Journal Entry, _order=date desc, name desc, invoice_date desc, id desc, _check_company_auto=True, _rec_names_search=['name', 'partner_id.name', 'ref']

## Số liệu

- Trường: 298 (Xboss 159, chuẩn bị sửa 6)
- Hàm: 515 (ghi đè hàm chuẩn 51, ghi đè không gọi super 22)
- Nút: 90 (Xboss 49); báo cáo 14; cron 6; record rule 11
- Phát hiện: {'Cao': 36, 'Trung bình': 57, 'Thấp': 47, 'Thông tin': 127}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | extend | models/account_bank_statement_line.py:803 |
| account | Chuẩn Odoo | define | models/account_move.py:81 |
| account | Chuẩn Odoo | extend | models/account_payment.py:1111 |
| account | Chuẩn Odoo | extend | populate/account_move.py:14 |
| account_debit_note | Chuẩn Odoo | extend | models/account_move.py:6 |
| account_edi | Chuẩn Odoo | extend | models/account_move.py:12 |
| account_move_name_sequence | Tùy chỉnh Xboss | extend | models/account_move.py:8 |
| account_payment | Chuẩn Odoo | extend | models/account_move.py:9 |
| account_payment_widget_amount | Tùy chỉnh Xboss | extend | models/account_move_line.py:8 |
| account_spread_cost_revenue | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| hotfix_account_move_requirement_chatter | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| hotfix_account_move_unique_name_company | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| hr_expense | Chuẩn Odoo | extend | models/account_move.py:9 |
| odoo_customer_progress_billing | Tùy chỉnh Xboss | extend | models/account_invoice.py:5 |
| purchase | Chuẩn Odoo | extend | models/account_invoice.py:16 |
| stock_account | Chuẩn Odoo | extend | models/account_move.py:7 |
| xb_account_accountant | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| xb_account_base | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| xb_account_reconciliation | Tùy chỉnh Xboss | extend | models/account_move.py:7 |
| xb_bank_currency_rate | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_inter_company_invoice | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| xb_workflow_dynamic_shift_accounting | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| purchase_stock | Chuẩn Odoo | extend | models/account_invoice.py:9 |
| sale | Chuẩn Odoo | extend | models/account_move.py:9 |
| xb_account | Tùy chỉnh Xboss | extend | models/account_move.py:17 |
| xb_account_counterpart | Tùy chỉnh Xboss | extend | model/account_move.py:19 |
| xb_account_spread_cost_revenue | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| xb_purchase_receipt | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_refund_account | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_stock_account_moves_link | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| hotfix_account_21 | Tùy chỉnh Xboss | extend | models/account_move.py:9 |
| hotfix_account_5 | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | extend | models/account_move.py:6 |
| l10n_vn_xb | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| sale_stock | Chuẩn Odoo | extend | models/account_move.py:11 |
| stock_landed_costs | Chuẩn Odoo | extend | models/account_move.py:7 |
| xb_account_analytic | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_account_auto_transfer | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_account_debit_note | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| xb_account_lock_date | Tùy chỉnh Xboss | extend | models/account_move.py:7 |
| xb_account_payment | Tùy chỉnh Xboss | extend | models/account_move.py:8 |
| xb_accounting_entry_report_flag | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_hr_expense | Tùy chỉnh Xboss | extend | models/account_move.py:8 |
| xb_legal_invoice_number | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| xb_loan_management | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_product_manufacturer | Tùy chỉnh Xboss | extend | models/account.py:5 |
| xb_purchase_requisition | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_purchase_stock | Tùy chỉnh Xboss | extend | models/account_move.py:47 |
| account_invoice_pricelist | Tùy chỉnh Xboss | extend | models/account_move.py:8 |
| cc1_parent_account | Tùy chỉnh Xboss | extend | models/account_move.py:6 |
| el_global_analytic_distribution | Tùy chỉnh Xboss | extend | models/account_move.py:7 |
| gt_secondary_uom | Tùy chỉnh Xboss | extend | models/account.py:6 |
| hotfix_account_7 | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| hotfix_xb_account_lock_date_01 | Tùy chỉnh Xboss | extend | models/account_move.py:7 |
| hotfix_xb_account_payment_2 | Tùy chỉnh Xboss | extend | models/account_move.py:8 |
| hotfix_xb_hr_expense2 | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| odoo_job_costing_progress_billing | Tùy chỉnh Xboss | extend | models/account_invoice.py:6 |
| sale_expense | Chuẩn Odoo | extend | models/account_move_line.py:46 |
| sh_register_payment_so_po | Tùy chỉnh Xboss | extend | models/account_move.py:7 |
| stock_landed_costs_analytic | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_account_asset | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| xb_account_onbehalf_payment | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| xb_hr_employee_advance | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| xb_inter_company_sale_purchase | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | extend | models/account_move.py:8 |
| xb_parent_account | Tùy chỉnh Xboss | extend | models/account_move.py:6 |
| xb_purchase_landed_cost | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_sale_subscription | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| xb_stock_picking_invoice | Tùy chỉnh Xboss | extend | models/account_move.py:6 |
| cc1_frm | Tùy chỉnh Xboss | extend | models/account_move.py:6 |
| xb_account_analytic_enforce | Tùy chỉnh Xboss | extend | models/account_move.py:6 |
| xb_account_asset_purchase | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_foreign_trade_import | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_stock_asset | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| hotfix_cc1_frm_3 | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| sale_timesheet | Chuẩn Odoo | extend | models/account_move.py:10 |
| xb_account_business_offset | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| xb_stock_asset_equipment | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_account_ipc | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | extend | models/account_move.py:6 |
| hotfix_account_17 | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_account_description | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_hr_expense_advance_opening | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_workflow_request | Tùy chỉnh Xboss | extend | models/account_move.py:7 |
| xb_hr_payroll_account_request | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/account_move.py:3 |
| hotfix_xb_approval_30 | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_job_costing_management_foreign_trade | Tùy chỉnh Xboss | extend | models/account_move.py:6 |
| xb_sale_account_request | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_workflow_request_ipc | Tùy chỉnh Xboss | extend | models/account_move.py:3 |
| cc1_approval | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_account_asset_tool | Tùy chỉnh Xboss | extend | models/account_move.py:6 |
| hotfix_asset_related_bill | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| hotfix_xb_approval_63 | Tùy chỉnh Xboss | extend | models/account_move.py:7 |
| xb_account_adjust | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| cc1_joint_venture_agreement | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_account_expense_tax_nosync | Tùy chỉnh Xboss | extend | models/account_move.py:31 |
| xb_account_unique_ref | Tùy chỉnh Xboss | extend | models/account_move.py:6 |
| hotfix_jva_1 | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| l10n_vn_xb_edi | Tùy chỉnh Xboss | extend | models/account_move.py:11 |
| xb_purchase_warning_date | Tùy chỉnh Xboss | extend | models/account_move.py:6 |
| xb_sale_warning_date | Tùy chỉnh Xboss | extend | models/account_move.py:6 |
| hotfix_l10n_vn_xb_edi | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| hotfix_l10n_vn_xb_edi2 | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| hotfix_l10n_vn_xb_edi3 | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| hotfix_l10n_vn_xb_edi5 | Tùy chỉnh Xboss | extend | models/account_move.py:10 |
| hotfix_l10n_vn_xb_edi6 | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| hrr4_frm | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | extend | models/account_move.py:16 |
| l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | extend | models/account_move_information_adjustment.py:7 |
| l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_purchase_cost_tracking | Tùy chỉnh Xboss | extend | models/account_move.py:6 |
| hotfix_l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| hotfix_l10n_vn_xb_accounting_sinvoice_13 | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| hotfix_l10n_vn_xb_accounting_sinvoice_16 | Tùy chỉnh Xboss | extend | models/account_move.py:9 |
| hotfix_l10n_vn_xb_accounting_sinvoice_8 | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| hotfix_l10n_vn_xb_accounting_sinvoice_9 | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| hotfix_sinvoice_5 | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| hotfix_sinvoice_adjust_info | Tùy chỉnh Xboss | extend | models/account_move.py:3 |
| hotfix_sinvoice_replace_invoice | Tùy chỉnh Xboss | extend | models/account_move.py:8 |
| l10n_vn_xb_account_reports_tt89 | Tùy chỉnh Xboss | extend | models/account_move.py:3 |
| hotfix_l10n_vn_xb_account_reports_tt89_7 | Tùy chỉnh Xboss | extend | models/account_move.py:3 |
| hotfix_l10n_vn_xb_account_reports_tt89_9 | Tùy chỉnh Xboss | extend | models/account_move.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Statements | `statement_line_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.bank.statement.line | account:807 | - |
| Number | `name` | Char | Chuẩn bị ghi đè | - | False | - | compute `_compute_name_by_sequence` (lưu) | - | account:114 | account_move_name_sequence |
| Reference | `ref` | Char | Chuẩn Odoo | - | - | - | - | - | account:121 | - |
| Date | `date` | Date | Chuẩn Odoo | True | False | - | compute `_compute_date` (lưu) | - | account:127 | - |
| Status | `state` | Selection | Chuẩn bị ghi đè | True | True | draft | - | `draft` = Draft; `posted` = Posted; `cancel` = Cancelled | account:134 | xb_account |
| Type | `move_type` | Selection | Chuẩn Odoo | True | True | entry | - | `entry` = Journal Entry; `out_invoice` = Customer Invoice; `out_refund` = Customer Credit Note; `in_invoice` = Vendor Bill; `in_refund` = Vendor Credit Note; `out_receipt` = Sales Receipt; `in_receipt | account:147 | - |
| - | `is_storno` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_is_storno` (lưu) | - | account:165 | - |
| Journal | `journal_id` | Many2one | Chuẩn Odoo | True | False | - | compute `_compute_journal_id` (lưu) | account.journal | account:169 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_company_id` (lưu) | res.company | account:177 | - |
| Journal Items | `line_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.move.line | account:183 | - |
| Payment | `payment_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.payment | account:191 | - |
| Statement Line | `statement_line_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.bank.statement.line | account:200 | - |
| - | `statement_id` | Many2one | Chuẩn Odoo | - | - | - | related `statement_line_id.statement_id` | - | account:207 | - |
| Tax Cash Basis Entry of | `tax_cash_basis_rec_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.partial.reconcile | account:215 | - |
| Cash Basis Origin | `tax_cash_basis_origin_move_id` | Many2one | Chuẩn Odoo | - | True | - | - | account.move | account:220 | - |
| Cash Basis Entries | `tax_cash_basis_created_move_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.move | account:227 | - |
| - | `always_tax_exigible` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_always_tax_exigible` (lưu) | - | account:236 | - |
| Auto-post | `auto_post` | Selection | Chuẩn Odoo | True | - | no | - | `no` = No; `at_date` = At Date; `monthly` = Monthly; `quarterly` = Quarterly; `yearly` = Yearly | account:239 | - |
| Auto-post until | `auto_post_until` | Date | Chuẩn Odoo | - | False | - | compute `_compute_auto_post_until` (lưu) | - | account:250 | - |
| First recurring entry | `auto_post_origin_id` | Many2one | Chuẩn Odoo | - | True | - | - | account.move | account:255 | - |
| - | `hide_post_button` | Boolean | Chuẩn Odoo | - | True | - | compute `_compute_hide_post_button` | - | account:261 | - |
| To Check | `to_check` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:262 | - |
| - | `posted_before` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:269 | - |
| - | `suitable_journal_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_suitable_journal_ids` | account.journal | account:270 | - |
| - | `highest_name` | Char | Chuẩn bị ghi đè | - | - | - | - | - | account:274 | account_move_name_sequence |
| - | `made_sequence_hole` | Boolean | Chuẩn bị ghi đè | - | - | - | - | - | account:275 | account_move_name_sequence |
| - | `show_name_warning` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:276 | - |
| Type Name | `type_name` | Char | Chuẩn Odoo | - | - | - | compute `_compute_type_name` | - | account:277 | - |
| - | `country_code` | Char | Chuẩn Odoo | - | True | - | related `company_id.account_fiscal_country_id.code` | - | account:278 | - |
| Attachments | `attachment_ids` | One2many | Chuẩn Odoo | - | - | - | - | ir.attachment | account:279 | - |
| - | `restrict_mode_hash_table` | Boolean | Chuẩn Odoo | - | - | - | related `journal_id.restrict_mode_hash_table` | - | account:282 | - |
| Inalteralbility No Gap Sequence # | `secure_sequence_number` | Integer | Chuẩn Odoo | - | True | - | - | - | account:283 | - |
| Inalterability Hash | `inalterable_hash` | Char | Chuẩn Odoo | - | True | - | - | - | account:284 | - |
| - | `string_to_hash` | Char | Chuẩn Odoo | - | True | - | compute `_compute_string_to_hash` | - | account:285 | - |
| Invoice lines | `invoice_line_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.move.line | account:291 | - |
| Invoice/Bill Date | `invoice_date` | Date | Chuẩn bị ghi đè | - | - | - | - | - | account:300 | xb_account_accountant |
| Due Date | `invoice_date_due` | Date | Chuẩn Odoo | - | False | - | compute `_compute_invoice_date_due` (lưu) | - | account:305 | - |
| Delivery Date | `delivery_date` | Date | Chuẩn Odoo | - | False | - | compute `_compute_delivery_date` (lưu) | - | account:311 | - |
| - | `show_delivery_date` | Boolean | Chuẩn bị ghi đè | - | - | - | compute `_compute_show_delivery_date_custom` | - | account:316 | cc1_frm |
| Payment Terms | `invoice_payment_term_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_invoice_payment_term_id` (lưu) | account.payment.term | account:317 | - |
| - | `needed_terms` | Binary | Chuẩn Odoo | - | - | - | compute `_compute_needed_terms` | - | account:324 | - |
| - | `needed_terms_dirty` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_needed_terms` | - | account:325 | - |
| Tax calculation rounding method | `tax_calculation_rounding_method` | Selection | Chuẩn Odoo | - | True | - | related `company_id.tax_calculation_rounding_method` | - | account:326 | - |
| Partner | `partner_id` | Many2one | Chuẩn Odoo | - | False | - | - | res.partner | account:330 | - |
| Commercial Entity | `commercial_partner_id` | Many2one | Chuẩn Odoo | - | True | - | compute `_compute_commercial_partner_id` (lưu) | res.partner | account:341 | - |
| Delivery Address | `partner_shipping_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_partner_shipping_id` (lưu) | res.partner | account:348 | - |
| Recipient Bank | `partner_bank_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_partner_bank_id` (lưu) | res.partner.bank | account:355 | - |
| Fiscal Position | `fiscal_position_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_fiscal_position_id` (lưu) | account.fiscal.position | account:366 | - |
| Payment Reference | `payment_reference` | Char | Chuẩn Odoo | - | False | - | compute `_compute_payment_reference` (lưu) | - | account:377 | - |
| Display QR-code | `display_qr_code` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_display_qr_code` | - | account:385 | - |
| Payment QR-code | `qr_code_method` | Selection | Chuẩn Odoo | - | - | - | - | `lambda self: self.env['res.partner.bank'].get_available_qr_methods_in_sequence()` | account:389 | - |
| - | `invoice_outstanding_credits_debits_widget` | Binary | Chuẩn Odoo | - | - | - | compute `_compute_payments_widget_to_reconcile_info` | - | account:398 | - |
| - | `invoice_has_outstanding` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_payments_widget_to_reconcile_info` | - | account:403 | - |
| - | `invoice_payments_widget` | Binary | Chuẩn Odoo | - | - | - | compute `_compute_payments_widget_reconciled_info` | - | account:407 | - |
| Company Currency | `company_currency_id` | Many2one | Chuẩn Odoo | - | True | - | related `company_id.currency_id` | - | account:414 | - |
| Currency | `currency_id` | Many2one | Chuẩn Odoo | True | False | - | compute `_compute_currency_id` (lưu) | res.currency | account:418 | - |
| - | `direction_sign` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_direction_sign` | - | account:427 | - |
| Untaxed Amount | `amount_untaxed` | Monetary | Chuẩn Odoo | - | True | - | compute `_compute_amount` (lưu) | - | account:431 | - |
| Tax | `amount_tax` | Monetary | Chuẩn Odoo | - | True | - | compute `_compute_amount` (lưu) | - | account:436 | - |
| Total | `amount_total` | Monetary | Chuẩn Odoo | - | True | - | compute `_compute_amount` (lưu) | - | account:440 | - |
| Amount Due | `amount_residual` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_amount` (lưu) | - | account:445 | - |
| Untaxed Amount Signed | `amount_untaxed_signed` | Monetary | Chuẩn Odoo | - | True | - | compute `_compute_amount` (lưu) | - | account:449 | - |
| Tax Signed | `amount_tax_signed` | Monetary | Chuẩn Odoo | - | True | - | compute `_compute_amount` (lưu) | - | account:454 | - |
| Total Signed | `amount_total_signed` | Monetary | Chuẩn Odoo | - | True | - | compute `_compute_amount` (lưu) | - | account:459 | - |
| Total in Currency Signed | `amount_total_in_currency_signed` | Monetary | Chuẩn Odoo | - | True | - | compute `_compute_amount` (lưu) | - | account:464 | - |
| Amount Due Signed | `amount_residual_signed` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_amount` (lưu) | - | account:469 | - |
| Invoice Totals | `tax_totals` | Binary | Chuẩn Odoo | - | - | - | compute `_compute_tax_totals` | - | account:474 | - |
| Payment Status | `payment_state` | Selection | Chuẩn Odoo | - | True | - | compute `_compute_payment_state` (lưu) | `PAYMENT_STATE_SELECTION` | account:481 | - |
| Amount total in words | `amount_total_words` | Char | Chuẩn Odoo | - | - | - | compute `_compute_amount_total_words` | - | account:488 | - |
| Reversal of | `reversed_entry_id` | Many2one | Chuẩn Odoo | - | True | - | - | account.move | account:494 | - |
| - | `reversal_move_id` | One2many | Chuẩn Odoo | - | - | - | - | account.move | account:502 | - |
| Vendor Bill | `invoice_vendor_bill_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.move | account:505 | - |
| Source Email | `invoice_source_email` | Char | Chuẩn Odoo | - | - | - | - | - | account:512 | - |
| - | `invoice_partner_display_name` | Char | Chuẩn Odoo | - | - | - | compute `_compute_invoice_partner_display_info` (lưu) | - | account:513 | - |
| - | `quick_edit_mode` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_quick_edit_mode` | - | account:516 | - |
| Total (Tax inc.) | `quick_edit_total_amount` | Monetary | Chuẩn Odoo | - | - | - | - | - | account:517 | - |
| - | `quick_encoding_vals` | Json | Chuẩn Odoo | - | - | - | compute `_compute_quick_encoding_vals` | - | account:522 | - |
| Terms and Conditions | `narration` | Html | Chuẩn Odoo | - | False | - | compute `_compute_narration` (lưu) | - | account:525 | - |
| - | `is_move_sent` | Boolean | Chuẩn Odoo | - | True | - | - | - | account:529 | - |
| - | `is_being_sent` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_being_sent` | - | account:535 | - |
| Salesperson | `invoice_user_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_invoice_default_sale_person` (lưu) | res.users | account:540 | - |
| User | `user_id` | Many2one | Chuẩn Odoo | - | - | - | related `invoice_user_id` | - | account:550 | - |
| Origin | `invoice_origin` | Char | Chuẩn Odoo | - | True | - | - | - | account:551 | - |
| Incoterm | `invoice_incoterm_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_incoterm` (lưu) | account.incoterms | account:558 | - |
| Incoterm Location | `incoterm_location` | Char | Chuẩn Odoo | - | False | - | compute `_compute_incoterm_location` (lưu) | - | account:567 | - |
| Cash Rounding Method | `invoice_cash_rounding_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.cash.rounding | account:573 | - |
| - | `send_and_print_values` | Json | Chuẩn Odoo | - | - | - | - | - | account:578 | - |
| PDF Attachment | `invoice_pdf_report_id` | Many2one | Chuẩn Odoo | - | - | - | compute `lambda self: self._compute_linked_attachment_id('invoice_pdf_report_id', 'invoice_pdf_report_file')` | ir.attachment | account:579 | - |
| PDF File | `invoice_pdf_report_file` | Binary | Chuẩn Odoo | - | - | - | - | - | account:585 | - |
| - | `invoice_filter_type_domain` | Char | Chuẩn Odoo | - | - | - | compute `_compute_invoice_filter_type_domain` | - | account:593 | - |
| - | `bank_partner_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_bank_partner_id` | res.partner | account:594 | - |
| - | `tax_lock_date_message` | Char | Chuẩn Odoo | - | - | - | compute `_compute_tax_lock_date_message` | - | account:600 | - |
| - | `display_inactive_currency_warning` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_display_inactive_currency_warning` | - | account:602 | - |
| - | `tax_country_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_tax_country_id` | res.country | account:603 | - |
| - | `tax_country_code` | Char | Chuẩn Odoo | - | - | - | compute `_compute_tax_country_code` | - | account:607 | - |
| - | `has_reconciled_entries` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_has_reconciled_entries` | - | account:608 | - |
| - | `show_reset_to_draft_button` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_reset_to_draft_button` | - | account:609 | - |
| - | `partner_credit_warning` | Text | Chuẩn Odoo | - | - | - | compute `_compute_partner_credit_warning` | - | account:610 | - |
| - | `partner_credit` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_partner_credit` | - | account:614 | - |
| - | `duplicated_ref_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_duplicated_ref_ids` | account.move | account:615 | - |
| - | `need_cancel_request` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_need_cancel_request` | - | account:616 | - |
| Has Fiscal Position Changed | `show_update_fpos` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:618 | - |
| - | `payment_term_details` | Binary | Chuẩn Odoo | - | - | - | compute `_compute_payment_term_details` | - | account:621 | - |
| - | `show_payment_term_details` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_payment_term_details` | - | account:622 | - |
| - | `show_discount_details` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_payment_term_details` | - | account:623 | - |
| Payments | `payment_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.payment | account:1115 | - |
| Original Invoice Debited | `debit_origin_id` | Many2one | Chuẩn Odoo | - | True | - | - | account.move | account_debit_note:9 | - |
| Debit Notes | `debit_note_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.move | account_debit_note:10 | - |
| Number of Debit Notes | `debit_note_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_debit_count` | - | account_debit_note:12 | - |
| - | `edi_document_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.edi.document | account_edi:15 | - |
| Electronic invoicing | `edi_state` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_edi_state` (lưu) | `to_send` = To Send; `sent` = Sent; `to_cancel` = To Cancel; `cancelled` = Cancelled | account_edi:18 | - |
| - | `edi_error_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_edi_error_count` | - | account_edi:24 | - |
| - | `edi_blocking_level` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_edi_error_message` | `info` = Info; `warning` = Warning; `error` = Error | account_edi:27 | - |
| - | `edi_error_message` | Html | Chuẩn Odoo | - | - | - | compute `_compute_edi_error_message` | - | account_edi:30 | - |
| - | `edi_web_services_to_process` | Text | Chuẩn Odoo | - | - | - | compute `_compute_edi_web_services_to_process` | - | account_edi:33 | - |
| - | `edi_show_cancel_button` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_edi_show_cancel_button` | - | account_edi:35 | - |
| - | `edi_show_abandon_cancel_button` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_edi_show_abandon_cancel_button` | - | account_edi:37 | - |
| - | `edi_show_force_cancel_button` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_edi_show_force_cancel_button` | - | account_edi:39 | - |
| - | `sequence_prefix` | Char | Tùy chỉnh Xboss | - | - | - | - | - | account_move_name_sequence:15 | - |
| - | `sequence_number` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | account_move_name_sequence:16 | - |
| Transactions | `transaction_ids` | Many2many | Chuẩn Odoo | - | True | - | - | payment.transaction | account_payment:12 | - |
| Authorized Transactions | `authorized_transaction_ids` | Many2many | Chuẩn Odoo | - | True | - | compute `_compute_authorized_transaction_ids` | payment.transaction | account_payment:16 | - |
| Amount paid | `amount_paid` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_amount_paid` | - | account_payment:20 | - |
| - | `expense_sheet_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.expense.sheet | hr_expense:12 | - |
| - | `show_commercial_partner_warning` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_commercial_partner_warning` | - | hr_expense:13 | - |
| Progress Billing Title | `progress_bill_title` | Char | Tùy chỉnh Xboss | - | - | - | - | - | odoo_customer_progress_billing:87 | - |
| Project | `project_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_project_id` (lưu) | account.analytic.account | odoo_customer_progress_billing:90 | xb_job_costing_management |
| Total Progress Billing | `total_progress_billing` | Float | Tùy chỉnh Xboss | - | - | - | compute `_set_total_progress_bill` (lưu) | - | odoo_customer_progress_billing:95 | - |
| Invoice To Date | `invoice_to_date` | Float | Tùy chỉnh Xboss | - | - | - | compute `_set_invoiceto_date` (lưu) | - | odoo_customer_progress_billing:101 | - |
| Remaining Progress Billing | `remaining_progress_billing` | Float | Tùy chỉnh Xboss | - | - | - | compute `_set_remaining_progress_billing` (lưu) | - | odoo_customer_progress_billing:107 | - |
| Previously Invoiced | `previously_invoice` | Float | Tùy chỉnh Xboss | - | - | - | compute `_set_previously_invoiced` (lưu) | - | odoo_customer_progress_billing:113 | - |
| Previously Invoiced Due | `previously_invoice_due` | Float | Tùy chỉnh Xboss | - | - | - | compute `_set_previously_invoiced` (lưu) | - | odoo_customer_progress_billing:120 | - |
| Current Invoiced | `current_invoice` | Float | Tùy chỉnh Xboss | - | - | - | compute `_set_current_invoiced` (lưu) | - | odoo_customer_progress_billing:127 | - |
| Less Paid Amount | `less_paid_amount` | Float | Tùy chỉnh Xboss | - | - | - | compute `_set_less_paid_amount` (lưu) | - | odoo_customer_progress_billing:133 | - |
| Total Due Now | `total_due` | Float | Tùy chỉnh Xboss | - | - | - | compute `_set_total_due` (lưu) | - | odoo_customer_progress_billing:139 | - |
| Auto-complete | `purchase_vendor_bill_id` | Many2one | Chuẩn Odoo | - | False | - | - | purchase.bill.union | purchase:19 | - |
| Purchase Order | `purchase_id` | Many2one | Chuẩn Odoo | - | False | - | - | purchase.order | purchase:22 | - |
| Purchase Order Count | `purchase_order_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_origin_po_count` | - | purchase:25 | - |
| Stock Move | `stock_move_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.move | stock_account:10 | - |
| Stock Valuation Layer | `stock_valuation_layer_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.valuation.layer | stock_account:11 | - |
| Journal Items Count | `lines_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_lines_count` | - | xb_account_accountant:8 | - |
| Manual Direct Entry | `manual_entry` | Boolean | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_accountant:9 | - |
| Posted Date | `post_date` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_accountant:13 | - |
| Reversed Entries | `reversed_entry_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | account.move | xb_account_base:8 | - |
| Transfer Journal Entries | `transfer_move_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_transfer_move_ids` | account.move | xb_account_base:9 | - |
| Transfer Journal Entries Count | `transfer_moves_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_transfer_move_ids` | - | xb_account_base:13 | - |
| Inter-Company Invoice | `inter_comp_invoice_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.move | xb_inter_company_invoice:8 | - |
| Sales Team | `team_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_team_id` (lưu) | crm.team | sale:13 | - |
| - | `campaign_id` | Many2one | Chuẩn Odoo | - | - | - | - | - | sale:20 | - |
| - | `medium_id` | Many2one | Chuẩn Odoo | - | - | - | - | - | sale:21 | - |
| - | `source_id` | Many2one | Chuẩn Odoo | - | - | - | - | - | sale:22 | - |
| Sale Order Count | `sale_order_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_origin_so_count` | - | sale:23 | - |
| Countered | `countered` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_countered` (lưu) | `no` = No; `partial` = Partial; `yes` = Countered | xb_account:35 | - |
| Amount Invoice Deduct | `amount_invoice_deduct` | Monetary | Tùy chỉnh Xboss | - | True | - | compute `_compute_amount_invoice_deduct` (lưu) | - | xb_account:38 | - |
| Amount Invoice Deduct Currency | `amount_invoice_deduct_currency` | Monetary | Tùy chỉnh Xboss | - | True | - | compute `_compute_amount_invoice_deduct` (lưu) | - | xb_account:39 | - |
| No need to specify counterpart accounts | `is_opening` | Boolean | Tùy chỉnh Xboss | - | - | - | related `journal_id.is_opening` | - | xb_account:43 | - |
| Is Initial Balance | `is_initial_balance` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:46 | - |
| Is Down Payment | `is_advance` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_is_advance` (lưu) | - | xb_account:49 | - |
| Many x Many | `is_manyxmany` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_manyxmany` (lưu) | - | xb_account:51 | - |
| Credit Note Count | `credit_note_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_credit_note_count` | - | xb_account:53 | - |
| Origin Move Count | `origin_move_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_origin_move_count` | - | xb_account:54 | - |
| Internal Notes | `comment` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:56 | hotfix_account_7 |
| Description | `description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:57 | hotfix_account_7 |
| Allow Sync Zero Line | `allow_sync_zero_line` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_allow_sync_zero_line` (lưu) | - | xb_account:58 | - |
| Serial Number | `serial_no` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:64 | - |
| Countered Status | `countered_status` | Selection | Tùy chỉnh Xboss | - | - | none | compute `_compute_countered_status` (lưu) | `none` = Not Countered; `partially` = Partially Countered; `fully` = Fully Countered | xb_account_counterpart:22 | - |
| Counterparts Mapping | `ctp_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_ctp_ids` (lưu) | account.move.line.ctp | xb_account_counterpart:29 | - |
| Manual Spread Template | `manual_spread_template_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.spread.template | xb_account_spread_cost_revenue:8 | - |
| Stock Picking | `stock_picking_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `stock_move_id.picking_id` | stock.picking | xb_stock_account_moves_link:7 | - |
| IPC | `custom_construction_ipc_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | construction.ipc | ipc_interim_payment_certificates_odoo:10 | - |
| Payment In/Out | `in_out_payment` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_in_out_payment` | `in` = In; `out` = Out | l10n_vn_xb:7 | - |
| Landed Costs | `landed_costs_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.landed.cost | stock_landed_costs:10 | - |
| - | `landed_costs_visible` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_landed_costs_visible` | - | stock_landed_costs:11 | - |
| Automatic Transfer Model | `auto_transfer_model_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.auto.transfer.model | xb_account_auto_transfer:7 | - |
| Journal Label | `move_label` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_move_label` | `entry` = Journal Entry; `out_invoice` = Customer Invoice; `out_refund` = Customer Credit Note; `in_invoice` = Vendor Bill; `in_refund` = Vendor Credit Note; `out_receipt` = Sales Receipt; `in_receipt | xb_account_debit_note:8 | - |
| Excluded in Legal Reports | `legal_report_off` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_accounting_entry_report_flag:7 | - |
| - | `expense_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.expense | xb_hr_expense:11 | hotfix_xb_hr_expense2 |
| Legal Number | `legal_number` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_legal_number` (lưu) | - | xb_legal_invoice_number:8 | l10n_vn_xb_edi |
| Old Number | `old_number` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_legal_invoice_number:9 | - |
| - | `display_manufacturer` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_manufacturer` | - | xb_product_manufacturer:8 | - |
| Blanket Order | `requisition_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.requisition | xb_purchase_requisition:7 | - |
| Price Difference Lines | `price_diff_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_price_diff_line_ids` | account.move.line | xb_purchase_stock:50 | - |
| Price Difference Lines Count | `price_diff_line_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_price_diff_line_ids` | - | xb_purchase_stock:57 | - |
| Pricelist | `pricelist_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_pricelist_id` (lưu) | product.pricelist | account_invoice_pricelist:11 | - |
| - | `analytic_distribution_text` | Text | Tùy chỉnh Xboss | - | - | - | - | - | el_global_analytic_distribution:11 | - |
| Analytic Distribution | `analytic_distribution` | Json | Tùy chỉnh Xboss | - | - | - | - | - | el_global_analytic_distribution:12 | - |
| - | `analytic_account_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_analytic_account_ids` | account.analytic.account | el_global_analytic_distribution:17 | - |
| - | `display_secondary_uom` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_secondary_uom` | - | gt_secondary_uom:9 | - |
| Job Cost Sheet | `job_cost_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | job.costing | odoo_job_costing_progress_billing:10 | - |
| Account Assets | `account_asset_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | compute `_compute_account_asset_ids` (lưu) | account.asset.asset | xb_account_asset:8 | - |
| Assets Count | `account_assets_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_account_assets_count` | - | xb_account_asset:14 | - |
| Assets Depreciation Lines | `asset_depreciation_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.asset.depreciation.line | xb_account_asset:15 | - |
| Revaluation Lines | `revaluation_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.asset.revaluation.line | xb_account_asset:16 | - |
| Asset | `account_asset_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.asset.asset | xb_account_asset:17 | - |
| Apply Manual Exchange | `manual_currency_rate_active` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_manual_currency_exchange_rate:11 | - |
| Rate | `manual_currency_rate` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_manual_currency_exchange_rate:12 | - |
| Is Display Manual Currency | `is_display_manual_currency` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_display_manual_currency` | - | xb_manual_currency_exchange_rate:13 | - |
| Landed Costs Count | `landed_costs_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_landed_costs_count` | - | xb_purchase_landed_cost:7 | - |
| Is Subscription Invoice | `is_subscription_invoice` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_subscription_invoice` | - | xb_sale_subscription:8 | - |
| Subscription Invoice Date | `subscr_invoice_date` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | xb_sale_subscription:9 | - |
| Receipts / Deliveries | `picking_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | stock.picking | xb_stock_picking_invoice:9 | - |
| - | `picking_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_picking_count` | - | xb_stock_picking_invoice:12 | - |
| Paid Amount | `amount_total_paid` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount_total_paid` (lưu) | - | cc1_frm:11 | - |
| Import Customs Declaration | `custom_declaration_import_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | custom.declaration.import | xb_foreign_trade_import:7 | - |
| Journal Entry Partner | `entry_partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | hotfix_cc1_frm_3:8 | - |
| Timesheets | `timesheet_ids` | One2many | Chuẩn Odoo | - | True | - | - | account.analytic.line | sale_timesheet:13 | - |
| Number of timesheets | `timesheet_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_timesheet_count` | - | sale_timesheet:14 | - |
| - | `timesheet_encode_uom_id` | Many2one | Chuẩn Odoo | - | - | - | related `company_id.timesheet_encode_uom_id` | uom.uom | sale_timesheet:15 | - |
| Timesheet Total Duration | `timesheet_total_duration` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_timesheet_total_duration` | - | sale_timesheet:16 | - |
| Business Offset | `business_offset_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.business.offset | xb_account_business_offset:8 | - |
| Opening Entries | `opening_entries` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_expense_employee_advance_request:10 | - |
| Tax Description | `tax_description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_description:7 | - |
| - | `is_required_tax_description` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_required_tax_description` | - | xb_account_description:8 | - |
| Reimbursement Count | `reimbursement_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_reimbursement_count` | - | xb_hr_expense_advance_opening:7 | - |
| Reimbursements | `reimbursement_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_reimbursement_ids` | hr.expense.sheet | xb_hr_expense_advance_opening:8 | - |
| Request Count | `workflow_request_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_workflow_request_count` | - | xb_workflow_request:10 | - |
| Is Ready Payment Request | `is_ready_apr` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_ready_apr` (lưu) | - | xb_workflow_request:11 | - |
| Is Linked to Request Payment | `is_linked_apr` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_linked_apr` (lưu) | - | xb_workflow_request:12 | - |
| Payslip Runs | `payslip_run_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.payslip.run | xb_hr_payroll_account_request:8 | - |
| Job Cost Line Count | `job_cost_line_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_job_cost_line_count` | - | xb_job_costing_management:20 | - |
| Payment Requests | `all_sheet_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_all_sheet_ids` (lưu) | hr.expense.sheet | hotfix_xb_approval_30:7 | cc1_approval |
| Related IPCs | `related_ipc_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_related_ipc_ids` | construction.ipc | xb_job_costing_management_foreign_trade:9 | - |
| Related IPC Count | `related_ipc_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_related_ipc_ids` | - | xb_job_costing_management_foreign_trade:10 | - |
| Joint Venture | `joint_venture_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sale.order | cc1_joint_venture_agreement:7 | - |
| Is Joint Venture Agreement | `is_joint_venture_agreement` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_joint_venture_agreement` (lưu) | - | cc1_joint_venture_agreement:9 | - |
| - | `display_warning_duplicate_ref` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_duplicated_ref_ids` | - | xb_account_unique_ref:9 | - |
| - | `duplicated_payment_ref_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_duplicated_ref_ids` | account.payment | xb_account_unique_ref:10 | - |
| - | `duplicated_expense_ref_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_duplicated_ref_ids` | hr.expense.sheet | xb_account_unique_ref:11 | - |
| Force Pass Unique Ref | `force_pass_unique_ref` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_unique_ref:12 | - |
| - | `is_required_ref` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_required_ref` | - | xb_account_unique_ref:13 | - |
| E-Invoice Issued Date | `einvoice_invoice_date` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_edi:15 | - |
| E-Invoice Issue User | `einvoice_issue_user_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | l10n_vn_xb_edi:17 | - |
| Posted User | `posted_user_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | res.users | l10n_vn_xb_edi:19 | - |
| Lock Legal Number | `lock_legal_number` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_lock_legal_number` | - | l10n_vn_xb_edi:20 | - |
| E-invoice Representation File(PDF) | `l10n_vn_edi_representation_pdf_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `lambda self: self._compute_linked_attachment_id('l10n_vn_edi_representation_pdf_id', 'l10n_vn_edi_representation_pdf')` | ir.attachment | l10n_vn_xb_edi:22 | - |
| E-invoice Representation File (PDF) | `l10n_vn_edi_representation_pdf` | Binary | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_edi:25 | - |
| E-invoice Representation Filename (PDF) | `l10n_vn_edi_representation_pdf_filename` | Char | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_edi:27 | - |
| E-invoice Offical Representation File(Zip/XML) | `l10n_vn_edi_official_representation_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `lambda self: self._compute_linked_attachment_id('l10n_vn_edi_official_representation_id', 'l10n_vn_edi_official_representation')` | ir.attachment | l10n_vn_xb_edi:28 | - |
| E-invoice Representation File (Zip/XML) | `l10n_vn_edi_official_representation` | Binary | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_edi:31 | - |
| E-invoice Representation Filename (Zip/XML) | `l10n_vn_edi_official_representation_filename` | Char | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_edi:33 | - |
| E-invoice Converted File(PDF) | `l10n_vn_edi_converted_file_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `lambda self: self._compute_linked_attachment_id('l10n_vn_edi_converted_file_id', 'l10n_vn_edi_converted_file')` | ir.attachment | l10n_vn_xb_edi:34 | - |
| VietNam E-invoice Converted File | `l10n_vn_edi_converted_file` | Binary | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_edi:37 | - |
| VietNam E-invoice Converted Filename | `l10n_vn_edi_converted_filename` | Char | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_edi:39 | - |
| E-Invoice Serial | `account_einvoice_serial_id` | Many2one | Tùy chỉnh Xboss | - | True | - | compute `_compute_account_einvoice_serial_id` (lưu) | account.einvoice.serial | l10n_vn_xb_edi:40 | - |
| E-invoice Service | `einvoice_service_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `account_einvoice_serial_id.einvoice_service_id` | - | l10n_vn_xb_edi:43 | - |
| - | `einvoice_service_mode` | Selection | Tùy chỉnh Xboss | - | - | - | related `einvoice_service_id.mode` | - | l10n_vn_xb_edi:44 | - |
| - | `einvoice_provider` | Selection | Tùy chỉnh Xboss | - | - | - | related `einvoice_service_id.provider` | - | l10n_vn_xb_edi:45 | - |
| E-invoice Transaction ID | `einvoice_transactionid` | Char | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_edi:46 | - |
| Reversed E-invoice State | `reversed_entry_edi_state` | Selection | Tùy chỉnh Xboss | - | - | - | related `reversed_entry_id.edi_state` | - | l10n_vn_xb_edi:48 | - |
| - | `einvoice_api_version` | Selection | Tùy chỉnh Xboss | - | - | - | related `einvoice_service_id.api_version` | - | l10n_vn_xb_edi:49 | - |
| E-Invoice Template | `account_einvoice_template_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `account_einvoice_serial_id.template_id` | account.einvoice.template | l10n_vn_xb_edi:50 | - |
| E-Invoice Type | `account_einvoice_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `account_einvoice_serial_id.type_id` | account.einvoice.type | l10n_vn_xb_edi:51 | - |
| E-invoice Adjust Description | `l10n_vn_edi_adjust_desc` | Char | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_xb_edi:52 | - |
| E-invoice Cancel Description | `l10n_vn_edi_cancel_desc` | Char | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_xb_edi:53 | - |
| E-invoice Cancel Date | `l10n_vn_edi_cancel_date` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_xb_edi:54 | - |
| E-invoice(VN) is sent? | `l10n_vn_edi_show_cancel` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_l10n_vn_edi_show_cancel` | - | l10n_vn_xb_edi:55 | - |
| - | `failed_cron_download_einvoice_file_times` | Integer | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_edi:56 | - |
| - | `failed_cron_download_einvoice_representation_file_times` | Integer | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_edi:60 | - |
| E-Invoice Required Date Invoice | `einvoice_required_date_invoice` | Boolean | Tùy chỉnh Xboss | - | - | - | related `journal_id.einvoice_required_date_invoice` | - | l10n_vn_xb_edi:64 | - |
| S-invoice State | `sinvoice_state` | Selection | Tùy chỉnh Xboss | - | True | not_paid | - | `not_paid` = Not Paid; `paid` = Paid; `adjusted` = Adjusted | l10n_vn_xb_accounting_sinvoice:19 | - |
| Tax Authority Status | `sinvoice_tax_status` | Selection | Tùy chỉnh Xboss | - | True | - | - | `invoice_no_code_not_sent` = Not Sent to Tax Authority; `invoice_no_code_sent` = Sent to Tax Authority; `invoice_no_code_approved` = Tax Authority Accepted; `invoice_no_code_dis_approved` = Tax Author | l10n_vn_xb_accounting_sinvoice:24 | - |
| Tax Authority Status Sync Date | `sinvoice_tax_status_date` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_accounting_sinvoice:44 | - |
| Tax Authority Description | `sinvoice_tax_status_description` | Text | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_accounting_sinvoice:48 | - |
| S-Invoice Secret Code | `sinvoice_reservation_code` | Char | Tùy chỉnh Xboss | - | True | - | - | - | l10n_vn_xb_accounting_sinvoice:52 | - |
| S-Invoice Need Paid? | `sinvoice_show_paid_button` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_sinvoice_show_paid_button` | - | l10n_vn_xb_accounting_sinvoice:53 | - |
| S-Invoice Exclude Quantity and Unit Price on All Lines | `sinvoice_is_construction` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_sinvoice_exclude_qty_unit_price` (lưu) | - | l10n_vn_xb_accounting_sinvoice:54 | - |
| S-Invoice Origin Legal Number | `sinvoice_origin_legal_number` | Char | Tùy chỉnh Xboss | - | False | - | - | - | l10n_vn_xb_accounting_sinvoice:59 | hotfix_l10n_vn_xb_accounting_sinvoice |
| S-Invoice Origin Issue Date | `sinvoice_origin_issue_date` | Datetime | Tùy chỉnh Xboss | - | False | - | - | - | l10n_vn_xb_accounting_sinvoice:60 | hotfix_l10n_vn_xb_accounting_sinvoice |
| S-Invoice Adjustment Note | `sinvoice_adjustment_note` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_sinvoice_adjustment_note` (lưu) | - | l10n_vn_xb_accounting_sinvoice:61 | - |
| S-Invoice Replace Note | `sinvoice_replace_note` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_sinvoice_replace_note` (lưu) | - | l10n_vn_xb_accounting_sinvoice:62 | hotfix_sinvoice_replace_invoice |
| S-Invoice Discount Only Display Total | `sinvoice_discount_only_display_total` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_sinvoice_discount_only_display_total` (lưu) | - | l10n_vn_xb_accounting_sinvoice:63 | - |
| S-Invoice Adjustment Type | `sinvoice_adjustment_type` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_sinvoice_adjustment_type` (lưu) | `1` = Original Invoice; `3` = Replacement Invoice; `5` = Adjustment Invoice | l10n_vn_xb_accounting_sinvoice:68 | hotfix_sinvoice_replace_invoice |
| S-Invoice Origin Invoice | `sinvoice_origin_move_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.move | l10n_vn_xb_accounting_sinvoice:75 | hotfix_sinvoice_replace_invoice |
| S-Invoice Replace Invoices | `sinvoice_replace_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.move | l10n_vn_xb_accounting_sinvoice:76 | hotfix_sinvoice_replace_invoice |
| S-Invoice Replace Count | `sinvoice_replace_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_sinvoice_replace_count` | - | l10n_vn_xb_accounting_sinvoice:77 | hotfix_sinvoice_replace_invoice |
| S-Invoice Adjustment Invoice Type | `sinvoice_adjustment_invoice_type` | Selection | Tùy chỉnh Xboss | - | False | - | compute `_compute_sinvoice_adjustment_invoice_type` (lưu) | `1` = Money Adjustment; `2` = Information Adjustment | l10n_vn_xb_accounting_sinvoice:78 | hotfix_sinvoice_adjust_info |
| S-Invoice Tax Adjustment | `is_sinvoice_tax_adjustment` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_sinvoice_tax_adjustment` (lưu) | - | l10n_vn_xb_accounting_sinvoice:85 | - |
| E-Invoice Payment Method | `sinvoice_payment_method` | Selection | Tùy chỉnh Xboss | - | - | 3 | - | `[('3', _('Cash/Bank')), ('6', _('Cash')), ('7', _('Bank Transfer')), ('5', _('Other'))]` | l10n_vn_xb_accounting_sinvoice:86 | hotfix_sinvoice_5 |
| E-Invoice Payment Method Name | `sinvoice_payment_method_name` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_sinvoice_payment_method_name` (lưu) | - | l10n_vn_xb_accounting_sinvoice:92 | hotfix_sinvoice_5 |
| E-Invoice Replacement Email | `sinvoice_replacement_email` | Char | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_xb_accounting_sinvoice:97 | hotfix_sinvoice_5 |
| S-Invoice Partner Is Company | `sinvoice_partner_is_company` | Boolean | Tùy chỉnh Xboss | - | - | - | related `commercial_partner_id.is_company` | - | l10n_vn_xb_accounting_sinvoice:98 | - |
| Show Customer Tax ID | `sinvoice_show_buyer_tax_code` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | l10n_vn_xb_accounting_sinvoice:99 | - |
| Reversed Entry Partner | `reversed_entry_partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `reversed_entry_id.partner_id` | res.partner | l10n_vn_xb_accounting_sinvoice:10 | - |
| Reversed Product Lines | `reversed_product_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_reversed_product_line_ids` | account.move.line | l10n_vn_xb_accounting_sinvoice:15 | - |
| Sinvoice Origin Buyer Name | `sinvoice_origin_buyer_name` | Char | Tùy chỉnh Xboss | - | True | - | compute `_compute_sinvoice_origin_buyer_information` (lưu) | - | l10n_vn_xb_accounting_sinvoice:22 | - |
| Sinvoice Origin Buyer Address | `sinvoice_origin_buyer_address` | Char | Tùy chỉnh Xboss | - | True | - | compute `_compute_sinvoice_origin_buyer_information` (lưu) | - | l10n_vn_xb_accounting_sinvoice:27 | - |
| Sinvoice Origin Buyer Tax Code | `sinvoice_origin_buyer_tax_code` | Char | Tùy chỉnh Xboss | - | True | - | compute `_compute_sinvoice_origin_buyer_information` (lưu) | - | l10n_vn_xb_accounting_sinvoice:32 | - |
| Sinvoice Origin Buyer Phone | `sinvoice_origin_buyer_phone` | Char | Tùy chỉnh Xboss | - | True | - | compute `_compute_sinvoice_origin_buyer_information` (lưu) | - | l10n_vn_xb_accounting_sinvoice:37 | - |
| Sinvoice Origin Buyer Email | `sinvoice_origin_buyer_email` | Char | Tùy chỉnh Xboss | - | True | - | compute `_compute_sinvoice_origin_buyer_information` (lưu) | - | l10n_vn_xb_accounting_sinvoice:42 | - |
| Sinvoice Buyer Name | `sinvoice_buyer_name` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_sinvoice_buyer_information` (lưu) | - | l10n_vn_xb_accounting_sinvoice:48 | - |
| Sinvoice Buyer Address | `sinvoice_buyer_address` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_sinvoice_buyer_information` (lưu) | - | l10n_vn_xb_accounting_sinvoice:53 | - |
| Sinvoice Buyer Tax Code | `sinvoice_buyer_tax_code` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_sinvoice_buyer_information` (lưu) | - | l10n_vn_xb_accounting_sinvoice:58 | - |
| Sinvoice Buyer Phone | `sinvoice_buyer_phone` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_sinvoice_buyer_information` (lưu) | - | l10n_vn_xb_accounting_sinvoice:63 | - |
| Sinvoice Buyer Email | `sinvoice_buyer_email` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_sinvoice_buyer_information` (lưu) | - | l10n_vn_xb_accounting_sinvoice:68 | - |
| Buyer Bank Account | `buyer_bank_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner.bank | hotfix_l10n_vn_xb_accounting_sinvoice_13:7 | - |
| S-Invoice Hide Unit Price | `sinvoice_is_hide_unit_price` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_l10n_vn_xb_accounting_sinvoice_9:7 | - |
| S-Invoice Hide Quantity | `sinvoice_is_hide_quantity` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_l10n_vn_xb_accounting_sinvoice_9:11 | - |
| Is Late Payment | `is_late_payment` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_late_payment` | - | l10n_vn_xb_account_reports_tt89:6 | hotfix_l10n_vn_xb_account_reports_tt89_7, hotfix_l10n_vn_xb_account_reports_tt89_9 |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_asset_ids` | compute | ['line_ids.account_asset_ids', 'line_ids.account_asset_ids'] | hotfix_asset_related_bill |
| `account_assets_count` | compute | ['account_asset_ids'] | xb_account_asset |
| `account_einvoice_serial_id` | compute | ['journal_id.account_einvoice_serial_id', 'state', 'company_id', 'invoice_date'] | l10n_vn_xb_edi |
| `account_einvoice_template_id` | related | account_einvoice_serial_id.template_id | - |
| `account_einvoice_type_id` | related | account_einvoice_serial_id.type_id | - |
| `action` | button_context | 'change_period' | account action_automatic_entry |
| `action` | button_context | 'change_partner' | xb_account_onbehalf_payment action_transfer_payable_receivable_btn |
| `action` | button_context | 'change_partner' | xb_account_onbehalf_payment action_transfer_payable_receivable_btn |
| `all_sheet_ids` | compute | ['line_ids.hr_expense_ids', 'line_ids.apr_expense_ids', 'expense_sheet_id', 'line_ids.hr_expense_ids', 'line_ids.apr_expense_ids', 'expense_sheet_id'] | cc1_approval |
| `allow_sync_zero_line` | compute | ['is_sinvoice_tax_adjustment'] | l10n_vn_xb_accounting_sinvoice |
| `always_tax_exigible` | compute | ['line_ids.account_id.account_type'] | account |
| `amount_invoice_deduct` | compute | ['line_ids.price_total', 'line_ids.balance', 'line_ids.currency_id', 'line_ids.amount_currency', 'state'] | xb_account |
| `amount_invoice_deduct_currency` | compute | ['line_ids.price_total', 'line_ids.balance', 'line_ids.currency_id', 'line_ids.amount_currency', 'state'] | xb_account |
| `amount_paid` | compute | ['transaction_ids'] | account_payment |
| `amount_residual` | compute | ['line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched', 'line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual', 'line_ids.matched_debit_ids.debit_move_id.move_i | account |
| `amount_residual_signed` | compute | ['line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched', 'line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual', 'line_ids.matched_debit_ids.debit_move_id.move_i | account |
| `amount_tax` | compute | ['line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched', 'line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual', 'line_ids.matched_debit_ids.debit_move_id.move_i | account |
| `amount_tax_signed` | compute | ['line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched', 'line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual', 'line_ids.matched_debit_ids.debit_move_id.move_i | account |
| `amount_total` | compute | ['line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched', 'line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual', 'line_ids.matched_debit_ids.debit_move_id.move_i | account |
| `amount_total_in_currency_signed` | compute | ['line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched', 'line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual', 'line_ids.matched_debit_ids.debit_move_id.move_i | account |
| `amount_total_paid` | compute | ['amount_total', 'amount_residual'] | cc1_frm |
| `amount_total_signed` | compute | ['line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched', 'line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual', 'line_ids.matched_debit_ids.debit_move_id.move_i | account |
| `amount_total_words` | compute | ['amount_total', 'currency_id'] | account |
| `amount_untaxed` | compute | ['line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched', 'line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual', 'line_ids.matched_debit_ids.debit_move_id.move_i | account |
| `amount_untaxed_signed` | compute | ['line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched', 'line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual', 'line_ids.matched_debit_ids.debit_move_id.move_i | account |
| `analytic_account_ids` | compute | ['analytic_distribution'] | el_global_analytic_distribution |
| `authorized_transaction_ids` | compute | ['transaction_ids'] | account_payment |
| `auto_post` | field_default | no | account |
| `auto_post_until` | compute | ['auto_post'] | account |
| `bank_partner_id` | compute | ['commercial_partner_id', 'company_id', 'move_type'] | account |
| `commercial_partner_id` | compute | ['partner_id', 'partner_id', 'expense_sheet_id', 'company_id'] | hr_expense |
| `company_currency_id` | related | company_id.currency_id | - |
| `company_id` | compute | ['journal_id'] | account |
| `countered` | compute | ['line_ids.countered'] | xb_account |
| `countered_status` | field_default | none | xb_account_counterpart |
| `countered_status` | compute | ['line_ids', 'line_ids.countered_status'] | xb_account_counterpart |
| `country_code` | related | company_id.account_fiscal_country_id.code | - |
| `credit_note_count` | compute | - | xb_account |
| `ctp_ids` | compute | ['line_ids.account_id', 'line_ids.partner_id', 'line_ids.balance'] | xb_account_counterpart |
| `currency_id` | onchange | ['invoice_vendor_bill_id'] | account _onchange_invoice_vendor_bill |
| `currency_id` | onchange | ['partner_id', 'company_id'] | purchase _onchange_partner_id |
| `currency_id` | compute | ['journal_id', 'statement_line_id', 'pricelist_id'] | account_invoice_pricelist |
| `current_invoice` | compute | ['amount_total'] | odoo_customer_progress_billing |
| `custom_declaration_import_id` | action_context | active_id | xb_foreign_trade_import action_custom_declaration_import_account_move |
| `date` | compute | ['invoice_date', 'company_id'] | xb_hr_expense |
| `debit_note_count` | compute | ['debit_note_ids'] | account_debit_note |
| `delivery_date` | compute | ['line_ids.sale_line_ids.order_id.effective_date'] | sale_stock |
| `direction_sign` | compute | ['move_type'] | account |
| `display_inactive_currency_warning` | compute | ['currency_id'] | account |
| `display_manufacturer` | compute | ['invoice_line_ids', 'invoice_line_ids.product_id'] | xb_product_manufacturer |
| `display_qr_code` | compute | ['company_id'] | account |
| `display_secondary_uom` | compute | ['invoice_line_ids', 'invoice_line_ids.product_id'] | gt_secondary_uom |
| `display_warning_duplicate_ref` | compute | ['ref', 'move_type', 'partner_id', 'invoice_date', 'ref', 'serial_no', 'move_type', 'partner_id', 'invoice_date'] | xb_account_unique_ref |
| `duplicated_expense_ref_ids` | compute | ['ref', 'move_type', 'partner_id', 'invoice_date', 'ref', 'serial_no', 'move_type', 'partner_id', 'invoice_date'] | xb_account_unique_ref |
| `duplicated_payment_ref_ids` | compute | ['ref', 'move_type', 'partner_id', 'invoice_date', 'ref', 'serial_no', 'move_type', 'partner_id', 'invoice_date'] | xb_account_unique_ref |
| `duplicated_ref_ids` | compute | ['ref', 'move_type', 'partner_id', 'invoice_date', 'ref', 'serial_no', 'move_type', 'partner_id', 'invoice_date'] | xb_account_unique_ref |
| `edi_blocking_level` | compute | ['edi_error_count', 'edi_document_ids.error', 'edi_document_ids.blocking_level'] | account_edi |
| `edi_error_count` | compute | ['edi_document_ids.error'] | account_edi |
| `edi_error_message` | compute | ['edi_error_count', 'edi_document_ids.error', 'edi_document_ids.blocking_level'] | account_edi |
| `edi_show_abandon_cancel_button` | compute | ['edi_document_ids.state'] | account_edi |
| `edi_show_cancel_button` | compute | ['edi_document_ids.state'] | account_edi |
| `edi_show_force_cancel_button` | compute | ['edi_document_ids.state'] | account_edi |
| `edi_state` | compute | ['edi_document_ids.state'] | account_edi |
| `edi_web_services_to_process` | compute | ['edi_document_ids', 'edi_document_ids.state', 'edi_document_ids.blocking_level', 'edi_document_ids.edi_format_id', 'edi_document_ids.edi_format_id.name'] | account_edi |
| `einvoice_api_version` | related | einvoice_service_id.api_version | - |
| `einvoice_provider` | related | einvoice_service_id.provider | - |
| `einvoice_required_date_invoice` | related | journal_id.einvoice_required_date_invoice | - |
| `einvoice_service_id` | related | account_einvoice_serial_id.einvoice_service_id | - |
| `einvoice_service_mode` | related | einvoice_service_id.mode | - |
| `fiscal_position_id` | onchange | ['invoice_vendor_bill_id'] | account _onchange_invoice_vendor_bill |
| `fiscal_position_id` | compute | ['partner_id', 'partner_shipping_id', 'company_id'] | account |
| `force_pass_unique_ref` | field_default | - | xb_account_unique_ref |
| `has_reconciled_entries` | compute | ['line_ids'] | account |
| `hide_post_button` | compute | ['date', 'auto_post'] | account |
| `in_out_payment` | compute | - | l10n_vn_xb |
| `incoterm_location` | compute | ['purchase_id', 'line_ids.sale_line_ids.order_id'] | sale_stock |
| `invoice_date` | onchange | ['quick_edit_mode', 'journal_id', 'company_id'] | account _quick_edit_mode_suggest_invoice_date |
| `invoice_date` | onchange | ['date'] | xb_hr_expense _onchange_invoice_date |
| `invoice_date_due` | compute | ['needed_terms'] | xb_account |
| `invoice_filter_type_domain` | compute | ['move_type'] | account |
| `invoice_has_outstanding` | compute | - | xb_manual_currency_exchange_rate |
| `invoice_incoterm_id` | compute | ['company_id', 'move_type'] | account |
| `invoice_line_ids` | onchange | ['invoice_vendor_bill_id'] | account _onchange_invoice_vendor_bill |
| `invoice_line_ids` | onchange | ['quick_edit_total_amount', 'partner_id'] | account _onchange_quick_edit_total_amount |
| `invoice_outstanding_credits_debits_widget` | compute | - | xb_manual_currency_exchange_rate |
| `invoice_partner_display_name` | compute | ['partner_id', 'invoice_source_email', 'partner_id.display_name'] | account |
| `invoice_payment_term_id` | compute | ['partner_id', 'partner_id'] | cc1_frm |
| `invoice_payments_widget` | compute | ['move_type', 'line_ids.amount_residual'] | hotfix_xb_account_payment_2 |
| `invoice_to_date` | compute | ['project_id', 'amount_total'] | odoo_customer_progress_billing |
| `invoice_user_id` | compute | ['move_type'] | account |
| `invoice_vendor_bill_id` | onchange | ['invoice_vendor_bill_id'] | account _onchange_invoice_vendor_bill |
| `is_advance` | compute | ['line_ids.product_id'] | xb_account |
| `is_being_sent` | compute | - | account |
| `is_display_manual_currency` | compute | ['currency_id'] | xb_manual_currency_exchange_rate |
| `is_joint_venture_agreement` | compute | ['expense_sheet_id', 'expense_sheet_id.is_joint_venture_agreement'] | cc1_joint_venture_agreement |
| `is_late_payment` | compute | ['move_type', 'invoice_date_due', 'line_ids.amount_residual', 'line_ids.matched_debit_ids.debit_move_id.date', 'line_ids.matched_credit_ids.credit_move_id.date', 'move_type', 'invoice_date_due', 'line | hotfix_l10n_vn_xb_account_reports_tt89_9 |
| `is_linked_apr` | compute | ['line_ids.hr_expense_ids', 'line_ids.apr_expense_ids', 'expense_sheet_id'] | xb_workflow_request |
| `is_manyxmany` | compute | ['line_ids.account_id', 'line_ids.balance', 'line_ids.line_group', 'line_ids.display_type'] | xb_account |
| `is_opening` | related | journal_id.is_opening | - |
| `is_ready_apr` | compute | ['line_ids.hr_expense_ids', 'line_ids.hr_expense_ids.state', 'amount_residual', 'move_type', 'state'] | xb_workflow_request |
| `is_required_ref` | compute | ['invoice_line_ids.tax_ids', 'move_type', 'state', 'account_einvoice_serial_id'] | l10n_vn_xb_edi |
| `is_required_tax_description` | compute | ['invoice_line_ids.tax_ids', 'move_type', 'state'] | xb_account_description |
| `is_sinvoice_tax_adjustment` | compute | ['sinvoice_adjustment_type', 'sinvoice_adjustment_invoice_type'] | l10n_vn_xb_accounting_sinvoice |
| `is_storno` | compute | ['move_type'] | account |
| `is_subscription_invoice` | compute | ['line_ids.sale_line_ids'] | xb_sale_subscription |
| `job_cost_line_count` | compute | ['line_ids.job_cost_line_id'] | xb_job_costing_management |
| `journal_id` | onchange | ['partner_id', 'company_id'] | purchase _onchange_partner_id |
| `journal_id` | compute | ['move_type'] | account |
| `l10n_vn_edi_show_cancel` | compute | ['edi_document_ids'] | l10n_vn_xb_edi |
| `landed_costs_count` | compute | - | xb_purchase_landed_cost |
| `landed_costs_visible` | compute | ['line_ids', 'line_ids.is_landed_costs_line'] | stock_landed_costs |
| `legal_number` | compute | ['ref', 'serial_no'] | xb_legal_invoice_number |
| `less_paid_amount` | compute | ['amount_residual'] | odoo_customer_progress_billing |
| `lines_count` | compute | ['line_ids'] | xb_account_accountant |
| `lock_legal_number` | compute | ['account_einvoice_serial_id', 'move_type', 'company_id.einvoice_lock_legal_number', 'company_id.country_code', 'edi_state'] | l10n_vn_xb_edi |
| `manual_currency_rate_active` | onchange | ['currency_id'] | xb_manual_currency_exchange_rate _onchange_check_manual_currency_rate_active |
| `manual_currency_rate_active` | onchange | ['manual_currency_rate_active', 'currency_id'] | xb_manual_currency_exchange_rate check_currency_id |
| `move_label` | compute | ['move_type', 'debit_origin_id'] | xb_account_debit_note |
| `move_type` | field_default | entry | account |
| `move_type` | action_context | 'entry' | account action_move_journal_line |
| `move_type` | action_context | 'out_invoice' | account action_move_out_invoice_type |
| `move_type` | action_context | 'out_refund' | account action_move_out_refund_type |
| `move_type` | action_context | 'in_invoice' | account action_move_in_invoice_type |
| `move_type` | action_context | 'in_refund' | account action_move_in_refund_type |
| `move_type` | action_context | 'out_receipt' | account action_move_out_receipt_type |
| `move_type` | action_context | 'in_receipt' | account action_move_in_receipt_type |
| `move_type` | action_context | 'in_invoice' | account res_partner_action_supplier_bills |
| `move_type` | action_context | 'in_invoice' | purchase act_res_partner_2_supplier_invoices |
| `move_type` | action_context | 'out_invoice' | sale action_invoice_salesteams |
| `move_type` | action_context | 'out_invoice' | xb_account action_down_payment_invoice |
| `move_type` | action_context | 'in_invoice' | xb_account action_down_payment_bill |
| `move_type` | action_context | 'in_invoice' | xb_purchase action_purchase_move_in_invoice_type |
| `move_type` | action_context | 'entry' | xb_hr_expense expense_entry_action |
| `name` | onchange | ['journal_id'] | account_move_name_sequence _onchange_journal_id |
| `name` | compute | ['state', 'journal_id', 'date'] | account_move_name_sequence |
| `narration` | compute | ['move_type', 'partner_id', 'company_id'] | account |
| `need_cancel_request` | compute | ['country_code'] | account |
| `needed_terms` | compute | ['invoice_payment_term_id', 'invoice_date', 'currency_id', 'amount_total_in_currency_signed', 'invoice_date_due', 'expense_sheet_id', 'amount_invoice_deduct', 'amount_invoice_deduct'] | xb_hr_expense |
| `needed_terms_dirty` | compute | ['invoice_payment_term_id', 'invoice_date', 'currency_id', 'amount_total_in_currency_signed', 'invoice_date_due', 'expense_sheet_id', 'amount_invoice_deduct', 'amount_invoice_deduct'] | xb_hr_expense |
| `opening_entries` | field_default | - | xb_hr_expense_employee_advance_request |
| `origin_move_count` | compute | - | xb_account |
| `partner_bank_id` | compute | ['bank_partner_id'] | account |
| `partner_credit` | compute | ['partner_id', 'line_ids.sale_line_ids.order_id', 'currency_id', 'tax_totals', 'date'] | sale |
| `partner_credit_warning` | compute | ['company_id', 'partner_id', 'tax_totals', 'currency_id'] | account |
| `partner_id` | action_context | active_id | account res_partner_action_supplier_bills |
| `partner_id` | action_context | active_id | purchase act_res_partner_2_supplier_invoices |
| `partner_shipping_id` | compute | ['partner_id'] | account |
| `payment_reference` | compute | ['description', 'comment', 'description'] | hotfix_account_7 |
| `payment_state` | compute | ['amount_residual', 'move_type', 'state', 'company_id'] | account |
| `payment_term_details` | compute | ['show_payment_term_details'] | account |
| `picking_count` | compute | ['picking_ids'] | xb_stock_picking_invoice |
| `previously_invoice` | compute | ['project_id', 'amount_total', 'amount_residual'] | odoo_customer_progress_billing |
| `previously_invoice_due` | compute | ['project_id', 'amount_total', 'amount_residual'] | odoo_customer_progress_billing |
| `price_diff_line_count` | compute | ['move_type', 'invoice_date', 'date', 'currency_id', 'invoice_line_ids.display_type', 'invoice_line_ids.product_id', 'invoice_line_ids.product_uom_id', 'invoice_line_ids.quantity', 'invoice_line_ids.p | xb_purchase_stock |
| `price_diff_line_ids` | compute | ['move_type', 'invoice_date', 'date', 'currency_id', 'invoice_line_ids.display_type', 'invoice_line_ids.product_id', 'invoice_line_ids.product_uom_id', 'invoice_line_ids.quantity', 'invoice_line_ids.p | xb_purchase_stock |
| `pricelist_id` | compute | ['partner_id', 'company_id'] | account_invoice_pricelist |
| `project_id` | compute | ['line_ids.sale_line_ids.order_id.contract_project_id.analytic_account_id'] | xb_job_costing_management |
| `purchase_order_count` | compute | ['line_ids.purchase_line_id'] | purchase |
| `quick_edit_mode` | compute | ['journal_id.type', 'company_id'] | account |
| `quick_encoding_vals` | compute | ['quick_edit_total_amount', 'invoice_line_ids.price_total', 'tax_totals'] | account |
| `reimbursement_count` | compute | - | xb_hr_expense_advance_opening |
| `reimbursement_ids` | compute | - | xb_hr_expense_advance_opening |
| `related_ipc_count` | compute | ['custom_construction_ipc_id'] | xb_job_costing_management_foreign_trade |
| `related_ipc_ids` | compute | ['custom_construction_ipc_id'] | xb_job_costing_management_foreign_trade |
| `remaining_progress_billing` | compute | ['total_progress_billing', 'invoice_to_date'] | odoo_customer_progress_billing |
| `restrict_mode_hash_table` | related | journal_id.restrict_mode_hash_table | - |
| `reversed_entry_edi_state` | related | reversed_entry_id.edi_state | - |
| `reversed_entry_partner_id` | related | reversed_entry_id.partner_id | - |
| `reversed_product_line_ids` | compute | ['reversed_entry_id'] | l10n_vn_xb_accounting_sinvoice |
| `sale_order_count` | compute | ['line_ids.sale_line_ids'] | sale |
| `show_commercial_partner_warning` | compute | ['commercial_partner_id'] | hr_expense |
| `show_delivery_date` | compute | - | cc1_frm |
| `show_discount_details` | compute | ['move_type', 'payment_state', 'invoice_payment_term_id'] | account |
| `show_name_warning` | onchange | ['name', 'highest_name'] | account _onchange_name_warning |
| `show_payment_term_details` | compute | ['move_type', 'payment_state', 'invoice_payment_term_id'] | account |
| `show_reset_to_draft_button` | compute | ['restrict_mode_hash_table', 'state', 'edi_document_ids.state'] | stock_account |
| `show_update_fpos` | onchange | ['fiscal_position_id'] | account _onchange_fpos_id_show_update_fpos |
| `sinvoice_adjustment_invoice_type` | compute | ['sinvoice_adjustment_type', 'move_type', 'debit_origin_id', 'sinvoice_adjustment_type', 'move_type'] | hotfix_sinvoice_adjust_info |
| `sinvoice_adjustment_note` | compute | ['is_sinvoice_tax_adjustment', 'reversed_entry_id', 'sinvoice_origin_legal_number', 'sinvoice_origin_issue_date', 'debit_origin_id', 'sinvoice_adjustment_invoice_type', 'sinvoice_buyer_name', 'sinvoic | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_adjustment_type` | compute | ['move_type', 'sinvoice_origin_move_id', 'sinvoice_origin_legal_number', 'sinvoice_origin_issue_date', 'debit_origin_id', 'sinvoice_replace_ids', 'sinvoice_replace_ids.state', 'move_type', 'sinvoice_o | hotfix_sinvoice_replace_invoice |
| `sinvoice_buyer_address` | compute | ['partner_id', 'sinvoice_adjustment_invoice_type'] | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_buyer_email` | compute | ['partner_id', 'sinvoice_adjustment_invoice_type'] | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_buyer_name` | compute | ['partner_id', 'sinvoice_adjustment_invoice_type'] | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_buyer_phone` | compute | ['partner_id', 'sinvoice_adjustment_invoice_type'] | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_buyer_tax_code` | compute | ['partner_id', 'sinvoice_adjustment_invoice_type'] | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_discount_only_display_total` | compute | ['journal_id'] | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_is_construction` | compute | ['journal_id'] | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_origin_buyer_address` | compute | ['reversed_entry_id', 'sinvoice_adjustment_invoice_type'] | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_origin_buyer_email` | compute | ['reversed_entry_id', 'sinvoice_adjustment_invoice_type'] | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_origin_buyer_name` | compute | ['reversed_entry_id', 'sinvoice_adjustment_invoice_type'] | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_origin_buyer_phone` | compute | ['reversed_entry_id', 'sinvoice_adjustment_invoice_type'] | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_origin_buyer_tax_code` | compute | ['reversed_entry_id', 'sinvoice_adjustment_invoice_type'] | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_partner_is_company` | related | commercial_partner_id.is_company | - |
| `sinvoice_payment_method` | field_default | 3 | hotfix_sinvoice_5 |
| `sinvoice_payment_method_name` | compute | ['sinvoice_payment_method', 'sinvoice_payment_method'] | hotfix_sinvoice_5 |
| `sinvoice_replace_count` | compute | - | hotfix_sinvoice_replace_invoice |
| `sinvoice_replace_note` | compute | ['sinvoice_adjustment_note', 'sinvoice_adjustment_note'] | hotfix_sinvoice_replace_invoice |
| `sinvoice_show_buyer_tax_code` | field_default | True | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_show_paid_button` | compute | ['edi_document_ids.state'] | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_state` | field_default | not_paid | l10n_vn_xb_accounting_sinvoice |
| `state` | field_default | draft | xb_account |
| `statement_id` | related | statement_line_id.statement_id | - |
| `stock_picking_id` | related | stock_move_id.picking_id | - |
| `string_to_hash` | compute | ['lambda self: self._get_integrity_hash_fields_and_subfields()', 'hash_version'] | account |
| `suitable_journal_ids` | compute | ['company_id', 'invoice_filter_type_domain'] | account |
| `tax_calculation_rounding_method` | related | company_id.tax_calculation_rounding_method | - |
| `tax_country_code` | compute | ['tax_country_id'] | account |
| `tax_country_id` | compute | ['company_id.account_fiscal_country_id', 'fiscal_position_id', 'fiscal_position_id.country_id', 'fiscal_position_id.foreign_vat'] | account |
| `tax_lock_date_message` | compute | ['date', 'line_ids.debit', 'line_ids.credit', 'line_ids.tax_line_id', 'line_ids.tax_ids', 'line_ids.tax_tag_ids', 'invoice_line_ids.debit', 'invoice_line_ids.credit', 'invoice_line_ids.tax_line_id', ' | account |
| `tax_totals` | compute | ['lang', 'invoice_line_ids.currency_rate', 'invoice_line_ids.tax_base_amount', 'invoice_line_ids.tax_line_id', 'invoice_line_ids.price_total', 'invoice_line_ids.price_subtotal', 'invoice_payment_term_ | xb_account_adjust |
| `team_id` | action_context | active_id | sale action_invoice_salesteams |
| `team_id` | compute | ['invoice_user_id', 'partner_id'] | sale |
| `timesheet_count` | compute | ['timesheet_ids'] | sale_timesheet |
| `timesheet_encode_uom_id` | related | company_id.timesheet_encode_uom_id | - |
| `timesheet_total_duration` | compute | ['timesheet_ids', 'company_id.timesheet_encode_uom_id'] | sale_timesheet |
| `total_due` | compute | ['less_paid_amount', 'previously_invoice', 'current_invoice'] | odoo_customer_progress_billing |
| `total_progress_billing` | compute | ['project_id'] | odoo_customer_progress_billing |
| `transfer_move_ids` | compute | ['line_ids.transferred_to_line_ids'] | xb_account_base |
| `transfer_moves_count` | compute | ['line_ids.transferred_to_line_ids'] | xb_account_base |
| `type_name` | compute | ['lang', 'move_type', 'move_type', 'debit_origin_id', 'move_label'] | xb_account_debit_note |
| `user_id` | related | invoice_user_id | - |
| `workflow_request_count` | compute | ['line_ids.hr_expense_ids', 'line_ids.apr_expense_ids', 'line_ids.hr_expense_ids', 'line_ids.apr_expense_ids', 'custom_construction_ipc_id'] | xb_workflow_request_ipc |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_inverse_partner_id` | partner_id | - | cc1_frm/models/account_move.py:86 |
| `_inverse_company_id` | company_id | - | account/models/account_move.py:1768 |
| `_inverse_currency_id` | currency_id | - | cc1_frm/models/account_move.py:92 |
| `_inverse_journal_id` | journal_id | - | account/models/account_move.py:1786 |
| `_inverse_payment_reference` | payment_reference | - | hrr4_frm/models/account_move.py:9 |
| `_inverse_invoice_payment_term_id` | invoice_payment_term_id | - | account/models/account_move.py:1803 |
| `_onchange_date` | date | - | account/models/account_move.py:1818 |
| `_onchange_invoice_vendor_bill` | invoice_vendor_bill_id | currency_id, fiscal_position_id, invoice_line_ids, invoice_vendor_bill_id | account/models/account_move.py:1823 |
| `_onchange_fpos_id_show_update_fpos` | fiscal_position_id | show_update_fpos | account/models/account_move.py:1837 |
| `_onchange_partner_id` | partner_id, company_id | currency_id, journal_id | purchase/models/account_invoice.py:94 |
| `_onchange_name_warning` | name, highest_name | show_name_warning | account/models/account_move.py:1868 |
| `_onchange_journal_id` | journal_id | name | account_move_name_sequence/models/account_move.py:82 |
| `_onchange_invoice_cash_rounding_id` | invoice_cash_rounding_id | - | account/models/account_move.py:1934 |
| `_quick_edit_mode_suggest_invoice_date` | quick_edit_mode, journal_id, company_id | invoice_date | account/models/account_move.py:2983 |
| `_onchange_quick_edit_total_amount` | quick_edit_total_amount, partner_id | invoice_line_ids | account/models/account_move.py:2998 |
| `_onchange_quick_edit_line_ids` | invoice_line_ids | - | account/models/account_move.py:3021 |
| `_onchange_purchase_auto_complete` | purchase_vendor_bill_id, purchase_id | - | xb_account_asset_purchase/models/account_move.py:8 |
| `_onchange_invoice_date` | date | invoice_date | xb_hr_expense/models/account_move.py:14 |
| `_onchange_check_manual_currency_rate_active` | currency_id | manual_currency_rate_active | xb_manual_currency_exchange_rate/models/account_move.py:21 |
| `check_currency_id` | manual_currency_rate_active, currency_id | manual_currency_rate_active | xb_manual_currency_exchange_rate/models/account_move.py:35 |
| `_onchange_manual_currency_rate_for_manual_entry` | manual_currency_rate_active, manual_currency_rate | - | cc1_frm/models/account_move.py:102 |
| `_onchange_is_sinvoice_tax_adjustment` | is_sinvoice_tax_adjustment | - | l10n_vn_xb_accounting_sinvoice/models/account_move.py:245 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name_by_sequence` | Có | state, journal_id, date | account_move_name_sequence/models/account_move.py:31 |
| `date` | `_compute_date` | Có | invoice_date, company_id | xb_hr_expense/models/account_move.py:18 |
| `is_storno` | `_compute_is_storno` | Có | move_type | account/models/account_move.py:777 |
| `journal_id` | `_compute_journal_id` | Có | move_type | account/models/account_move.py:726 |
| `company_id` | `_compute_company_id` | Có | journal_id | account/models/account_move.py:720 |
| `always_tax_exigible` | `_compute_always_tax_exigible` | Có | line_ids.account_id.account_type | account/models/account_move.py:861 |
| `auto_post_until` | `_compute_auto_post_until` | Có | auto_post | account/models/account_move.py:707 |
| `hide_post_button` | `_compute_hide_post_button` | Không | date, auto_post | account/models/account_move.py:713 |
| `suitable_journal_ids` | `_compute_suitable_journal_ids` | Không | company_id, invoice_filter_type_domain | account/models/account_move.py:784 |
| `type_name` | `_compute_type_name` | Không | lang, move_type, move_type, debit_origin_id, move_label | xb_account_debit_note/models/account_move.py:40 |
| `string_to_hash` | `_compute_string_to_hash` | Không | lambda self: self._get_integrity_hash_fields_and_subfields(), hash_version | account/models/account_move.py:3092 |
| `invoice_date_due` | `_compute_invoice_date_due` | Có | needed_terms | xb_account/models/account_move.py:131 |
| `delivery_date` | `_compute_delivery_date` | Có | line_ids.sale_line_ids.order_id.effective_date | sale_stock/models/account_move.py:116 |
| `show_delivery_date` | `_compute_show_delivery_date_custom` | Không | - | cc1_frm/models/account_move.py:18 |
| `invoice_payment_term_id` | `_compute_invoice_payment_term_id` | Có | partner_id, partner_id | cc1_frm/models/account_move.py:39 |
| `needed_terms` | `_compute_needed_terms` | Không | invoice_payment_term_id, invoice_date, currency_id, amount_total_in_currency_signed, invoice_date_due, expense_sheet_id, amount_invoice_deduct, amount_invoice_deduct | xb_hr_expense/models/account_move.py:23 |
| `needed_terms_dirty` | `_compute_needed_terms` | Không | invoice_payment_term_id, invoice_date, currency_id, amount_total_in_currency_signed, invoice_date_due, expense_sheet_id, amount_invoice_deduct, amount_invoice_deduct | xb_hr_expense/models/account_move.py:23 |
| `commercial_partner_id` | `_compute_commercial_partner_id` | Có | partner_id, partner_id, expense_sheet_id, company_id | hr_expense/models/account_move.py:16 |
| `partner_shipping_id` | `_compute_partner_shipping_id` | Có | partner_id | account/models/account_move.py:876 |
| `partner_bank_id` | `_compute_partner_bank_id` | Có | bank_partner_id | account/models/account_move.py:895 |
| `fiscal_position_id` | `_compute_fiscal_position_id` | Có | partner_id, partner_shipping_id, company_id | account/models/account_move.py:885 |
| `payment_reference` | `_compute_payment_reference` | Có | description, comment, description | hotfix_account_7/models/account_move.py:14 |
| `display_qr_code` | `_compute_display_qr_code` | Không | company_id | account/models/account_move.py:1669 |
| `invoice_outstanding_credits_debits_widget` | `_compute_payments_widget_to_reconcile_info` | Không | - | xb_manual_currency_exchange_rate/models/account_move.py:41 |
| `invoice_has_outstanding` | `_compute_payments_widget_to_reconcile_info` | Không | - | xb_manual_currency_exchange_rate/models/account_move.py:41 |
| `invoice_payments_widget` | `_compute_payments_widget_reconciled_info` | Không | move_type, line_ids.amount_residual | hotfix_xb_account_payment_2/models/account_move.py:15 |
| `currency_id` | `_compute_currency_id` | Có | journal_id, statement_line_id, pricelist_id | account_invoice_pricelist/models/account_move.py:46 |
| `direction_sign` | `_compute_direction_sign` | Không | move_type | account/models/account_move.py:943 |
| `amount_untaxed` | `_compute_amount` | Có | line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched, line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual, line_ids.matched_debit_ids.debit_move_id.move_id.line | account/models/account_move.py:965 |
| `amount_tax` | `_compute_amount` | Có | line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched, line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual, line_ids.matched_debit_ids.debit_move_id.move_id.line | account/models/account_move.py:965 |
| `amount_total` | `_compute_amount` | Có | line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched, line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual, line_ids.matched_debit_ids.debit_move_id.move_id.line | account/models/account_move.py:965 |
| `amount_residual` | `_compute_amount` | Có | line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched, line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual, line_ids.matched_debit_ids.debit_move_id.move_id.line | account/models/account_move.py:965 |
| `amount_untaxed_signed` | `_compute_amount` | Có | line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched, line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual, line_ids.matched_debit_ids.debit_move_id.move_id.line | account/models/account_move.py:965 |
| `amount_tax_signed` | `_compute_amount` | Có | line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched, line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual, line_ids.matched_debit_ids.debit_move_id.move_id.line | account/models/account_move.py:965 |
| `amount_total_signed` | `_compute_amount` | Có | line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched, line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual, line_ids.matched_debit_ids.debit_move_id.move_id.line | account/models/account_move.py:965 |
| `amount_total_in_currency_signed` | `_compute_amount` | Có | line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched, line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual, line_ids.matched_debit_ids.debit_move_id.move_id.line | account/models/account_move.py:965 |
| `amount_residual_signed` | `_compute_amount` | Có | line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched, line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual, line_ids.matched_debit_ids.debit_move_id.move_id.line | account/models/account_move.py:965 |
| `tax_totals` | `_compute_tax_totals` | Không | lang, invoice_line_ids.currency_rate, invoice_line_ids.tax_base_amount, invoice_line_ids.tax_line_id, invoice_line_ids.price_total, invoice_line_ids.price_subtotal, invoice_payment_term_id, partner_id | xb_account_adjust/models/account_move.py:18 |
| `payment_state` | `_compute_payment_state` | Có | amount_residual, move_type, state, company_id | account/models/account_move.py:1018 |
| `amount_total_words` | `_compute_amount_total_words` | Không | amount_total, currency_id | account/models/account_move.py:1677 |
| `invoice_partner_display_name` | `_compute_invoice_partner_display_info` | Có | partner_id, invoice_source_email, partner_id.display_name | account/models/account_move.py:1433 |
| `quick_edit_mode` | `_compute_quick_edit_mode` | Không | journal_id.type, company_id | account/models/account_move.py:1597 |
| `quick_encoding_vals` | `_compute_quick_encoding_vals` | Không | quick_edit_total_amount, invoice_line_ids.price_total, tax_totals | account/models/account_move.py:1608 |
| `narration` | `_compute_narration` | Có | move_type, partner_id, company_id | account/models/account_move.py:1508 |
| `is_being_sent` | `_compute_is_being_sent` | Không | - | account/models/account_move.py:676 |
| `invoice_user_id` | `_compute_invoice_default_sale_person` | Có | move_type | account/models/account_move.py:667 |
| `invoice_incoterm_id` | `_compute_incoterm` | Có | company_id, move_type | account/models/account_move.py:1682 |
| `incoterm_location` | `_compute_incoterm_location` | Có | purchase_id, line_ids.sale_line_ids.order_id | sale_stock/models/account_move.py:129 |
| `invoice_filter_type_domain` | `_compute_invoice_filter_type_domain` | Không | move_type | account/models/account_move.py:1444 |
| `bank_partner_id` | `_compute_bank_partner_id` | Không | commercial_partner_id, company_id, move_type | account/models/account_move.py:1454 |
| `tax_lock_date_message` | `_compute_tax_lock_date_message` | Không | date, line_ids.debit, line_ids.credit, line_ids.tax_line_id, line_ids.tax_ids, line_ids.tax_tag_ids, invoice_line_ids.debit, invoice_line_ids.credit, invoice_line_ids.tax_line_id, invoice_line_ids.tax | account/models/account_move.py:1463 |
| `display_inactive_currency_warning` | `_compute_display_inactive_currency_warning` | Không | currency_id | account/models/account_move.py:1470 |
| `tax_country_id` | `_compute_tax_country_id` | Không | company_id.account_fiscal_country_id, fiscal_position_id, fiscal_position_id.country_id, fiscal_position_id.foreign_vat | account/models/account_move.py:1475 |
| `tax_country_code` | `_compute_tax_country_code` | Không | tax_country_id | account/models/account_move.py:1484 |
| `has_reconciled_entries` | `_compute_has_reconciled_entries` | Không | line_ids | account/models/account_move.py:1489 |
| `show_reset_to_draft_button` | `_compute_show_reset_to_draft_button` | Không | restrict_mode_hash_table, state, edi_document_ids.state | stock_account/models/account_move.py:13 |
| `partner_credit_warning` | `_compute_partner_credit_warning` | Không | company_id, partner_id, tax_totals, currency_id | account/models/account_move.py:1528 |
| `partner_credit` | `_compute_partner_credit` | Không | partner_id, line_ids.sale_line_ids.order_id, currency_id, tax_totals, date | sale/models/account_move.py:190 |
| `duplicated_ref_ids` | `_compute_duplicated_ref_ids` | Không | ref, move_type, partner_id, invoice_date, ref, serial_no, move_type, partner_id, invoice_date | xb_account_unique_ref/models/account_move.py:28 |
| `need_cancel_request` | `_compute_need_cancel_request` | Không | country_code | account/models/account_move.py:1428 |
| `payment_term_details` | `_compute_payment_term_details` | Không | show_payment_term_details | account/models/account_move.py:1386 |
| `show_payment_term_details` | `_compute_show_payment_term_details` | Không | move_type, payment_state, invoice_payment_term_id | account/models/account_move.py:1403 |
| `show_discount_details` | `_compute_show_payment_term_details` | Không | move_type, payment_state, invoice_payment_term_id | account/models/account_move.py:1403 |
| `debit_note_count` | `_compute_debit_count` | Không | debit_note_ids | account_debit_note/models/account_move.py:15 |
| `edi_state` | `_compute_edi_state` | Có | edi_document_ids.state | account_edi/models/account_move.py:43 |
| `edi_error_count` | `_compute_edi_error_count` | Không | edi_document_ids.error | account_edi/models/account_move.py:63 |
| `edi_blocking_level` | `_compute_edi_error_message` | Không | edi_error_count, edi_document_ids.error, edi_document_ids.blocking_level | account_edi/models/account_move.py:68 |
| `edi_error_message` | `_compute_edi_error_message` | Không | edi_error_count, edi_document_ids.error, edi_document_ids.blocking_level | account_edi/models/account_move.py:68 |
| `edi_web_services_to_process` | `_compute_edi_web_services_to_process` | Không | edi_document_ids, edi_document_ids.state, edi_document_ids.blocking_level, edi_document_ids.edi_format_id, edi_document_ids.edi_format_id.name | account_edi/models/account_move.py:95 |
| `edi_show_cancel_button` | `_compute_edi_show_cancel_button` | Không | edi_document_ids.state | account_edi/models/account_move.py:121 |
| `edi_show_abandon_cancel_button` | `_compute_edi_show_abandon_cancel_button` | Không | edi_document_ids.state | account_edi/models/account_move.py:138 |
| `edi_show_force_cancel_button` | `_compute_edi_show_force_cancel_button` | Không | edi_document_ids.state | account_edi/models/account_move.py:58 |
| `authorized_transaction_ids` | `_compute_authorized_transaction_ids` | Không | transaction_ids | account_payment/models/account_move.py:26 |
| `amount_paid` | `_compute_amount_paid` | Không | transaction_ids | account_payment/models/account_move.py:33 |
| `show_commercial_partner_warning` | `_compute_show_commercial_partner_warning` | Không | commercial_partner_id | hr_expense/models/account_move.py:39 |
| `project_id` | `_compute_project_id` | Có | line_ids.sale_line_ids.order_id.contract_project_id.analytic_account_id | xb_job_costing_management/models/account_move.py:15 |
| `total_progress_billing` | `_set_total_progress_bill` | Có | project_id | odoo_customer_progress_billing/models/account_invoice.py:11 |
| `invoice_to_date` | `_set_invoiceto_date` | Có | project_id, amount_total | odoo_customer_progress_billing/models/account_invoice.py:18 |
| `remaining_progress_billing` | `_set_remaining_progress_billing` | Có | total_progress_billing, invoice_to_date | odoo_customer_progress_billing/models/account_invoice.py:35 |
| `previously_invoice` | `_set_previously_invoiced` | Có | project_id, amount_total, amount_residual | odoo_customer_progress_billing/models/account_invoice.py:42 |
| `previously_invoice_due` | `_set_previously_invoiced` | Có | project_id, amount_total, amount_residual | odoo_customer_progress_billing/models/account_invoice.py:42 |
| `current_invoice` | `_set_current_invoiced` | Có | amount_total | odoo_customer_progress_billing/models/account_invoice.py:69 |
| `less_paid_amount` | `_set_less_paid_amount` | Có | amount_residual | odoo_customer_progress_billing/models/account_invoice.py:76 |
| `total_due` | `_set_total_due` | Có | less_paid_amount, previously_invoice, current_invoice | odoo_customer_progress_billing/models/account_invoice.py:83 |
| `purchase_order_count` | `_compute_origin_po_count` | Không | line_ids.purchase_line_id | purchase/models/account_invoice.py:119 |
| `lines_count` | `_compute_lines_count` | Không | line_ids | xb_account_accountant/models/account_move.py:23 |
| `transfer_move_ids` | `_compute_transfer_move_ids` | Không | line_ids.transferred_to_line_ids | xb_account_base/models/account_move.py:16 |
| `transfer_moves_count` | `_compute_transfer_move_ids` | Không | line_ids.transferred_to_line_ids | xb_account_base/models/account_move.py:16 |
| `team_id` | `_compute_team_id` | Có | invoice_user_id, partner_id | sale/models/account_move.py:33 |
| `sale_order_count` | `_compute_origin_so_count` | Không | line_ids.sale_line_ids | sale/models/account_move.py:48 |
| `countered` | `_compute_countered` | Có | line_ids.countered | xb_account/models/account_move.py:108 |
| `amount_invoice_deduct` | `_compute_amount_invoice_deduct` | Có | line_ids.price_total, line_ids.balance, line_ids.currency_id, line_ids.amount_currency, state | xb_account/models/account_move.py:119 |
| `amount_invoice_deduct_currency` | `_compute_amount_invoice_deduct` | Có | line_ids.price_total, line_ids.balance, line_ids.currency_id, line_ids.amount_currency, state | xb_account/models/account_move.py:119 |
| `is_advance` | `_compute_is_advance` | Có | line_ids.product_id | xb_account/models/account_move.py:103 |
| `is_manyxmany` | `_compute_is_manyxmany` | Có | line_ids.account_id, line_ids.balance, line_ids.line_group, line_ids.display_type | xb_account/models/account_move.py:91 |
| `credit_note_count` | `_compute_credit_note_count` | Không | - | xb_account/models/account_move.py:76 |
| `origin_move_count` | `_compute_origin_move_count` | Không | - | xb_account/models/account_move.py:80 |
| `allow_sync_zero_line` | `_compute_allow_sync_zero_line` | Có | is_sinvoice_tax_adjustment | l10n_vn_xb_accounting_sinvoice/models/account_move.py:116 |
| `countered_status` | `_compute_countered_status` | Có | line_ids, line_ids.countered_status | xb_account_counterpart/model/account_move.py:62 |
| `ctp_ids` | `_compute_ctp_ids` | Có | line_ids.account_id, line_ids.partner_id, line_ids.balance | xb_account_counterpart/model/account_move.py:37 |
| `in_out_payment` | `_compute_in_out_payment` | Không | - | l10n_vn_xb/models/account_move.py:10 |
| `landed_costs_visible` | `_compute_landed_costs_visible` | Không | line_ids, line_ids.is_landed_costs_line | stock_landed_costs/models/account_move.py:14 |
| `move_label` | `_compute_move_label` | Không | move_type, debit_origin_id | xb_account_debit_note/models/account_move.py:22 |
| `legal_number` | `_compute_legal_number` | Có | ref, serial_no | xb_legal_invoice_number/models/account_move.py:16 |
| `display_manufacturer` | `_compute_display_manufacturer` | Không | invoice_line_ids, invoice_line_ids.product_id | xb_product_manufacturer/models/account.py:11 |
| `price_diff_line_ids` | `_compute_price_diff_line_ids` | Không | move_type, invoice_date, date, currency_id, invoice_line_ids.display_type, invoice_line_ids.product_id, invoice_line_ids.product_uom_id, invoice_line_ids.quantity, invoice_line_ids.price_unit, invoice | xb_purchase_stock/models/account_move.py:80 |
| `price_diff_line_count` | `_compute_price_diff_line_ids` | Không | move_type, invoice_date, date, currency_id, invoice_line_ids.display_type, invoice_line_ids.product_id, invoice_line_ids.product_uom_id, invoice_line_ids.quantity, invoice_line_ids.price_unit, invoice | xb_purchase_stock/models/account_move.py:80 |
| `pricelist_id` | `_compute_pricelist_id` | Có | partner_id, company_id | account_invoice_pricelist/models/account_move.py:36 |
| `analytic_account_ids` | `_compute_analytic_account_ids` | Không | analytic_distribution | el_global_analytic_distribution/models/account_move.py:26 |
| `display_secondary_uom` | `_compute_display_secondary_uom` | Không | invoice_line_ids, invoice_line_ids.product_id | gt_secondary_uom/models/account.py:12 |
| `account_asset_ids` | `_compute_account_asset_ids` | Có | line_ids.account_asset_ids, line_ids.account_asset_ids | hotfix_asset_related_bill/models/account_move.py:9 |
| `account_assets_count` | `_compute_account_assets_count` | Không | account_asset_ids | xb_account_asset/models/account_move.py:26 |
| `is_display_manual_currency` | `_compute_is_display_manual_currency` | Không | currency_id | xb_manual_currency_exchange_rate/models/account_move.py:16 |
| `landed_costs_count` | `_compute_landed_costs_count` | Không | - | xb_purchase_landed_cost/models/account_move.py:9 |
| `is_subscription_invoice` | `_compute_is_subscription_invoice` | Không | line_ids.sale_line_ids | xb_sale_subscription/models/account_move.py:14 |
| `picking_count` | `_compute_picking_count` | Không | picking_ids | xb_stock_picking_invoice/models/account_move.py:15 |
| `amount_total_paid` | `_compute_amount_total_paid` | Có | amount_total, amount_residual | cc1_frm/models/account_move.py:14 |
| `timesheet_count` | `_compute_timesheet_count` | Không | timesheet_ids | sale_timesheet/models/account_move.py:39 |
| `timesheet_total_duration` | `_compute_timesheet_total_duration` | Không | timesheet_ids, company_id.timesheet_encode_uom_id | sale_timesheet/models/account_move.py:21 |
| `is_required_tax_description` | `_compute_is_required_tax_description` | Không | invoice_line_ids.tax_ids, move_type, state | xb_account_description/models/account_move.py:11 |
| `reimbursement_count` | `_compute_reimbursement_count` | Không | - | xb_hr_expense_advance_opening/models/account_move.py:17 |
| `reimbursement_ids` | `_compute_reimbursement_ids` | Không | - | xb_hr_expense_advance_opening/models/account_move.py:10 |
| `workflow_request_count` | `_compute_workflow_request_count` | Không | line_ids.hr_expense_ids, line_ids.apr_expense_ids, line_ids.hr_expense_ids, line_ids.apr_expense_ids, custom_construction_ipc_id | xb_workflow_request_ipc/models/account_move.py:19 |
| `is_ready_apr` | `_compute_is_ready_apr` | Có | line_ids.hr_expense_ids, line_ids.hr_expense_ids.state, amount_residual, move_type, state | xb_workflow_request/models/account_move.py:20 |
| `is_linked_apr` | `_compute_is_linked_apr` | Có | line_ids.hr_expense_ids, line_ids.apr_expense_ids, expense_sheet_id | xb_workflow_request/models/account_move.py:15 |
| `job_cost_line_count` | `_compute_job_cost_line_count` | Không | line_ids.job_cost_line_id | xb_job_costing_management/models/account_move.py:26 |
| `all_sheet_ids` | `_compute_all_sheet_ids` | Có | line_ids.hr_expense_ids, line_ids.apr_expense_ids, expense_sheet_id, line_ids.hr_expense_ids, line_ids.apr_expense_ids, expense_sheet_id | cc1_approval/models/account_move.py:12 |
| `related_ipc_ids` | `_compute_related_ipc_ids` | Không | custom_construction_ipc_id | xb_job_costing_management_foreign_trade/models/account_move.py:13 |
| `related_ipc_count` | `_compute_related_ipc_ids` | Không | custom_construction_ipc_id | xb_job_costing_management_foreign_trade/models/account_move.py:13 |
| `is_joint_venture_agreement` | `_compute_is_joint_venture_agreement` | Có | expense_sheet_id, expense_sheet_id.is_joint_venture_agreement | cc1_joint_venture_agreement/models/account_move.py:13 |
| `display_warning_duplicate_ref` | `_compute_duplicated_ref_ids` | Không | ref, move_type, partner_id, invoice_date, ref, serial_no, move_type, partner_id, invoice_date | xb_account_unique_ref/models/account_move.py:28 |
| `duplicated_payment_ref_ids` | `_compute_duplicated_ref_ids` | Không | ref, move_type, partner_id, invoice_date, ref, serial_no, move_type, partner_id, invoice_date | xb_account_unique_ref/models/account_move.py:28 |
| `duplicated_expense_ref_ids` | `_compute_duplicated_ref_ids` | Không | ref, move_type, partner_id, invoice_date, ref, serial_no, move_type, partner_id, invoice_date | xb_account_unique_ref/models/account_move.py:28 |
| `is_required_ref` | `_compute_is_required_ref` | Không | invoice_line_ids.tax_ids, move_type, state, account_einvoice_serial_id | l10n_vn_xb_edi/models/account_move.py:257 |
| `lock_legal_number` | `_compute_lock_legal_number` | Không | account_einvoice_serial_id, move_type, company_id.einvoice_lock_legal_number, company_id.country_code, edi_state | l10n_vn_xb_edi/models/account_move.py:104 |
| `account_einvoice_serial_id` | `_compute_account_einvoice_serial_id` | Có | journal_id.account_einvoice_serial_id, state, company_id, invoice_date | l10n_vn_xb_edi/models/account_move.py:86 |
| `l10n_vn_edi_show_cancel` | `_compute_l10n_vn_edi_show_cancel` | Không | edi_document_ids | l10n_vn_xb_edi/models/account_move.py:81 |
| `sinvoice_show_paid_button` | `_compute_sinvoice_show_paid_button` | Không | edi_document_ids.state | l10n_vn_xb_accounting_sinvoice/models/account_move.py:164 |
| `sinvoice_is_construction` | `_compute_sinvoice_exclude_qty_unit_price` | Có | journal_id | l10n_vn_xb_accounting_sinvoice/models/account_move.py:235 |
| `sinvoice_adjustment_note` | `_compute_sinvoice_adjustment_note` | Có | is_sinvoice_tax_adjustment, reversed_entry_id, sinvoice_origin_legal_number, sinvoice_origin_issue_date, debit_origin_id, sinvoice_adjustment_invoice_type, sinvoice_buyer_name, sinvoice_buyer_address, | l10n_vn_xb_accounting_sinvoice/models/account_move.py:189 |
| `sinvoice_replace_note` | `_compute_sinvoice_replace_note` | Có | sinvoice_adjustment_note, sinvoice_adjustment_note | hotfix_sinvoice_replace_invoice/models/account_move.py:26 |
| `sinvoice_discount_only_display_total` | `_compute_sinvoice_discount_only_display_total` | Có | journal_id | l10n_vn_xb_accounting_sinvoice/models/account_move.py:240 |
| `sinvoice_adjustment_type` | `_compute_sinvoice_adjustment_type` | Có | move_type, sinvoice_origin_move_id, sinvoice_origin_legal_number, sinvoice_origin_issue_date, debit_origin_id, sinvoice_replace_ids, sinvoice_replace_ids.state, move_type, sinvoice_origin_move_id, sin | hotfix_sinvoice_replace_invoice/models/account_move.py:31 |
| `sinvoice_replace_count` | `_compute_sinvoice_replace_count` | Không | - | hotfix_sinvoice_replace_invoice/models/account_move.py:21 |
| `sinvoice_adjustment_invoice_type` | `_compute_sinvoice_adjustment_invoice_type` | Có | sinvoice_adjustment_type, move_type, debit_origin_id, sinvoice_adjustment_type, move_type | hotfix_sinvoice_adjust_info/models/account_move.py:14 |
| `is_sinvoice_tax_adjustment` | `_compute_is_sinvoice_tax_adjustment` | Có | sinvoice_adjustment_type, sinvoice_adjustment_invoice_type | l10n_vn_xb_accounting_sinvoice/models/account_move.py:171 |
| `sinvoice_payment_method_name` | `_compute_sinvoice_payment_method_name` | Có | sinvoice_payment_method, sinvoice_payment_method | hotfix_sinvoice_5/models/account_move.py:21 |
| `reversed_product_line_ids` | `_compute_reversed_product_line_ids` | Không | reversed_entry_id | l10n_vn_xb_accounting_sinvoice/models/account_move_information_adjustment.py:75 |
| `sinvoice_origin_buyer_name` | `_compute_sinvoice_origin_buyer_information` | Có | reversed_entry_id, sinvoice_adjustment_invoice_type | l10n_vn_xb_accounting_sinvoice/models/account_move_information_adjustment.py:80 |
| `sinvoice_origin_buyer_address` | `_compute_sinvoice_origin_buyer_information` | Có | reversed_entry_id, sinvoice_adjustment_invoice_type | l10n_vn_xb_accounting_sinvoice/models/account_move_information_adjustment.py:80 |
| `sinvoice_origin_buyer_tax_code` | `_compute_sinvoice_origin_buyer_information` | Có | reversed_entry_id, sinvoice_adjustment_invoice_type | l10n_vn_xb_accounting_sinvoice/models/account_move_information_adjustment.py:80 |
| `sinvoice_origin_buyer_phone` | `_compute_sinvoice_origin_buyer_information` | Có | reversed_entry_id, sinvoice_adjustment_invoice_type | l10n_vn_xb_accounting_sinvoice/models/account_move_information_adjustment.py:80 |
| `sinvoice_origin_buyer_email` | `_compute_sinvoice_origin_buyer_information` | Có | reversed_entry_id, sinvoice_adjustment_invoice_type | l10n_vn_xb_accounting_sinvoice/models/account_move_information_adjustment.py:80 |
| `sinvoice_buyer_name` | `_compute_sinvoice_buyer_information` | Có | partner_id, sinvoice_adjustment_invoice_type | l10n_vn_xb_accounting_sinvoice/models/account_move_information_adjustment.py:98 |
| `sinvoice_buyer_address` | `_compute_sinvoice_buyer_information` | Có | partner_id, sinvoice_adjustment_invoice_type | l10n_vn_xb_accounting_sinvoice/models/account_move_information_adjustment.py:98 |
| `sinvoice_buyer_tax_code` | `_compute_sinvoice_buyer_information` | Có | partner_id, sinvoice_adjustment_invoice_type | l10n_vn_xb_accounting_sinvoice/models/account_move_information_adjustment.py:98 |
| `sinvoice_buyer_phone` | `_compute_sinvoice_buyer_information` | Có | partner_id, sinvoice_adjustment_invoice_type | l10n_vn_xb_accounting_sinvoice/models/account_move_information_adjustment.py:98 |
| `sinvoice_buyer_email` | `_compute_sinvoice_buyer_information` | Có | partner_id, sinvoice_adjustment_invoice_type | l10n_vn_xb_accounting_sinvoice/models/account_move_information_adjustment.py:98 |
| `is_late_payment` | `_compute_is_late_payment` | Không | move_type, invoice_date_due, line_ids.amount_residual, line_ids.matched_debit_ids.debit_move_id.date, line_ids.matched_credit_ids.credit_move_id.date, move_type, invoice_date_due, line_ids.amount_resi | hotfix_l10n_vn_xb_account_reports_tt89_9/models/account_move.py:25 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_require_bill_date_for_autopost` | auto_post, invoice_date | For this entry to be automatically posted, it required a bill date. | account/models/account_move.py:2008 |
| `_validate_taxes_country` | line_ids, fiscal_position_id, company_id | This entry contains one or more taxes that are incompatible with your fiscal country. Check company fiscal country in the settings and tax country in taxes configuration.; This entry contains taxes that are not compatible with your fiscal position. Check the country set in fiscal position and in your tax configuration. | account/models/account_move.py:2023 |
| `_unlink_forbid_parts_of_chain` | - | You cannot delete this entry, as it has already consumed a sequence number and is not the last one in the chain. You should probably revert it instead. | xb_account_base/models/account_move.py:47 |
| `_check_currency` | pricelist_id, currency_id | Pricelist and Invoice need to use the same currency. | account_invoice_pricelist/models/account_move.py:21 |
| `_check_manual_currency_rate` | manual_currency_rate | Exchange Rate Field is required , Please fill that.; Exchange Rate Field is not valid, Please fill that with a positive value. | xb_manual_currency_exchange_rate/models/account_move.py:26 |
| `_check_picking_ids` | picking_ids, partner_id, invoice_date | %(move)s: transfers %(pickings)s belong to another partner than %(partner)s.; %(move)s: the invoice date %(date)s is before the done date of transfers %(pickings)s. | xb_stock_picking_invoice/models/account_move.py:20 |
| `_check_format_reference` | ref | Bill Number must be a number. | cc1_frm/models/account_move.py:28 |
| `_check_partner_draft_journal_entry` | entry_partner_id, move_type, line_ids | The partner on the journal entry must be among the partners on the journal items. | hotfix_cc1_frm_3/models/account_move.py:16 |
| `_check_state` | state | You cannot change state of the invoice '%s' when it has been issued.You can instead cancel einvoice through button 'Request EDI cancellation' first and then set to draft and finally reissue it. | l10n_vn_xb_edi/models/account_move.py:73 |
| SQL `unique_name` | - | Another entry with the same name already exists. | account/models/account_move.py:81 |
| SQL `name_state_diagonal` | CHECK(COALESCE(name, '') NOT IN ('/', '') OR state!='posted') | A move can not be posted with name "/" or empty value Check the journal sequence, please | account_move_name_sequence/models/account_move.py:8 |
| SQL `unique_name_company` | - | Another entry with the same name already exists. | hotfix_account_move_unique_name_company/models/account_move.py:5 |
| SQL `unique_name_company_open` | - | Another entry with the same name already exists. | xb_account/models/account_move.py:17 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Register Payment | `action_register_payment` | object | context.get('default_move_type') not in ('out_invoice', 'out_refund', 'out_receipt', 'in_invoice', 'in_refund','in_receipt') | account.group_account_user | - | account |
| Post | `action_post` | object | hide_post_button or move_type != 'entry' | account.group_account_invoice | - | account |
| Confirm | `action_post` | object | hide_post_button or move_type == 'entry' or display_inactive_currency_warning | account.group_account_invoice | - | account |
| Send & Print | `action_invoice_sent` | object | state != 'posted' or is_being_sent or invoice_pdf_report_id or move_type not in ('out_invoice', 'out_refund') | - | - | account |
| Send & Print | `action_invoice_sent` | object | state != 'posted' or not is_being_sent and not invoice_pdf_report_id or move_type not in ('out_invoice', 'out_refund', 'in_invoice', 'in_refund') | - | - | account |
| Register Payment | `action_register_payment` | object | state != 'posted' or payment_state not in ('not_paid', 'partial') or move_type not in ('out_invoice', 'out_refund', 'in_invoice', 'in_refund', 'out_receipt', 'in_receipt') | account.group_account_invoice | - | account |
| Preview | `preview_invoice` | object | move_type not in ('out_invoice', 'out_refund') or state == 'cancel' | - | - | account |
| Reverse Entry | `%(action_view_account_move_reversal)d` | action | move_type != 'entry' or state != 'posted' or payment_state == 'reversed' | account.group_account_invoice | - | account |
| Credit Note | `action_reverse` | object | move_type not in ('out_invoice', 'in_invoice') or state != 'posted' | account.group_account_invoice | - | account |
| Cancel Entry | `button_cancel` | object | not id or state != 'draft' or move_type != 'entry' | account.group_account_invoice | - | account |
| Cancel | `button_cancel` | object | not id or state != 'draft' or move_type == 'entry' | account.group_account_invoice | - | account |
| Reset to Draft | `button_draft` | object | not show_reset_to_draft_button | account.group_account_invoice | - | account |
| Request Cancel | `button_request_cancel` | object | state != 'posted' or show_reset_to_draft_button or not need_cancel_request | account.group_account_invoice | - | account |
| Set as Checked | `button_set_checked` | object | not to_check | account.group_account_invoice | - | account |
| one of those bills | `open_duplicated_ref_bill_view` | object | - | - | - | account |
| - | `action_activate_currency` | object | - | - | - | account |
| - | `action_activate_currency` | object | - | - | - | account |
| - | `action_open_business_doc` | object | move_type != 'entry' or not id or not payment_id | - | - | account |
| - | `open_reconcile_view` | object | move_type != 'entry' or not id or not has_reconciled_entries | - | - | account |
| - | `open_created_caba_entries` | object | not tax_cash_basis_created_move_ids | - | - | account |
| Update Taxes and Accounts | `action_update_fpos_values` | object | not show_update_fpos or state in ['cancel', 'posted'] | - | This will update all taxes and accounts based on the currently selected fiscal position. | account |
| Cut-Off | `action_automatic_entry` | object | account_internal_group not in ('income', 'expense') | - | - | account |
| - | `action_view_debit_notes` | object | debit_note_count == 0 | - | - | account_debit_note |
| Request EDI Cancellation | `button_cancel_posted_moves` | object | not edi_show_cancel_button | account.group_account_invoice | - | account_edi |
| Call off EDI Cancellation | `button_abandon_cancel_posted_posted_moves` | object | not edi_show_abandon_cancel_button | account.group_account_invoice | - | account_edi |
| Process now | `button_process_edi_web_services` | object | - | - | - | account_edi |
| Force Cancel | `button_force_cancel` | object | not edi_show_force_cancel_button | account.group_account_invoice | Are you sure you want to cancel this invoice without waiting for the EDI document to be canceled? | account_edi |
| ⇒ See errors | `%(account_edi.action_open_edi_documents)d` | action | edi_error_count == 1 | - | - | account_edi |
| Retry | `action_retry_edi_documents_error` | object | - | - | - | account_edi |
| ⇒ See errors | `%(account_edi.action_open_edi_documents)d` | action | edi_error_count == 1 | - | - | account_edi |
| ⇒ See errors | `%(account_edi.action_open_edi_documents)d` | action | edi_error_count == 1 | - | - | account_edi |
| Download | `action_export_xml` | object | not error or blocking_level == 'info' | base.group_no_one | - | account_edi |
| Capture Transaction | `payment_action_capture` | object | move_type not in ('out_invoice', 'out_refund', 'in_invoice', 'in_refund') or state != 'posted' or not authorized_transaction_ids | account.group_account_invoice | - | account_payment |
| Void Transaction | `payment_action_void` | object | move_type not in ('out_invoice', 'out_refund', 'in_invoice', 'in_refund') or state != 'posted' or not authorized_transaction_ids | account.group_account_invoice | Are you sure you want to void the authorized transaction? This action can't be undone. | account_payment |
| - | `action_view_payment_transactions` | object | not transaction_ids | account.group_account_invoice | - | account_payment |
| - | `spread_details` | object | spread_check != 'unlinked' | account.group_account_user,account.group_account_manager | - | account_spread_cost_revenue |
| - | `spread_details` | object | spread_check != 'linked' | account.group_account_user,account.group_account_manager | - | account_spread_cost_revenue |
| - | `spread_details` | object | spread_check != 'linked' | account.group_account_user,account.group_account_manager | - | account_spread_cost_revenue |
| - | `action_open_expense_report` | object | not expense_sheet_id | - | - | hr_expense |
| - | `action_view_source_purchase_orders` | object | purchase_order_count == 0 or move_type not in ('out_invoice', 'out_refund', 'in_invoice', 'in_refund', 'out_receipt', 'in_receipt') | purchase.group_purchase_user | - | purchase |
| Transfers | `action_view_transfer_moves` | object | transfer_moves_count <= 0 | - | - | xb_account_base |
| Journal Items | `action_open_move_line` | object | move_type != 'entry' or not id | - | - | xb_account_base |
| View Transfers | `action_view_account_transfer_allocation` | object | not transfer_to_allocation_ids and not transfer_from_allocation_ids | - | - | xb_account_base |
| - | `action_view_source_sale_orders` | object | sale_order_count == 0 or move_type not in ('out_invoice', 'out_refund', 'in_invoice', 'in_refund', 'out_receipt', 'in_receipt') | - | - | sale |
| - | `action_open_credit_note` | object | move_type not in ('out_invoice', 'out_refund', 'in_invoice', 'in_refund') or not id or credit_note_count <= 0 | - | - | xb_account |
| - | `action_open_origin_move` | object | move_type not in ('out_invoice', 'out_refund', 'in_invoice', 'in_refund') or not id or origin_move_count <= 0 | - | - | xb_account |
| Determine Counterpart Accounts | `action_create_ctp` | object | countered == 'yes' and state != 'draft' or move_type != 'entry' | account.group_account_user | - | xb_account |
| Remove Counterparts | `action_delete_counterpart` | object | countered_status == 'none' or move_type != 'entry' | account.group_account_user | Delete counterparts may make reports wrong. Please make sure to recreate them later. | xb_account_counterpart |
| Create Counterparts | `action_smart_create_counterpart` | object | countered_status == 'fully' or move_type != 'entry' | account.group_account_user | - | xb_account_counterpart |
| Landed Costs | `action_view_landed_costs` | object | not landed_costs_ids | - | - | stock_landed_costs |
| Create Landed Costs | `button_create_landed_costs` | object | not landed_costs_visible | account.group_account_invoice | - | stock_landed_costs |
| - | `update_analytic_distribution` | object | state != 'draft' | analytic.group_analytic_accounting | - | xb_account_analytic |
| Debit Note | `action_debit_note` | object | move_type not in ('out_invoice', 'in_invoice') or state != 'posted' or debit_origin_id | account.group_account_invoice | - | xb_account_debit_note |
| - | `action_open_requisition` | object | not requisition_id | - | - | xb_purchase_requisition |
| - | `action_view_purchase_bill_price_diff_report` | object | move_type not in ['in_invoice', 'in_refund', 'in_receipt'] or not price_diff_line_count | purchase.group_purchase_user,account.group_account_invoice | - | xb_purchase_stock |
| - | `action_invoice_sent` | - | - | - | - | account_invoice_pricelist |
| Update prices | `button_update_prices_from_pricelist` | object | not pricelist_id or state != 'draft' or move_type not in ['out_invoice', 'out_refund'] | product.group_product_pricelist | - | account_invoice_pricelist |
| - | `update_analytic_distribution` | object | state != 'draft' | analytic.group_analytic_accounting | - | el_global_analytic_distribution |
| View Assets | `action_view_account_assets` | object | not account_assets_count | xb_account_asset.group_asset_manager | - | xb_account_asset |
| Transfer Payable | `action_transfer_payable_receivable_btn` | object | state != 'posted' or payment_state not in ('not_paid', 'partial') or move_type not in ('in_invoice', 'in_refund', 'in_receipt') | account.group_account_invoice | - | xb_account_onbehalf_payment |
| Transfer Receivable | `action_transfer_payable_receivable_btn` | object | state != 'posted' or payment_state not in ('not_paid', 'partial') or move_type not in ('out_invoice', 'out_refund', 'out_receipt') | account.group_account_invoice | - | xb_account_onbehalf_payment |
| - | `action_register_payment` | - | - | - | - | xb_hr_employee_advance |
| Register Advance Payment | `action_register_advance_payment` | object | state != 'posted' or payment_state not in ('not_paid', 'partial') or move_type not in ('out_invoice', 'out_refund', 'in_invoice', 'in_refund', 'out_receipt', 'in_receipt') | account.group_account_invoice | - | xb_hr_employee_advance |
| - | `action_view_landed_costs` | object | not landed_costs_ids or state not in 'posted' | - | - | xb_purchase_landed_cost |
| - | `action_view_pickings` | object | picking_count == 0 | - | - | xb_stock_picking_invoice |
| - | `%(sale_timesheet.action_timesheet_from_invoice)d` | action | timesheet_count == 0 | hr_timesheet.group_hr_timesheet_user | - | sale_timesheet |
| - | `action_view_reimbursements` | object | reimbursement_count == 0 | - | - | xb_hr_expense_advance_opening |
| Request Payments | `action_create_move_payment_request` | object | move_type not in ['in_invoice', 'out_refund', 'in_receipt'] or state == 'cancel' or expense_sheet_id or amount_residual == 0 | - | - | xb_workflow_request |
| - | `action_view_workflow_request` | object | workflow_request_count == 0 | - | - | xb_workflow_request |
| Request Payments | `action_create_move_payment_request` | object | context.get('default_move_type') not in ['in_invoice', 'out_refund', 'in_receipt'] | - | - | xb_workflow_request |
| - | `action_view_job_cost_lines` | object | - | - | - | xb_job_costing_management |
| - | `action_view_related_ipc` | object | move_type != 'in_invoice' or related_ipc_count == 0 | - | - | xb_job_costing_management_foreign_trade |
| one of those payments | `open_duplicated_ref_bill_view` | object | not duplicated_payment_ref_ids or not id | - | - | xb_account_unique_ref |
| one of those expenses | `open_duplicated_ref_bill_view` | object | not duplicated_expense_ref_ids or not id | - | - | xb_account_unique_ref |
| Add Vietnamese Invoice Line Description | `action_l10n_vn_edi_prepend_vietnamese_description_to_invoice_lines` | object | edi_state not in (False, 'to_send') or not einvoice_provider or state != 'draft' or move_type not in ('out_invoice', 'out_refund', 'out_receipt') | account.group_account_invoice | This action will prepend sale description in Vietnamese of the products to the corresponding invoice lines' label.       Please note that this will not check duplication. So, don't do it multiple time | l10n_vn_xb_edi |
| Download | `action_get_l10n_vn_edi_converted_files` | object | l10n_vn_edi_converted_file or edi_state == 'cancelled' | account.group_account_invoice | - | l10n_vn_xb_edi |
| Re-Download | `action_get_l10n_vn_edi_converted_files` | object | not l10n_vn_edi_converted_file | account.group_account_invoice | - | l10n_vn_xb_edi |
| Download | `action_get_l10n_vn_edi_representation_files` | object | l10n_vn_edi_representation_pdf | account.group_account_invoice | - | l10n_vn_xb_edi |
| Re-Download | `action_get_l10n_vn_edi_representation_files` | object | not l10n_vn_edi_representation_pdf | account.group_account_invoice | - | l10n_vn_xb_edi |
| - | `action_open_sinvoice_replace_invoices` | object | sinvoice_replace_count == 0 | - | - | l10n_vn_xb_accounting_sinvoice |
| Sync Status | `action_sync_sinvoice_tax_status` | object | state != 'posted' or edi_state != 'sent' | account.group_account_invoice | - | l10n_vn_xb_accounting_sinvoice |
| Cancel | `action_sinvoice_cancel` | object | not id or state != 'posted' or einvoice_provider != 'sinvoice' or sinvoice_tax_status not in ['invoice_no_code_dis_approved', 'invoice_has_code_dis_approved', 'invoice_need_check', 'invoice_no_code_ne | account.group_account_invoice | - | l10n_vn_xb_accounting_sinvoice |
| Preview Draft S-invoice | `button_preview_draft_sinvoice` | object | einvoice_provider != 'sinvoice' or edi_state not in (False, 'to_send') | account.group_account_invoice | - | l10n_vn_xb_accounting_sinvoice |
| Set S-Invoice as Paid | `action_l10n_vn_edi_sinvoice_set_paid` | object | not sinvoice_show_paid_button or sinvoice_state != 'not_paid' | account.group_account_invoice | - | l10n_vn_xb_accounting_sinvoice |
| Set S-Invoice as Unpaid | `action_l10n_vn_edi_sinvoice_set_unpaid` | object | not sinvoice_show_paid_button or sinvoice_state != 'paid' | account.group_account_invoice | - | l10n_vn_xb_accounting_sinvoice |
| Replace Invoice | `action_edi_replace_invoice` | object | move_type != 'out_invoice' or state != 'posted' or edi_state != 'sent' | account.group_account_invoice | - | l10n_vn_xb_accounting_sinvoice |
| Credit Note Information | `action_sinvoice_credit_note_information` | object | move_type != 'out_invoice' or state != 'posted' or edi_state != 'sent' | account.group_account_invoice | - | l10n_vn_xb_accounting_sinvoice |
| Sync Lines | `action_sync_lines_for_credit_note_information` | object | - | - | - | l10n_vn_xb_accounting_sinvoice |
| Replace Invoice | `action_edi_replace_invoice` | object | move_type != 'out_invoice' or state != 'posted' or edi_state != 'sent' | account.group_account_invoice | - | hotfix_sinvoice_replace_invoice |
| - | `action_open_sinvoice_replace_invoices` | object | sinvoice_replace_count == 0 | - | - | hotfix_sinvoice_replace_invoice |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_post`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4281 | Không | - | - | - | - | - | - | - |
| 2 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_move.py:7 | Có | 1/6 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_inter_company_invoice | Tùy chỉnh Xboss | models/account_move.py:23 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 4 | sale | Chuẩn Odoo | models/account_move.py:64 | Có | 0/7 | - | - | - | - | - | - |
| 5 | xb_account | Tùy chỉnh Xboss | models/account_move.py:264 | Có | 4/0 | - | - | - | - | You are not allowed to change the liquidity account to a different account than the one configured in the journal. Please contact the administrator for assistance. | ghi đè chuẩn; gọi _check_group_balanced,action_create_ctp |
| 6 | xb_account_lock_date | Tùy chỉnh Xboss | models/account_move.py:22 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 7 | xb_purchase_requisition | Tùy chỉnh Xboss | models/account_move.py:16 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi js_assign_outstanding_line |
| 8 | cc1_parent_account | Tùy chỉnh Xboss | models/account_move.py:14 | Có | 1/0 | - | - | - | 1 | - | ghi đè chuẩn; gọi check_post_parent_account |
| 9 | sh_register_payment_so_po | Tùy chỉnh Xboss | models/account_move.py:10 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi js_assign_outstanding_line |
| 10 | xb_account_asset | Tùy chỉnh Xboss | models/account_move.py:43 | Có | 1/0 | - | - | - | 1 | The Invoice Date cannot be set before First/Last Depreciation Date! | ghi đè chuẩn |
| 11 | xb_parent_account | Tùy chỉnh Xboss | models/account_move.py:14 | Có | 1/0 | - | - | - | 1 | - | ghi đè chuẩn; gọi check_post_parent_account |
| 12 | cc1_frm | Tùy chỉnh Xboss | models/account_move.py:59 | Có | 1/1 | - | - | - | - | - | ghi đè chuẩn; gọi _check_in_invoice_due_date_required |
| 13 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_move.py:9 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |
| 14 | xb_stock_asset | Tùy chỉnh Xboss | models/account_move.py:8 | Có | 0/3 | date, move_line_ids | - | - | 1 | - | ghi đè chuẩn |
| 15 | sale_timesheet | Chuẩn Odoo | models/account_move.py:90 | Có | 0/4 | timesheet_invoice_id | - | - | 1 | - | - |
| 16 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_move.py:10 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 17 | xb_account_ipc | Tùy chỉnh Xboss | models/account_move.py:7 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 18 | xb_job_costing_management_foreign_trade | Tùy chỉnh Xboss | models/account_move.py:26 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 19 | cc1_approval | Tùy chỉnh Xboss | models/account_move.py:78 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 20 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/account_move.py:20 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 21 | hotfix_jva_1 | Tùy chỉnh Xboss | models/account_move.py:7 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 22 | xb_purchase_warning_date | Tùy chỉnh Xboss | models/account_move.py:9 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 23 | xb_sale_warning_date | Tùy chỉnh Xboss | models/account_move.py:9 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 24 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:382 | Có | 1/1 | - | - | - | - | - | ghi đè chuẩn; gọi _load_sinvoice_origin_move |
| 25 | xb_purchase_cost_tracking | Tùy chỉnh Xboss | models/account_move.py:9 | Có | 0/2 | - | - | - | - | The accounting date must be after the receipt date. Please review the receipt date before posting the vendor bill.  Vendor Bill: %(bill_name)s Accounting Date: %(accounting_date)s Earliest Receipt Dat | ghi đè chuẩn |
| 26 | hotfix_l10n_vn_xb_accounting_sinvoice_8 | Tùy chỉnh Xboss | models/account_move.py:22 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn; gọi _load_sinvoice_origin_move |
| 27 | hotfix_sinvoice_replace_invoice | Tùy chỉnh Xboss | models/account_move.py:78 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_post`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3927 | Không | - | auto_post, date, invoice_date, partner_bank_id, partner_id, posted_before, state | - | - | 1 | You don't have the access rights to post an invoice.; You cannot post an entry with an archived analytic account: %s; The current total is %s but the expected total is %s. In order to post the invoice | ref base.user_root; activity_schedule,message_post; gọi _affect_tax_report,_get_accounting_date,_get_violated_lock_dates,is_invoice |
| 2 | account_edi | Chuẩn Odoo | models/account_move.py:248 | Có | 0/6 | attachment_id, state | tạo account.edi.document | - | 1 | Invalid invoice configuration:  %s | ref account_edi.ir_cron_edi_network |
| 3 | account_move_name_sequence | Tùy chỉnh Xboss | models/account_move.py:87 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |
| 4 | stock_account | Chuẩn Odoo | models/account_move.py:40 | Có | 0/4 | - | tạo account.move.line | - | - | - | gọi _stock_account_prepare_anglo_saxon_out_lines_vals |
| 5 | purchase_stock | Chuẩn Odoo | models/account_invoice.py:117 | Có | 6/4 | description, standard_price | tạo account.move.line | - | 4 | - | gọi _stock_account_anglo_saxon_reconcile_valuation,_stock_account_prepare_anglo_saxon_in_lines_vals |
| 6 | sale | Chuẩn Odoo | models/account_move.py:96 | Có | 0/2 | - | - | - | - | - | gọi is_invoice |
| 7 | xb_account | Tùy chỉnh Xboss | models/account_move.py:283 | Có | 6/2 | - | - | - | - | Unable to determine counterpart account | ghi đè chuẩn; gọi _apply_group_in_journal_items,_check_create_counterpart_entries,_check_group_balanced,_check_invoice_line_only_one_vat_tax,action_create_ctp |
| 8 | stock_landed_costs | Chuẩn Odoo | models/account_move.py:50 | Có | 0/2 | - | - | - | 1 | - | - |
| 9 | xb_hr_expense | Tùy chỉnh Xboss | models/account_move.py:71 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _exclude_aml_from_expense_sheet_auto_reconcile,_skip_expense_sheet_auto_reconcile |
| 10 | xb_purchase_stock | Tùy chỉnh Xboss | models/account_move.py:128 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; activity_feedback |
| 11 | xb_account_asset | Tùy chỉnh Xboss | models/account_move.py:83 | Có | 1/5 | - | - | - | 5 | The accounting date cannot be set before the first accounting date! | ghi đè chuẩn |
| 12 | xb_foreign_trade_import | Tùy chỉnh Xboss | models/account_move.py:20 | Có | 0/3 | - | - | - | 1 | - | ghi đè chuẩn |
| 13 | xb_stock_asset | Tùy chỉnh Xboss | models/account_move.py:30 | Có | 2/2 | date, move_line_ids | - | - | 2 | The date cannot be set before purchase date/stock input date! | ghi đè chuẩn |
| 14 | xb_stock_asset_equipment | Tùy chỉnh Xboss | models/account_move.py:7 | Có | 0/3 | - | - | - | 2 | - | ghi đè chuẩn |
| 15 | xb_account_asset_tool | Tùy chỉnh Xboss | models/account_move.py:9 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 16 | xb_account_unique_ref | Tùy chỉnh Xboss | models/account_move.py:83 | Có | 3/0 | - | - | - | - | The Bill Reference must be unique within the current fiscal year. Please verify it before posting. | ghi đè chuẩn; gọi _check_unique_ref |
| 17 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:244 | Có | 2/0 | posted_user_id | - | - | - | The Invoice Date is required to validate this document. | ghi đè chuẩn; gọi is_invoice |

### `button_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4314 | Không | - | state | - | - | - | Only posted/cancelled journal entries can be reset to draft.; You can't reset to draft those journal entries. You need to request a cancellation instead. | gọi _check_draftable |
| 2 | account_edi | Chuẩn Odoo | models/account_move.py:306 | Có | 1/3 | blocking_level, error | - | - | - | You can't edit the following journal entry %s because an electronic document has already been sent. Please use the 'Request EDI Cancellation' button instead. | gọi _edi_allow_button_draft |
| 3 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_move.py:35 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 4 | stock_account | Chuẩn Odoo | models/account_move.py:58 | Có | 0/2 | - | - | - | - | - | - |
| 5 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move.py:10 | Có | 2/0 | - | - | - | - | You can't change the state of journal entry %s, as it has been reconciliation with bank statement line %s. To make adjustments, you need to revert reconciliation first. | ghi đè chuẩn |
| 6 | sale | Chuẩn Odoo | models/account_move.py:80 | Có | 0/2 | - | - | - | - | - | - |
| 7 | xb_account | Tùy chỉnh Xboss | models/account_move.py:465 | Có | 2/0 | line_group | - | - | - | Cannot change legacy invoice to draft state. (%s) | ghi đè chuẩn |
| 8 | xb_hr_expense | Tùy chỉnh Xboss | models/account_move.py:51 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |
| 9 | xb_loan_management | Tùy chỉnh Xboss | models/account_move.py:28 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn; gọi action_re_confirm_interest_lines |
| 10 | sale_expense | Chuẩn Odoo | models/account_move_line.py:54 | Có | 0/2 | - | - | - | - | - | - |
| 11 | xb_account_asset | Tùy chỉnh Xboss | models/account_move.py:63 | Có | 0/3 | state | - | - | 2 | - | ghi đè chuẩn; message_post |
| 12 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/account_move.py:8 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn; gọi _validate_advance_reconcile_line |
| 13 | xb_foreign_trade_import | Tùy chỉnh Xboss | models/account_move.py:13 | Có | 2/0 | - | - | - | 1 | - | ghi đè chuẩn |
| 14 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:344 | Có | 1/0 | - | - | - | 1 | You cannot reset to draft an invoice that has been replaced. | ghi đè chuẩn |
| 15 | hotfix_sinvoice_replace_invoice | Tùy chỉnh Xboss | models/account_move.py:65 | Có | 1/0 | - | - | - | 1 | You cannot reset to draft an invoice that has been replaced. | ghi đè chuẩn |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2544 | Có | 5/2 | name, inalterable_hash, secure_sequence_number, tax_totals | - | - | - | You cannot edit the following fields due to restrict mode being activated on the journal: %s.; You cannot overwrite the values ensuring the inalterability of the accounting.; You cannot edit the journ | gọi _check_balanced,_check_fiscalyear_lock_date,_get_integrity_hash_fields,_get_new_hash,_get_protected_vals,_sanitize_vals |
| 2 | purchase | Chuẩn Odoo | models/account_invoice.py:151 | Có | 1/2 | - | - | - | - | - | message_post |
| 3 | xb_account_accountant | Tùy chỉnh Xboss | models/account_move.py:17 | Có | 1/0 | post_date | - | - | - | - | ghi đè chuẩn |
| 4 | xb_account | Tùy chỉnh Xboss | models/account_move.py:478 | Có | 2/2 | - | - | - | - | Down Payment Invoice/Bill must have down payment line and vice versa. | ghi đè chuẩn |
| 5 | xb_purchase_receipt | Tùy chỉnh Xboss | models/account_move.py:7 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 6 | xb_account_lock_date | Tùy chỉnh Xboss | models/account_move.py:36 | Có | 0/5 | - | - | - | - | - | ghi đè chuẩn; gọi _field_will_change |
| 7 | xb_account_ipc | Tùy chỉnh Xboss | models/account_move.py:37 | Có | 0/2 | - | tạo ipc.select.existed.invoice.wizard | - | - | - | ghi đè chuẩn |
| 8 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_move.py:30 | Có | 2/2 | - | - | - | - | - | ghi đè chuẩn; gọi _check_sheet_lock_ref_amount |
| 9 | xb_account_expense_tax_nosync | Tùy chỉnh Xboss | models/account_move.py:66 | Có | 0/7 | - | - | - | - | - | ghi đè chuẩn; gọi _expense_vals_trigger_tax_sync |
| 10 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/account_move.py:7 | Có | 0/8 | move_id | - | - | 1 | - | ghi đè chuẩn |

### `button_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4369 | Không | - | auto_post, state | - | - | - | Only draft journal entries can be cancelled. | gọi write |
| 2 | account_edi | Chuẩn Odoo | models/account_move.py:290 | Có | 0/5 | blocking_level, error, state | - | - | - | - | ref account_edi.ir_cron_edi_network |
| 3 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_move.py:21 | Có | 7/1 | - | - | - | - | Cannot cancel the invoice because there are posted spread moves. | ghi đè chuẩn |
| 4 | stock_account | Chuẩn Odoo | models/account_move.py:66 | Có | 0/2 | - | - | - | - | - | - |
| 5 | xb_inter_company_invoice | Tùy chỉnh Xboss | models/account_move.py:15 | Có | 1/0 | - | - | - | 1 | - | ghi đè chuẩn; message_post |
| 6 | sale | Chuẩn Odoo | models/account_move.py:88 | Có | 0/2 | - | - | - | - | - | - |
| 7 | xb_purchase_stock | Tùy chỉnh Xboss | models/account_move.py:133 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn; activity_unlink |
| 8 | xb_account_asset | Tùy chỉnh Xboss | models/account_move.py:74 | Có | 2/0 | - | ghi account.asset.asset | - | 2 | - | ghi đè chuẩn |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2644 | Có | 2/0 | - | - | - | - | - | - |
| 2 | sale | Chuẩn Odoo | models/account_move.py:25 | Có | 1/2 | - | - | - | - | - | - |
| 3 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move.py:31 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |
| 4 | xb_loan_management | Tùy chỉnh Xboss | models/account_move.py:20 | Có | 2/3 | - | - | - | - | - | ghi đè chuẩn |
| 5 | xb_account_asset | Tùy chỉnh Xboss | models/account_move.py:106 | Có | 3/3 | disposal, state | - | - | 3 | - | ghi đè chuẩn; message_post |
| 6 | xb_sale_subscription | Tùy chỉnh Xboss | models/account_move.py:21 | Có | 2/2 | - | tạo mail.activity | - | - | - | ghi đè chuẩn; gọi _prepare_schedule_activity_for_order_of_invoice |
| 7 | xb_stock_asset | Tùy chỉnh Xboss | models/account_move.py:64 | Có | 2/0 | - | - | - | 1 | - | ghi đè chuẩn |

### `update_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic | Tùy chỉnh Xboss | models/account_move.py:8 | Không | - | analytic_distribution | - | - | - | - | - |
| 2 | el_global_analytic_distribution | Tùy chỉnh Xboss | models/account_move.py:32 | Không | - | - | - | - | - | - | **ghi đè không super** |
| 3 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_move.py:16 | Không | - | analytic_distribution | - | - | - | - | **ghi đè không super**; gọi _check_entries_update_analytic_line_total |
| 4 | hotfix_l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:7 | Không | - | analytic_distribution | - | - | - | - | **ghi đè không super** |
| 5 | hotfix_l10n_vn_xb_edi2 | Tùy chỉnh Xboss | models/account_move.py:7 | Không | - | analytic_distribution | - | - | - | - | **ghi đè không super** |
| 6 | hotfix_l10n_vn_xb_edi3 | Tùy chỉnh Xboss | models/account_move.py:7 | Không | - | analytic_distribution | - | - | - | - | **ghi đè không super** |

### `_compute_needed_terms`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1105 | Không | - | needed_terms, needed_terms_dirty | - | - | - | - | - |
| 2 | hr_expense | Chuẩn Odoo | models/account_move.py:57 | Có | 0/1 | needed_terms | - | - | - | - | - |
| 3 | xb_account | Tùy chỉnh Xboss | models/account_move.py:194 | Có | 0/1 | needed_terms | - | - | - | - | ghi đè chuẩn; gọi _align_needed_term_keys |
| 4 | hotfix_account_21 | Tùy chỉnh Xboss | models/account_move.py:52 | Có | 0/1 | needed_terms | - | - | - | - | ghi đè chuẩn; gọi _align_needed_term_keys |
| 5 | xb_hr_expense | Tùy chỉnh Xboss | models/account_move.py:23 | Có | 0/1 | needed_terms | - | - | - | - | ghi đè chuẩn |

### `_invoice_paid_hook`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5175 | Không | - | - | - | - | - | - | - |
| 2 | sale | Chuẩn Odoo | models/account_move.py:109 | Có | 0/4 | - | - | - | - | - | message_post; gọi is_invoice |
| 3 | xb_loan_management | Tùy chỉnh Xboss | models/account_move.py:7 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn |
| 4 | xb_sale_subscription | Tùy chỉnh Xboss | models/account_move.py:62 | Có | 0/5 | - | - | - | - | - | ghi đè chuẩn |
| 5 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:251 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi action_l10n_vn_edi_sinvoice_set_paid |

### `_reverse_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3856 | Không | - | line_ids, move_type, partner_id, reversed_entry_id | - | - | - | - | - |
| 2 | hr_expense | Chuẩn Odoo | models/account_move.py:78 | Có | 2/0 | expense_sheet_id, ref | - | - | - | - | - |
| 3 | sale | Chuẩn Odoo | models/account_move.py:52 | Có | 2/0 | campaign_id, medium_id, source_id | - | - | - | - | - |
| 4 | xb_refund_account | Tùy chỉnh Xboss | models/account_move.py:7 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 5 | sale_expense | Chuẩn Odoo | models/account_move_line.py:49 | Có | 1/1 | - | - | - | - | - | - |

### `_compute_payment_reference`
Decorator: `api.depends('description')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:680 | Không | - | payment_reference | - | - | - | - | gọi _get_invoice_computed_reference,_inverse_payment_reference |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_move.py:67 | Có | 1/1 | payment_reference | - | - | - | - | ghi đè chuẩn |
| 3 | hotfix_account_5 | Tùy chỉnh Xboss | models/account_move.py:8 | Có | 1/1 | payment_reference | - | - | - | - | ghi đè chuẩn |
| 4 | hotfix_account_7 | Tùy chỉnh Xboss | models/account_move.py:14 | Có | 1/1 | payment_reference | - | - | - | - | ghi đè chuẩn |

### `_compute_payments_widget_to_reconcile_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1168 | Không | - | invoice_has_outstanding, invoice_outstanding_credits_debits_widget | - | - | - | - | gọi is_inbound,is_invoice |
| 2 | xb_account_payment | Tùy chỉnh Xboss | models/account_move.py:12 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn; gọi _enrich_payments_widget |
| 3 | hotfix_xb_account_payment_2 | Tùy chỉnh Xboss | models/account_move.py:11 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn; gọi _enrich_payments_widget |
| 4 | xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | models/account_move.py:41 | Có | 0/1 | invoice_outstanding_credits_debits_widget | - | - | - | - | ghi đè chuẩn; gọi _get_manual_currency_rate |

### `_creation_message`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5064 | Có | 0/1 | - | - | - | - | - | gọi is_invoice |
| 2 | hr_expense | Chuẩn Odoo | models/account_move.py:51 | Có | 1/0 | - | - | - | - | - | - |
| 3 | xb_account | Tùy chỉnh Xboss | models/account_move.py:858 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |
| 4 | xb_account_debit_note | Tùy chỉnh Xboss | models/account_move.py:47 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |

### `_get_mail_thread_data_attachments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5098 | Có | 0/1 | - | - | - | - | - | - |
| 2 | hotfix_account_move_requirement_chatter | Tùy chỉnh Xboss | models/account_move.py:7 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_sale_account_request | Tùy chỉnh Xboss | models/account_move.py:38 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 4 | hotfix_l10n_vn_xb_edi6 | Tùy chỉnh Xboss | models/account_move.py:7 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn |

### `_sync_dynamic_line`
Decorator: `contextmanager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2242 | Không | - | key | tạo account.move.line; ghi account.move.line | - | - | - | gọi write |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_move.py:708 | Không | - | key | tạo account.move.line | - | - | - | **ghi đè không super**; ghi đè chuẩn; gọi _sync_dynamic_line_changed_vals,_sync_dynamic_line_needed,write |
| 3 | hotfix_account_21 | Tùy chỉnh Xboss | models/account_move.py:67 | Không | - | key | tạo account.move.line | - | - | - | **ghi đè không super**; ghi đè chuẩn; gọi _sync_dynamic_line_changed_vals,_sync_dynamic_line_needed,write |
| 4 | hrr4_frm | Tùy chỉnh Xboss | models/account_move.py:22 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn; gọi _hrr4_apply_entry_line_description |

### `_auto_init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:629 | Có | 0/4 | - | - | 4 | - | - | - |
| 2 | hotfix_account_move_unique_name_company | Tùy chỉnh Xboss | models/account_move.py:13 | Có | 0/1 | - | - | 1 | - | - | ghi đè chuẩn |
| 3 | xb_account | Tùy chỉnh Xboss | models/account_move.py:25 | Có | 0/1 | - | - | 1 | - | - | ghi đè chuẩn |

### `_compute_incoterm_location`
Decorator: `api.depends('line_ids.sale_line_ids.order_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1701 | Không | - | - | - | - | - | - | - |
| 2 | purchase_stock | Chuẩn Odoo | models/account_invoice.py:164 | Có | 0/1 | incoterm_location | - | - | - | - | - |
| 3 | sale_stock | Chuẩn Odoo | models/account_move.py:129 | Có | 0/1 | incoterm_location | - | - | - | - | - |

### `_compute_is_late_payment`
Decorator: `api.depends('currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_reports_tt89 | Tùy chỉnh Xboss | models/account_move.py:15 | Không | - | is_late_payment | - | - | - | - | gọi _get_reconciled_amls |
| 2 | hotfix_l10n_vn_xb_account_reports_tt89_7 | Tùy chỉnh Xboss | models/account_move.py:15 | Không | - | is_late_payment | - | - | - | - | gọi _get_reconciled_amls |
| 3 | hotfix_l10n_vn_xb_account_reports_tt89_9 | Tùy chỉnh Xboss | models/account_move.py:25 | Không | - | is_late_payment | - | - | - | - | - |

### `_compute_payments_widget_reconciled_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1232 | Không | - | invoice_payments_widget | - | - | 1 | - | gọi is_invoice |
| 2 | xb_account_payment | Tùy chỉnh Xboss | models/account_move.py:16 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn; gọi _enrich_payments_widget |
| 3 | hotfix_xb_account_payment_2 | Tùy chỉnh Xboss | models/account_move.py:15 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn; gọi _enrich_payments_widget |

### `_compute_show_reset_to_draft_button`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1494 | Không | - | show_reset_to_draft_button | - | - | - | - | - |
| 2 | account_edi | Chuẩn Odoo | models/account_move.py:113 | Có | 0/1 | show_reset_to_draft_button | - | - | - | - | gọi _check_edi_documents_for_reset_to_draft |
| 3 | stock_account | Chuẩn Odoo | models/account_move.py:13 | Có | 0/1 | show_reset_to_draft_button | - | - | 1 | - | - |

### `_compute_sinvoice_adjustment_type`
Decorator: `api.depends('move_type', 'sinvoice_origin_move_id', 'sinvoice_origin_legal_number', 'sinvoice_origin_issue_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:145 | Không | - | sinvoice_adjustment_type | - | - | - | - | - |
| 2 | hotfix_l10n_vn_xb_accounting_sinvoice_8 | Tùy chỉnh Xboss | models/account_move.py:8 | Có | 1/0 | - | - | - | - | - | - |
| 3 | hotfix_sinvoice_replace_invoice | Tùy chỉnh Xboss | models/account_move.py:31 | Không | - | sinvoice_adjustment_type | - | - | - | - | - |

### `_get_protected_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2518 | Không | - | - | - | - | - | - | - |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_move.py:690 | Có | 1/1 | - | - | - | - | - | ghi đè chuẩn |
| 3 | sale_stock | Chuẩn Odoo | models/account_move.py:147 | Có | 0/3 | - | - | - | - | - | - |

### `_stock_account_get_last_step_stock_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/account_move.py:180 | Không | - | - | - | - | - | - | - |
| 2 | purchase_stock | Chuẩn Odoo | models/account_invoice.py:153 | Có | 0/3 | - | - | - | - | - | - |
| 3 | sale_stock | Chuẩn Odoo | models/account_move.py:14 | Có | 0/2 | - | - | - | - | - | - |

### `button_create_landed_costs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_landed_costs | Chuẩn Odoo | models/account_move.py:21 | Không | - | - | tạo stock.landed.cost | - | - | - | - |
| 2 | stock_landed_costs_analytic | Tùy chỉnh Xboss | models/account_move.py:7 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn; gọi _set_landed_cost_lines_analytic_distribution |
| 3 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/account_move.py:13 | Có | 0/6 | picking_ids | - | - | - | - | ghi đè chuẩn |

### `copy_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2460 | Có | 0/3 | line_ids, partner_id | - | - | - | - | - |
| 2 | stock_account | Chuẩn Odoo | models/account_move.py:27 | Có | 0/2 | - | - | - | - | - | - |
| 3 | xb_accounting_entry_report_flag | Tùy chỉnh Xboss | models/account_move.py:18 | Có | 2/0 | legal_report_off | - | - | 1 | - | ghi đè chuẩn |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2527 | Có | 2/1 | tax_totals | tạo ? | - | - | You cannot create a move already in the posted state. Please create a draft move and post it after. | gọi _check_balanced,_get_protected_vals,_sanitize_vals,_stolen_move,_sync_dynamic_lines |
| 2 | purchase | Chuẩn Odoo | models/account_invoice.py:137 | Có | 0/2 | - | tạo ? | - | - | - | message_post |
| 3 | xb_sale_account_request | Tùy chỉnh Xboss | models/account_move.py:9 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn; gọi _get_reference_document_from_source |

### `_action_invoice_ready_to_be_sent`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5144 | Không | - | - | - | - | - | - | - |
| 2 | sale | Chuẩn Odoo | models/account_move.py:121 | Có | 0/3 | - | - | - | - | - | ref sale.send_invoice_cron |

### `_align_needed_term_keys`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:153 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_account_21 | Tùy chỉnh Xboss | models/account_move.py:12 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_check_entries_update_analytic_line_total`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic | Tùy chỉnh Xboss | models/account_move.py:29 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_move.py:43 | Có | 1/0 | - | - | - | - | - | - |

### `_check_journal_move_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2015 | Không | - | - | - | - | - | Cannot create a purchase document in a non purchase journal; Cannot create a sale document in a non sale journal | gọi is_purchase_document,is_sale_document |
| 2 | hr_expense | Chuẩn Odoo | models/account_move.py:48 | Có | 0/0 | - | - | - | - | - | - |

### `_check_partner_draft_journal_entry`
Decorator: `api.constrains('entry_partner_id', 'move_type', 'line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_frm | Tùy chỉnh Xboss | models/account_move.py:107 | Không | - | - | - | - | - | The partner on the journal entry must be among the partners on the journal items. | - |
| 2 | hotfix_cc1_frm_3 | Tùy chỉnh Xboss | models/account_move.py:16 | Không | - | - | - | - | - | The partner on the journal entry must be among the partners on the journal items. | - |

### `_check_sheet_lock_ref_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_move.py:21 | Không | - | - | - | - | 3 | The journal entry amount does not match the Payment Request. Editing the outstanding balance is not allowed. | - |
| 2 | hotfix_account_17 | Tùy chỉnh Xboss | models/account_move.py:7 | Có | 2/0 | - | - | - | - | - | - |

### `_compute_account_asset_ids`
Decorator: `api.depends('line_ids.account_asset_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_move.py:21 | Không | - | account_asset_ids | - | - | - | - | - |
| 2 | hotfix_asset_related_bill | Tùy chỉnh Xboss | models/account_move.py:9 | Không | - | account_asset_ids | - | - | - | - | - |

### `_compute_all_sheet_ids`
Decorator: `api.depends('line_ids.hr_expense_ids', 'line_ids.apr_expense_ids', 'expense_sheet_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_approval_30 | Tùy chỉnh Xboss | models/account_move.py:12 | Không | - | all_sheet_ids | - | - | - | - | - |
| 2 | cc1_approval | Tùy chỉnh Xboss | models/account_move.py:12 | Không | - | all_sheet_ids | - | - | - | - | - |

### `_compute_allow_sync_zero_line`
Decorator: `api.depends('is_sinvoice_tax_adjustment')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:73 | Không | - | allow_sync_zero_line | - | - | - | - | - |
| 2 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:116 | Có | 2/0 | allow_sync_zero_line | - | - | - | - | - |

### `_compute_commercial_partner_id`
Decorator: `api.depends('partner_id', 'expense_sheet_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:871 | Không | - | commercial_partner_id | - | - | - | - | - |
| 2 | hr_expense | Chuẩn Odoo | models/account_move.py:16 | Có | 2/0 | commercial_partner_id | - | - | 1 | - | - |

### `_compute_currency_id`
Decorator: `api.depends('pricelist_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:932 | Không | - | currency_id | - | - | - | - | - |
| 2 | account_invoice_pricelist | Tùy chỉnh Xboss | models/account_move.py:46 | Có | 0/2 | currency_id | - | - | - | - | ghi đè chuẩn |

### `_compute_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:690 | Không | - | date | - | - | - | - | gọi _affect_tax_report,_get_accounting_date,is_sale_document |
| 2 | xb_hr_expense | Tùy chỉnh Xboss | models/account_move.py:18 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_delivery_date`
Decorator: `api.depends('line_ids.sale_line_ids.order_id.effective_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:923 | Không | - | - | - | - | - | - | - |
| 2 | sale_stock | Chuẩn Odoo | models/account_move.py:116 | Có | 0/1 | delivery_date | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends_context('is_ipc_context')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2651 | Không | - | - | - | - | - | - | gọi _get_move_display_name |
| 2 | xb_foreign_trade_import | Tùy chỉnh Xboss | models/account_move.py:29 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_duplicated_ref_ids`
Decorator: `api.depends('ref', 'serial_no', 'move_type', 'partner_id', 'invoice_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1613 | Không | - | duplicated_ref_ids | - | - | - | - | gọi _fetch_duplicate_supplier_reference |
| 2 | xb_account_unique_ref | Tùy chỉnh Xboss | models/account_move.py:28 | Không | - | display_warning_duplicate_ref, duplicated_expense_ref_ids, duplicated_payment_ref_ids, duplicated_ref_ids | - | - | - | - | ghi đè chuẩn |

### `_compute_field_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_lock_date | Tùy chỉnh Xboss | models/account_move.py:46 | Có | 1/0 | - | - | - | - | - | gọi _compute_with_lock_date_checks |
| 2 | hotfix_xb_account_lock_date_01 | Tùy chỉnh Xboss | models/account_move.py:10 | Có | 1/0 | - | - | - | - | - | gọi _compute_with_lock_date_checks |

### `_compute_invoice_date_due`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:915 | Không | - | invoice_date_due | - | - | - | - | - |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_move.py:131 | Không | - | invoice_date_due | - | - | - | - | ghi đè chuẩn; nuốt lỗi |

### `_compute_invoice_payment_term_id`
Decorator: `api.depends('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:904 | Không | - | invoice_payment_term_id | - | - | - | - | gọi is_purchase_document,is_sale_document |
| 2 | cc1_frm | Tùy chỉnh Xboss | models/account_move.py:39 | Có | 0/1 | invoice_payment_term_id | - | - | - | - | ghi đè chuẩn; gọi _get_default_vendor_bill_payment_term |

### `_compute_is_required_ref`
Decorator: `api.depends('account_einvoice_serial_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_unique_ref | Tùy chỉnh Xboss | models/account_move.py:16 | Không | - | is_required_ref | - | - | - | - | - |
| 2 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:257 | Có | 1/1 | - | - | - | - | - | - |

### `_compute_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:794 | Không | - | name | - | - | - | - | gọi _get_last_sequence,_inverse_name |
| 2 | account_move_name_sequence | Tùy chỉnh Xboss | models/account_move.py:91 | Không | - | - | - | - | - | - | ghi đè chuẩn; gọi _compute_name_by_sequence |

### `_compute_partner_credit`
Decorator: `api.depends('line_ids.sale_line_ids.order_id', 'currency_id', 'tax_totals', 'date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1545 | Không | - | partner_credit | - | - | - | - | - |
| 2 | sale | Chuẩn Odoo | models/account_move.py:190 | Có | 0/1 | partner_credit | - | - | - | - | - |

### `_compute_sinvoice_adjustment_invoice_type`
Decorator: `api.depends('sinvoice_adjustment_type', 'move_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:122 | Không | - | sinvoice_adjustment_invoice_type | - | - | - | - | - |
| 2 | hotfix_sinvoice_adjust_info | Tùy chỉnh Xboss | models/account_move.py:14 | Không | - | sinvoice_adjustment_invoice_type | - | - | - | - | - |

### `_compute_sinvoice_payment_method_name`
Decorator: `api.depends('sinvoice_payment_method')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:110 | Không | - | sinvoice_payment_method_name | - | - | - | - | - |
| 2 | hotfix_sinvoice_5 | Tùy chỉnh Xboss | models/account_move.py:21 | Không | - | sinvoice_payment_method_name | - | - | - | - | - |

### `_compute_sinvoice_replace_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:127 | Không | - | sinvoice_replace_count | - | - | - | - | - |
| 2 | hotfix_sinvoice_replace_invoice | Tùy chỉnh Xboss | models/account_move.py:21 | Không | - | sinvoice_replace_count | - | - | - | - | - |

### `_compute_sinvoice_replace_note`
Decorator: `api.depends('sinvoice_adjustment_note')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:132 | Không | - | sinvoice_replace_note | - | - | - | - | - |
| 2 | hotfix_sinvoice_replace_invoice | Tùy chỉnh Xboss | models/account_move.py:26 | Không | - | sinvoice_replace_note | - | - | - | - | - |

### `_compute_tax_totals`
Decorator: `api.depends_context('lang')`, `api.depends('invoice_line_ids.currency_rate', 'invoice_line_ids.tax_base_amount', 'invoice_line_ids.tax_line_id', 'invoice_line_ids.price_total', 'invoice_line_ids.price_subtotal', 'invoice_payment_term_id', 'partner_id', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1285 | Không | - | tax_totals | - | - | - | - | gọi is_invoice |
| 2 | xb_account_adjust | Tùy chỉnh Xboss | models/account_move.py:18 | Có | 1/1 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_type_name`
Decorator: `api.depends('move_type', 'debit_origin_id', 'move_label')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:850 | Không | - | type_name | - | - | - | - | - |
| 2 | xb_account_debit_note | Tùy chỉnh Xboss | models/account_move.py:40 | Có | 0/2 | type_name | - | - | - | - | ghi đè chuẩn |

### `_compute_with_lock_date_checks`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_lock_date | Tùy chỉnh Xboss | models/account_move.py:58 | Không | - | - | - | - | - | - | gọi _field_will_change |
| 2 | hotfix_xb_account_lock_date_01 | Tùy chỉnh Xboss | models/account_move.py:24 | Không | - | - | - | - | - | - | gọi _field_will_change |

### `_compute_workflow_request_count`
Decorator: `api.depends('line_ids.hr_expense_ids', 'line_ids.apr_expense_ids', 'custom_construction_ipc_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request | Tùy chỉnh Xboss | models/account_move.py:33 | Không | - | workflow_request_count | - | - | - | - | - |
| 2 | xb_workflow_request_ipc | Tùy chỉnh Xboss | models/account_move.py:19 | Không | - | workflow_request_count | - | - | - | - | - |

### `_creation_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5041 | Có | 0/0 | - | - | - | - | - | ref account.mt_invoice_created |
| 2 | xb_account_debit_note | Tùy chỉnh Xboss | models/account_move.py:56 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |

### `_enrich_payments_widget`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_payment | Tùy chỉnh Xboss | models/account_move.py:20 | Không | - | - | - | - | - | - | gọi _prepare_enriched_payments_widgets |
| 2 | hotfix_xb_account_payment_2 | Tùy chỉnh Xboss | models/account_move.py:19 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _prepare_enriched_payments_widgets |

### `_exclude_aml_from_expense_sheet_auto_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/account_move.py:68 | Không | - | - | - | - | - | - | - |
| 2 | cc1_approval | Tùy chỉnh Xboss | models/account_move.py:34 | Có | 0/5 | - | - | - | - | - | - |

### `_fetch_duplicate_supplier_reference`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1619 | Không | - | - | - | 1 | - | - | - |
| 2 | account_move_name_sequence | Tùy chỉnh Xboss | models/account_move.py:72 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |

### `_find_and_set_purchase_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4113 | Không | - | - | - | - | - | - | - |
| 2 | purchase | Chuẩn Odoo | models/account_invoice.py:403 | Không | - | invoice_line_ids | tạo ? | - | - | - | **ghi đè không super**; gọi _get_edi_creation,_match_purchase_orders,_set_purchase_orders |

### `_generate_inter_comp_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_invoice | Tùy chỉnh Xboss | models/account_move.py:35 | Không | - | inter_comp_invoice_id, inter_comp_invoice_line_id, move_id | tạo ?; tạo ? | - | 7 | Inter company user of company %s doesn't have enough access rights | gọi _get_inter_company,write |
| 2 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/account_move.py:7 | Có | 1/2 | - | - | - | 2 | - | - |

### `_get_all_reconciled_invoice_partials`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3732 | Không | - | - | - | 2 | - | - | - |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_move.py:447 | Có | 0/4 | - | - | - | - | - | ghi đè chuẩn |

### `_get_anglo_saxon_price_ctx`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/account_move.py:174 | Không | - | - | - | - | - | - | - |
| 2 | sale_stock | Chuẩn Odoo | models/account_move.py:138 | Có | 0/3 | - | - | - | - | - | - |

### `_get_condition_check_reference`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_frm | Tùy chỉnh Xboss | models/account_move.py:23 | Không | - | - | - | - | - | - | - |
| 2 | cc1_approval | Tùy chỉnh Xboss | models/account_move.py:16 | Có | 1/0 | - | - | - | - | - | - |

### `_get_debit_note_origin`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5214 | Không | - | - | - | - | - | - | - |
| 2 | account_debit_note | Chuẩn Odoo | models/account_move.py:36 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_invoice_legal_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4767 | Không | - | - | - | - | - | - | gọi _get_invoice_proforma_pdf_report_filename |
| 2 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:181 | Có | 1/1 | - | - | - | - | - | ghi đè chuẩn |

### `_get_invoiced_lot_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/account_move.py:252 | Không | - | - | - | - | - | - | - |
| 2 | sale_stock | Chuẩn Odoo | models/account_move.py:31 | Có | 1/16 | - | - | - | 1 | - | - |

### `_get_lines_onchange_currency`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5178 | Không | - | - | - | - | - | - | - |
| 2 | stock_account | Chuẩn Odoo | models/account_move.py:23 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_lock_date_message`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4670 | Không | - | - | - | - | - | - | gọi _get_accounting_date,_get_violated_lock_dates |
| 2 | xb_account_lock_date | Tùy chỉnh Xboss | models/account_move.py:11 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn; gọi _get_accounting_date,_get_violated_lock_dates |

### `_get_move_display_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3685 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_debit_note | Tùy chỉnh Xboss | models/account_move.py:33 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |

### `_get_outstanding_display_info`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_payment | Tùy chỉnh Xboss | models/account_move.py:121 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_account_payment_2 | Tùy chỉnh Xboss | models/account_move.py:120 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_partner_credit_warning_exclude_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1522 | Không | - | - | - | - | - | - | - |
| 2 | sale | Chuẩn Odoo | models/account_move.py:169 | Có | 0/2 | - | - | - | - | - | gọi _get_sale_order_invoiced_amount |

### `_get_sinvoice_payment_method_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:390 | Không | - | - | - | - | - | E-Invoice Payment Method is invalid. | - |
| 2 | hotfix_sinvoice_5 | Tùy chỉnh Xboss | models/account_move.py:26 | Không | - | - | - | - | - | E-Invoice Payment Method is invalid. | **ghi đè không super** |

### `_get_unbalanced_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1972 | Không | - | - | - | 1 | - | - | - |
| 2 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_move.py:40 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_inverse_currency_id`
Decorator: `api.onchange('currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1779 | Không | - | - | - | - | - | - | - |
| 2 | cc1_frm | Tùy chỉnh Xboss | models/account_move.py:92 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |

### `_inverse_partner_id`
Decorator: `api.onchange('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1759 | Không | - | partner_id | - | - | - | - | - |
| 2 | cc1_frm | Tùy chỉnh Xboss | models/account_move.py:86 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_inverse_payment_reference`
Decorator: `api.onchange('payment_reference')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1797 | Không | - | - | - | - | - | - | - |
| 2 | hrr4_frm | Tùy chỉnh Xboss | models/account_move.py:9 | Không | - | - | - | - | - | - | ghi đè chuẩn |

### `_is_downpayment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5195 | Không | - | - | - | - | - | - | - |
| 2 | sale | Chuẩn Odoo | models/account_move.py:145 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_is_ready_to_be_sent`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5149 | Không | - | - | - | - | - | - | - |
| 2 | account_edi | Chuẩn Odoo | models/account_move.py:237 | Có | 0/3 | - | - | - | - | - | - |

### `_load_sinvoice_origin_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:406 | Không | - | debit_origin_id, reversed_entry_id, sinvoice_origin_move_id | - | - | 1 | - | _message_log |
| 2 | hotfix_l10n_vn_xb_accounting_sinvoice_8 | Tùy chỉnh Xboss | models/account_move.py:27 | Không | - | debit_origin_id, reversed_entry_id, sinvoice_origin_move_id | - | - | 1 | - | **ghi đè không super**; _message_log |

### `_message_set_main_attachment_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4796 | Có | 1/0 | - | - | - | - | - | - |
| 2 | account_edi | Chuẩn Odoo | models/account_move.py:365 | Có | 1/0 | - | - | - | - | - | - |

### `_onchange_journal_id`
Decorator: `api.onchange('journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1928 | Không | - | name | - | - | - | - | gọi _compute_name |
| 2 | account_move_name_sequence | Tùy chỉnh Xboss | models/account_move.py:82 | Không | - | name | - | - | - | - | ghi đè chuẩn; gọi _compute_name_by_sequence |

### `_onchange_partner_id`
Decorator: `api.onchange('partner_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1841 | Không | - | partner_id | - | - | - | - | ref account.action_account_config |
| 2 | purchase | Chuẩn Odoo | models/account_invoice.py:94 | Có | 0/3 | currency_id, journal_id | - | - | - | - | - |

### `_onchange_purchase_auto_complete`
Decorator: `api.onchange('purchase_vendor_bill_id', 'purchase_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/account_invoice.py:35 | Không | - | company_id, currency_id, invoice_line_ids, invoice_origin, invoice_vendor_bill_id, payment_reference, purchase_id, purchase_vendor_bill_id, ref | - | - | - | - | gọi _get_invoice_reference,_onchange_invoice_vendor_bill |
| 2 | xb_account_asset_purchase | Tùy chỉnh Xboss | models/account_move.py:8 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_prepare_enriched_payments_widgets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_payment | Tùy chỉnh Xboss | models/account_move.py:49 | Không | - | comment | - | - | - | - | gọi _prepare_outstanding_widget_extra_vals |
| 2 | hotfix_xb_account_payment_2 | Tùy chỉnh Xboss | models/account_move.py:48 | Không | - | comment | - | - | - | - | **ghi đè không super**; gọi _prepare_outstanding_widget_extra_vals |

### `_prepare_outstanding_widget_extra_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_payment | Tùy chỉnh Xboss | models/account_move.py:88 | Không | - | - | - | - | - | - | gọi _get_outstanding_display_info |
| 2 | hotfix_xb_account_payment_2 | Tùy chỉnh Xboss | models/account_move.py:87 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _get_outstanding_display_info |

### `_set_serial_no_ref`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:274 | Không | - | ref, serial_no | - | - | - | - | gọi _serial_no_with_year,manual_input_legal_number |
| 2 | hotfix_l10n_vn_xb_edi5 | Tùy chỉnh Xboss | models/account_move.py:22 | Không | - | ref, serial_no | - | - | - | - | **ghi đè không super**; gọi _serial_no_with_year_action,manual_input_legal_number |

### `_skip_expense_sheet_auto_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/account_move.py:65 | Không | - | - | - | - | - | - | - |
| 2 | cc1_approval | Tùy chỉnh Xboss | models/account_move.py:29 | Có | 1/0 | - | - | - | - | - | gọi _is_retention_recovery_entry |

### `_sync_dynamic_line_changed_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:241 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_account_21 | Tùy chỉnh Xboss | models/account_move.py:57 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_sync_unbalanced_lines`
Decorator: `contextmanager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2195 | Không | - | account_id, currency_id, move_id, name | tạo account.move.line | - | - | - | gọi _get_unbalanced_moves |
| 2 | hrr4_frm | Tùy chỉnh Xboss | models/account_move.py:30 | Không | - | account_id, currency_id, move_id, name | tạo account.move.line | - | - | - | **ghi đè không super**; ghi đè chuẩn; gọi _get_unbalanced_moves |

### `_synchronize_business_models`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2052 | Không | - | - | - | - | 1 | - | - |
| 2 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move.py:31 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |

### `_unlink_forbid_parts_of_chain`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2625 | Không | - | - | - | - | - | You cannot delete this entry, as it has already consumed a sequence number and is not the last one in the chain. You should probably revert it instead. | gọi check_move_sequence_chain |
| 2 | xb_account_base | Tùy chỉnh Xboss | models/account_move.py:47 | Có | 0/1 | - | - | - | - | You cannot delete this entry, as it has already consumed a sequence number and is not the last one in the chain. You should probably revert it instead. | ghi đè chuẩn; gọi check_move_sequence_chain |

### `action_cancel_by_replace_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:350 | Không | - | - | - | - | - | - | _message_log; gọi action_process_edi_web_services,button_cancel_posted_moves |
| 2 | hotfix_sinvoice_replace_invoice | Tùy chỉnh Xboss | models/account_move.py:71 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi action_process_edi_web_services,button_cancel_posted_moves |

### `action_edi_replace_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:321 | Không | - | - | - | - | - | You cannot replace an invoice that already has a credit note ! | - |
| 2 | hotfix_sinvoice_replace_invoice | Tùy chỉnh Xboss | models/account_move.py:42 | Không | - | - | - | - | - | You cannot replace an invoice that already has a credit note ! | **ghi đè không super** |

### `action_open_sinvoice_replace_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:333 | Không | - | create, delete | - | - | - | - | - |
| 2 | hotfix_sinvoice_replace_invoice | Tùy chỉnh Xboss | models/account_move.py:54 | Không | - | create, delete | - | - | - | - | **ghi đè không super** |

### `action_view_workflow_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request | Tùy chỉnh Xboss | models/account_move.py:38 | Không | - | - | - | - | - | - | - |
| 2 | xb_workflow_request_ipc | Tùy chỉnh Xboss | models/account_move.py:37 | Có | 0/5 | context, domain | - | - | - | - | gọi _get_expense_sheets |

### `button_cancel_posted_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:322 | Không | - | blocking_level, error, state | - | - | - | - | message_post; gọi _check_fiscalyear_lock_date |
| 2 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:289 | Có | 2/0 | - | - | - | - | To cancel E-invoice set cancel description and cancel date at VN E-invoice tab in invoices:  %s | ghi đè chuẩn; gọi _get_l10n_vn_einvoice_docs |

### `button_preview_draft_sinvoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:258 | Không | - | - | tạo ir.attachment | - | - | Something wrong when get S-invoice preview. Debugger information below:  %s | mở ir.actions.act_url; gọi _load_sinvoice_origin_move |
| 2 | hotfix_l10n_vn_xb_accounting_sinvoice_8 | Tùy chỉnh Xboss | models/account_move.py:17 | Có | 2/0 | - | - | - | - | - | gọi _load_sinvoice_origin_move |

### `check_post_parent_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_parent_account | Tùy chỉnh Xboss | models/account_move.py:9 | Không | - | - | - | - | - | You cannot post a transaction to a view only account. | - |
| 2 | xb_parent_account | Tùy chỉnh Xboss | models/account_move.py:9 | Không | - | - | - | - | - | You cannot post a transaction to a view only account. | **ghi đè không super** |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2477 | Có | 2/4 | - | - | - | - | - | _message_log |
| 2 | xb_bank_currency_rate | Tùy chỉnh Xboss | models/account_move.py:34 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `get_view`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:490 | Có | 0/3 | arch | - | - | - | - | - |
| 2 | hotfix_xb_approval_63 | Tùy chỉnh Xboss | models/account_move.py:11 | Có | 0/2 | arch | - | - | - | - | - |

### `is_sale_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4536 | Không | - | - | - | - | - | - | gọi get_sale_types |
| 2 | xb_hr_expense | Tùy chỉnh Xboss | models/account_move.py:45 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `js_assign_outstanding_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4290 | Không | - | - | - | - | - | - | - |
| 2 | account_payment_widget_amount | Tùy chỉnh Xboss | models/account_move_line.py:11 | Có | 1/1 | - | - | - | - | - | ghi đè chuẩn |

### `js_remove_outstanding_partial`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4301 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_move.py:12 | Có | 2/2 | analytic_distribution | - | - | - | - | ghi đè chuẩn |

### `manual_input_legal_number`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_legal_invoice_number | Tùy chỉnh Xboss | models/account_move.py:12 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:262 | Có | 1/0 | - | - | - | - | - | - |

### `onchange`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2655 | Có | 1/0 | - | - | - | - | - | - |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_move.py:838 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `open_duplicated_ref_bill_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4187 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_unique_ref | Tùy chỉnh Xboss | models/account_move.py:61 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `_affect_tax_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3682 | Không | - | - | - | - | - | - | - |

### `_apply_delta_recurring_entries`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3122 | Không | - | - | - | - | - | - | - |

### `_apply_group_in_journal_items`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:431 | Không | - | line_group | - | - | - | - | gọi write |

### `_auto_add_outstanding_credits`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:667 | Không | - | - | - | - | - | Not found outstanding line. | gọi js_assign_outstanding_line |

### `_autopost_draft_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4425 | Không | - | to_check | - | - | - | - | ref account.ir_cron_auto_post_draft_entry; message_post; gọi _post |

### `_build_credit_warning_message`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1549 | Không | - | - | - | - | - | - | - |

### `_can_be_unlinked`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3901 | Không | - | - | - | - | - | - | - |

### `_can_commit`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5233 | Không | - | - | - | - | - | - | - |

### `_can_force_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5157 | Không | - | - | - | - | - | - | - |

### `_cancel_origin_by_replace_on_tax_approved`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:369 | Không | - | - | - | - | - | - | - |

### `_check_and_decode_attachment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5012 | Không | - | - | - | - | - | - | message_post; gọi _extend_with_attachments,is_invoice |

### `_check_balanced`
Decorator: `contextmanager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1947 | Không | - | - | - | - | - | - | gọi _disable_recursion,_get_unbalanced_moves |

### `_check_create_counterpart_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:147 | Không | - | - | - | - | - | - | gọi is_invoice |

### `_check_currency`
Decorator: `api.constrains('pricelist_id', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_invoice_pricelist | Tùy chỉnh Xboss | models/account_move.py:21 | Không | - | - | - | - | - | Pricelist and Invoice need to use the same currency. | - |

### `_check_draftable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4326 | Không | - | - | - | 1 | - | You cannot reset to draft an exchange difference journal entry.; You cannot reset to draft a tax cash basis journal entry.; You cannot modify a posted entry of this journal because it is in strict mod | - |

### `_check_edi_documents_for_reset_to_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:101 | Không | - | - | - | - | - | - | - |

### `_check_fiscalyear_lock_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1996 | Không | - | - | - | - | - | - | - |

### `_check_format_reference`
Decorator: `api.constrains('ref')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_frm | Tùy chỉnh Xboss | models/account_move.py:28 | Không | - | - | - | - | - | Bill Number must be a number. | gọi _get_condition_check_reference |

### `_check_group_balanced`
Decorator: `contextmanager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:405 | Không | - | - | - | - | - | - | gọi _disable_recursion,_get_group_unbalanced_moves |

### `_check_in_invoice_due_date_required`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_frm | Tùy chỉnh Xboss | models/account_move.py:47 | Không | - | - | - | - | - | Due Date is required on vendor bills when Payment Terms is empty. | - |

### `_check_invoice_line_only_one_vat_tax`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:250 | Không | - | - | - | - | - | %(message)s %(errors)s | - |

### `_check_lock_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_lock_date | Tùy chỉnh Xboss | models/account_move.py:32 | Không | - | - | - | - | - | - | gọi _check_fiscalyear_lock_date |

### `_check_manual_currency_rate`
Decorator: `api.constrains('manual_currency_rate')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | models/account_move.py:26 | Không | - | - | - | - | - | Exchange Rate Field is required , Please fill that.; Exchange Rate Field is not valid, Please fill that with a positive value. | - |

### `_check_picking_ids`
Decorator: `api.constrains('picking_ids', 'partner_id', 'invoice_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_picking_invoice | Tùy chỉnh Xboss | models/account_move.py:20 | Không | - | - | - | - | - | %(move)s: transfers %(pickings)s belong to another partner than %(partner)s.; %(move)s: the invoice date %(date)s is before the done date of transfers %(pickings)s. | - |

### `_check_state`
Decorator: `api.constrains('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:73 | Không | - | - | - | - | - | You cannot change state of the invoice '%s' when it has been issued.You can instead cancel einvoice through button 'Request EDI cancellation' first and then set to draft and finally reissue it. | - |

### `_check_total_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3033 | Không | - | tax_totals | - | - | - | - | - |

### `_check_unique_ref`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_unique_ref | Tùy chỉnh Xboss | models/account_move.py:74 | Không | - | - | - | - | - | - | - |

### `_cleanup_write_orm_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4874 | Không | - | - | - | - | - | - | gọi _field_will_change |

### `_collect_tax_cash_basis_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2683 | Không | - | currency, is_fully_paid, total_amount_currency, total_balance, total_residual, total_residual_currency | - | - | - | - | - |

### `_compute_access_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1502 | Có | 0/1 | - | - | - | - | - | gọi is_invoice |

### `_compute_account_assets_count`
Decorator: `api.depends('account_asset_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_move.py:26 | Không | - | account_assets_count | - | - | - | - | - |

### `_compute_account_einvoice_serial_id`
Decorator: `api.depends('journal_id.account_einvoice_serial_id', 'state', 'company_id', 'invoice_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:86 | Không | - | account_einvoice_serial_id | - | - | - | - | - |

### `_compute_always_tax_exigible`
Decorator: `api.depends('line_ids.account_id.account_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:861 | Không | - | always_tax_exigible | - | - | - | - | gọi _collect_tax_cash_basis_values,is_invoice |

### `_compute_amount`
Decorator: `api.depends('line_ids.matched_debit_ids.debit_move_id.move_id.payment_id.is_matched', 'line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual', 'line_ids.matched_debit_ids.debit_move_id.move_id.line_ids.amount_residual_currency', 'line_ids.matched_credit_ids.credit_move_id.move_id.payment_id.is_matched', 'line_ids.matched_credit_ids.credit_move_id.move_id.line_ids.amount_residual', 'line_ids.matched_credit_ids.credit_move_id.move_id.line_ids.amount_residual_currency', 'line_ids.balance', 'line_ids.currency_id', 'line_ids.amount_currency', 'line_ids.amount_residual', 'line_ids.amount_residual_currency', 'line_ids.payment_id.state', 'line_ids.full_reconcile_id', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:965 | Không | - | amount_residual, amount_residual_signed, amount_tax, amount_tax_signed, amount_total, amount_total_in_currency_signed, amount_total_signed, amount_untaxed, amount_untaxed_signed | - | - | - | - | gọi is_invoice |

### `_compute_amount_invoice_deduct`
Decorator: `api.depends('line_ids.price_total', 'line_ids.balance', 'line_ids.currency_id', 'line_ids.amount_currency', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:119 | Không | - | amount_invoice_deduct, amount_invoice_deduct_currency | - | - | - | - | - |

### `_compute_amount_paid`
Decorator: `api.depends('transaction_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_move.py:33 | Không | - | amount_paid | - | - | - | - | - |

### `_compute_amount_total_paid`
Decorator: `api.depends('amount_total', 'amount_residual')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_frm | Tùy chỉnh Xboss | models/account_move.py:14 | Không | - | amount_total_paid | - | - | - | - | - |

### `_compute_amount_total_words`
Decorator: `api.depends('amount_total', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1677 | Không | - | amount_total_words | - | - | - | - | - |

### `_compute_analytic_account_ids`
Decorator: `api.depends('analytic_distribution')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | el_global_analytic_distribution | Tùy chỉnh Xboss | models/account_move.py:26 | Không | - | analytic_account_ids | - | - | - | - | - |

### `_compute_analytic_distribution`
Decorator: `api.depends('project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic | Tùy chỉnh Xboss | models/account_move.py:17 | Có | 0/1 | analytic_distribution | - | - | - | - | gọi _get_department_analytic_account |

### `_compute_authorized_transaction_ids`
Decorator: `api.depends('transaction_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_move.py:26 | Không | - | authorized_transaction_ids | - | - | - | - | - |

### `_compute_auto_post_until`
Decorator: `api.depends('auto_post')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:707 | Không | - | auto_post_until | - | - | - | - | - |

### `_compute_bank_partner_id`
Decorator: `api.depends('commercial_partner_id', 'company_id', 'move_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1454 | Không | - | bank_partner_id | - | - | - | - | gọi is_inbound |

### `_compute_company_id`
Decorator: `api.depends('journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:720 | Không | - | company_id | - | - | - | - | - |

### `_compute_countered`
Decorator: `api.depends('line_ids.countered')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:108 | Không | - | countered | - | - | - | - | - |

### `_compute_countered_status`
Decorator: `api.depends('line_ids', 'line_ids.countered_status')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move.py:62 | Không | - | countered_status | - | - | - | - | - |

### `_compute_credit_note_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:76 | Không | - | credit_note_count | - | - | - | - | - |

### `_compute_ctp_ids`
Decorator: `api.depends('line_ids.account_id', 'line_ids.partner_id', 'line_ids.balance')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move.py:37 | Không | - | ctp_ids | tạo ? | - | - | - | - |

### `_compute_debit_count`
Decorator: `api.depends('debit_note_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_debit_note | Chuẩn Odoo | models/account_move.py:15 | Không | - | debit_note_count | - | - | - | - | - |

### `_compute_direction_sign`
Decorator: `api.depends('move_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:943 | Không | - | direction_sign | - | - | - | - | - |

### `_compute_display_inactive_currency_warning`
Decorator: `api.depends('currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1470 | Không | - | display_inactive_currency_warning | - | - | - | - | - |

### `_compute_display_manufacturer`
Decorator: `api.depends('invoice_line_ids', 'invoice_line_ids.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_manufacturer | Tùy chỉnh Xboss | models/account.py:11 | Không | - | display_manufacturer | - | - | - | - | - |

### `_compute_display_qr_code`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1669 | Không | - | display_qr_code | - | - | - | - | - |

### `_compute_display_secondary_uom`
Decorator: `api.depends('invoice_line_ids', 'invoice_line_ids.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gt_secondary_uom | Tùy chỉnh Xboss | models/account.py:12 | Không | - | display_secondary_uom | - | - | - | - | - |

### `_compute_edi_error_count`
Decorator: `api.depends('edi_document_ids.error')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:63 | Không | - | edi_error_count | - | - | - | - | - |

### `_compute_edi_error_message`
Decorator: `api.depends('edi_error_count', 'edi_document_ids.error', 'edi_document_ids.blocking_level')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:68 | Không | - | edi_blocking_level, edi_error_message | - | - | - | - | - |

### `_compute_edi_show_abandon_cancel_button`
Decorator: `api.depends('edi_document_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:138 | Không | - | edi_show_abandon_cancel_button | - | - | 1 | - | - |

### `_compute_edi_show_cancel_button`
Decorator: `api.depends('edi_document_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:121 | Không | - | edi_show_cancel_button | - | - | - | - | - |

### `_compute_edi_show_force_cancel_button`
Decorator: `api.depends('edi_document_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:58 | Không | - | edi_show_force_cancel_button | - | - | - | - | gọi _can_force_cancel |

### `_compute_edi_state`
Decorator: `api.depends('edi_document_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:43 | Không | - | edi_state | - | - | - | - | - |

### `_compute_edi_web_services_to_process`
Decorator: `api.depends('edi_document_ids', 'edi_document_ids.state', 'edi_document_ids.blocking_level', 'edi_document_ids.edi_format_id', 'edi_document_ids.edi_format_id.name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:95 | Không | - | edi_web_services_to_process | - | - | - | - | - |

### `_compute_fiscal_position_id`
Decorator: `api.depends('partner_id', 'partner_shipping_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:885 | Không | - | fiscal_position_id | - | - | - | - | - |

### `_compute_has_reconciled_entries`
Decorator: `api.depends('line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1489 | Không | - | has_reconciled_entries | - | - | - | - | - |

### `_compute_hash`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3083 | Không | - | - | - | - | - | - | - |

### `_compute_hide_post_button`
Decorator: `api.depends('date', 'auto_post')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:713 | Không | - | hide_post_button | - | - | - | - | - |

### `_compute_highest_name`
Decorator: `api.depends('journal_id', 'date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:824 | Không | - | highest_name | - | - | - | - | gọi _get_last_sequence |

### `_compute_in_out_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/account_move.py:10 | Không | - | in_out_payment | - | - | - | - | - |

### `_compute_incoterm`
Decorator: `api.depends('company_id', 'move_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1682 | Không | - | invoice_incoterm_id | - | - | - | - | - |

### `_compute_invoice_default_sale_person`
Decorator: `api.depends('move_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:667 | Không | - | invoice_user_id | - | - | - | - | gọi is_sale_document |

### `_compute_invoice_filter_type_domain`
Decorator: `api.depends('move_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1444 | Không | - | invoice_filter_type_domain | - | - | - | - | gọi is_purchase_document,is_sale_document |

### `_compute_invoice_partner_display_info`
Decorator: `api.depends('partner_id', 'invoice_source_email', 'partner_id.display_name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1433 | Không | - | invoice_partner_display_name | - | - | 1 | - | - |

### `_compute_is_advance`
Decorator: `api.depends('line_ids.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:103 | Không | - | is_advance | - | - | - | - | gọi _is_downpayment |

### `_compute_is_being_sent`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:676 | Không | - | is_being_sent | - | - | - | - | - |

### `_compute_is_display_manual_currency`
Decorator: `api.depends('currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | models/account_move.py:16 | Không | - | is_display_manual_currency | - | - | - | - | - |

### `_compute_is_joint_venture_agreement`
Decorator: `api.depends('expense_sheet_id', 'expense_sheet_id.is_joint_venture_agreement')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/account_move.py:13 | Không | - | is_joint_venture_agreement | - | - | - | - | - |

### `_compute_is_linked_apr`
Decorator: `api.depends('line_ids.hr_expense_ids', 'line_ids.apr_expense_ids', 'expense_sheet_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request | Tùy chỉnh Xboss | models/account_move.py:15 | Không | - | is_linked_apr | - | - | - | - | - |

### `_compute_is_manyxmany`
Decorator: `api.depends('line_ids.account_id', 'line_ids.balance', 'line_ids.line_group', 'line_ids.display_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:91 | Không | - | is_manyxmany | - | - | - | - | - |

### `_compute_is_ready_apr`
Decorator: `api.depends('line_ids.hr_expense_ids', 'line_ids.hr_expense_ids.state', 'amount_residual', 'move_type', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request | Tùy chỉnh Xboss | models/account_move.py:20 | Không | - | is_ready_apr | - | - | - | - | - |

### `_compute_is_required_tax_description`
Decorator: `api.depends('invoice_line_ids.tax_ids', 'move_type', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_description | Tùy chỉnh Xboss | models/account_move.py:11 | Không | - | is_required_tax_description | - | - | - | - | - |

### `_compute_is_sinvoice_tax_adjustment`
Decorator: `api.depends('sinvoice_adjustment_type', 'sinvoice_adjustment_invoice_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:171 | Không | - | is_sinvoice_tax_adjustment | - | - | - | - | - |

### `_compute_is_storno`
Decorator: `api.depends('move_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:777 | Không | - | is_storno | - | - | - | - | - |

### `_compute_is_subscription_invoice`
Decorator: `api.depends('line_ids.sale_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/account_move.py:14 | Không | - | is_subscription_invoice | - | - | - | - | - |

### `_compute_job_cost_line_count`
Decorator: `api.depends('line_ids.job_cost_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/account_move.py:26 | Không | - | job_cost_line_count | - | - | - | - | - |

### `_compute_journal_id`
Decorator: `api.depends('move_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:726 | Không | - | journal_id | - | - | - | - | gọi _get_valid_journal_types,_search_default_journal |

### `_compute_l10n_vn_edi_show_cancel`
Decorator: `api.depends('edi_document_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:81 | Không | - | l10n_vn_edi_show_cancel | - | - | - | - | gọi _get_l10n_vn_einvoice_docs |

### `_compute_landed_costs_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/account_move.py:9 | Không | - | landed_costs_count | - | - | - | - | - |

### `_compute_landed_costs_visible`
Decorator: `api.depends('line_ids', 'line_ids.is_landed_costs_line')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_landed_costs | Chuẩn Odoo | models/account_move.py:14 | Không | - | landed_costs_visible | - | - | - | - | - |

### `_compute_legal_number`
Decorator: `api.depends('ref', 'serial_no')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_legal_invoice_number | Tùy chỉnh Xboss | models/account_move.py:16 | Không | - | legal_number | - | - | - | - | gọi manual_input_legal_number |

### `_compute_lines_count`
Decorator: `api.depends('line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_accountant | Tùy chỉnh Xboss | models/account_move.py:23 | Không | - | lines_count | - | - | - | - | - |

### `_compute_linked_attachment_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1687 | Không | - | - | - | - | - | - | - |

### `_compute_lock_legal_number`
Decorator: `api.depends('account_einvoice_serial_id', 'move_type', 'company_id.einvoice_lock_legal_number', 'company_id.country_code', 'edi_state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:104 | Không | - | lock_legal_number | - | - | - | - | gọi manual_input_legal_number |

### `_compute_made_sequence_hole`
Decorator: `api.depends('name', 'journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:829 | Không | - | made_sequence_hole | - | 1 | - | - | - |

### `_compute_move_label`
Decorator: `api.depends('move_type', 'debit_origin_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_debit_note | Tùy chỉnh Xboss | models/account_move.py:22 | Không | - | move_label | - | - | - | - | - |

### `_compute_name_by_sequence`
Decorator: `api.depends('state', 'journal_id', 'date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_move_name_sequence | Tùy chỉnh Xboss | models/account_move.py:31 | Không | - | name | - | - | - | - | gọi _inverse_name |

### `_compute_narration`
Decorator: `api.depends('move_type', 'partner_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1508 | Không | - | narration | - | - | 1 | - | - |

### `_compute_need_cancel_request`
Decorator: `api.depends('country_code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1428 | Không | - | need_cancel_request | - | - | - | - | gọi _need_cancel_request |

### `_compute_origin_move_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:80 | Không | - | origin_move_count | - | - | - | - | - |

### `_compute_origin_po_count`
Decorator: `api.depends('line_ids.purchase_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/account_invoice.py:119 | Không | - | purchase_order_count | - | - | - | - | - |

### `_compute_origin_so_count`
Decorator: `api.depends('line_ids.sale_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/account_move.py:48 | Không | - | sale_order_count | - | - | - | - | - |

### `_compute_partner_bank_id`
Decorator: `api.depends('bank_partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:895 | Không | - | partner_bank_id | - | - | - | - | - |

### `_compute_partner_credit_warning`
Decorator: `api.depends('company_id', 'partner_id', 'tax_totals', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1528 | Không | - | partner_credit_warning | - | - | - | - | gọi _build_credit_warning_message,_get_partner_credit_warning_exclude_amount |

### `_compute_partner_shipping_id`
Decorator: `api.depends('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:876 | Không | - | partner_shipping_id | - | - | - | - | gọi is_invoice |

### `_compute_payment_state`
Decorator: `api.depends('amount_residual', 'move_type', 'state', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1018 | Không | - | payment_state | - | 1 | - | - | gọi is_invoice |

### `_compute_payment_term_details`
Decorator: `api.depends('show_payment_term_details')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1386 | Không | - | payment_term_details | - | - | - | - | - |

### `_compute_picking_count`
Decorator: `api.depends('picking_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_picking_invoice | Tùy chỉnh Xboss | models/account_move.py:15 | Không | - | picking_count | - | - | - | - | - |

### `_compute_price_diff_line_ids`
Decorator: `api.depends('move_type', 'invoice_date', 'date', 'currency_id', 'invoice_line_ids.display_type', 'invoice_line_ids.product_id', 'invoice_line_ids.product_uom_id', 'invoice_line_ids.quantity', 'invoice_line_ids.price_unit', 'invoice_line_ids.discount', 'invoice_line_ids.price_subtotal', 'invoice_line_ids.purchase_line_id', 'invoice_line_ids.purchase_line_id.price_unit', 'invoice_line_ids.purchase_line_id.product_uom', 'invoice_line_ids.purchase_line_id.currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_stock | Tùy chỉnh Xboss | models/account_move.py:80 | Không | - | price_diff_line_count, price_diff_line_ids | - | - | - | - | - |

### `_compute_pricelist_id`
Decorator: `api.depends('partner_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_invoice_pricelist | Tùy chỉnh Xboss | models/account_move.py:36 | Không | - | pricelist_id | - | - | - | - | - |

### `_compute_project_id`
Decorator: `api.depends('line_ids.sale_line_ids.order_id.contract_project_id.analytic_account_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/account_move.py:15 | Không | - | project_id | - | - | - | - | - |

### `_compute_quick_edit_mode`
Decorator: `api.depends('journal_id.type', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1597 | Không | - | quick_edit_mode | - | - | - | - | - |

### `_compute_quick_encoding_vals`
Decorator: `api.depends('quick_edit_total_amount', 'invoice_line_ids.price_total', 'tax_totals')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1608 | Không | - | quick_encoding_vals | - | - | - | - | gọi _get_quick_edit_suggestions |

### `_compute_reimbursement_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_advance_opening | Tùy chỉnh Xboss | models/account_move.py:17 | Không | - | reimbursement_count | - | - | - | - | - |

### `_compute_reimbursement_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_advance_opening | Tùy chỉnh Xboss | models/account_move.py:10 | Không | - | reimbursement_ids | - | - | - | - | - |

### `_compute_related_ipc_ids`
Decorator: `api.depends('custom_construction_ipc_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management_foreign_trade | Tùy chỉnh Xboss | models/account_move.py:13 | Không | - | related_ipc_count, related_ipc_ids | - | - | - | - | - |

### `_compute_reversed_product_line_ids`
Decorator: `api.depends('reversed_entry_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move_information_adjustment.py:75 | Không | - | reversed_product_line_ids | - | - | - | - | - |

### `_compute_show_commercial_partner_warning`
Decorator: `api.depends('commercial_partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/account_move.py:39 | Không | - | show_commercial_partner_warning | - | - | 1 | - | - |

### `_compute_show_delivery_date`
Decorator: `api.depends('delivery_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:927 | Không | - | show_delivery_date | - | - | - | - | gọi is_sale_document |

### `_compute_show_delivery_date_custom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_frm | Tùy chỉnh Xboss | models/account_move.py:18 | Không | - | show_delivery_date | - | - | - | - | - |

### `_compute_show_payment_term_details`
Decorator: `api.depends('move_type', 'payment_state', 'invoice_payment_term_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1403 | Không | - | show_discount_details, show_payment_term_details | - | - | - | - | - |

### `_compute_sinvoice_adjustment_note`
Decorator: `api.depends('is_sinvoice_tax_adjustment', 'reversed_entry_id', 'sinvoice_origin_legal_number', 'sinvoice_origin_issue_date', 'debit_origin_id', 'sinvoice_adjustment_invoice_type', 'sinvoice_buyer_name', 'sinvoice_buyer_address', 'sinvoice_buyer_tax_code', 'sinvoice_buyer_phone', 'sinvoice_buyer_email')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:189 | Không | - | sinvoice_adjustment_note | - | - | - | - | - |

### `_compute_sinvoice_buyer_information`
Decorator: `api.depends('partner_id', 'sinvoice_adjustment_invoice_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move_information_adjustment.py:98 | Không | - | sinvoice_buyer_address, sinvoice_buyer_email, sinvoice_buyer_name, sinvoice_buyer_phone, sinvoice_buyer_tax_code | - | - | - | - | - |

### `_compute_sinvoice_discount_only_display_total`
Decorator: `api.depends('journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:240 | Không | - | sinvoice_discount_only_display_total | - | - | - | - | - |

### `_compute_sinvoice_exclude_qty_unit_price`
Decorator: `api.depends('journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:235 | Không | - | sinvoice_is_construction | - | - | - | - | - |

### `_compute_sinvoice_origin_buyer_information`
Decorator: `api.depends('reversed_entry_id', 'sinvoice_adjustment_invoice_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move_information_adjustment.py:80 | Không | - | sinvoice_origin_buyer_address, sinvoice_origin_buyer_email, sinvoice_origin_buyer_name, sinvoice_origin_buyer_phone, sinvoice_origin_buyer_tax_code | - | - | - | - | - |

### `_compute_sinvoice_show_paid_button`
Decorator: `api.depends('edi_document_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:164 | Không | - | sinvoice_show_paid_button | - | - | - | - | gọi _get_l10n_vn_einvoice_docs |

### `_compute_string_to_hash`
Decorator: `api.depends(lambda self: self._get_integrity_hash_fields_and_subfields())`, `api.depends_context('hash_version')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3092 | Không | - | string_to_hash, field, k | - | - | - | - | gọi _get_integrity_hash_fields,_get_integrity_hash_fields_and_subfields |

### `_compute_suitable_journal_ids`
Decorator: `api.depends('company_id', 'invoice_filter_type_domain')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:784 | Không | - | suitable_journal_ids | - | - | - | - | - |

### `_compute_tax_country_code`
Decorator: `api.depends('tax_country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1484 | Không | - | tax_country_code | - | - | - | - | - |

### `_compute_tax_country_id`
Decorator: `api.depends('company_id.account_fiscal_country_id', 'fiscal_position_id', 'fiscal_position_id.country_id', 'fiscal_position_id.foreign_vat')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1475 | Không | - | - | - | - | - | - | - |

### `_compute_tax_lock_date_message`
Decorator: `api.depends('date', 'line_ids.debit', 'line_ids.credit', 'line_ids.tax_line_id', 'line_ids.tax_ids', 'line_ids.tax_tag_ids', 'invoice_line_ids.debit', 'invoice_line_ids.credit', 'invoice_line_ids.tax_line_id', 'invoice_line_ids.tax_ids', 'invoice_line_ids.tax_tag_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1463 | Không | - | tax_lock_date_message | - | - | - | - | gọi _affect_tax_report,_get_lock_date_message |

### `_compute_team_id`
Decorator: `api.depends('invoice_user_id', 'partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/account_move.py:33 | Không | - | - | - | - | - | - | gọi is_sale_document |

### `_compute_timesheet_count`
Decorator: `api.depends('timesheet_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/account_move.py:39 | Không | - | timesheet_count | - | - | - | - | - |

### `_compute_timesheet_total_duration`
Decorator: `api.depends('timesheet_ids', 'company_id.timesheet_encode_uom_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/account_move.py:21 | Không | - | timesheet_total_duration | - | - | - | - | - |

### `_compute_transfer_move_ids`
Decorator: `api.depends('line_ids.transferred_to_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/account_move.py:16 | Không | - | transfer_move_ids, transfer_moves_count | - | - | - | - | - |

### `_conditional_add_to_compute`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5107 | Không | - | - | - | - | - | - | - |

### `_constrains_date_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_move_name_sequence | Tùy chỉnh Xboss | models/account_move.py:60 | Không | - | - | - | - | - | - | - |

### `_copy_recurring_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3128 | Không | - | auto_post_origin_id | - | - | - | - | gọi _apply_delta_recurring_entries,_get_fields_to_copy_recurring_entries,copy |

### `_create_activities_for_price_diff_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_stock | Tùy chỉnh Xboss | models/account_move.py:98 | Không | - | - | - | - | 1 | - | ref activity_type_xmlid; activity_schedule,message_post; gọi _get_price_diff_layers |

### `_cron_account_move_send`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4454 | Không | - | send_and_print_values | - | 1 | - | - | ref account.ir_cron_account_move_send |

### `_cron_alert_sinvoice_failures`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:577 | Không | - | - | - | - | 1 | S-Invoice failure alert cron is disabled manually. Please set ir.config_parameter '%s' to 1 to activate. | ref l10n_vn_xb_accounting_sinvoice.mail_template_sinvoice_failure_alert; send_mail; gọi _cron_sync_sinvoice_tax_status |

### `_cron_auto_download_einvoice_converted_files`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:297 | Không | - | - | - | 1 | - | - | ref l10n_vn_xb_edi.ir_cron_ensure_download_einvoice_file; gọi _prepare_auto_download_einvoice_converted_files_domain |

### `_cron_auto_download_einvoice_files`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:209 | Không | - | - | - | - | - | - | gọi _cron_auto_download_einvoice_converted_files,_cron_auto_download_einvoice_representation_files |

### `_cron_auto_download_einvoice_representation_files`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:349 | Không | - | - | - | 1 | - | - | ref l10n_vn_xb_edi.ir_cron_ensure_download_einvoice_representation_file; gọi _prepare_auto_download_einvoice_representation_files_domain |

### `_cron_sync_sinvoice_tax_status`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:453 | Không | - | sinvoice_tax_status | - | - | - | - | ref mail.mail_activity_data_todo,l10n_vn_xb_accounting_sinvoice.ir_cron_sync_sinvoice_tax_status; activity_schedule,message_post |

### `_delete_counterpart`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move.py:125 | Không | - | - | - | - | - | - | - |

### `_disable_discount_precision`
Decorator: `contextmanager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3179 | Không | - | - | - | - | - | - | gọi _disable_recursion |

### `_disable_recursion`
Decorator: `contextmanager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4882 | Không | - | - | - | - | - | - | - |

### `_edi_allow_button_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:302 | Không | - | - | - | - | - | - | - |

### `_expense_vals_trigger_tax_sync`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_expense_tax_nosync | Tùy chỉnh Xboss | models/account_move.py:37 | Không | - | - | - | - | - | - | - |

### `_extend_with_attachments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3202 | Không | - | res_id, res_model | tạo ? | - | 1 | - | message_post; gọi _post_process_link_to_purchase_order,create |

### `_fetch_duplicate_supplier_reference_new`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_unique_ref | Tùy chỉnh Xboss | models/account_move.py:98 | Không | - | amount_total, id | - | 1 | - | - | gọi _check_unique_ref |

### `_fetch_duplicate_supplier_reference_with_expense`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_unique_ref | Tùy chỉnh Xboss | models/account_move.py:250 | Không | - | - | - | 1 | - | - | gọi _check_unique_ref |

### `_fetch_duplicate_supplier_reference_with_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_unique_ref | Tùy chỉnh Xboss | models/account_move.py:196 | Không | - | - | - | 1 | - | - | gọi _check_unique_ref |

### `_field_will_change`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4853 | Không | - | - | - | - | - | - | - |

### `_find_matching_po_and_inv_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/account_invoice.py:216 | Không | - | - | - | - | - | - | - |

### `_find_matching_subset_po_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/account_invoice.py:166 | Không | - | - | - | - | - | - | - |

### `_generate_invoice_payment_link`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/account_move.py:56 | Không | - | - | tạo payment.link.wizard | - | 1 | - | - |

### `_generate_pdf_and_send_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4756 | Không | - | - | tạo account.move.send | - | - | - | gọi _get_pdf_and_send_invoice_vals |

### `_generate_qr_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4705 | Không | - | qr_code_method | - | - | - | - | - |

### `_get_accounting_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4626 | Không | - | - | - | - | - | - | gọi _get_last_sequence,_get_violated_lock_dates,is_sale_document |

### `_get_currency_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_currency_rate | Tùy chỉnh Xboss | models/account_move.py:7 | Không | - | - | - | - | - | - | gọi get_purchase_types,get_sale_types |

### `_get_default_payment_link_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_move.py:94 | Không | - | - | - | - | - | - | - |

### `_get_default_vendor_bill_payment_term`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_frm | Tùy chỉnh Xboss | models/account_move.py:34 | Không | - | - | - | - | - | - | ref account.account_payment_term_30days |

### `_get_department_analytic_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/account_move.py:37 | Có | 1/0 | - | - | - | - | - | - |

### `_get_discount_allocation_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4841 | Không | - | - | - | - | - | - | gọi is_purchase_document,is_sale_document |

### `_get_edi_attachment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:361 | Không | - | - | - | - | 1 | - | gọi _get_edi_document |

### `_get_edi_creation`
Decorator: `contextmanager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3163 | Không | - | - | tạo ? | - | - | - | gọi _check_balanced,_disable_discount_precision,_sync_dynamic_lines,create |

### `_get_edi_decoder`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3189 | Không | - | - | - | - | - | - | - |

### `_get_edi_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:358 | Không | - | - | - | - | - | - | - |

### `_get_epd_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4560 | Không | - | - | - | - | - | - | - |

### `_get_expense_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request_ipc | Tùy chỉnh Xboss | models/account_move.py:6 | Không | - | - | - | - | - | - | - |

### `_get_fields_to_copy_recurring_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3140 | Không | - | auto_post, auto_post_origin_id, auto_post_until, invoice_date, invoice_date_due, invoice_user_id | - | - | - | - | gọi _apply_delta_recurring_entries |

### `_get_frequent_account_and_taxes`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2889 | Không | - | - | - | 1 | - | - | - |

### `_get_group_unbalanced_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:380 | Không | - | - | - | 1 | - | - | - |

### `_get_integrity_hash_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3055 | Không | - | - | - | - | - | f"hash_version={hash_version} doesn't exist" | - |

### `_get_integrity_hash_fields_and_subfields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3064 | Không | - | - | - | - | - | - | gọi _get_integrity_hash_fields |

### `_get_inter_comp_invoice_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_invoice | Tùy chỉnh Xboss | models/account_move.py:87 | Không | - | - | - | - | - | - | - |

### `_get_inter_comp_journal_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_invoice | Tùy chỉnh Xboss | models/account_move.py:96 | Không | - | - | - | - | - | Could not find a proper journal type for inter-company invoice generation from the invoice in type of %s | - |

### `_get_inter_company`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_invoice | Tùy chỉnh Xboss | models/account_move.py:12 | Không | - | - | - | - | - | - | - |

### `_get_invoice_computed_reference`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2876 | Không | - | - | - | - | - | The combination of reference model and reference type on the journal is not implemented | - |

### `_get_invoice_counterpart_amls_for_early_payment_discount`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3604 | Không | - | - | - | - | - | - | - |

### `_get_invoice_counterpart_amls_for_early_payment_discount_per_payment_term_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3417 | Không | - | - | - | - | - | - | gọi is_inbound |

### `_get_invoice_in_payment_state`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5183 | Không | - | - | - | - | - | - | - |

### `_get_invoice_next_payment_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4565 | Không | - | discount_date, epd_days_left, epd_discount_amount, epd_discount_amount_currency, epd_discount_msg, epd_line | - | - | - | - | - |

### `_get_invoice_portal_extra_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4618 | Không | - | - | - | - | - | - | gọi _get_invoice_next_payment_values |

### `_get_invoice_proforma_pdf_report_filename`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4807 | Không | - | - | - | - | - | - | - |

### `_get_invoice_reference`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/account_invoice.py:27 | Không | - | - | - | - | - | - | - |

### `_get_invoice_reference_euro_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2832 | Không | - | - | - | - | - | - | - |

### `_get_invoice_reference_euro_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2841 | Không | - | - | - | - | - | - | - |

### `_get_invoice_reference_odoo_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2858 | Không | - | - | - | - | - | - | - |

### `_get_invoice_reference_odoo_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2866 | Không | - | - | - | - | - | - | - |

### `_get_invoice_report_filename`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4802 | Không | - | - | - | - | - | - | - |

### `_get_l10n_vn_edi_currency_rate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:113 | Không | - | - | - | - | - | - | ref base.VND |

### `_get_l10n_vn_einvoice_docs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:68 | Không | - | - | - | - | - | - | - |

### `_get_l10n_vn_pdf_print_stream`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:215 | Không | - | - | - | - | - | - | gọi action_get_l10n_vn_edi_converted_files,action_get_l10n_vn_edi_representation_files,is_sale_document |

### `_get_last_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_move_name_sequence | Tùy chỉnh Xboss | models/account_move.py:78 | Có | 0/0 | - | - | - | - | - | - |

### `_get_last_sequence_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2764 | Không | - | - | - | - | 2 | - | gọi _get_sequence_date_range |

### `_get_mail_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4384 | Không | - | - | - | - | - | - | - |

### `_get_manual_currency_rate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | models/account_move.py:62 | Không | - | - | - | - | - | - | - |

### `_get_merge_draft_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:543 | Không | - | - | - | - | - | - | - |

### `_get_merge_invoice_key_cols`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:531 | Không | - | - | - | - | - | - | - |

### `_get_moves_zip_export_docs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5121 | Không | - | - | - | - | - | - | nuốt lỗi; gọi _get_invoice_legal_documents |

### `_get_name_invoice_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5189 | Không | - | - | - | - | - | - | - |

### `_get_new_hash`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3067 | Không | - | - | - | - | 1 | An error occurred when computing the inalterability. Impossible to get the unique previous posted journal entry. | gọi _compute_hash |

### `_get_pdf_and_send_invoice_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4747 | Không | - | - | - | - | - | - | - |

### `_get_price_diff_layers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_stock | Tùy chỉnh Xboss | models/account_move.py:91 | Không | - | - | - | - | - | - | - |

### `_get_quick_edit_suggestions`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2928 | Không | - | - | - | - | - | - | gọi _get_frequent_account_and_taxes,is_sale_document |

### `_get_reconciled_amls`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3715 | Không | - | - | - | - | - | - | - |

### `_get_reconciled_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3728 | Không | - | - | - | - | - | - | gọi _get_reconciled_amls,is_invoice |

### `_get_reconciled_invoices_partials`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3815 | Không | - | - | - | - | - | - | - |

### `_get_reconciled_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3720 | Không | - | - | - | - | - | - | gọi _get_reconciled_amls |

### `_get_reconciled_statement_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3724 | Không | - | - | - | - | - | - | gọi _get_reconciled_amls |

### `_get_reference_document_from_source`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_account_request | Tùy chỉnh Xboss | models/account_move.py:20 | Không | - | - | - | - | - | - | - |

### `_get_report_base_filename`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4418 | Không | - | - | - | - | - | - | gọi _get_move_display_name |

### `_get_sale_order_invoiced_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/account_move.py:150 | Không | - | - | - | - | - | - | - |

### `_get_sequence_date_range`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2822 | Có | 1/0 | - | - | - | - | - | - |

### `_get_starting_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2809 | Không | - | - | - | - | - | - | - |

### `_get_tax_lines_to_aggregate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3319 | Không | - | - | - | - | - | - | - |

### `_get_valid_journal_types`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:730 | Không | - | - | - | - | - | - | gọi is_purchase_document,is_sale_document |

### `_get_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_move.py:36 | Có | 0/2 | - | - | - | 1 | - | - |

### `_get_violated_lock_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4662 | Không | - | - | - | - | - | - | - |

### `_has_to_be_paid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_move.py:43 | Không | - | - | - | - | 1 | - | - |

### `_hrr4_apply_entry_line_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_frm | Tùy chỉnh Xboss | models/account_move.py:12 | Không | - | name | - | - | - | - | - |

### `_inverse_amount_total`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1738 | Không | - | line_ids | - | - | - | - | gọi is_invoice,write |

### `_inverse_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | el_global_analytic_distribution | Tùy chỉnh Xboss | models/account_move.py:21 | Không | - | analytic_distribution_text | - | - | - | - | - |

### `_inverse_company_id`
Decorator: `api.onchange('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1768 | Không | - | - | - | - | - | We can't leave this document without any company. Please select a company for this document. | gọi _conditional_add_to_compute |

### `_inverse_invoice_payment_term_id`
Decorator: `api.onchange('invoice_payment_term_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1803 | Không | - | - | - | - | - | - | - |

### `_inverse_journal_id`
Decorator: `api.onchange('journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1786 | Không | - | - | - | - | - | - | gọi _conditional_add_to_compute |

### `_inverse_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1808 | Không | - | - | - | - | - | - | gọi _conditional_add_to_compute |

### `_inverse_tax_totals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1708 | Không | - | - | - | - | - | - | gọi _compute_amount,_disable_recursion,_sync_dynamic_line,is_inbound,is_invoice |

### `_is_eligible_for_early_payment_discount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2040 | Không | - | - | - | - | - | - | - |

### `_is_end_of_seq_chain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_move_name_sequence | Tùy chỉnh Xboss | models/account_move.py:63 | Có | 3/0 | - | - | - | - | - | - |

### `_is_exportable_as_self_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4230 | Không | - | - | - | - | - | - | - |

### `_is_protected_by_audit_trail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3906 | Không | - | - | - | - | - | - | - |

### `_is_retention_recovery_entry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/account_move.py:21 | Không | - | - | - | - | - | - | - |

### `_l10n_vn_edi_prepend_vietnamese_description_to_invoice_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:123 | Không | - | - | - | - | - | - | gọi get_sale_types |

### `_link_bill_origin_to_purchase_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4117 | Không | - | - | - | - | - | - | gọi _find_and_set_purchase_orders,get_purchase_types |

### `_link_timesheets_to_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/account_move.py:70 | Không | - | timesheet_invoice_id | - | - | 1 | - | - |

### `_match_purchase_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/account_invoice.py:302 | Không | - | - | - | - | - | - | gọi _find_matching_po_and_inv_lines,_find_matching_subset_po_lines |

### `_message_post_after_hook`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4976 | Có | 0/7 | attachment_ids, res_id | - | - | - | - | gọi _check_and_decode_attachment |

### `_move_dict_to_preview_vals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4691 | Không | - | - | - | - | 1 | - | - |

### `_must_check_constrains_date_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2760 | Không | - | - | - | - | - | - | - |

### `_must_delete_all_expense_entries`
Decorator: `ondelete(at_uninstall=True)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/account_move.py:85 | Không | - | - | - | - | - | You cannot delete only some entries linked to an expense report. All entries must be deleted at the same time. | - |

### `_need_cancel_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1418 | Không | - | - | - | - | - | - | - |

### `_notify_by_email_prepare_rendering_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5077 | Có | 0/4 | - | - | - | - | - | gọi is_invoice |

### `_notify_get_recipients_groups`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4394 | Có | 0/3 | - | - | - | - | - | - |

### `_onchange_check_manual_currency_rate_active`
Decorator: `api.onchange('currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | models/account_move.py:21 | Không | - | manual_currency_rate_active | - | - | - | - | - |

### `_onchange_date`
Decorator: `api.onchange('date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1818 | Không | - | - | - | - | - | - | gọi is_invoice |

### `_onchange_fpos_id_show_update_fpos`
Decorator: `api.onchange('fiscal_position_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1837 | Không | - | show_update_fpos | - | - | - | - | - |

### `_onchange_invoice_cash_rounding_id`
Decorator: `api.onchange('invoice_cash_rounding_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1934 | Không | - | - | - | - | - | - | - |

### `_onchange_invoice_date`
Decorator: `api.onchange('date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/account_move.py:14 | Không | - | invoice_date | - | - | - | - | - |

### `_onchange_invoice_vendor_bill`
Decorator: `api.onchange('invoice_vendor_bill_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1823 | Không | - | currency_id, fiscal_position_id, invoice_line_ids, invoice_vendor_bill_id | - | - | - | - | gọi copy_data |

### `_onchange_is_sinvoice_tax_adjustment`
Decorator: `api.onchange('is_sinvoice_tax_adjustment')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:245 | Không | - | - | - | - | - | - | - |

### `_onchange_manual_currency_rate_for_manual_entry`
Decorator: `api.onchange('manual_currency_rate_active', 'manual_currency_rate')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_frm | Tùy chỉnh Xboss | models/account_move.py:102 | Không | - | - | - | - | - | - | gọi is_entry |

### `_onchange_name_warning`
Decorator: `api.onchange('name', 'highest_name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:1868 | Không | - | show_name_warning | - | - | - | - | - |

### `_onchange_quick_edit_line_ids`
Decorator: `api.onchange('invoice_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3021 | Không | - | - | - | - | - | - | gọi _check_total_amount |

### `_onchange_quick_edit_total_amount`
Decorator: `api.onchange('quick_edit_total_amount', 'partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2998 | Không | - | invoice_line_ids | - | - | - | - | gọi _check_total_amount |

### `_populate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | populate/account_move.py:231 | Có | 0/4 | - | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | populate/account_move.py:31 | Không | - | - | tạo ?; tạo ? | - | - | - | gọi get_invoice_types,get_purchase_types,get_sale_types |

### `_post_process_link_to_purchase_order`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3311 | Không | - | - | - | - | - | - | - |

### `_prepare_auto_download_einvoice_converted_files_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:286 | Không | - | - | - | - | - | - | gọi get_sale_types |

### `_prepare_auto_download_einvoice_files_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:191 | Không | - | - | - | - | - | - | gọi get_sale_types |

### `_prepare_auto_download_einvoice_representation_files_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:336 | Không | - | - | - | - | - | - | gọi get_sale_types |

### `_prepare_edi_tax_details`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:154 | Không | - | - | - | - | - | - | gọi _prepare_invoice_aggregated_taxes |

### `_prepare_edi_vals_to_export`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4812 | Không | - | total_price_discount, total_price_subtotal_before_discount | - | - | - | - | gọi is_inbound |

### `_prepare_inter_comp_invoice_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_invoice | Tùy chỉnh Xboss | models/account_move.py:106 | Không | - | - | - | - | - | Please define %s journal for this company: "%s" (id:%d). | gọi _get_inter_comp_invoice_type,_get_inter_comp_journal_type,_get_inter_company |

### `_prepare_invoice_aggregated_taxes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3323 | Không | - | - | - | - | - | - | gọi is_inbound |

### `_prepare_schedule_activity_for_order_of_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/account_move.py:37 | Không | - | - | - | - | - | - | ref mail.mail_activity_data_warning |

### `_process_attachments_for_template_post`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:397 | Có | 0/2 | move.id | - | - | - | - | - |

### `_quick_edit_mode_suggest_invoice_date`
Decorator: `api.onchange('quick_edit_mode', 'journal_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2983 | Không | - | invoice_date | - | - | - | - | gọi _get_accounting_date |

### `_recompute_cash_rounding_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2074 | Không | - | account_id, name, tax_ids, tax_repartition_line_id, tax_tag_ids | tạo account.move.line | - | - | - | - |

### `_reconcile_retention_recovery_entry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/account_move.py:47 | Không | - | - | - | - | - | - | - |

### `_reconcile_reversed_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3835 | Không | - | - | - | - | - | - | - |

### `_refunds_origin_required`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5201 | Không | - | - | - | - | - | - | - |

### `_require_bill_date_for_autopost`
Decorator: `api.constrains('auto_post', 'invoice_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2008 | Không | - | - | - | - | - | For this entry to be automatically posted, it required a bill date. | gọi is_purchase_document |

### `_retry_edi_documents_error_hook`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:382 | Không | - | - | - | - | - | - | - |

### `_sanitize_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2489 | Không | - | line_ids | - | - | - | - | - |

### `_search_default_journal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:739 | Không | - | - | - | - | - | - | gọi _get_valid_journal_types |

### `_search_is_late_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_l10n_vn_xb_account_reports_tt89_9 | Tùy chỉnh Xboss | models/account_move.py:9 | Không | - | - | - | - | - | - | - |

### `_search_lines_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_accountant | Tùy chỉnh Xboss | models/account_move.py:29 | Không | - | - | - | 1 | - | Unsupported operator | - |

### `_search_reimbursement_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_advance_opening | Tùy chỉnh Xboss | models/account_move.py:14 | Không | - | - | - | - | - | - | - |

### `_send_only_when_ready`
Decorator: `contextmanager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5165 | Không | - | - | - | - | - | - | - |

### `_sequence_fixed_regex`
Decorator: `property`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:105 | Có | 0/0 | - | - | - | - | - | - |

### `_sequence_monthly_regex`
Decorator: `property`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:93 | Có | 0/0 | - | - | - | - | - | - |

### `_sequence_year_range_regex`
Decorator: `property`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:101 | Có | 0/0 | - | - | - | - | - | - |

### `_sequence_yearly_regex`
Decorator: `property`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:97 | Có | 0/0 | - | - | - | - | - | - |

### `_serial_no_with_year`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:267 | Không | - | - | - | - | - | - | - |

### `_serial_no_with_year_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_l10n_vn_xb_edi5 | Tùy chỉnh Xboss | models/account_move.py:14 | Không | - | - | - | - | - | - | - |

### `_set_current_invoiced`
Decorator: `api.depends('amount_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_customer_progress_billing | Tùy chỉnh Xboss | models/account_invoice.py:69 | Không | - | current_invoice | - | - | - | - | - |

### `_set_invoiceto_date`
Decorator: `api.depends('project_id', 'amount_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_customer_progress_billing | Tùy chỉnh Xboss | models/account_invoice.py:18 | Không | - | invoice_to_date | - | - | - | - | - |

### `_set_landed_cost_lines_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_landed_costs_analytic | Tùy chỉnh Xboss | models/account_move.py:15 | Không | - | analytic_distribution | - | - | - | - | - |

### `_set_less_paid_amount`
Decorator: `api.depends('amount_residual')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_customer_progress_billing | Tùy chỉnh Xboss | models/account_invoice.py:76 | Không | - | less_paid_amount | - | - | - | - | - |

### `_set_previously_invoiced`
Decorator: `api.depends('project_id', 'amount_total', 'amount_residual')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_customer_progress_billing | Tùy chỉnh Xboss | models/account_invoice.py:42 | Không | - | previously_invoice, previously_invoice_due | - | - | - | - | - |

### `_set_purchase_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/account_invoice.py:284 | Không | - | invoice_line_ids, purchase_id | tạo ? | - | - | - | gọi _get_edi_creation |

### `_set_remaining_progress_billing`
Decorator: `api.depends('total_progress_billing', 'invoice_to_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_customer_progress_billing | Tùy chỉnh Xboss | models/account_invoice.py:35 | Không | - | remaining_progress_billing | - | - | - | - | - |

### `_set_reversed_entry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5204 | Không | - | reversed_entry_id | - | - | - | - | - |

### `_set_total_due`
Decorator: `api.depends('less_paid_amount', 'previously_invoice', 'current_invoice')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_customer_progress_billing | Tùy chỉnh Xboss | models/account_invoice.py:83 | Không | - | total_due | - | - | - | - | - |

### `_set_total_progress_bill`
Decorator: `api.depends('project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_customer_progress_billing | Tùy chỉnh Xboss | models/account_invoice.py:11 | Không | - | total_progress_billing | - | - | - | - | - |

### `_sheet_apply_group_items`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/account_move.py:91 | Không | - | line_group | - | - | - | - | gọi write |

### `_show_date_mismatch_wizard_bill`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_warning_date | Tùy chỉnh Xboss | models/account_move.py:31 | Không | - | - | tạo wizard.warning.purchase | - | - | - | mở wizard.warning.purchase |

### `_show_date_mismatch_wizard_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_warning_date | Tùy chỉnh Xboss | models/account_move.py:32 | Không | - | - | tạo wizard.warning.sale | - | - | - | mở wizard.warning.sale |

### `_sinvoice_get_tax_sync_failed_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_l10n_vn_xb_accounting_sinvoice_16 | Tùy chỉnh Xboss | models/account_move.py:35 | Không | - | - | - | - | 1 | - | ref mail.mail_activity_data_todo; gọi _sinvoice_tax_sync_failed_summaries |

### `_sinvoice_hide_buyer_tax_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:105 | Không | - | - | - | - | - | - | - |

### `_sinvoice_mark_done_tax_sync_failed_activities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_l10n_vn_xb_accounting_sinvoice_16 | Tùy chỉnh Xboss | models/account_move.py:49 | Không | - | - | - | - | - | - | gọi _sinvoice_get_tax_sync_failed_activities |

### `_sinvoice_tax_sync_done_feedback`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_l10n_vn_xb_accounting_sinvoice_16 | Tùy chỉnh Xboss | models/account_move.py:61 | Không | - | - | - | - | - | - | - |

### `_sinvoice_tax_sync_failed_summaries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_l10n_vn_xb_accounting_sinvoice_16 | Tùy chỉnh Xboss | models/account_move.py:25 | Không | - | - | - | - | - | - | - |

### `_smart_create_counterpart`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move.py:139 | Không | - | - | - | - | - | - | - |

### `_split_entries_by_group`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:310 | Không | - | - | - | - | - | - | - |

### `_stock_account_anglo_saxon_reconcile_valuation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/account_move.py:186 | Không | - | - | - | - | 2 | - | gọi _stock_account_get_last_step_stock_moves,is_invoice,is_sale_document |

### `_stock_account_prepare_anglo_saxon_in_lines_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/account_invoice.py:12 | Không | - | - | - | - | - | - | - |

### `_stock_account_prepare_anglo_saxon_out_lines_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/account_move.py:80 | Không | - | - | - | - | - | - | gọi _get_anglo_saxon_price_ctx,is_sale_document |

### `_stolen_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2511 | Không | - | - | - | - | - | - | - |

### `_sync_dynamic_line_needed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:697 | Không | - | - | - | - | - | - | - |

### `_sync_dynamic_lines`
Decorator: `contextmanager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2398 | Không | - | - | - | - | - | - | gọi _disable_recursion,_sync_dynamic_line,_sync_invoice,_sync_rounding_lines,_sync_unbalanced_lines |

### `_sync_invoice`
Decorator: `contextmanager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2377 | Không | - | - | - | - | - | - | - |

### `_sync_rounding_lines`
Decorator: `contextmanager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2235 | Không | - | - | - | - | - | - | - |

### `_track_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5048 | Có | 1/2 | - | - | - | - | - | ref account.mt_invoice_paid,account.mt_invoice_validated; gọi is_invoice,is_sale_document |

### `_unlink_or_reverse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:3909 | Không | - | - | - | - | - | - | gọi _can_be_unlinked,_is_protected_by_audit_trail |

### `_validate_advance_reconcile_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/account_move.py:28 | Không | - | - | - | - | 1 | You cannot set journal entry %s to draft because it linked to Employee Advance Reconcile %s. You must delete Employee Advance Reconcile %s first.; You cannot set payment %s to draft because it linked  | - |

### `_validate_taxes_country`
Decorator: `api.constrains('line_ids', 'fiscal_position_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2023 | Không | - | - | - | - | - | This entry contains one or more taxes that are incompatible with your fiscal country. Check company fiscal country in the settings and tax country in taxes configuration.; This entry contains taxes th | gọi _compute_tax_country_id |

### `_write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/account_move.py:13 | Có | 0/3 | - | - | - | - | - | gọi action_re_confirm_interest_lines |

### `action_activate_currency`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4381 | Không | - | active | - | - | - | - | - |

### `action_cancel_legacy_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:659 | Không | - | payment_state | - | - | 2 | - | - |

### `action_create_ctp`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:319 | Không | - | ctp_aml_ids | - | - | - | - | gọi _split_entries_by_group |

### `action_create_move_payment_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request | Tùy chỉnh Xboss | models/account_move.py:49 | Không | - | - | - | - | - | Vendor Bill was canceled.; You can only request payment for one partner at a time.; Vendor Bill was fully paid.; You can only request payment for one currency at a time.; You can only request payment  | - |

### `action_debit_note`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_debit_note | Chuẩn Odoo | models/account_move.py:32 | Không | - | - | - | - | - | - | ref account_debit_note.action_view_account_move_debit |

### `action_delete_counterpart`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move.py:74 | Không | - | - | - | 1 | - | - | - |

### `action_duplicate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4220 | Không | - | - | - | - | - | - | ref account.view_move_form; gọi copy |

### `action_export_zip`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5133 | Không | - | - | - | - | - | Nothing to export. | mở ir.actions.act_url; gọi _get_moves_zip_export_docs |

### `action_flag_report_off`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_accounting_entry_report_flag | Tùy chỉnh Xboss | models/account_move.py:12 | Không | - | legal_report_off | - | - | - | - | - |

### `action_flag_report_on`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_accounting_entry_report_flag | Tùy chỉnh Xboss | models/account_move.py:15 | Không | - | legal_report_off | - | - | - | - | - |

### `action_get_l10n_vn_edi_converted_files`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:156 | Không | - | l10n_vn_edi_converted_file, l10n_vn_edi_converted_filename, name | - | - | - | - | gọi write |

### `action_get_l10n_vn_edi_representation_files`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:134 | Không | - | name | - | - | - | - | gọi write |

### `action_invoice_sent`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4253 | Không | - | - | - | - | - | - | gọi action_send_and_print |

### `action_l10n_vn_edi_prepend_vietnamese_description_to_invoice_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:128 | Không | - | - | - | - | - | Only users in the group %s can do this action | ref account.group_account_invoice; gọi _l10n_vn_edi_prepend_vietnamese_description_to_invoice_lines |

### `action_l10n_vn_edi_sinvoice_set_paid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:306 | Không | - | - | - | - | - | - | - |

### `action_l10n_vn_edi_sinvoice_set_unpaid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:309 | Không | - | - | - | - | - | - | - |

### `action_l10n_vn_sync_einvoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move.py:118 | Không | - | - | - | - | - | - | - |

### `action_open_business_doc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4130 | Không | - | - | - | - | - | - | mở res_model |

### `action_open_credit_note`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:636 | Không | - | - | - | - | - | - | gọi action_open_move_reference |

### `action_open_expense_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/account_move.py:27 | Không | - | - | - | - | - | - | mở hr.expense.sheet |

### `action_open_move_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/account_move.py:21 | Không | - | - | - | - | - | - | - |

### `action_open_move_line_views`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:459 | Không | - | domain | - | - | - | - | ref xb_account.action_move_line_views_form |

### `action_open_move_reference`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:649 | Không | - | - | - | - | - | - | ref account.view_move_form |

### `action_open_origin_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:640 | Không | - | - | - | - | - | - | gọi action_open_move_reference |

### `action_open_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | models/account_move.py:9 | Không | - | - | - | - | - | - | ref purchase_requisition.view_purchase_requisition_form |

### `action_process_edi_web_services`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:378 | Không | - | - | - | - | - | - | - |

### `action_re_confirm_interest_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_management | Tùy chỉnh Xboss | models/account_move.py:32 | Không | - | - | - | - | - | - | - |

### `action_register_advance_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/account_move.py:12 | Không | - | - | - | - | - | - | mở account.advance.payment.register |

### `action_register_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4217 | Không | - | - | - | - | - | - | - |

### `action_retry_edi_documents_error`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:388 | Không | - | blocking_level, error | - | - | - | - | gọi _retry_edi_documents_error_hook,action_process_edi_web_services |

### `action_reverse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4273 | Không | - | - | - | - | - | - | gọi is_invoice |

### `action_send_and_print`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4234 | Không | - | - | - | - | - | You can only send sales documents | ref self._get_mail_template(); mở account.move.send; gọi _get_mail_template |

### `action_sinvoice_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:558 | Không | - | - | - | - | - | This invoice is not a S-Invoice.; This invoice is not rejected by Tax Authority. | gọi action_process_edi_web_services,button_cancel_posted_moves |

### `action_sinvoice_credit_note_information`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move_information_adjustment.py:124 | Không | - | - | - | - | - | - | gọi action_reverse |

### `action_smart_create_counterpart`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move.py:131 | Không | - | - | - | - | - | - | - |

### `action_switch_move_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4193 | Không | - | name, currency_id, fiscal_position_id, line_ids, move_type | - | - | - | You cannot switch the type of a document with an existing sequence number.; This action isn't available for this document. | gọi write |

### `action_sync_lines_for_credit_note_information`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move_information_adjustment.py:115 | Không | - | invoice_line_ids | tạo ? | - | - | - | - |

### `action_sync_sinvoice_tax_status`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:445 | Không | - | - | - | - | - | Something wrong when sync S-Invoice tax status. Debugger information below:  %s | - |

### `action_synch_legal_number`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_legal_invoice_number | Tùy chỉnh Xboss | models/account_move.py:21 | Không | - | name, old_number, payment_reference | - | - | - | Only the users in the group %s can carry out this action. Please ask them for help if you still need to get this done. | ref account.group_account_manager; message_post; gọi write |

### `action_transfer_payable_receivable_btn`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_move.py:8 | Không | - | - | - | - | - | The %s is not an invoice or a bill to transfer its receivable or payable amount to another partner.; The %s must be not paid or partially paid to get its due amount transferred to another partner. | gọi is_invoice |

### `action_unlink_ctp`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:374 | Không | - | countered, ctp_aml_ids | - | - | - | - | - |

### `action_update_fpos_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4155 | Không | - | - | - | - | - | - | - |

### `action_view_account_assets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_move.py:30 | Không | - | - | - | - | 1 | - | ref xb_account_asset.view_account_asset_asset_form |

### `action_view_debit_notes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_debit_note | Chuẩn Odoo | models/account_move.py:22 | Không | - | - | - | - | - | - | mở account.move |

### `action_view_job_cost_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/account_move.py:30 | Không | - | - | - | - | - | - | - |

### `action_view_landed_costs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_landed_costs | Chuẩn Odoo | models/account_move.py:42 | Không | - | - | - | - | - | - | ref stock_landed_costs.view_stock_landed_cost_tree2 |

### `action_view_payment_transactions`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_move.py:82 | Không | - | - | - | - | - | - | - |

### `action_view_pickings`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_picking_invoice | Tùy chỉnh Xboss | models/account_move.py:42 | Không | - | create, res_id, views | - | - | - | - | - |

### `action_view_purchase_bill_price_diff_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_stock | Tùy chỉnh Xboss | models/account_move.py:137 | Không | - | - | - | - | - | - | ref action_xmlid |

### `action_view_reimbursements`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_advance_opening | Tùy chỉnh Xboss | models/account_move.py:21 | Không | - | - | - | - | - | - | ref hr_expense.view_hr_expense_sheet_form |

### `action_view_related_ipc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management_foreign_trade | Tùy chỉnh Xboss | models/account_move.py:56 | Không | - | create, res_id, views | - | - | - | - | - |

### `action_view_source_purchase_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/account_invoice.py:123 | Không | - | domain, res_id, views | - | - | - | - | ref purchase.purchase_order_form |

### `action_view_source_sale_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/account_move.py:132 | Không | - | domain, res_id, views | - | - | - | - | ref sale.view_order_form |

### `action_view_timesheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/account_move.py:45 | Không | - | - | - | - | - | - | mở account.analytic.line |

### `action_view_transfer_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/account_move.py:35 | Không | - | - | - | - | - | - | ref account.view_move_form |

### `button_abandon_cancel_posted_posted_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:342 | Không | - | blocking_level, error, state | - | - | - | - | message_post |

### `button_force_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:282 | Không | - | - | - | - | - | - | message_post; gọi button_cancel |

### `button_process_edi_web_services`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_move.py:374 | Không | - | - | - | - | - | - | gọi action_process_edi_web_services |

### `button_request_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4363 | Không | - | - | - | - | - | You can only request a cancellation for invoice sent to the government. | - |

### `button_set_checked`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4310 | Không | - | to_check | - | - | - | - | - |

### `button_update_prices_from_pricelist`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_invoice_pricelist | Tùy chỉnh Xboss | models/account_move.py:63 | Không | - | - | - | - | - | - | - |

### `check_currency_id`
Decorator: `api.onchange('manual_currency_rate_active', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | models/account_move.py:35 | Không | - | manual_currency_rate_active | - | - | - | Company currency and invoice currency same, You can not add manual Exchange rate for same currency. | - |

### `check_field_access_rights`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2453 | Có | 0/2 | - | - | - | - | - | - |

### `check_issue_adjustment_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:312 | Không | - | - | - | - | - | S-Invoice Origin Legal Number and Origin Issue Date are not set. | - |

### `check_move_sequence_chain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:2621 | Không | - | - | - | - | - | - | - |

### `check_sinvoice_origin_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_move.py:11 | Không | - | - | - | - | - | S-Invoice Origin Legal Number and Origin Issue Date are not set. | - |

### `custom_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_frm | Tùy chỉnh Xboss | models/account_move.py:64 | Có | 0/2 | account_credit, label | - | - | - | - | - |

### `do_merge`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move.py:548 | Không | - | invoice_origin, move_id, payment_reference, transaction_ids | - | - | - | - | gọi _get_merge_draft_invoices |

### `get_inbound_types`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4547 | Không | - | - | - | - | - | - | - |

### `get_invoice_localisation_fields_required_to_invoice`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:5221 | Không | - | - | - | - | - | - | - |

### `get_invoice_pdf_report_attachment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4783 | Không | - | - | - | - | - | - | gọi _get_invoice_report_filename |

### `get_invoice_types`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4523 | Không | - | - | - | - | - | - | gọi get_purchase_types,get_sale_types |

### `get_outbound_types`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4554 | Không | - | - | - | - | - | - | - |

### `get_portal_last_transaction`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_move.py:63 | Không | - | - | - | - | 1 | - | - |

### `get_purchase_types`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4540 | Không | - | - | - | - | - | - | - |

### `get_sale_types`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4533 | Không | - | - | - | - | - | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:655 | Có | 0/1 | - | - | - | - | - | - |

### `is_entry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4529 | Không | - | - | - | - | - | - | - |

### `is_inbound`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4550 | Không | - | - | - | - | - | - | gọi get_inbound_types |

### `is_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4526 | Không | - | - | - | - | - | - | gọi is_purchase_document,is_sale_document |

### `is_outbound`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4557 | Không | - | - | - | - | - | - | gọi get_outbound_types |

### `is_purchase_document`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4543 | Không | - | - | - | - | - | - | gọi get_purchase_types |

### `message_new`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4915 | Có | 0/18 | - | - | - | - | - | gọi _compute_name |

### `open_created_caba_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4176 | Không | - | - | - | - | - | - | ref account.view_move_tree; mở account.move |

### `open_reconcile_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4127 | Không | - | - | - | - | - | - | - |

### `payment_action_capture`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_move.py:67 | Không | - | - | - | - | 1 | - | - |

### `payment_action_void`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_move.py:75 | Không | - | - | - | - | 1 | - | - |

### `preview_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move.py:4265 | Không | - | - | - | - | - | - | mở ir.actions.act_url |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| just_workflow_engine | models/base.py:345 | `VM` | `get_view` | `new_fields_view_get` | - |
| xb_purchase_stock | models/account_move.py:44 | `PurchaseStockAccountMove` | `_post` | `_post` | account.move |
| hotfix_account_7 | models/account_move.py:25 | `MoveOrigin` | `_compute_payment_reference` | `_compute_payment_reference` | account.move |
| hotfix_account_7 | models/account_move_line.py:24 | `AccountMoveLine` | `_compute_name` | `_compute_name` | - |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_move_journal_line | Journal Entries | tree,kanban,form,activity | - | {'default_move_type': 'entry', 'search_default_posted':1, 'view_no_maturity': True} | account |
| action_move_out_invoice_type | Invoices | tree,kanban,form,activity | [('move_type', '=', 'out_invoice')] | {'default_move_type': 'out_invoice'} | account |
| action_move_out_refund_type | Credit Notes | tree,kanban,form,activity | [('move_type', '=', 'out_refund')] | {'default_move_type': 'out_refund', 'display_account_trust': True} | account |
| action_move_in_invoice_type | Bills | tree,kanban,form,activity | [('move_type', '=', 'in_invoice')] | {'default_move_type': 'in_invoice', 'display_account_trust': True} | account |
| action_move_in_refund_type | Refunds | tree,kanban,form,activity | [('move_type', '=', 'in_refund')] | {'default_move_type': 'in_refund'} | account |
| action_move_out_receipt_type | Receipts | tree,kanban,form,activity | [('move_type', '=', 'out_receipt')] | {'default_move_type': 'out_receipt'} | account |
| action_move_in_receipt_type | Receipts | tree,kanban,form,activity | [('move_type', '=', 'in_receipt')] | {'default_move_type': 'in_receipt', 'display_account_trust': True} | account |
| action_move_line_form | Entries | - | - | - | account |
| res_partner_action_supplier_bills | Vendor Bills | tree,form,graph | [('move_type','in',('in_invoice', 'in_refund'))] | {'search_default_partner_id': active_id, 'default_move_type': 'in_invoice', 'default_partner_id': active_id} | account |
| act_res_partner_2_supplier_invoices | Vendor Bills | tree,form,graph | [('move_type','in',('in_invoice', 'in_refund'))] | {'search_default_partner_id': active_id, 'default_move_type': 'in_invoice', 'default_partner_id': active_id} | purchase |
| action_invoice_salesteams | Invoices | tree,form,kanban | [             ('state', '=', 'posted'),             ('move_type', 'in', ['out_invoice', 'out_refund'])] | {                 'search_default_team_id': [active_id],                 'default_team_id': active_id,                 'default_move_type':'out_invoice',                 'move_type':'out_invoice',     | sale |
| action_down_payment_invoice | Down Payment Invoices | tree,kanban,form,activity | [('move_type', '=', 'out_invoice'), ('is_advance', '=', True)] | {'default_move_type': 'out_invoice', 'create': False} | xb_account |
| action_down_payment_bill | Down Payment Bills | tree,kanban,form,activity | [('move_type', '=', 'in_invoice'), ('is_advance', '=', True)] | {'default_move_type': 'in_invoice', 'display_account_trust': True, 'create': False} | xb_account |
| action_purchase_move_in_invoice_type | Vendor Bills | tree,kanban,form,activity | [('move_type', '=', 'in_invoice')] | {'default_move_type': 'in_invoice', 'display_account_trust': True, 'search_default_in_invoice': 1} | xb_purchase |
| action_view_generated_transfer | Generated Transfers | tree,form | - | - | xb_account_auto_transfer |
| expense_entry_action | Journal Entries | tree,kanban,form | - | {'default_move_type': 'entry', 'view_no_maturity': True} | xb_hr_expense |
| action_custom_declaration_import_account_move | Journal Entries | tree,form | - | {'search_default_custom_declaration_import_id': [active_id], 'default_custom_declaration_import_id': active_id} | xb_foreign_trade_import |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_move_out_invoice_type | - | - | - | account |
| menu_action_move_out_refund_type | - | - | - | account |
| menu_action_move_out_receipt_type | - | - | account.group_sale_receipts | account |
| menu_action_move_in_invoice_type | - | - | - | account |
| menu_action_move_in_refund_type | - | - | - | account |
| menu_action_move_in_receipt_type | - | - | account.group_purchase_receipts | account |
| menu_action_move_journal_line_form | - | - | account.group_account_readonly | account |
| menu_action_down_payment_invoice | - | account.menu_finance_receivables | - | xb_account |
| menu_action_down_payment_bill | - | account.menu_finance_payables | - | xb_account |
| menu_action_purchase_move_in_invoice_type | - | menu_purchase_control | - | xb_purchase |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| account_invoices | Invoices | qweb-pdf | account.report_invoice_with_payments | - | account |
| action_account_original_vendor_bill | Original Bills | qweb-pdf | account.report_original_vendor_bill | - | account |
| account_invoices_without_payment | Invoices without Payment | qweb-pdf | account.report_invoice | - | account |
| customer_progress_billing_custom | Progress Billing | qweb-pdf | odoo_customer_progress_billing.report_progress_bill | - | odoo_customer_progress_billing |
| act_report_account_move_journal_entry | Journal Entry | qweb-pdf | l10n_vn_xb.report_account_move_journal_entry | l10n_vn_xb.report_paperformat_template_paperformat_portrait | l10n_vn_xb |
| account_move_action_payment_receipt | Payment Receipt (Template 01-TT/02-TT) | qweb-pdf | l10n_vn_xb.report_account_move_payment_receipt | l10n_vn_xb.report_paperformat_template_paperformat_portrait | l10n_vn_xb |
| action_print_journal_entries | Journal Entries | controller | journal_entries_report | - | xb_account_reports |
| report_phieu_nhap_mua_xlsx | Phiếu Nhập Mua (XLSX) | controller | cc1_frm.phieu_nhap_mua_xlsx | - | cc1_frm |
| report_phieu_nhap_mua_pdf | Phiếu Nhập Mua (PDF) | controller | cc1_frm.phieu_nhap_mua_pdf | - | cc1_frm |
| report_chung_tu_ke_toan_xlsx | Chứng từ kế toán_mẫu mới (XLSX) | controller | cc1_frm.chung_tu_ke_toan_xlsx | - | cc1_frm |
| report_chung_tu_ke_toan_pdf | Chứng từ kế toán_mẫu mới (PDF) | controller | cc1_frm.chung_tu_ke_toan_pdf | - | cc1_frm |
| report_chung_tu_hach_toan | Chứng từ hạch toán | controller | cc1_frm.chung_tu_hach_toan | - | cc1_frm |
| report_chung_tu_hach_toan_cn | Chứng từ hạch toán công nợ | controller | cc1_frm.chung_tu_hach_toan_cn | - | cc1_frm |
| timesheet_report_account_move | Timesheets | qweb-pdf | sale_timesheet.report_timesheet_account_move | - | sale_timesheet |

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_auto_post_draft_entry | Account: Post draft entries with auto_post enabled and accounting date up to today | 1 days | - | model._autopost_draft_entries() | account |
| ir_cron_account_move_send | Send invoices automatically | 1 days | - | model._cron_account_move_send(job_count=20) | account |
| ir_cron_ensure_download_einvoice_file | Auto Download E-invoice Converted Files | 1 days | - | model._cron_auto_download_einvoice_converted_files() | l10n_vn_xb_edi |
| ir_cron_ensure_download_einvoice_representation_file | Auto Download E-invoice Representation Files | 1 days | - | model._cron_auto_download_einvoice_representation_files() | l10n_vn_xb_edi |
| ir_cron_sync_sinvoice_tax_status | S-Invoice: Sync Tax Authority Status | 30 minutes | True | model._cron_sync_sinvoice_tax_status(job_count=10) | l10n_vn_xb_accounting_sinvoice |
| ir_cron_alert_sinvoice_failures | S-Invoice: Alert Unsuccessful E-Invoices | 1 hours | True | model._cron_alert_sinvoice_failures() | l10n_vn_xb_accounting_sinvoice |

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| model_account_move_action_share | Share | code | account.model_account_move | account |
| action_move_switch_move_type | Switch into invoice/credit note | code | account.model_account_move | account |
| action_move_export_zip | Export ZIP | code | account.model_account_move | account |
| action_account_invoice_from_list | Register Payment | code | account.model_account_move | account |
| invoice_send | Send & Print | code | model_account_move | account |
| action_move_debit_note | Debit Note | code | account.model_account_move | account_debit_note |
| ir_actions_server_invoice_legacy_cancel | Cancel Legacy Invoice | code | account.model_account_move | xb_account |
| action_server_delete_counterparts | Delete Counterparts | code | model_account_move | xb_account_counterpart |
| action_server_create_counterparts | Generate Counterparts | code | model_account_move | xb_account_counterpart |
| action_server_account_move_report_flag_off | Flag Report Off | code | model_account_move | xb_accounting_entry_report_flag |
| action_server_account_move_report_flag_on | Flag Report On | code | model_account_move | xb_accounting_entry_report_flag |
| action_server_synch_legal_number | Synchronize Legal Number to Invoice Number | code | model_account_move | xb_legal_invoice_number |
| action_server_sync_einvoice_status | Synchronize VN-Einvoice Information | code | model_account_move | l10n_vn_xb_edi |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_template_edi_invoice | Invoice: Sending | {{ object.company_id.name }} Invoice (Ref {{ object.name or 'n/a' }}) | - | {{ object.partner_id.id }} | account |
| email_template_edi_credit_note | Credit Note: Sending | {{ object.company_id.name }} Credit Note (Ref {{ object.name or 'n/a' }}) | - | {{ object.partner_id.id }} | account |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| account_move_comp_rule | Account Entry | [('company_id', 'in', company_ids)] | - | - | account |
| account_move_see_all | All Journal Entries | [(1, '=', 1)] | ['account.group_account_invoice'] | - | account |
| account_invoice_rule_portal | Portal Personal Account Invoices | [('state', 'not in', ('cancel', 'draft')), ('move_type', 'in', ('out_invoice', 'out_refund', 'in_invoice', 'in_refund')), ('message_partner_ids','child_of',[user.commercial_partner_id.id])] | ['base.group_portal'] | - | account |
| account_move_rule_group_readonly | Readonly Move | [(1, '=', 1)] | ['account.group_account_readonly'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | account |
| account_move_rule_group_invoice | Readonly Move | [(1, '=', 1)] | ['account.group_account_invoice'] | - | account |
| hr_expense_team_approver_account_move_rule | Expense Team Approver Account Move | [('line_ids.expense_id', '!=', False)] | ['hr_expense.group_hr_expense_team_approver'] | - | hr_expense |
| purchase_user_account_move_rule | Purchase User Account Move | [('move_type', 'in', ('in_invoice', 'in_refund', 'in_receipt'))] | ['purchase.group_purchase_user'] | - | purchase |
| account_invoice_rule_see_personal | Personal Invoices | [('move_type', 'in', ('out_invoice', 'out_refund')), '\|', ('invoice_user_id', '=', user.id), ('invoice_user_id', '=', False)] | ['sales_team.group_sale_salesman'] | - | sale |
| account_invoice_rule_see_all | All Invoices | [('move_type', 'in', ('out_invoice', 'out_refund'))] | ['sales_team.group_sale_salesman_all_leads'] | - | sale |
| hr_expense_team_approver_account_move_rule_new | Expense Team Approver Account Move New | ['\|', '\|', ('line_ids.hr_expense_ids', '!=', False), ('line_ids.expense_advance_line_ids', '!=', False), ('line_ids.expense_id', '!=', False)] | ['hr_expense.group_hr_expense_team_approver'] | - | xb_hr_expense_advance_opening |
| hr_payroll_account_move_rule | HR Payroll Account Move | [('payslip_run_ids', '!=', False)] | ['xb_hr_payroll.group_hr_payroll_user'] | - | xb_hr_payroll_account_request |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_manager` | R--- | account |
| `account.group_account_readonly` | R--- | account |
| `account.group_account_invoice` | RWCD | account |
| `base.group_portal` | R--- | account |
| `hr_expense.group_hr_expense_team_approver` | R--- | hr_expense |
| `group_purchase_user` | RWCD | purchase |
| `sales_team.group_sale_salesman` | R--- | sale |
| `base.group_user` | R--- | xb_hr_expense_employee_advance_request |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `base.group_portal` | Portal | - |
| `base.base.group_portal` | - | - |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `sales_team.group_sale_salesman` | User: Own Documents Only | base.group_user |
| `sales_team.group_sale_salesman_all_leads` | User: All Documents | group_sale_salesman |
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_invoice` | Billing | base.group_user |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `project.base.group_user` | - | group_project_milestone |
| `project.base.group_portal` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `stock.base.group_portal` | - | stock.group_production_lot |
| `website.base.group_portal` | - | website.website_page_controller_expose |
| `hr_expense.group_hr_expense_team_approver` | Team Approver | base.group_user |
| `purchase.group_purchase_user` | User | base.group_user |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |
| `xb_account_accountant.account.group_account_invoice` | - | - |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `xb_hr_payroll.group_hr_payroll_user` | Officer | xb_hr_payroll.group_hr_payroll_team_leader, hr.group_hr_user, hr_contract.group_hr_contract_employee_manager |
| `xb_account_asset.account.group_account_manager` | - | group_asset_manager |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | hotfix_account_move_unique_name_company/models/account_move.py:13 _auto_init | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account/models/account_move.py:25 _auto_init | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | hrr4_frm/models/account_move.py:30 _sync_unbalanced_lines | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_account/models/account_move.py:708 _sync_dynamic_line | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_account_21/models/account_move.py:67 _sync_dynamic_line | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_account_unique_ref/models/account_move.py:61 open_duplicated_ref_bill_view | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_account_accountant/models/account_move.py:29 _search_lines_count | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | hotfix_account_21/models/account_move.py:12 _align_needed_term_keys | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_account_21/models/account_move.py:57 _sync_dynamic_line_changed_vals | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_account/models/account_move.py:380 _get_group_unbalanced_moves | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_counterpart/model/account_move.py:74 action_delete_counterpart | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | el_global_analytic_distribution/models/account_move.py:32 update_analytic_distribution | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_account_analytic_enforce/models/account_move.py:16 update_analytic_distribution | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_l10n_vn_xb_edi/models/account_move.py:7 update_analytic_distribution | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_l10n_vn_xb_edi2/models/account_move.py:7 update_analytic_distribution | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_l10n_vn_xb_edi3/models/account_move.py:7 update_analytic_distribution | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_account_payment_2/models/account_move.py:19 _enrich_payments_widget | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_account_payment_2/models/account_move.py:48 _prepare_enriched_payments_widgets | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_account_payment_2/models/account_move.py:87 _prepare_outstanding_widget_extra_vals | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_account_payment_2/models/account_move.py:120 _get_outstanding_display_info | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_parent_account/models/account_move.py:9 check_post_parent_account | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_account_unique_ref/models/account_move.py:98 _fetch_duplicate_supplier_reference_new | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_unique_ref/models/account_move.py:196 _fetch_duplicate_supplier_reference_with_payment | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_unique_ref/models/account_move.py:250 _fetch_duplicate_supplier_reference_with_expense | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | hotfix_l10n_vn_xb_edi5/models/account_move.py:22 _set_serial_no_ref | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | l10n_vn_xb_edi/models/account_move.py:297 _cron_auto_download_einvoice_converted_files | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | l10n_vn_xb_edi/models/account_move.py:349 _cron_auto_download_einvoice_representation_files | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | hotfix_sinvoice_replace_invoice/models/account_move.py:42 action_edi_replace_invoice | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_sinvoice_replace_invoice/models/account_move.py:54 action_open_sinvoice_replace_invoices | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_sinvoice_replace_invoice/models/account_move.py:71 action_cancel_by_replace_invoice | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_sinvoice_5/models/account_move.py:26 _get_sinvoice_payment_method_data | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_l10n_vn_xb_accounting_sinvoice_8/models/account_move.py:27 _load_sinvoice_origin_move | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | just_workflow_engine/models/base.py:345 | Gán thay hàm VM.get_view = new_fields_view_get: thay toàn bộ hàm, không theo thứ tự kế thừa (chưa xác định được model của class, cần kiểm tay) |
| monkey_patch | Cao | xb_purchase_stock/models/account_move.py:44 | Gán thay hàm PurchaseStockAccountMove._post = _post: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_account_7/models/account_move.py:25 | Gán thay hàm MoveOrigin._compute_payment_reference = _compute_payment_reference: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_account_7/models/account_move_line.py:24 | Gán thay hàm AccountMoveLine._compute_name = _compute_name: thay toàn bộ hàm, không theo thứ tự kế thừa (chưa xác định được model của class, cần kiểm tay) |
| silent_except | Trung bình | xb_account/models/account_move.py:131 _compute_invoice_date_due | Bắt lỗi rồi bỏ qua im lặng |
| sudo | Trung bình | xb_accounting_entry_report_flag/models/account_move.py:18 copy_data | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | l10n_vn_xb_einvoice_sync_base/models/account_move.py:7 write | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_asset/models/account_move.py:106 unlink | Chạy quyền hệ thống (3 chỗ) |
| sudo | Trung bình | xb_stock_asset/models/account_move.py:64 unlink | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_asset/models/account_move.py:83 _post | Chạy quyền hệ thống (5 chỗ) |
| sudo | Trung bình | xb_foreign_trade_import/models/account_move.py:20 _post | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_stock_asset/models/account_move.py:30 _post | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_stock_asset_equipment/models/account_move.py:7 _post | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | cc1_parent_account/models/account_move.py:14 action_post | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_asset/models/account_move.py:43 action_post | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_parent_account/models/account_move.py:14 action_post | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_stock_asset/models/account_move.py:8 action_post | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_asset/models/account_move.py:63 button_draft | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_foreign_trade_import/models/account_move.py:13 button_draft | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | l10n_vn_xb_accounting_sinvoice/models/account_move.py:344 button_draft | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_sinvoice_replace_invoice/models/account_move.py:65 button_draft | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_inter_company_invoice/models/account_move.py:15 button_cancel | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_asset/models/account_move.py:74 button_cancel | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_account_base/models/account_move.py:35 action_view_transfer_moves | Tham chiếu cứng: account.view_move_form |
| sudo | Trung bình | xb_inter_company_invoice/models/account_move.py:35 _generate_inter_comp_invoice | Chạy quyền hệ thống (7 chỗ) |
| sudo | Trung bình | xb_inter_company_sale_purchase/models/account_move.py:7 _generate_inter_comp_invoice | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_account/models/account_move.py:459 action_open_move_line_views | Tham chiếu cứng: xb_account.action_move_line_views_form |
| env_ref | Trung bình | xb_account/models/account_move.py:649 action_open_move_reference | Tham chiếu cứng: account.view_move_form |
| sudo | Trung bình | xb_account/models/account_move.py:659 action_cancel_legacy_invoice | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_legal_invoice_number/models/account_move.py:21 action_synch_legal_number | Tham chiếu cứng: account.group_account_manager |
| env_ref | Trung bình | xb_purchase_requisition/models/account_move.py:9 action_open_requisition | Tham chiếu cứng: purchase_requisition.view_purchase_requisition_form |
| sudo | Trung bình | xb_purchase_stock/models/account_move.py:98 _create_activities_for_price_diff_entries | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_purchase_stock/models/account_move.py:98 _create_activities_for_price_diff_entries | Tham chiếu cứng: activity_type_xmlid |
| env_ref | Trung bình | xb_purchase_stock/models/account_move.py:137 action_view_purchase_bill_price_diff_report | Tham chiếu cứng: action_xmlid |
| sudo | Trung bình | xb_account_asset/models/account_move.py:30 action_view_account_assets | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_account_asset/models/account_move.py:30 action_view_account_assets | Tham chiếu cứng: xb_account_asset.view_account_asset_asset_form |
| sudo | Trung bình | xb_hr_employee_advance/models/account_move.py:28 _validate_advance_reconcile_line | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_sale_subscription/models/account_move.py:37 _prepare_schedule_activity_for_order_of_invoice | Tham chiếu cứng: mail.mail_activity_data_warning |
| sudo | Trung bình | xb_sale_subscription/models/account_move.py:56 _generate_invoice_payment_link | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | cc1_frm/models/account_move.py:34 _get_default_vendor_bill_payment_term | Tham chiếu cứng: account.account_payment_term_30days |
| sudo | Trung bình | xb_account_analytic_enforce/models/account_move.py:36 _get_view | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/account_move.py:21 _check_sheet_lock_ref_amount | Chạy quyền hệ thống (3 chỗ) |
| env_ref | Trung bình | xb_hr_expense_advance_opening/models/account_move.py:21 action_view_reimbursements | Tham chiếu cứng: hr_expense.view_hr_expense_sheet_form |
| env_ref | Trung bình | l10n_vn_xb_edi/models/account_move.py:113 _get_l10n_vn_edi_currency_rate | Tham chiếu cứng: base.VND |
| env_ref | Trung bình | l10n_vn_xb_edi/models/account_move.py:128 action_l10n_vn_edi_prepend_vietnamese_description_to_invoice_lines | Tham chiếu cứng: account.group_account_invoice |
| env_ref | Trung bình | l10n_vn_xb_edi/models/account_move.py:297 _cron_auto_download_einvoice_converted_files | Tham chiếu cứng: l10n_vn_xb_edi.ir_cron_ensure_download_einvoice_file |
| env_ref | Trung bình | l10n_vn_xb_edi/models/account_move.py:349 _cron_auto_download_einvoice_representation_files | Tham chiếu cứng: l10n_vn_xb_edi.ir_cron_ensure_download_einvoice_representation_file |
| sudo | Trung bình | l10n_vn_xb_accounting_sinvoice/models/account_move.py:406 _load_sinvoice_origin_move | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_l10n_vn_xb_accounting_sinvoice_8/models/account_move.py:27 _load_sinvoice_origin_move | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | l10n_vn_xb_accounting_sinvoice/models/account_move.py:453 _cron_sync_sinvoice_tax_status | Tham chiếu cứng: mail.mail_activity_data_todo, l10n_vn_xb_accounting_sinvoice.ir_cron_sync_sinvoice_tax_status |
| sudo | Trung bình | l10n_vn_xb_accounting_sinvoice/models/account_move.py:577 _cron_alert_sinvoice_failures | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | l10n_vn_xb_accounting_sinvoice/models/account_move.py:577 _cron_alert_sinvoice_failures | Tham chiếu cứng: l10n_vn_xb_accounting_sinvoice.mail_template_sinvoice_failure_alert |
| sudo | Trung bình | hotfix_l10n_vn_xb_accounting_sinvoice_16/models/account_move.py:35 _sinvoice_get_tax_sync_failed_activities | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | hotfix_l10n_vn_xb_accounting_sinvoice_16/models/account_move.py:35 _sinvoice_get_tax_sync_failed_activities | Tham chiếu cứng: mail.mail_activity_data_todo |
| stacked_overrides | Trung bình | write | 8 module Xboss lần lượt ghi đè hàm này (xb_account_accountant, xb_account, xb_purchase_receipt, xb_account_lock_date, xb_account_ipc, xb_hr_expense_employee_advance_request...); chỉ bản cuối và các tầ |
| stacked_overrides | Trung bình | unlink | 5 module Xboss lần lượt ghi đè hàm này (xb_account_counterpart, xb_loan_management, xb_account_asset, xb_sale_subscription, xb_stock_asset); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _post | 11 module Xboss lần lượt ghi đè hàm này (account_move_name_sequence, xb_account, xb_hr_expense, xb_purchase_stock, xb_account_asset, xb_foreign_trade_import...); chỉ bản cuối và các tầng nó gọi super  |
| stacked_overrides | Trung bình | action_post | 24 module Xboss lần lượt ghi đè hàm này (account_spread_cost_revenue, xb_inter_company_invoice, xb_account, xb_account_lock_date, xb_purchase_requisition, cc1_parent_account...); chỉ bản cuối và các t |
| stacked_overrides | Trung bình | button_draft | 10 module Xboss lần lượt ghi đè hàm này (account_spread_cost_revenue, xb_account_reconciliation, xb_account, xb_hr_expense, xb_loan_management, xb_account_asset...); chỉ bản cuối và các tầng nó gọi su |
| stacked_overrides | Trung bình | button_cancel | 4 module Xboss lần lượt ghi đè hàm này (account_spread_cost_revenue, xb_inter_company_invoice, xb_purchase_stock, xb_account_asset); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | update_analytic_distribution | 6 module Xboss lần lượt ghi đè hàm này (xb_account_analytic, el_global_analytic_distribution, xb_account_analytic_enforce, hotfix_l10n_vn_xb_edi, hotfix_l10n_vn_xb_edi2, hotfix_l10n_vn_xb_edi3); chỉ b |
| todo_debug | Thấp | xb_account/models/account_move.py:708 _sync_dynamic_line | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_account_base/models/account_move.py:47 _unlink_forbid_parts_of_chain | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_account_counterpart/model/account_move.py:125 _delete_counterpart | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | account_move_name_sequence/models/account_move.py:15 | Trường sequence_prefix không có trên view nào đã quét |
| field_not_on_view | Thấp | account_move_name_sequence/models/account_move.py:16 | Trường sequence_number không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/account_move.py:8 | Trường reversed_entry_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/account_move.py:9 | Trường transfer_move_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_inter_company_invoice/models/account_move.py:8 | Trường inter_comp_invoice_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move.py:43 | Trường is_opening không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move.py:51 | Trường is_manyxmany không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb/models/account_move.py:7 | Trường in_out_payment không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense/models/account_move.py:11 | Trường expense_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_legal_invoice_number/models/account_move.py:9 | Trường old_number không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_stock/models/account_move.py:50 | Trường price_diff_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/models/account_move.py:8 | Trường account_asset_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/models/account_move.py:15 | Trường asset_depreciation_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/models/account_move.py:16 | Trường revaluation_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/models/account_move.py:17 | Trường account_asset_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_subscription/models/account_move.py:8 | Trường is_subscription_invoice không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_subscription/models/account_move.py:9 | Trường subscr_invoice_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_picking_invoice/models/account_move.py:9 | Trường picking_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_business_offset/models/account_move.py:8 | Trường business_offset_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/account_move.py:10 | Trường opening_entries không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_advance_opening/models/account_move.py:8 | Trường reimbursement_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_workflow_request/models/account_move.py:11 | Trường is_ready_apr không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_workflow_request/models/account_move.py:12 | Trường is_linked_apr không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll_account_request/models/account_move.py:8 | Trường payslip_run_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management_foreign_trade/models/account_move.py:9 | Trường related_ipc_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_joint_venture_agreement/models/account_move.py:7 | Trường joint_venture_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_joint_venture_agreement/models/account_move.py:9 | Trường is_joint_venture_agreement không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_unique_ref/models/account_move.py:12 | Trường force_pass_unique_ref không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/account_move.py:19 | Trường posted_user_id không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/account_move.py:22 | Trường l10n_vn_edi_representation_pdf_id không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/account_move.py:28 | Trường l10n_vn_edi_official_representation_id không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/account_move.py:34 | Trường l10n_vn_edi_converted_file_id không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/account_move.py:43 | Trường einvoice_service_id không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/account_move.py:44 | Trường einvoice_service_mode không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/account_move.py:48 | Trường reversed_entry_edi_state không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/account_move.py:49 | Trường einvoice_api_version không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/account_move.py:50 | Trường account_einvoice_template_id không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/account_move.py:51 | Trường account_einvoice_type_id không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/account_move.py:56 | Trường failed_cron_download_einvoice_file_times không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/account_move.py:60 | Trường failed_cron_download_einvoice_representation_file_times không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/account_move.py:64 | Trường einvoice_required_date_invoice không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_accounting_sinvoice/models/account_move.py:52 | Trường sinvoice_reservation_code không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_accounting_sinvoice/models/account_move.py:76 | Trường sinvoice_replace_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_accounting_sinvoice/models/account_move_information_adjustment.py:10 | Trường reversed_entry_partner_id không có trên view nào đã quét |
| overrides_core | Thông tin | hotfix_account_move_unique_name_company/models/account_move.py:13 _auto_init | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move.py:25 _auto_init | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move.py:67 _compute_payment_reference | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_account_5/models/account_move.py:8 _compute_payment_reference | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_account_7/models/account_move.py:14 _compute_payment_reference | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/account_move.py:18 _compute_date | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | account_move_name_sequence/models/account_move.py:91 _compute_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_debit_note/models/account_move.py:40 _compute_type_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_frm/models/account_move.py:39 _compute_invoice_payment_term_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move.py:131 _compute_invoice_date_due | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | account_invoice_pricelist/models/account_move.py:46 _compute_currency_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move.py:194 _compute_needed_terms | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_account_21/models/account_move.py:52 _compute_needed_terms | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/account_move.py:23 _compute_needed_terms | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_payment/models/account_move.py:12 _compute_payments_widget_to_reconcile_info | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_account_payment_2/models/account_move.py:11 _compute_payments_widget_to_reconcile_info | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_manual_currency_exchange_rate/models/account_move.py:41 _compute_payments_widget_to_reconcile_info | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_payment/models/account_move.py:16 _compute_payments_widget_reconciled_info | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_account_payment_2/models/account_move.py:15 _compute_payments_widget_reconciled_info | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_adjust/models/account_move.py:18 _compute_tax_totals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_unique_ref/models/account_move.py:28 _compute_duplicated_ref_ids | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | account_move_name_sequence/models/account_move.py:72 _fetch_duplicate_supplier_reference | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_frm/models/account_move.py:86 _inverse_partner_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_frm/models/account_move.py:92 _inverse_currency_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hrr4_frm/models/account_move.py:9 _inverse_payment_reference | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | account_move_name_sequence/models/account_move.py:82 _onchange_journal_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | account_spread_cost_revenue/models/account_move.py:40 _get_unbalanced_moves | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_reconciliation/models/account_move.py:31 _synchronize_business_models | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hrr4_frm/models/account_move.py:30 _sync_unbalanced_lines | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move.py:708 _sync_dynamic_line | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_account_21/models/account_move.py:67 _sync_dynamic_line | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hrr4_frm/models/account_move.py:22 _sync_dynamic_line | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_accounting_entry_report_flag/models/account_move.py:18 copy_data | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_bank_currency_rate/models/account_move.py:34 copy | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move.py:690 _get_protected_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_account_request/models/account_move.py:9 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_accountant/models/account_move.py:17 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move.py:478 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_receipt/models/account_move.py:7 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_lock_date/models/account_move.py:36 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_ipc/models/account_move.py:37 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/account_move.py:30 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_expense_tax_nosync/models/account_move.py:66 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_einvoice_sync_base/models/account_move.py:7 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_base/models/account_move.py:47 _unlink_forbid_parts_of_chain | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_counterpart/model/account_move.py:31 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_loan_management/models/account_move.py:20 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_asset/models/account_move.py:106 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/account_move.py:21 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_asset/models/account_move.py:64 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade_import/models/account_move.py:29 _compute_display_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move.py:838 onchange | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_debit_note/models/account_move.py:33 _get_move_display_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move.py:447 _get_all_reconciled_invoice_partials | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_refund_account/models/account_move.py:7 _reverse_moves | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | account_move_name_sequence/models/account_move.py:87 _post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move.py:283 _post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/account_move.py:71 _post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_stock/models/account_move.py:128 _post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_asset/models/account_move.py:83 _post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade_import/models/account_move.py:20 _post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_asset/models/account_move.py:30 _post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_asset_equipment/models/account_move.py:7 _post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_asset_tool/models/account_move.py:9 _post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_unique_ref/models/account_move.py:83 _post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_edi/models/account_move.py:244 _post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_unique_ref/models/account_move.py:61 open_duplicated_ref_bill_view | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | account_spread_cost_revenue/models/account_move.py:7 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_inter_company_invoice/models/account_move.py:23 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move.py:264 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_lock_date/models/account_move.py:22 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_requisition/models/account_move.py:16 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_parent_account/models/account_move.py:14 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | sh_register_payment_so_po/models/account_move.py:10 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_asset/models/account_move.py:43 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_parent_account/models/account_move.py:14 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_frm/models/account_move.py:59 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_analytic_enforce/models/account_move.py:9 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_asset/models/account_move.py:8 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_business_offset/models/account_move.py:10 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_ipc/models/account_move.py:7 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_job_costing_management_foreign_trade/models/account_move.py:26 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_approval/models/account_move.py:78 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_joint_venture_agreement/models/account_move.py:20 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_jva_1/models/account_move.py:7 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_warning_date/models/account_move.py:9 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_warning_date/models/account_move.py:9 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_accounting_sinvoice/models/account_move.py:382 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_cost_tracking/models/account_move.py:9 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_l10n_vn_xb_accounting_sinvoice_8/models/account_move.py:22 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_sinvoice_replace_invoice/models/account_move.py:78 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | account_payment_widget_amount/models/account_move_line.py:11 js_assign_outstanding_line | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/account_move.py:12 js_remove_outstanding_partial | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | account_spread_cost_revenue/models/account_move.py:35 button_draft | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_reconciliation/models/account_move.py:10 button_draft | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move.py:465 button_draft | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/account_move.py:51 button_draft | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_loan_management/models/account_move.py:28 button_draft | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_asset/models/account_move.py:63 button_draft | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_employee_advance/models/account_move.py:8 button_draft | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade_import/models/account_move.py:13 button_draft | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_accounting_sinvoice/models/account_move.py:344 button_draft | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_sinvoice_replace_invoice/models/account_move.py:65 button_draft | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | account_spread_cost_revenue/models/account_move.py:21 button_cancel | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_inter_company_invoice/models/account_move.py:15 button_cancel | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_stock/models/account_move.py:133 button_cancel | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_asset/models/account_move.py:74 button_cancel | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/account_move.py:45 is_sale_document | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_lock_date/models/account_move.py:11 _get_lock_date_message | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_edi/models/account_move.py:181 _get_invoice_legal_documents | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_debit_note/models/account_move.py:56 _creation_subtype | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move.py:858 _creation_message | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_debit_note/models/account_move.py:47 _creation_message | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_account_move_requirement_chatter/models/account_move.py:7 _get_mail_thread_data_attachments | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_account_request/models/account_move.py:38 _get_mail_thread_data_attachments | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_l10n_vn_xb_edi6/models/account_move.py:7 _get_mail_thread_data_attachments | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_loan_management/models/account_move.py:7 _invoice_paid_hook | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/account_move.py:62 _invoice_paid_hook | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_accounting_sinvoice/models/account_move.py:251 _invoice_paid_hook | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_accounting_sinvoice/models/account_move.py:289 button_cancel_posted_moves | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_asset_purchase/models/account_move.py:8 _onchange_purchase_auto_complete | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | stock_landed_costs_analytic/models/account_move.py:7 button_create_landed_costs | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_landed_cost/models/account_move.py:13 button_create_landed_costs | Ghi đè hàm chuẩn Odoo |
| cron | Thông tin | l10n_vn_xb_edi/data/scheduler_data.xml | Cron Auto Download E-invoice Converted Files (1 days) |
| cron | Thông tin | l10n_vn_xb_edi/data/scheduler_data.xml | Cron Auto Download E-invoice Representation Files (1 days) |
| cron | Thông tin | l10n_vn_xb_accounting_sinvoice/data/sinvoice_cron.xml | Cron S-Invoice: Sync Tax Authority Status (30 minutes) |
| cron | Thông tin | l10n_vn_xb_accounting_sinvoice/data/sinvoice_cron.xml | Cron S-Invoice: Alert Unsuccessful E-Invoices (1 hours) |

## Cần xác nhận kỹ thuật

- Module trùng tên trong source (bản Xboss được chọn nếu có): {"base_view_inheritance_extension": ["/Users/macmini/Documents/Code/xboss-odoo/pms-scm-frm/base_view_inheritance_extension", "/Users/macmini/Documents/Code/xboss-odoo/xboss/core/base_view_inheritance_extension"]}

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Post

- Điểm vào: Post (hàm action_post)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account (models/account_move.py:4281), Chuẩn Odoo, không gọi super
  2. account_spread_cost_revenue (models/account_move.py:7), Tùy chỉnh Xboss, gọi super
  3. xb_inter_company_invoice (models/account_move.py:23), Tùy chỉnh Xboss, gọi super
  4. sale (models/account_move.py:64), Chuẩn Odoo, gọi super
  5. xb_account (models/account_move.py:264), Tùy chỉnh Xboss, gọi super
  6. xb_account_lock_date (models/account_move.py:22), Tùy chỉnh Xboss, gọi super
  7. xb_purchase_requisition (models/account_move.py:16), Tùy chỉnh Xboss, gọi super
  8. cc1_parent_account (models/account_move.py:14), Tùy chỉnh Xboss, gọi super
  9. sh_register_payment_so_po (models/account_move.py:10), Tùy chỉnh Xboss, gọi super
  10. xb_account_asset (models/account_move.py:43), Tùy chỉnh Xboss, gọi super
  11. xb_parent_account (models/account_move.py:14), Tùy chỉnh Xboss, gọi super
  12. cc1_frm (models/account_move.py:59), Tùy chỉnh Xboss, gọi super
  13. xb_account_analytic_enforce (models/account_move.py:9), Tùy chỉnh Xboss, gọi super
  14. xb_stock_asset (models/account_move.py:8), Tùy chỉnh Xboss, gọi super
  15. sale_timesheet (models/account_move.py:90), Chuẩn Odoo, gọi super
  16. xb_account_business_offset (models/account_move.py:10), Tùy chỉnh Xboss, gọi super
  17. xb_account_ipc (models/account_move.py:7), Tùy chỉnh Xboss, gọi super
  18. xb_job_costing_management_foreign_trade (models/account_move.py:26), Tùy chỉnh Xboss, gọi super
  19. cc1_approval (models/account_move.py:78), Tùy chỉnh Xboss, gọi super
  20. cc1_joint_venture_agreement (models/account_move.py:20), Tùy chỉnh Xboss, gọi super
  21. hotfix_jva_1 (models/account_move.py:7), Tùy chỉnh Xboss, gọi super
  22. xb_purchase_warning_date (models/account_move.py:9), Tùy chỉnh Xboss, gọi super
  23. xb_sale_warning_date (models/account_move.py:9), Tùy chỉnh Xboss, gọi super
  24. l10n_vn_xb_accounting_sinvoice (models/account_move.py:382), Tùy chỉnh Xboss, gọi super
  25. xb_purchase_cost_tracking (models/account_move.py:9), Tùy chỉnh Xboss, gọi super
  26. hotfix_l10n_vn_xb_accounting_sinvoice_8 (models/account_move.py:22), Tùy chỉnh Xboss, gọi super
  27. hotfix_sinvoice_replace_invoice (models/account_move.py:78), Tùy chỉnh Xboss, gọi super
- Báo lỗi: You are not allowed to change the liquidity account to a different account than the one configured in the journal. Please contact the administrator for assistance.; The Invoice Date cannot be set before First/Last Depreciation Date!; The accounting date must be after the receipt date. Please review the receipt date before posting the vendor bill.

Vendor Bill: %(bill_name)s
Accounting Date: %(accounting_date)s
Earliest Receipt Date: %(receipt_date)s
- Hàm phụ được gọi: _check_group_balanced; action_create_ctp; js_assign_outstanding_line; check_post_parent_account; _check_in_invoice_due_date_required; _load_sinvoice_origin_move
- Chạy quyền hệ thống (sudo) ở: cc1_parent_account:14, xb_account_asset:43, xb_parent_account:14, xb_stock_asset:8, sale_timesheet:90
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Reset to Draft

- Điểm vào: Reset to Draft (hàm button_draft)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account (models/account_move.py:4314), Chuẩn Odoo, không gọi super
  2. account_edi (models/account_move.py:306), Chuẩn Odoo, gọi super
  3. account_spread_cost_revenue (models/account_move.py:35), Tùy chỉnh Xboss, gọi super
  4. stock_account (models/account_move.py:58), Chuẩn Odoo, gọi super
  5. xb_account_reconciliation (models/account_move.py:10), Tùy chỉnh Xboss, gọi super
  6. sale (models/account_move.py:80), Chuẩn Odoo, gọi super
  7. xb_account (models/account_move.py:465), Tùy chỉnh Xboss, gọi super
  8. xb_hr_expense (models/account_move.py:51), Tùy chỉnh Xboss, gọi super
  9. xb_loan_management (models/account_move.py:28), Tùy chỉnh Xboss, gọi super
  10. sale_expense (models/account_move_line.py:54), Chuẩn Odoo, gọi super
  11. xb_account_asset (models/account_move.py:63), Tùy chỉnh Xboss, gọi super
  12. xb_hr_employee_advance (models/account_move.py:8), Tùy chỉnh Xboss, gọi super
  13. xb_foreign_trade_import (models/account_move.py:13), Tùy chỉnh Xboss, gọi super
  14. l10n_vn_xb_accounting_sinvoice (models/account_move.py:344), Tùy chỉnh Xboss, gọi super
  15. hotfix_sinvoice_replace_invoice (models/account_move.py:65), Tùy chỉnh Xboss, gọi super
- Trường được gán: state
- Báo lỗi: Only posted/cancelled journal entries can be reset to draft.; You can't reset to draft those journal entries. You need to request a cancellation instead.; You can't edit the following journal entry %s because an electronic document has already been sent. Please use the 'Request EDI Cancellation' button instead.; You can't change the state of journal entry %s, as it has been reconciliation with bank statement line %s. To make adjustments, you need to revert reconciliation first.; Cannot change legacy invoice to draft state. (%s); You cannot reset to draft an invoice that has been replaced.
- Tác động phụ: message_post
- Hàm phụ được gọi: _check_draftable; _edi_allow_button_draft; action_re_confirm_interest_lines; _validate_advance_reconcile_line
- Chạy quyền hệ thống (sudo) ở: xb_account_asset:63, xb_foreign_trade_import:13, l10n_vn_xb_accounting_sinvoice:344, hotfix_sinvoice_replace_invoice:65
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### update_analytic_distribution

- Điểm vào: update_analytic_distribution (hàm update_analytic_distribution)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_analytic (models/account_move.py:8), Tùy chỉnh Xboss, không gọi super
  2. el_global_analytic_distribution (models/account_move.py:32), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
  3. xb_account_analytic_enforce (models/account_move.py:16), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
  4. hotfix_l10n_vn_xb_edi (models/account_move.py:7), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
  5. hotfix_l10n_vn_xb_edi2 (models/account_move.py:7), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
  6. hotfix_l10n_vn_xb_edi3 (models/account_move.py:7), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
- Hàm phụ được gọi: _check_entries_update_analytic_line_total
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel Entry

- Điểm vào: Cancel Entry (hàm button_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account (models/account_move.py:4369), Chuẩn Odoo, không gọi super
  2. account_edi (models/account_move.py:290), Chuẩn Odoo, gọi super
  3. account_spread_cost_revenue (models/account_move.py:21), Tùy chỉnh Xboss, gọi super
  4. stock_account (models/account_move.py:66), Chuẩn Odoo, gọi super
  5. xb_inter_company_invoice (models/account_move.py:15), Tùy chỉnh Xboss, gọi super
  6. sale (models/account_move.py:88), Chuẩn Odoo, gọi super
  7. xb_purchase_stock (models/account_move.py:133), Tùy chỉnh Xboss, gọi super
  8. xb_account_asset (models/account_move.py:74), Tùy chỉnh Xboss, gọi super
- Ghi sang model khác: account.asset.asset
- Báo lỗi: Only draft journal entries can be cancelled.; Cannot cancel the invoice because there are posted spread moves.
- Tác động phụ: message_post; activity_unlink
- Hàm phụ được gọi: write
- Chạy quyền hệ thống (sudo) ở: xb_inter_company_invoice:15, xb_account_asset:74
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Replace Invoice

- Điểm vào: Replace Invoice (hàm action_edi_replace_invoice)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. l10n_vn_xb_accounting_sinvoice (models/account_move.py:321), Tùy chỉnh Xboss, không gọi super
  2. hotfix_sinvoice_replace_invoice (models/account_move.py:42), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
- Báo lỗi: You cannot replace an invoice that already has a credit note !
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Preview Draft S-invoice

- Điểm vào: Preview Draft S-invoice (hàm button_preview_draft_sinvoice)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. l10n_vn_xb_accounting_sinvoice (models/account_move.py:258), Tùy chỉnh Xboss, không gọi super
  2. hotfix_l10n_vn_xb_accounting_sinvoice_8 (models/account_move.py:17), Tùy chỉnh Xboss, gọi super
- Tạo bản ghi: ir.attachment
- Báo lỗi: Something wrong when get S-invoice preview. Debugger information below: 
%s
- Hàm phụ được gọi: _load_sinvoice_origin_move
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Create Landed Costs

- Điểm vào: Create Landed Costs (hàm button_create_landed_costs)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. stock_landed_costs (models/account_move.py:21), Chuẩn Odoo, không gọi super
  2. stock_landed_costs_analytic (models/account_move.py:7), Tùy chỉnh Xboss, gọi super
  3. xb_purchase_landed_cost (models/account_move.py:13), Tùy chỉnh Xboss, gọi super
- Tạo bản ghi: stock.landed.cost
- Hàm phụ được gọi: _set_landed_cost_lines_analytic_distribution
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_view_workflow_request

- Điểm vào: action_view_workflow_request (hàm action_view_workflow_request)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_workflow_request (models/account_move.py:38), Tùy chỉnh Xboss, không gọi super
  2. xb_workflow_request_ipc (models/account_move.py:37), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: _get_expense_sheets
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
