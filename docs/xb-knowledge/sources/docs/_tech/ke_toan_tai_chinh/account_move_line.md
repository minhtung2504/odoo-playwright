# Hồ sơ kỹ thuật: `account.move.line`

Mô tả: Journal Item  
Loại: model  
Kế thừa: `analytic.mixin`, `account.reconcile.abstract`, `account.one.vat.mixin`, `analytic.enforce.mixin`  
Thuộc tính: _description=Journal Item, _order=date desc, move_id desc, line_group, debit desc, credit, id desc, _check_company_auto=True, _rec_names_search=['name', 'move_id', 'product_id']

## Số liệu

- Trường: 178 (Xboss 94, chuẩn bị sửa 11)
- Hàm: 264 (ghi đè hàm chuẩn 33, ghi đè không gọi super 6)
- Nút: 14 (Xboss 10); báo cáo 0; cron 0; record rule 10
- Phát hiện: {'Cao': 29, 'Trung bình': 24, 'Thấp': 71, 'Thông tin': 72}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/account_move_line.py:20 |
| account | Chuẩn Odoo | extend | models/account_move_line_tax_details.py:6 |
| account_payment_widget_amount | Tùy chỉnh Xboss | extend | models/account_move_line.py:24 |
| account_spread_cost_revenue | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| base_account_merge | Tùy chỉnh Xboss | extend | models/account_move_line.py:3 |
| d_bank_connector | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| hr_expense | Chuẩn Odoo | extend | models/account_move_line.py:8 |
| purchase | Chuẩn Odoo | extend | models/account_invoice.py:474 |
| stock_account | Chuẩn Odoo | extend | models/account_move.py:256 |
| xb_account_accountant | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| xb_account_base | Tùy chỉnh Xboss | extend | models/account_move_line.py:6 |
| xb_account_reconciliation | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| xb_account_subscription | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| xb_bank_currency_rate | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| xb_inter_company_invoice | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| xb_partner_account | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| hotfix_xb_partner_account | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| purchase_stock | Chuẩn Odoo | extend | models/account_move_line.py:10 |
| sale | Chuẩn Odoo | extend | models/account_move_line.py:9 |
| xb_account | Tùy chỉnh Xboss | extend | models/account_move_line.py:264 |
| xb_account_counterpart | Tùy chỉnh Xboss | extend | model/account_move_line.py:6 |
| xb_account_spread_cost_revenue | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| xb_currency_conversion_diff | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| xb_refund_account | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| xb_stock_account_moves_link | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| hotfix_account_8 | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| hotfix_account_9 | Tùy chỉnh Xboss | extend | models/account_move_line.py:24 |
| odoo_job_costing_management | Tùy chỉnh Xboss | extend | models/account_invoice_line.py:6 |
| stock_landed_costs | Chuẩn Odoo | extend | models/account_move.py:56 |
| xb_account_analytic | Tùy chỉnh Xboss | extend | models/account_move_line.py:6 |
| xb_account_auto_transfer | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| xb_account_lock_date | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| xb_account_payment | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| xb_accounting_entry_report_flag | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| xb_hr_expense | Tùy chỉnh Xboss | extend | models/account_move_line.py:42 |
| xb_loan_management | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| xb_product_manufacturer | Tùy chỉnh Xboss | extend | models/account.py:15 |
| xb_purchase_requisition | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| xb_purchase_stock | Tùy chỉnh Xboss | extend | models/account_move_line.py:214 |
| account_invoice_pricelist | Tùy chỉnh Xboss | extend | models/account_move.py:69 |
| cc1_purchase_stock_account | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| el_global_analytic_distribution | Tùy chỉnh Xboss | extend | models/account_move.py:36 |
| gt_secondary_uom | Tùy chỉnh Xboss | extend | models/account.py:17 |
| hotfix_account_11 | Tùy chỉnh Xboss | extend | models/account_move_line.py:6 |
| hotfix_xb_account_lock_date_01 | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| odoo_job_costing_progress_billing | Tùy chỉnh Xboss | extend | models/account_invoice.py:17 |
| sale_expense | Chuẩn Odoo | extend | models/account_move_line.py:6 |
| xb_account_asset | Tùy chỉnh Xboss | extend | models/account_move_line.py:8 |
| xb_account_onbehalf_payment | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| xb_account_payment_loan | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| xb_hr_payroll_account | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | extend | models/account_move_line.py:147 |
| xb_purchase_landed_cost | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| cc1_frm | Tùy chỉnh Xboss | extend | models/account_move_line.py:24 |
| hotfix_xb_account_asset_2 | Tùy chỉnh Xboss | extend | models/account_move_line.py:38 |
| job_costing_profit_loss | Tùy chỉnh Xboss | extend | models/account_invoice_line.py:5 |
| sale_project | Chuẩn Odoo | extend | models/account_move.py:6 |
| xb_account_analytic_enforce | Tùy chỉnh Xboss | extend | models/account_move_line.py:8 |
| xb_hr_payroll_account_entry_analytic | Tùy chỉnh Xboss | extend | models/account_move_line.py:3 |
| xb_product_manufacturer_secondary_uom | Tùy chỉnh Xboss | extend | models/account.py:6 |
| xb_stock_asset | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| sale_timesheet | Chuẩn Odoo | extend | models/account_move.py:102 |
| xb_account_reconciliation_extract | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| xb_account_ipc | Tùy chỉnh Xboss | extend | models/account_move_line.py:128 |
| xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| hotfix_account_16 | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| xb_account_description | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| xb_hr_expense_advance_opening | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| xb_approval_project | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| xb_hr_expense_payment_widget | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/account_move.py:44 |
| xb_job_costing_management_foreign_trade | Tùy chỉnh Xboss | extend | models/account_move.py:77 |
| cc1_approval | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| hotfix_xb_approval_29 | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| hrr4_pms | Tùy chỉnh Xboss | extend | models/account_move.py:4 |
| xb_account_asset_tool | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| hotfix_approval_support_change_data | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| hotfix_asset_related_bill | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| xb_account_adjust | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| cc1_joint_venture_agreement | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| hotfix_xb_account_adjust_3 | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| xb_account_expense_tax_nosync | Tùy chỉnh Xboss | extend | models/account_move_line.py:6 |
| hotfix_xb_approval_37 | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| l10n_vn_xb_edi | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| xb_stock_account_specific_identification_purchase_stock | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| xb_stock_costprice | Tùy chỉnh Xboss | extend | models/account_move.py:5 |
| hrr4_frm | Tùy chỉnh Xboss | extend | models/account_move.py:63 |
| l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | extend | models/account_move_line.py:5 |
| xb_product_cost_by_warehouse_specific_identification | Tùy chỉnh Xboss | extend | models/account_move_line.py:7 |
| xb_purchase_sale_stock_auto_create_lot | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| hotfix_sinvoice_replace_invoice | Tùy chỉnh Xboss | extend | models/account_move_line.py:4 |
| hotfix_xb_product_cost_by_warehouse_specific_identification_2 | Tùy chỉnh Xboss | extend | models/account_move_line.py:14 |
| l10n_vn_xb_account_reports | Tùy chỉnh Xboss | extend | models/account_move_line.py:3 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Journal Entry | `move_id` | Many2one | Chuẩn Odoo | True | True | - | - | account.move | account:33 | - |
| - | `journal_id` | Many2one | Chuẩn Odoo | - | - | - | related `move_id.journal_id` | - | account:43 | - |
| - | `company_id` | Many2one | Chuẩn Odoo | - | True | - | related `move_id.company_id` | - | account:48 | - |
| Company Currency | `company_currency_id` | Many2one | Chuẩn Odoo | - | True | - | related `move_id.company_currency_id` | - | account:52 | - |
| Number | `move_name` | Char | Chuẩn Odoo | - | - | - | related `move_id.name` | - | account:56 | - |
| - | `parent_state` | Selection | Chuẩn bị ghi đè | - | - | - | related `move_id.state` | - | account:61 | xb_account |
| - | `date` | Date | Chuẩn Odoo | - | - | - | related `move_id.date` | - | account:62 | - |
| - | `invoice_date` | Date | Chuẩn bị ghi đè | - | False | - | compute `_compute_invoice_date` (lưu) | - | account:67 | xb_account |
| - | `ref` | Char | Chuẩn bị ghi đè | - | False | - | compute `_compute_ref` (lưu) | - | account:72 | xb_account |
| Storno Accounting | `is_storno` | Boolean | Chuẩn bị ghi đè | - | False | - | compute `_compute_is_storno` (lưu) | - | account:77 | xb_account, xb_hr_payroll_account_entry_analytic, hotfix_xb_approval_37 |
| - | `sequence` | Integer | Chuẩn Odoo | - | False | - | compute `_compute_sequence` (lưu) | - | account:82 | - |
| - | `move_type` | Selection | Chuẩn bị ghi đè | - | - | - | related `move_id.move_type` | - | account:83 | xb_account_asset |
| Account | `account_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_account_id` (lưu) | account.account | account:86 | - |
| Label | `name` | Char | Chuẩn bị ghi đè | - | False | - | compute `_compute_name_dependent_without_payment_reference` (lưu) | - | account:98 | hrr4_frm |
| Debit | `debit` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_debit_credit` (lưu) | - | account:103 | - |
| Credit | `credit` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_debit_credit` (lưu) | - | account:108 | - |
| Balance | `balance` | Monetary | Chuẩn Odoo | - | False | - | compute `_compute_balance` (lưu) | - | account:113 | - |
| Cumulated Balance | `cumulated_balance` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_cumulated_balance` | - | account:119 | - |
| - | `currency_rate` | Float | Chuẩn Odoo | - | - | - | compute `_compute_currency_rate` | - | account:125 | - |
| Amount in Currency | `amount_currency` | Monetary | Chuẩn Odoo | - | False | - | compute `_compute_amount_currency` (lưu) | - | account:129 | - |
| Currency | `currency_id` | Many2one | Chuẩn Odoo | True | False | - | compute `_compute_currency_id` (lưu) | res.currency | account:134 | - |
| - | `is_same_currency` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_same_currency` | - | account:140 | - |
| Partner | `partner_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_partner_id` (lưu) | res.partner | account:141 | - |
| Reconciliation Model | `reconcile_model_id` | Many2one | Chuẩn Odoo | - | True | - | - | account.reconcile.model | account:149 | - |
| Originator Payment | `payment_id` | Many2one | Chuẩn Odoo | - | - | - | related `move_id.payment_id` | account.payment | account:156 | - |
| Originator Statement Line | `statement_line_id` | Many2one | Chuẩn Odoo | - | - | - | related `move_id.statement_line_id` | account.bank.statement.line | account:163 | - |
| - | `statement_id` | Many2one | Chuẩn Odoo | - | - | - | related `statement_line_id.statement_id` | - | account:170 | - |
| Taxes | `tax_ids` | Many2many | Chuẩn Odoo | - | False | - | compute `_compute_tax_ids` (lưu) | account.tax | account:178 | - |
| Originator Group of Taxes | `group_tax_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.tax | account:189 | - |
| Originator Tax | `tax_line_id` | Many2one | Chuẩn Odoo | - | - | - | related `tax_repartition_line_id.tax_id` | account.tax | account:195 | - |
| Originator tax group | `tax_group_id` | Many2one | Chuẩn Odoo | - | - | - | related `tax_line_id.tax_group_id` | - | account:201 | - |
| Base Amount | `tax_base_amount` | Monetary | Chuẩn Odoo | - | True | - | - | - | account:205 | - |
| Originator Tax Distribution Line | `tax_repartition_line_id` | Many2one | Chuẩn Odoo | - | True | - | - | account.tax.repartition.line | account:210 | - |
| Tags | `tax_tag_ids` | Many2many | Chuẩn Odoo | - | - | - | - | account.account.tag | account:217 | - |
| Invert Tags | `tax_tag_invert` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_tax_tag_invert` (lưu) | - | account:227 | - |
| Residual Amount | `amount_residual` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_amount_residual` (lưu) | - | account:233 | - |
| Residual Amount in Currency | `amount_residual_currency` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_amount_residual` (lưu) | - | account:239 | - |
| - | `reconciled` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_amount_residual` (lưu) | - | account:246 | - |
| Matching | `full_reconcile_id` | Many2one | Chuẩn Odoo | - | True | - | - | account.full.reconcile | account:247 | - |
| Matched Debits | `matched_debit_ids` | One2many | Chuẩn Odoo | - | True | - | - | account.partial.reconcile | account:254 | - |
| Matched Credits | `matched_credit_ids` | One2many | Chuẩn Odoo | - | True | - | - | account.partial.reconcile | account:260 | - |
| Matching # | `matching_number` | Char | Chuẩn Odoo | - | - | - | - | - | account:266 | - |
| Account Reconcile | `is_account_reconcile` | Boolean | Chuẩn bị ghi đè | - | - | - | related `account_id.reconcile` | - | account:273 | xb_account |
| Internal Type | `account_type` | Selection | Chuẩn bị ghi đè | - | - | - | related `account_id.account_type` | - | account:279 | xb_account |
| - | `account_internal_group` | Selection | Chuẩn Odoo | - | - | - | related `account_id.internal_group` | - | account:283 | - |
| Account Root | `account_root_id` | Many2one | Chuẩn Odoo | - | - | - | related `account_id.root_id` | - | account:284 | - |
| - | `display_type` | Selection | Chuẩn Odoo | True | False | - | compute `_compute_display_type` (lưu) | `product` = Product; `cogs` = Cost of Goods Sold; `tax` = Tax; `discount` = Discount; `rounding` = Rounding; `payment_term` = Payment Term; `line_section` = Section; `line_note` = Note; `epd` = Early  | account:294 | - |
| Product | `product_id` | Many2one | Chuẩn Odoo | - | - | - | - | product.product | account:309 | - |
| Unit of Measure | `product_uom_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_product_uom_id` (lưu) | uom.uom | account:317 | - |
| - | `product_uom_category_id` | Many2one | Chuẩn Odoo | - | - | - | related `product_id.uom_id.category_id` | uom.category | account:324 | - |
| Quantity | `quantity` | Float | Chuẩn Odoo | - | False | - | compute `_compute_quantity` (lưu) | - | account:328 | - |
| Due Date | `date_maturity` | Date | Chuẩn Odoo | - | - | - | - | - | account:335 | - |
| Unit Price | `price_unit` | Float | Chuẩn Odoo | - | False | - | compute `_compute_price_unit` (lưu) | - | account:344 | - |
| Subtotal | `price_subtotal` | Monetary | Chuẩn bị ghi đè | - | False | - | compute `_compute_totals` (lưu) | - | account:349 | xb_account_adjust |
| Total | `price_total` | Monetary | Chuẩn bị ghi đè | - | False | - | compute `_compute_totals` (lưu) | - | account:354 | xb_account_adjust, hotfix_sinvoice_replace_invoice |
| Discount (%) | `discount` | Float | Chuẩn Odoo | - | - | 0.0 | - | - | account:359 | - |
| Tax calculation rounding method | `tax_calculation_rounding_method` | Selection | Chuẩn Odoo | - | True | - | related `company_id.tax_calculation_rounding_method` | - | account:364 | - |
| - | `term_key` | Binary | Chuẩn Odoo | - | - | - | compute `_compute_term_key` | - | account:368 | - |
| - | `tax_key` | Binary | Chuẩn Odoo | - | - | - | compute `_compute_tax_key` | - | account:369 | - |
| - | `compute_all_tax` | Binary | Chuẩn Odoo | - | - | - | compute `_compute_all_tax` | - | account:370 | - |
| - | `compute_all_tax_dirty` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_all_tax` | - | account:371 | - |
| - | `epd_key` | Binary | Chuẩn Odoo | - | - | - | compute `_compute_epd_key` | - | account:372 | - |
| - | `epd_needed` | Binary | Chuẩn Odoo | - | - | - | compute `_compute_epd_needed` | - | account:373 | - |
| - | `epd_dirty` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_epd_needed` | - | account:374 | - |
| - | `discount_allocation_key` | Binary | Chuẩn Odoo | - | - | - | compute `_compute_discount_allocation_key` | - | account:375 | - |
| - | `discount_allocation_needed` | Binary | Chuẩn Odoo | - | - | - | compute `_compute_discount_allocation_needed` | - | account:376 | - |
| - | `discount_allocation_dirty` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_discount_allocation_needed` | - | account:377 | - |
| Analytic lines | `analytic_line_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.analytic.line | account:380 | - |
| - | `analytic_distribution` | Json | Chuẩn Odoo | - | - | - | - | - | account:384 | - |
| Discount Date | `discount_date` | Date | Chuẩn Odoo | - | - | - | - | - | account:389 | - |
| Discount amount in Currency | `discount_amount_currency` | Monetary | Chuẩn Odoo | - | - | - | - | - | account:395 | - |
| Discount Balance | `discount_balance` | Monetary | Chuẩn Odoo | - | - | - | - | - | account:402 | - |
| Payment Date | `payment_date` | Date | Chuẩn Odoo | - | - | - | compute `_compute_payment_date` | - | account:410 | - |
| No Follow-up | `blocked` | Boolean | Chuẩn Odoo | - | - | False | - | - | account:417 | - |
| - | `is_refund` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_refund` | - | account:423 | - |
| Spread Board | `spread_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.spread | account_spread_cost_revenue:8 | - |
| - | `spread_check` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_spread_check` | `linked` = Linked; `unlinked` = Unlinked; `unavailable` = Unavailable | account_spread_cost_revenue:9 | - |
| Expense | `expense_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.expense | hr_expense:11 | - |
| Purchase Order Line | `purchase_line_id` | Many2one | Chuẩn Odoo | - | - | - | - | purchase.order.line | purchase:478 | - |
| Purchase Order | `purchase_order_id` | Many2one | Chuẩn bị ghi đè | - | True | - | related `purchase_line_id.order_id` | purchase.order | purchase:479 | xb_purchase_landed_cost |
| Stock Valuation Layer | `stock_valuation_layer_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.valuation.layer | stock_account:259 | - |
| - | `cogs_origin_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.move.line | stock_account:260 | - |
| - | `move_attachment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_attachment` | ir.attachment | xb_account_accountant:8 | - |
| - | `reversed_move_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | related `move_id.reversed_entry_id.line_ids` | - | xb_account_base:9 | - |
| Reversal of | `reversed_move_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.move.line | xb_account_base:10 | - |
| Transfer to Allocations | `transfer_to_allocation_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | account.transfer.allocation | xb_account_base:15 | - |
| - | `transferred_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_transferred_amount` | - | xb_account_base:18 | - |
| - | `transferred_amount_currency` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_transfer_amount_currency` | - | xb_account_base:19 | - |
| - | `transferred_percentage` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_transferred_percentage` | - | xb_account_base:20 | - |
| - | `to_transfer_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_transferred_amount` | - | xb_account_base:21 | - |
| - | `to_transfer_amount_currency` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_transfer_amount_currency` | - | xb_account_base:22 | - |
| - | `to_transfer_percentage` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_transferred_percentage` | - | xb_account_base:23 | - |
| Transferred To | `transferred_to_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_transferred_to_line_ids` (lưu) | account.move.line | xb_account_base:25 | - |
| Transfer From Allocations | `transfer_from_allocation_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | account.transfer.allocation | xb_account_base:32 | - |
| Transferred From | `transferred_from_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.move.line | xb_account_base:36 | - |
| - | `to_check` | Boolean | Tùy chỉnh Xboss | - | - | - | related `move_id.to_check` | - | xb_account_reconciliation:9 | - |
| Subscription From | `subscription_from` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_subscription:9 | - |
| Subscription To | `subscription_to` | Datetime | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_subscription:10 | - |
| - | `subscription_hours` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_subscription_hours` | - | xb_account_subscription:11 | - |
| Inter-Company Invoice Line | `inter_comp_invoice_line_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.move.line | xb_inter_company_invoice:7 | - |
| - | `is_downpayment` | Boolean | Chuẩn Odoo | - | - | - | - | - | sale:12 | - |
| Sales Order Lines | `sale_line_ids` | Many2many | Chuẩn Odoo | - | True | - | - | sale.order.line | sale:13 | - |
| Group | `line_group` | Integer | Tùy chỉnh Xboss | - | False | 0 | - | - | xb_account:270 | - |
| Countered | `countered` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_countered` (lưu) | `no` = No Countered; `partial` = Partial Countered; `yes` = Countered | xb_account:271 | - |
| Countered Journal Items | `ctp_aml_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_ctp_aml_ids` (lưu) | account.move.line | xb_account:272 | xb_account_counterpart |
| Countered Accounts | `ctp_account_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_ctp_account_ids` (lưu) | account.account | xb_account:273 | xb_account_counterpart |
| Field Readonly | `field_readonly` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_field_readonly` | - | xb_account:276 | - |
| Doc. Date | `document_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_document_date` (lưu) | - | xb_account:278 | - |
| Is Tax Deduct | `is_tax_deduct` | Boolean | Tùy chỉnh Xboss | - | False | - | - | - | xb_account:282 | - |
| Is Negative Invoice | `is_negative_invl` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_is_negative_invl` (lưu) | - | xb_account:283 | - |
| Is Invoice Deduct | `is_invoice_deduct` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:284 | - |
| Is Term Deduct | `is_term_deduct` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:285 | - |
| Is Initial Balance | `is_initial_balance` | Boolean | Tùy chỉnh Xboss | - | - | - | related `move_id.is_initial_balance` | - | xb_account:288 | - |
| Is Debit | `is_line_debit` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_debit` (lưu) | - | xb_account:289 | - |
| Balance Qty | `product_qty_balance` | Float | Tùy chỉnh Xboss | - | True | - | compute `_compute_product_qty_residual` (lưu) | - | xb_account:290 | - |
| Debit Qty | `product_qty_debit` | Float | Tùy chỉnh Xboss | - | True | - | compute `_compute_product_qty_residual` (lưu) | - | xb_account:291 | - |
| Credit Qty | `product_qty_credit` | Float | Tùy chỉnh Xboss | - | True | - | compute `_compute_product_qty_residual` (lưu) | - | xb_account:292 | - |
| Is Payment Write Off | `is_payment_write_off` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:294 | - |
| Payment Counterpart | `payment_counterpart_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.payment.counterpart | xb_account:295 | - |
| Serial Number | `serial_no` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_serial_no` (lưu) | - | xb_account:307 | - |
| Credit Counterparts | `cr_ctp_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.move.line.ctp | xb_account_counterpart:9 | - |
| Debit Counterparts | `dr_ctp_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.move.line.ctp | xb_account_counterpart:11 | - |
| Counterparts | `ctp_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_ctp_ids` | account.move.line.ctp | xb_account_counterpart:14 | - |
| Countered Amount | `countered_amt` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_countered_amt` (lưu) | - | xb_account_counterpart:22 | - |
| Countered Amount Currency | `countered_amt_currency` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_countered_amt_currency` (lưu) | - | xb_account_counterpart:27 | - |
| Countered Status | `countered_status` | Selection | Tùy chỉnh Xboss | - | - | none | compute `_compute_countered_status` (lưu) | `none` = Not Countered; `partially` = Partially Countered; `fully` = Fully Countered | xb_account_counterpart:33 | - |
| Stock Move | `stock_move_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `move_id.stock_move_id` | - | xb_stock_account_moves_link:7 | - |
| Stock Picking | `stock_picking_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `stock_move_id.picking_id` | - | xb_stock_account_moves_link:8 | - |
| Is Flexible Account | `is_flexible_account` | Boolean | Tùy chỉnh Xboss | - | - | - | related `account_id.is_flexible_account` | - | hotfix_account_8:7 | cc1_frm |
| Job Cost Center | `job_cost_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | job.costing | odoo_job_costing_management:10 | - |
| Job Cost Line | `job_cost_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | job.cost.line | odoo_job_costing_management:14 | - |
| - | `product_type` | Selection | Chuẩn Odoo | - | True | - | related `product_id.detailed_type` | - | stock_landed_costs:59 | - |
| - | `is_landed_costs_line` | Boolean | Chuẩn Odoo | - | - | - | - | - | stock_landed_costs:60 | - |
| Automatic Transfer Model Source Line | `transfer_model_src_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.auto.transfer.model.src.line | xb_account_auto_transfer:7 | - |
| Automatic Transfer Model Destination Line | `transfer_model_dest_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.auto.transfer.model.dest.line | xb_account_auto_transfer:12 | - |
| Payment Line | `payment_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.payment.line | xb_account_payment:8 | - |
| Excluded in Legal Reports | `legal_report_off` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_legal_report_off` (lưu) | - | xb_accounting_entry_report_flag:8 | - |
| Loan Borrow Interest Line | `loan_borrow_interest_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | loan.borrow.interest.line | xb_loan_management:7 | - |
| Loan Lend Interest Line | `loan_lend_interest_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | loan.lend.interest.line | xb_loan_management:8 | - |
| - | `product_manufacturer_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | related `product_id.manufacturere_ids` | - | xb_product_manufacturer:18 | - |
| Manufacturer | `manufacturere_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.manufacturer | xb_product_manufacturer:19 | - |
| Blanket Order Line | `requisition_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.requisition.line | xb_purchase_requisition:7 | - |
| Secondary Qty | `secondary_qty` | Float | Tùy chỉnh Xboss | - | False | - | compute `_compute_secondary_qty` (lưu) | - | gt_secondary_uom:20 | - |
| Secondary UOM | `secondary_uom` | Many2one | Tùy chỉnh Xboss | - | True | - | - | uom.uom | gt_secondary_uom:21 | - |
| - | `use_secondary_unit` | Boolean | Tùy chỉnh Xboss | - | - | - | related `product_id.is_secondary_unit` | - | gt_secondary_uom:22 | - |
| Job Cost Lines | `job_cost_line_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | job.cost.line | odoo_job_costing_progress_billing:20 | - |
| Asset Category | `asset_category_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_asset_category` (lưu) | account.asset.category | xb_account_asset:11 | xb_stock_asset |
| Asset Start Date | `asset_start_date` | Date | Tùy chỉnh Xboss | - | True | - | compute `_compute_asset_date` (lưu) | - | xb_account_asset:16 | - |
| Asset End Date | `asset_end_date` | Date | Tùy chỉnh Xboss | - | True | - | compute `_compute_asset_date` (lưu) | - | xb_account_asset:20 | - |
| Monthly Recurring Revenue | `asset_mrr` | Float | Tùy chỉnh Xboss | - | True | - | compute `_compute_asset_date` (lưu) | - | xb_account_asset:24 | - |
| Asset | `account_asset_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.asset.asset | xb_account_asset:29 | - |
| Account Assets | `account_asset_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.asset.asset | xb_account_asset:35 | hotfix_asset_related_bill |
| On-behalf Payment Distributions | `onbehalf_payment_distribution_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.payment.onbehalf.distribution | xb_account_onbehalf_payment:7 | - |
| Disbursement Code | `disbursement_code` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_disbursement_code` (lưu) | - | xb_account_payment_loan:7 | - |
| Salary Rule | `salary_rule_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.salary.rule | xb_hr_payroll_account:7 | - |
| Landed Cost for POs | `landed_cost_for_po_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_landed_cost_for_po_ids` | purchase.order | xb_purchase_landed_cost:11 | - |
| Landed Cost for Pickings | `landed_cost_for_stock_picking_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_landed_cost_for_stock_picking_ids` | stock.picking | xb_purchase_landed_cost:14 | - |
| Landed Cost for Done Pickings | `landed_cost_for_stock_done_picking_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_landed_cost_for_stock_picking_ids` | stock.picking | xb_purchase_landed_cost:17 | - |
| Account Name | `account_name` | Char | Tùy chỉnh Xboss | - | True | - | related `account_id.name` | - | cc1_frm:28 | - |
| Job Cost Center | `customer_job_cost_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | job.costing | job_costing_profit_loss:9 | - |
| Job Cost Line | `customer_job_cost_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | job.cost.line | job_costing_profit_loss:13 | - |
| Project | `reconcile_project_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_reconcile_extract_display` | account.analytic.account | xb_account_reconciliation_extract:8 | - |
| Project Name | `reconcile_project_name` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_reconcile_extract_display` | - | xb_account_reconciliation_extract:14 | - |
| IPC Line | `ipc_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | construction.ipc.line | xb_account_ipc:131 | - |
| Expenses | `hr_expense_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.expense | xb_hr_expense_employee_advance_request:7 | - |
| APR Expenses | `apr_expense_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.expense | xb_hr_expense_employee_advance_request:8 | - |
| Tax Description | `tax_description` | Text | Tùy chỉnh Xboss | - | False | - | compute `_compute_tax_description` (lưu) | - | xb_account_description:7 | - |
| Expense Advance Lines | `expense_advance_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.expense.advance.line | xb_hr_expense_advance_opening:8 | - |
| Allocation Lines | `apa_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.payment.allocation.line | xb_hr_expense_payment_widget:7 | - |
| CDI Acceptance Source Line | `cdi_acceptance_source_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.move.line | xb_job_costing_management_foreign_trade:83 | - |
| Lot/Serial Number | `stock_lot_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.lot | xb_account_asset_tool:8 | - |
| Is Joint Venture Agreement | `is_joint_venture_agreement` | Boolean | Tùy chỉnh Xboss | - | - | - | related `move_id.is_joint_venture_agreement` | - | cc1_joint_venture_agreement:7 | - |
| E-Invoice Credit Note Option | `einvoice_credit_note_option` | Selection | Tùy chỉnh Xboss | - | False | - | compute `_compute_einvoice_credit_note_option` (lưu) | `price_unit` = Price Unit; `quantity` = Quantity | l10n_vn_xb_edi:7 | - |
| - | `anglo_saxon_cost` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_stock_costprice:8 | - |
| Is Already Out | `is_already_out` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_stock_costprice:9 | - |
| Warehouse | `warehouse_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.warehouse | xb_stock_costprice:11 | - |
| Group Tax | `group_analytic_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.account | hrr4_frm:70 | - |
| S-Invoice Item Note | `sinvoice_item_note` | Char | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_xb_accounting_sinvoice:8 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_id` | default_get | - | account |
| `account_id` | compute | ['move_id.fiscal_position_id', 'move_id.journal_id', 'asset_category_id', 'move_id.journal_id'] | cc1_frm |
| `account_internal_group` | related | account_id.internal_group | - |
| `account_name` | related | account_id.name | - |
| `account_root_id` | related | account_id.root_id | - |
| `account_type` | related | account_id.account_type | - |
| `amount_currency` | compute | ['currency_rate', 'balance'] | account |
| `amount_residual` | compute | ['debit', 'credit', 'amount_currency', 'account_id', 'currency_id', 'company_id', 'matched_debit_ids', 'matched_credit_ids'] | account |
| `amount_residual_currency` | compute | ['debit', 'credit', 'amount_currency', 'account_id', 'currency_id', 'company_id', 'matched_debit_ids', 'matched_credit_ids'] | account |
| `analytic_distribution` | onchange | ['product_id'] | el_global_analytic_distribution _onchange_product_analytic |
| `anglo_saxon_cost` | field_default | - | xb_stock_costprice |
| `asset_category_id` | compute | ['product_id'] | xb_account_asset |
| `asset_end_date` | compute | ['asset_category_id', 'move_id.invoice_date'] | xb_account_asset |
| `asset_mrr` | compute | ['asset_category_id', 'move_id.invoice_date'] | xb_account_asset |
| `asset_start_date` | compute | ['asset_category_id', 'move_id.invoice_date'] | xb_account_asset |
| `balance` | onchange | ['amount_currency', 'currency_id'] | account _inverse_amount_currency |
| `balance` | onchange | ['debit'] | account _inverse_debit |
| `balance` | onchange | ['credit'] | account _inverse_credit |
| `balance` | compute | ['move_id'] | account |
| `blocked` | field_default | - | account |
| `company_currency_id` | related | move_id.company_currency_id | - |
| `company_id` | related | move_id.company_id | - |
| `compute_all_tax` | compute | ['tax_ids', 'currency_id', 'partner_id', 'analytic_distribution', 'balance', 'partner_id', 'move_id.partner_id', 'price_unit', 'quantity', 'move_id.allow_sync_zero_line', 'tax_ids', 'currency_id', 'pa | xb_account_expense_tax_nosync |
| `compute_all_tax_dirty` | compute | ['tax_ids', 'currency_id', 'partner_id', 'analytic_distribution', 'balance', 'partner_id', 'move_id.partner_id', 'price_unit', 'quantity', 'move_id.allow_sync_zero_line', 'tax_ids', 'currency_id', 'pa | xb_account_expense_tax_nosync |
| `countered` | compute | ['ctp_aml_ids'] | xb_account |
| `countered_amt` | compute | ['cr_ctp_ids.countered_amt', 'dr_ctp_ids.countered_amt'] | xb_account_counterpart |
| `countered_amt_currency` | compute | ['cr_ctp_ids.countered_amt_currency', 'dr_ctp_ids.countered_amt_currency', 'amount_currency'] | xb_account_counterpart |
| `countered_status` | field_default | none | xb_account_counterpart |
| `countered_status` | compute | ['balance', 'countered_amt', 'company_currency_id', 'display_type'] | xb_account_counterpart |
| `credit` | onchange | ['debit'] | account _inverse_debit |
| `credit` | compute | ['balance', 'move_id.is_storno'] | account |
| `ctp_account_ids` | compute | ['ctp_aml_ids.account_id', 'ctp_aml_ids', 'ctp_aml_ids.account_id'] | xb_account_counterpart |
| `ctp_aml_ids` | compute | ['cr_ctp_ids.cr_aml_id', 'dr_ctp_ids.dr_aml_id'] | xb_account_counterpart |
| `ctp_ids` | compute | ['dr_ctp_ids', 'cr_ctp_ids'] | xb_account_counterpart |
| `cumulated_balance` | compute | ['order_cumulated_balance', 'domain_cumulated_balance'] | account |
| `currency_id` | compute | ['move_id.currency_id'] | cc1_frm |
| `currency_rate` | compute | ['currency_id', 'company_id', 'move_id.date', 'move_id.manual_currency_rate_active', 'move_id.manual_currency_rate'] | xb_manual_currency_exchange_rate |
| `date` | related | move_id.date | - |
| `debit` | onchange | ['credit'] | account _inverse_credit |
| `debit` | compute | ['balance', 'move_id.is_storno'] | account |
| `disbursement_code` | compute | ['payment_id.disbursement_code', 'payment_line_id.disbursement_code', 'payment_line_id', 'payment_id.account_payment_line_ids.disbursement_code'] | xb_account_payment_loan |
| `discount` | field_default | - | account |
| `discount_allocation_dirty` | compute | ['account_id', 'company_id', 'price_unit', 'quantity', 'currency_rate', 'move_id.line_ids.discount', 'move_id.line_ids.analytic_distribution', 'account_id', 'company_id', 'discount', 'price_unit', 'qu | xb_account |
| `discount_allocation_key` | compute | ['account_id', 'company_id'] | account |
| `discount_allocation_needed` | compute | ['account_id', 'company_id', 'price_unit', 'quantity', 'currency_rate', 'move_id.line_ids.discount', 'move_id.line_ids.analytic_distribution', 'account_id', 'company_id', 'discount', 'price_unit', 'qu | xb_account |
| `display_type` | compute | ['move_id'] | account |
| `document_date` | compute | ['move_id.date', 'move_id.invoice_date', 'move_id.delivery_date'] | xb_account |
| `einvoice_credit_note_option` | compute | ['move_id.journal_id'] | l10n_vn_xb_edi |
| `epd_dirty` | compute | ['move_id.needed_terms', 'account_id', 'analytic_distribution', 'tax_ids', 'tax_tag_ids', 'company_id'] | account |
| `epd_key` | compute | ['tax_ids', 'account_id', 'company_id'] | account |
| `epd_needed` | compute | ['move_id.needed_terms', 'account_id', 'analytic_distribution', 'tax_ids', 'tax_tag_ids', 'company_id'] | account |
| `field_readonly` | compute | - | xb_account |
| `invoice_date` | compute | ['move_id.invoice_date', 'payment_line_id', 'payment_line_id.document_date', 'expense_id', 'expense_id.date', 'expense_id'] | hotfix_xb_approval_29 |
| `is_account_reconcile` | related | account_id.reconcile | - |
| `is_flexible_account` | related | account_id.is_flexible_account | - |
| `is_initial_balance` | related | move_id.is_initial_balance | - |
| `is_joint_venture_agreement` | related | move_id.is_joint_venture_agreement | - |
| `is_landed_costs_line` | onchange | ['product_id'] | stock_landed_costs _onchange_product_id_landed_costs |
| `is_landed_costs_line` | onchange | ['is_landed_costs_line'] | stock_landed_costs _onchange_is_landed_costs_line |
| `is_line_debit` | compute | ['debit'] | xb_account |
| `is_negative_invl` | compute | ['display_type', 'price_total'] | xb_account |
| `is_refund` | compute | ['move_id.move_type', 'balance', 'tax_repartition_line_id', 'tax_ids'] | account |
| `is_same_currency` | compute | ['currency_id', 'company_currency_id'] | account |
| `is_storno` | compute | ['move_id.is_storno', 'move_id.is_storno', 'expense_id.total_amount_currency', 'move_id.is_storno', 'expense_id.total_amount_currency', 'move_id.is_storno'] | hotfix_xb_approval_37 |
| `journal_id` | related | move_id.journal_id | - |
| `landed_cost_for_po_ids` | compute | - | xb_purchase_landed_cost |
| `landed_cost_for_stock_done_picking_ids` | compute | - | xb_purchase_landed_cost |
| `landed_cost_for_stock_picking_ids` | compute | - | xb_purchase_landed_cost |
| `legal_report_off` | compute | ['move_id.legal_report_off'] | xb_accounting_entry_report_flag |
| `line_group` | field_default | - | xb_account |
| `move_attachment_ids` | compute | ['move_id', 'payment_id'] | xb_account_accountant |
| `move_name` | related | move_id.name | - |
| `move_type` | related | move_id.move_type | - |
| `name` | compute | ['product_id', 'move_id.description'] | hrr4_frm |
| `parent_state` | related | move_id.state | - |
| `partner_id` | action_context | active_id | account action_account_moves_all_tree |
| `partner_id` | onchange | ['manual_account_id', 'manual_partner_id', 'manual_name', 'manual_amount', 'manual_analytic_distribution', 'manual_journal_id'] | xb_account_reconciliation _onchange_manual_reconcile_vals |
| `partner_id` | compute | - | account |
| `payment_date` | compute | ['discount_date', 'date_maturity'] | account |
| `payment_id` | related | move_id.payment_id | - |
| `price_subtotal` | compute | ['quantity', 'discount', 'price_unit', 'tax_ids', 'currency_id', 'quantity', 'discount', 'price_unit', 'tax_ids', 'currency_id', 'quantity', 'discount', 'price_unit', 'tax_ids', 'currency_id'] | hotfix_xb_account_adjust_3 |
| `price_total` | compute | ['quantity', 'discount', 'price_unit', 'tax_ids', 'currency_id', 'quantity', 'discount', 'price_unit', 'tax_ids', 'currency_id', 'quantity', 'discount', 'price_unit', 'tax_ids', 'currency_id'] | hotfix_xb_account_adjust_3 |
| `price_unit` | default_get | - | account |
| `price_unit` | compute | ['product_id', 'product_uom_id', 'quantity'] | account_invoice_pricelist |
| `product_manufacturer_ids` | related | product_id.manufacturere_ids | - |
| `product_qty_balance` | compute | ['balance', 'quantity'] | xb_account |
| `product_qty_credit` | compute | ['balance', 'quantity'] | xb_account |
| `product_qty_debit` | compute | ['balance', 'quantity'] | xb_account |
| `product_type` | related | product_id.detailed_type | - |
| `product_uom_category_id` | related | product_id.uom_id.category_id | - |
| `product_uom_id` | compute | ['product_id'] | account |
| `purchase_order_id` | related | purchase_line_id.order_id | - |
| `quantity` | onchange | ['secondary_qty'] | xb_product_manufacturer_secondary_uom _onchange_uom_qty |
| `quantity` | compute | ['display_type'] | account |
| `reconcile_project_id` | compute | ['analytic_account_id', 'move_id.line_ids.analytic_account_id', 'analytic_distribution', 'move_id.invoice_line_ids.analytic_distribution'] | xb_account_reconciliation_extract |
| `reconcile_project_name` | compute | ['analytic_account_id', 'move_id.line_ids.analytic_account_id', 'analytic_distribution', 'move_id.invoice_line_ids.analytic_distribution'] | xb_account_reconciliation_extract |
| `reconciled` | compute | ['debit', 'credit', 'amount_currency', 'account_id', 'currency_id', 'company_id', 'matched_debit_ids', 'matched_credit_ids'] | account |
| `ref` | compute | ['move_id.ref', 'payment_line_id', 'payment_line_id.ref', 'expense_id', 'expense_id.reference', 'expense_id'] | hotfix_xb_approval_29 |
| `reversed_move_line_ids` | related | move_id.reversed_entry_id.line_ids | - |
| `secondary_qty` | compute | ['secondary_uom', 'product_uom_id', 'quantity', 'product_id', 'secondary_uom', 'product_uom_id', 'quantity', 'product_id'] | xb_product_manufacturer_secondary_uom |
| `sequence` | compute | ['display_type'] | account |
| `serial_no` | compute | ['move_id.serial_no', 'payment_line_id', 'payment_line_id.serial_no', 'expense_id', 'expense_id.serial_no'] | xb_hr_expense_employee_advance_request |
| `spread_check` | compute | ['spread_id', 'move_id.state'] | account_spread_cost_revenue |
| `statement_id` | related | statement_line_id.statement_id | - |
| `statement_line_id` | related | move_id.statement_line_id | - |
| `stock_move_id` | related | move_id.stock_move_id | - |
| `stock_picking_id` | related | stock_move_id.picking_id | - |
| `subscription_hours` | compute | ['subscription_from', 'subscription_to'] | xb_account_subscription |
| `tax_calculation_rounding_method` | related | company_id.tax_calculation_rounding_method | - |
| `tax_description` | compute | ['move_id.tax_description'] | xb_account_description |
| `tax_group_id` | related | tax_line_id.tax_group_id | - |
| `tax_ids` | default_get | - | account |
| `tax_ids` | compute | ['product_id', 'product_uom_id'] | account |
| `tax_key` | compute | ['tax_ids', 'currency_id', 'partner_id', 'account_id', 'group_tax_id', 'analytic_distribution'] | xb_account_payment |
| `tax_line_id` | related | tax_repartition_line_id.tax_id | - |
| `tax_tag_invert` | compute | ['move_id.move_type', 'tax_ids', 'tax_repartition_line_id', 'debit', 'credit', 'tax_tag_ids', 'is_refund', 'move_id.tax_cash_basis_origin_move_id'] | account |
| `term_key` | compute | ['date_maturity', 'is_invoice_deduct', 'is_term_deduct'] | xb_account |
| `to_check` | related | move_id.to_check | - |
| `to_transfer_amount` | compute | ['transfer_to_allocation_ids.src_aml_id.move_id.state', 'transfer_to_allocation_ids.amount'] | xb_account_base |
| `to_transfer_amount_currency` | compute | ['transfer_to_allocation_ids.src_aml_id.move_id.state', 'transfer_to_allocation_ids.amount_currency'] | xb_account_base |
| `to_transfer_percentage` | compute | ['transferred_amount', 'balance'] | xb_account_base |
| `transferred_amount` | compute | ['transfer_to_allocation_ids.src_aml_id.move_id.state', 'transfer_to_allocation_ids.amount'] | xb_account_base |
| `transferred_amount_currency` | compute | ['transfer_to_allocation_ids.src_aml_id.move_id.state', 'transfer_to_allocation_ids.amount_currency'] | xb_account_base |
| `transferred_percentage` | compute | ['transferred_amount', 'balance'] | xb_account_base |
| `transferred_to_line_ids` | compute | ['transfer_to_allocation_ids.dest_aml_id.parent_state'] | xb_account_base |
| `use_secondary_unit` | related | product_id.is_secondary_unit | - |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_inverse_partner_id` | partner_id | - | account/models/account_move_line.py:1238 |
| `_inverse_product_id` | product_id | - | stock_account/models/account_move.py:323 |
| `_inverse_amount_currency` | amount_currency, currency_id | balance | account/models/account_move_line.py:1251 |
| `_inverse_debit` | debit | balance, credit | account/models/account_move_line.py:1263 |
| `_inverse_credit` | credit | balance, debit | account/models/account_move_line.py:1270 |
| `_onchange_add_account_move_line_id` | add_account_move_line_id | - | xb_account_reconciliation/models/account_move_line.py:12 |
| `_onchange_manual_reconcile_reference` | manual_reference, manual_delete | - | xb_account_reconciliation/models/account_move_line.py:38 |
| `_onchange_manual_reconcile_vals` | manual_account_id, manual_partner_id, manual_name, manual_amount, manual_analytic_distribution, manual_journal_id | partner_id | xb_account_reconciliation/models/account_move_line.py:87 |
| `_onchange_only_one_vat_tax` | tax_ids | - | xb_account/models/account_move_line.py:464 |
| `_onchange_product_id_landed_costs` | product_id | is_landed_costs_line | stock_landed_costs/models/account_move.py:63 |
| `_onchange_is_landed_costs_line` | is_landed_costs_line | is_landed_costs_line | stock_landed_costs/models/account_move.py:70 |
| `_onchange_product_analytic` | product_id | analytic_distribution | el_global_analytic_distribution/models/account_move.py:40 |
| `_onchange_product_uom` | product_uom_id, quantity, product_id | - | gt_secondary_uom/models/account.py:39 |
| `_onchange_uom_qty` | secondary_qty | quantity | xb_product_manufacturer_secondary_uom/models/account.py:18 |
| `_onchange_manufacturere_id` | manufacturere_id | - | xb_product_manufacturer_secondary_uom/models/account.py:26 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `invoice_date` | `_compute_invoice_date` | Có | move_id.invoice_date, payment_line_id, payment_line_id.document_date, expense_id, expense_id.date, expense_id | hotfix_xb_approval_29/models/account_move_line.py:15 |
| `ref` | `_compute_ref` | Có | move_id.ref, payment_line_id, payment_line_id.ref, expense_id, expense_id.reference, expense_id | hotfix_xb_approval_29/models/account_move_line.py:8 |
| `is_storno` | `_compute_is_storno` | Có | move_id.is_storno, move_id.is_storno, expense_id.total_amount_currency, move_id.is_storno, expense_id.total_amount_currency, move_id.is_storno | hotfix_xb_approval_37/models/account_move_line.py:11 |
| `sequence` | `_compute_sequence` | Có | display_type | account/models/account_move_line.py:858 |
| `account_id` | `_compute_account_id` | Có | move_id.fiscal_position_id, move_id.journal_id, asset_category_id, move_id.journal_id | cc1_frm/models/account_move_line.py:32 |
| `name` | `_compute_name_dependent_without_payment_reference` | Có | product_id, move_id.description | hrr4_frm/models/account_move.py:73 |
| `debit` | `_compute_debit_credit` | Có | balance, move_id.is_storno | account/models/account_move_line.py:675 |
| `credit` | `_compute_debit_credit` | Có | balance, move_id.is_storno | account/models/account_move_line.py:675 |
| `balance` | `_compute_balance` | Có | move_id | account/models/account_move_line.py:656 |
| `cumulated_balance` | `_compute_cumulated_balance` | Không | order_cumulated_balance, domain_cumulated_balance | account/models/account_move_line.py:715 |
| `currency_rate` | `_compute_currency_rate` | Không | currency_id, company_id, move_id.date, move_id.manual_currency_rate_active, move_id.manual_currency_rate | xb_manual_currency_exchange_rate/models/account_move_line.py:151 |
| `amount_currency` | `_compute_amount_currency` | Có | currency_rate, balance | account/models/account_move_line.py:707 |
| `currency_id` | `_compute_currency_id` | Có | move_id.currency_id | cc1_frm/models/account_move_line.py:50 |
| `is_same_currency` | `_compute_same_currency` | Không | currency_id, company_currency_id | account/models/account_move_line.py:702 |
| `partner_id` | `_compute_partner_id` | Có | - | account/models/account_move_line.py:483 |
| `tax_ids` | `_compute_tax_ids` | Có | product_id, product_uom_id | account/models/account_move_line.py:912 |
| `tax_tag_invert` | `_compute_tax_tag_invert` | Có | move_id.move_type, tax_ids, tax_repartition_line_id, debit, credit, tax_tag_ids, is_refund, move_id.tax_cash_basis_origin_move_id | account/models/account_move_line.py:820 |
| `amount_residual` | `_compute_amount_residual` | Có | debit, credit, amount_currency, account_id, currency_id, company_id, matched_debit_ids, matched_credit_ids | account/models/account_move_line.py:751 |
| `amount_residual_currency` | `_compute_amount_residual` | Có | debit, credit, amount_currency, account_id, currency_id, company_id, matched_debit_ids, matched_credit_ids | account/models/account_move_line.py:751 |
| `reconciled` | `_compute_amount_residual` | Có | debit, credit, amount_currency, account_id, currency_id, company_id, matched_debit_ids, matched_credit_ids | account/models/account_move_line.py:751 |
| `display_type` | `_compute_display_type` | Có | move_id | account/models/account_move_line.py:471 |
| `product_uom_id` | `_compute_product_uom_id` | Có | product_id | account/models/account_move_line.py:841 |
| `quantity` | `_compute_quantity` | Có | display_type | account/models/account_move_line.py:850 |
| `price_unit` | `_compute_price_unit` | Có | product_id, product_uom_id, quantity | account_invoice_pricelist/models/account_move.py:73 |
| `price_subtotal` | `_compute_totals` | Có | quantity, discount, price_unit, tax_ids, currency_id, quantity, discount, price_unit, tax_ids, currency_id, quantity, discount, price_unit, tax_ids, currency_id | hotfix_xb_account_adjust_3/models/account_move_line.py:16 |
| `price_total` | `_compute_totals` | Có | quantity, discount, price_unit, tax_ids, currency_id, quantity, discount, price_unit, tax_ids, currency_id, quantity, discount, price_unit, tax_ids, currency_id | hotfix_xb_account_adjust_3/models/account_move_line.py:16 |
| `term_key` | `_compute_term_key` | Không | date_maturity, is_invoice_deduct, is_term_deduct | xb_account/models/account_move_line.py:501 |
| `tax_key` | `_compute_tax_key` | Không | tax_ids, currency_id, partner_id, account_id, group_tax_id, analytic_distribution | xb_account_payment/models/account_move_line.py:42 |
| `compute_all_tax` | `_compute_all_tax` | Không | tax_ids, currency_id, partner_id, analytic_distribution, balance, partner_id, move_id.partner_id, price_unit, quantity, move_id.allow_sync_zero_line, tax_ids, currency_id, partner_id, analytic_distrib | xb_account_expense_tax_nosync/models/account_move_line.py:31 |
| `compute_all_tax_dirty` | `_compute_all_tax` | Không | tax_ids, currency_id, partner_id, analytic_distribution, balance, partner_id, move_id.partner_id, price_unit, quantity, move_id.allow_sync_zero_line, tax_ids, currency_id, partner_id, analytic_distrib | xb_account_expense_tax_nosync/models/account_move_line.py:31 |
| `epd_key` | `_compute_epd_key` | Không | tax_ids, account_id, company_id | account/models/account_move_line.py:1085 |
| `epd_needed` | `_compute_epd_needed` | Không | move_id.needed_terms, account_id, analytic_distribution, tax_ids, tax_tag_ids, company_id | account/models/account_move_line.py:1100 |
| `epd_dirty` | `_compute_epd_needed` | Không | move_id.needed_terms, account_id, analytic_distribution, tax_ids, tax_tag_ids, company_id | account/models/account_move_line.py:1100 |
| `discount_allocation_key` | `_compute_discount_allocation_key` | Không | account_id, company_id | account/models/account_move_line.py:1020 |
| `discount_allocation_needed` | `_compute_discount_allocation_needed` | Không | account_id, company_id, price_unit, quantity, currency_rate, move_id.line_ids.discount, move_id.line_ids.analytic_distribution, account_id, company_id, discount, price_unit, quantity, currency_rate | xb_account/models/account_move_line.py:338 |
| `discount_allocation_dirty` | `_compute_discount_allocation_needed` | Không | account_id, company_id, price_unit, quantity, currency_rate, move_id.line_ids.discount, move_id.line_ids.analytic_distribution, account_id, company_id, discount, price_unit, quantity, currency_rate | xb_account/models/account_move_line.py:338 |
| `payment_date` | `_compute_payment_date` | Không | discount_date, date_maturity | account/models/account_move_line.py:1201 |
| `is_refund` | `_compute_is_refund` | Không | move_id.move_type, balance, tax_repartition_line_id, tax_ids | account/models/account_move_line.py:1152 |
| `spread_check` | `_compute_spread_check` | Không | spread_id, move_id.state | account_spread_cost_revenue/models/account_move_line.py:19 |
| `move_attachment_ids` | `_compute_attachment` | Không | move_id, payment_id | xb_account_accountant/models/account_move_line.py:11 |
| `transferred_amount` | `_compute_transferred_amount` | Không | transfer_to_allocation_ids.src_aml_id.move_id.state, transfer_to_allocation_ids.amount | xb_account_base/models/account_move_line.py:53 |
| `transferred_amount_currency` | `_compute_transfer_amount_currency` | Không | transfer_to_allocation_ids.src_aml_id.move_id.state, transfer_to_allocation_ids.amount_currency | xb_account_base/models/account_move_line.py:64 |
| `transferred_percentage` | `_compute_transferred_percentage` | Không | transferred_amount, balance | xb_account_base/models/account_move_line.py:73 |
| `to_transfer_amount` | `_compute_transferred_amount` | Không | transfer_to_allocation_ids.src_aml_id.move_id.state, transfer_to_allocation_ids.amount | xb_account_base/models/account_move_line.py:53 |
| `to_transfer_amount_currency` | `_compute_transfer_amount_currency` | Không | transfer_to_allocation_ids.src_aml_id.move_id.state, transfer_to_allocation_ids.amount_currency | xb_account_base/models/account_move_line.py:64 |
| `to_transfer_percentage` | `_compute_transferred_percentage` | Không | transferred_amount, balance | xb_account_base/models/account_move_line.py:73 |
| `transferred_to_line_ids` | `_compute_transferred_to_line_ids` | Có | transfer_to_allocation_ids.dest_aml_id.parent_state | xb_account_base/models/account_move_line.py:44 |
| `subscription_hours` | `_compute_subscription_hours` | Không | subscription_from, subscription_to | xb_account_subscription/models/account_move_line.py:20 |
| `countered` | `_compute_countered` | Có | ctp_aml_ids | xb_account/models/account_move_line.py:448 |
| `ctp_aml_ids` | `_compute_ctp_aml_ids` | Có | cr_ctp_ids.cr_aml_id, dr_ctp_ids.dr_aml_id | xb_account_counterpart/model/account_move_line.py:87 |
| `ctp_account_ids` | `_compute_ctp_account_ids` | Có | ctp_aml_ids.account_id, ctp_aml_ids, ctp_aml_ids.account_id | xb_account_counterpart/model/account_move_line.py:97 |
| `field_readonly` | `_compute_field_readonly` | Không | - | xb_account/models/account_move_line.py:379 |
| `document_date` | `_compute_document_date` | Có | move_id.date, move_id.invoice_date, move_id.delivery_date | xb_account/models/account_move_line.py:429 |
| `is_negative_invl` | `_compute_is_negative_invl` | Có | display_type, price_total | xb_account/models/account_move_line.py:471 |
| `is_line_debit` | `_compute_is_debit` | Có | debit | xb_account/models/account_move_line.py:397 |
| `product_qty_balance` | `_compute_product_qty_residual` | Có | balance, quantity | xb_account/models/account_move_line.py:402 |
| `product_qty_debit` | `_compute_product_qty_residual` | Có | balance, quantity | xb_account/models/account_move_line.py:402 |
| `product_qty_credit` | `_compute_product_qty_residual` | Có | balance, quantity | xb_account/models/account_move_line.py:402 |
| `serial_no` | `_compute_serial_no` | Có | move_id.serial_no, payment_line_id, payment_line_id.serial_no, expense_id, expense_id.serial_no | xb_hr_expense_employee_advance_request/models/account_move_line.py:19 |
| `ctp_ids` | `_compute_ctp_ids` | Không | dr_ctp_ids, cr_ctp_ids | xb_account_counterpart/model/account_move_line.py:82 |
| `countered_amt` | `_compute_countered_amt` | Có | cr_ctp_ids.countered_amt, dr_ctp_ids.countered_amt | xb_account_counterpart/model/account_move_line.py:102 |
| `countered_amt_currency` | `_compute_countered_amt_currency` | Có | cr_ctp_ids.countered_amt_currency, dr_ctp_ids.countered_amt_currency, amount_currency | xb_account_counterpart/model/account_move_line.py:116 |
| `countered_status` | `_compute_countered_status` | Có | balance, countered_amt, company_currency_id, display_type | xb_account_counterpart/model/account_move_line.py:130 |
| `legal_report_off` | `_compute_legal_report_off` | Có | move_id.legal_report_off | xb_accounting_entry_report_flag/models/account_move_line.py:26 |
| `secondary_qty` | `_compute_secondary_qty` | Có | secondary_uom, product_uom_id, quantity, product_id, secondary_uom, product_uom_id, quantity, product_id | xb_product_manufacturer_secondary_uom/models/account.py:10 |
| `asset_category_id` | `_compute_asset_category` | Có | product_id | xb_account_asset/models/account_move_line.py:61 |
| `asset_start_date` | `_compute_asset_date` | Có | asset_category_id, move_id.invoice_date | xb_account_asset/models/account_move_line.py:42 |
| `asset_end_date` | `_compute_asset_date` | Có | asset_category_id, move_id.invoice_date | xb_account_asset/models/account_move_line.py:42 |
| `asset_mrr` | `_compute_asset_date` | Có | asset_category_id, move_id.invoice_date | xb_account_asset/models/account_move_line.py:42 |
| `disbursement_code` | `_compute_disbursement_code` | Có | payment_id.disbursement_code, payment_line_id.disbursement_code, payment_line_id, payment_id.account_payment_line_ids.disbursement_code | xb_account_payment_loan/models/account_move_line.py:10 |
| `landed_cost_for_po_ids` | `_compute_landed_cost_for_po_ids` | Không | - | xb_purchase_landed_cost/models/account_move_line.py:20 |
| `landed_cost_for_stock_picking_ids` | `_compute_landed_cost_for_stock_picking_ids` | Không | - | xb_purchase_landed_cost/models/account_move_line.py:26 |
| `landed_cost_for_stock_done_picking_ids` | `_compute_landed_cost_for_stock_picking_ids` | Không | - | xb_purchase_landed_cost/models/account_move_line.py:26 |
| `reconcile_project_id` | `_compute_reconcile_extract_display` | Không | analytic_account_id, move_id.line_ids.analytic_account_id, analytic_distribution, move_id.invoice_line_ids.analytic_distribution | xb_account_reconciliation_extract/models/account_move_line.py:24 |
| `reconcile_project_name` | `_compute_reconcile_extract_display` | Không | analytic_account_id, move_id.line_ids.analytic_account_id, analytic_distribution, move_id.invoice_line_ids.analytic_distribution | xb_account_reconciliation_extract/models/account_move_line.py:24 |
| `tax_description` | `_compute_tax_description` | Có | move_id.tax_description | xb_account_description/models/account_move_line.py:10 |
| `einvoice_credit_note_option` | `_compute_einvoice_credit_note_option` | Có | move_id.journal_id | l10n_vn_xb_edi/models/account_move_line.py:18 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_off_balance` | account_id, tax_ids, tax_line_id, reconciled | If you want to use "Off-Balance Sheet" accounts, all the accounts of the journal entry must be of this type; You cannot use taxes on lines with an Off-Balance account; Lines from "Off-Balance Sheet" accounts cannot be reconciled | account/models/account_move_line.py:1324 |
| `_check_payable_receivable` | account_id, display_type | - | cc1_frm/models/account_move_line.py:47 |
| `_check_product_uom_category_id` | product_uom_id | The Unit of Measure (UoM) '%s' you have selected for product '%s', is incompatible with its category : %s. | account/models/account_move_line.py:1350 |
| `_check_caba_non_caba_shared_tags` | tax_ids, tax_repartition_line_id | Taxes exigible on payment and on invoice cannot be mixed on the same journal item if they share some tag. | account/models/account_move_line.py:1381 |
| `_constrains_matching_number` | matching_number, matched_debit_ids, matched_credit_ids | Invalid matching number format; Should have number; A temporary number can not be used in a real matching; Should have partials; Should not be partial number; Should not be full number; Matching number should be the full reconcile | account/models/account_move_line.py:1422 |
| `_unlink_except_posted` | - | You can't delete a posted journal item. Don’t play games with your accounting records; reset the journal entry to draft before deleting it. | account/models/account_move_line.py:1753 |
| `_prevent_automatic_line_deletion` | - | You cannot delete a tax line as it would impact the tax report; You cannot delete a payable/receivable line as it would not be consistent with the payment terms | account/models/account_move_line.py:1759 |
| `_check_ctp` | cr_ctp_ids, dr_ctp_ids | An Journal Item must not have both both credit and debit counterparts. It should have either only. | xb_account_counterpart/model/account_move_line.py:76 |
| `_check_legal_report_off` | legal_report_off, ctp_aml_ids | You should also exclude journal items off report that are countered with this one. Here are the counterpart of this journal item: %s; You should also include journal items on report that are countered with this one. Here are the counterpart of this journal item: %s | xb_accounting_entry_report_flag/models/account_move_line.py:16 |
| SQL `check_credit_debit` | CHECK(display_type IN ('line_section', 'line_note') OR credit * debit=0) | Wrong credit or debit value in accounting entry! | account/models/account_move_line.py:20 |
| SQL `check_amount_currency_balance_sign` | CHECK(                 display_type IN ('line_section', 'line_note')                 OR (                     (balance <= 0 AND amount_currency <= 0)                     OR                     (balanc | The amount expressed in the secondary currency must be positive when account is debited and negative when account is credited. If the currency is the same as the one from the company, this amount must | account/models/account_move_line.py:20 |
| SQL `check_accountable_required_fields` | CHECK(display_type IN ('line_section', 'line_note') OR account_id IS NOT NULL) | Missing required account on accountable line. | account/models/account_move_line.py:20 |
| SQL `check_non_accountable_fields_null` | CHECK(display_type NOT IN ('line_section', 'line_note') OR (amount_currency = 0 AND debit = 0 AND credit = 0 AND account_id IS NULL)) | Forbidden balance or account on non-accountable line | account/models/account_move_line.py:20 |
| SQL `check_subscription_from_to` | CHECK(subscription_to >= subscription_from) | Subscription To must be later than or equal to the Subscription From! | xb_account_subscription/models/account_move_line.py:5 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| -> View partially reconciled entries | `open_reconcile_view` | object | full_reconcile_id or not matched_debit_ids and not matched_credit_ids | - | - | account |
| - | `edit` | edit | - | - | - | account |
| Register Payment | `action_register_payment` | object | - | - | - | account |
| - | `edit` | edit | - | - | - | account |
| Reconcile Selected | `action_d_bank_connector_manual_reconcile` | object | - | account.group_account_user | - | d_bank_connector |
| Reconcile Selected | `action_d_bank_connector_manual_reconcile` | object | - | account.group_account_user | - | d_bank_connector |
| View Transfers | `action_view_account_transfer_allocation` | object | not transfer_to_allocation_ids and not transfer_from_allocation_ids | - | - | xb_account_base |
| View | `action_open_business_doc` | object | - | - | - | xb_account_reconciliation |
| Validate | `action_validate` | object | not can_reconcile | - | - | xb_account_reconciliation |
| Validate | `action_validate` | object | can_reconcile | - | - | xb_account_reconciliation |
| Revert reconciliation | `remove_move_reconcile` | object | can_reconcile | - | Are you sure that the move should be unreconciled? | xb_account_reconciliation |
| To Check | `action_to_check` | object | to_check | - | - | xb_account_reconciliation |
| Set as Checked | `action_set_as_checked` | object | not to_check | - | - | xb_account_reconciliation |
| - | `action_manual_reference_full_paid` | object | - | - | - | xb_account_reconciliation |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_account_id`
Decorator: `api.depends('move_id.journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:537 | Không | - | account_id | - | 1 | - | - | - |
| 2 | stock_account | Chuẩn Odoo | models/account_move.py:266 | Có | 0/2 | account_id | - | - | - | - | gọi _can_use_stock_accounts |
| 3 | xb_partner_account | Tùy chỉnh Xboss | models/account_move_line.py:8 | Có | 0/2 | account_id | - | 1 | - | - | ghi đè chuẩn |
| 4 | hotfix_xb_partner_account | Tùy chỉnh Xboss | models/account_move_line.py:7 | Có | 0/2 | account_id | - | 1 | - | - | ghi đè chuẩn |
| 5 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:393 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |
| 6 | xb_refund_account | Tùy chỉnh Xboss | models/account_move_line.py:7 | Có | 0/2 | account_id | - | - | - | - | ghi đè chuẩn |
| 7 | hotfix_account_9 | Tùy chỉnh Xboss | models/account_move_line.py:29 | Có | 0/2 | account_id | - | - | - | - | ghi đè chuẩn |
| 8 | xb_hr_expense | Tùy chỉnh Xboss | models/account_move_line.py:52 | Có | 0/1 | account_id | - | - | - | - | ghi đè chuẩn |
| 9 | cc1_purchase_stock_account | Tùy chỉnh Xboss | models/account_move_line.py:8 | Có | 0/1 | account_id | - | - | - | - | ghi đè chuẩn |
| 10 | xb_account_asset | Tùy chỉnh Xboss | models/account_move_line.py:68 | Có | 1/1 | account_id | - | - | - | - | ghi đè chuẩn |
| 11 | cc1_frm | Tùy chỉnh Xboss | models/account_move_line.py:32 | Có | 0/4 | account_id | - | - | - | - | ghi đè chuẩn |

### `_compute_analytic_distribution`
Decorator: `api.depends('job_cost_id', 'job_cost_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1184 | Không | - | analytic_distribution | - | - | - | - | - |
| 2 | xb_account_analytic | Tùy chỉnh Xboss | models/account_move_line.py:10 | Có | 1/1 | analytic_distribution | - | - | - | - | ghi đè chuẩn |
| 3 | xb_hr_expense | Tùy chỉnh Xboss | models/account_move_line.py:60 | Có | 1/1 | analytic_distribution | - | - | - | - | ghi đè chuẩn |
| 4 | xb_account_asset | Tùy chỉnh Xboss | models/account_move_line.py:79 | Có | 0/1 | analytic_distribution | - | - | - | - | ghi đè chuẩn |
| 5 | sale_project | Chuẩn Odoo | models/account_move.py:9 | Có | 1/2 | analytic_distribution | - | - | - | - | - |
| 6 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_move_line.py:12 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn; gọi _set_analytic_distribution_enforce |
| 7 | hrr4_pms | Tùy chỉnh Xboss | models/account_move.py:8 | Có | 1/1 | analytic_distribution | - | - | - | - | ghi đè chuẩn |

### `create`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1604 | Có | 3/4 | - | tạo ? | - | - | - | _message_log; gọi _check_tax_lock_date,_sanitize_vals,_sync_invoice |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:623 | Có | 1/0 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 3 | xb_account_analytic | Tùy chỉnh Xboss | models/account_move_line.py:144 | Có | 0/3 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 4 | xb_account_lock_date | Tùy chỉnh Xboss | models/account_move_line.py:8 | Có | 0/4 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 5 | hotfix_xb_account_lock_date_01 | Tùy chỉnh Xboss | models/account_move_line.py:8 | Có | 0/4 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 6 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_move_line.py:56 | Có | 0/3 | - | tạo ? | - | - | - | ghi đè chuẩn; gọi _get_dynamic_analytic_plan_field_enforce |
| 7 | xb_purchase_sale_stock_auto_create_lot | Tùy chỉnh Xboss | models/account_move_line.py:36 | Có | 0/5 | - | tạo ? | - | - | - | ghi đè chuẩn; gọi _update_purchase_lot_description |

### `_compute_all_tax`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:965 | Không | - | compute_all_tax, compute_all_tax_dirty | - | - | - | - | - |
| 2 | hr_expense | Chuẩn Odoo | models/account_move_line.py:36 | Có | 1/2 | - | - | - | - | - | - |
| 3 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:489 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn; gọi _check_tax_line_negative_amount |
| 4 | xb_account_payment | Tùy chỉnh Xboss | models/account_move_line.py:31 | Có | 2/1 | - | - | - | - | - | ghi đè chuẩn |
| 5 | xb_account_adjust | Tùy chỉnh Xboss | models/account_move_line.py:23 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |
| 6 | xb_account_expense_tax_nosync | Tùy chỉnh Xboss | models/account_move_line.py:31 | Có | 0/2 | compute_all_tax_dirty | - | - | - | - | ghi đè chuẩn |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1639 | Có | 14/1 | field | - | - | - | You cannot use a deprecated account.; You cannot edit the following fields: %s. The following entries are already hashed: %s; You cannot modify the taxes related to a posted journal item, you should r | _message_log; gọi _check_constrains_account_id_journal_id,_check_reconciliation,_get_integrity_hash_fields,_get_lock_date_protected_fields,_sanitize_vals,_sync_invoice |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:660 | Có | 3/2 | - | - | - | - | You are not allowed to change the liquidity account to a different account than the one configured in the journal. Please contact the administrator for assistance. | ghi đè chuẩn |
| 3 | xb_account_analytic | Tùy chỉnh Xboss | models/account_move_line.py:136 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _check_line_total_to_update_analytic_distribution |
| 4 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_move_line.py:68 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _get_dynamic_analytic_plan_field_enforce,_sync_dynamic_analytic_plan_fields_to_enforce |
| 5 | xb_account_expense_tax_nosync | Tùy chỉnh Xboss | models/account_move_line.py:9 | Có | 0/8 | - | - | - | - | - | ghi đè chuẩn |
| 6 | xb_purchase_sale_stock_auto_create_lot | Tùy chỉnh Xboss | models/account_move_line.py:49 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn; gọi _update_purchase_lot_description |

### `_check_payable_receivable`
Decorator: `api.constrains('account_id', 'display_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1335 | Không | - | - | - | - | - | Account %s is of payable type, but is used in a sale operation.; Any journal item on a receivable account must have a due date and vice versa.; Account %s is of receivable type, but is used in a purch | - |
| 2 | hr_expense | Chuẩn Odoo | models/account_move_line.py:14 | Có | 0/0 | - | - | - | - | - | - |
| 3 | hotfix_account_8 | Tùy chỉnh Xboss | models/account_move_line.py:10 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |
| 4 | xb_hr_expense | Tùy chỉnh Xboss | models/account_move_line.py:71 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |
| 5 | cc1_frm | Tùy chỉnh Xboss | models/account_move_line.py:47 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_copy_data_extend_business_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3562 | Không | - | - | - | - | - | - | - |
| 2 | purchase | Chuẩn Odoo | models/account_invoice.py:481 | Có | 0/1 | purchase_line_id | - | - | - | - | - |
| 3 | xb_account_base | Tùy chỉnh Xboss | models/account_move_line.py:112 | Có | 0/1 | reversed_move_line_id | - | - | - | - | ghi đè chuẩn |
| 4 | sale | Chuẩn Odoo | models/account_move_line.py:19 | Có | 0/1 | sale_line_ids | - | - | - | - | - |
| 5 | xb_account_asset | Tùy chỉnh Xboss | models/account_move_line.py:162 | Có | 0/2 | asset_category_id | - | - | - | - | ghi đè chuẩn |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1772 | Có | 6/1 | - | - | - | - | - | _message_log; gọi _check_reconciliation,_check_tax_lock_date |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:639 | Có | 3/2 | - | - | - | 1 | - | ghi đè chuẩn; message_post; gọi write |
| 3 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move_line.py:40 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |
| 4 | sale_timesheet | Chuẩn Odoo | models/account_move.py:122 | Có | 8/0 | timesheet_invoice_id | - | - | 2 | - | - |
| 5 | xb_hr_expense_advance_opening | Tùy chỉnh Xboss | models/account_move_line.py:10 | Có | 1/0 | - | - | - | 1 | You cannot delete journal item(s) linked to reimbursement advance lines: %s | ghi đè chuẩn |

### `_compute_display_name`
Decorator: `api.depends('amount_residual', 'balance', 'move_type')`, `api.depends_context('display_info_to_change_data')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1828 | Không | - | - | - | - | - | - | gọi _format_aml_name |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:604 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move_line.py:340 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn; gọi is_credit,is_zero |
| 4 | hotfix_approval_support_change_data | Tùy chỉnh Xboss | models/account_move_line.py:10 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn; gọi is_credit,is_zero |

### `_compute_invoice_date`
Decorator: `api.depends('expense_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:333 | Không | - | invoice_date | - | - | - | - | - |
| 2 | xb_account_payment | Tùy chỉnh Xboss | models/account_move_line.py:25 | Có | 1/1 | invoice_date | - | - | - | - | - |
| 3 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_move_line.py:26 | Có | 1/1 | invoice_date | - | - | - | - | - |
| 4 | hotfix_xb_approval_29 | Tùy chỉnh Xboss | models/account_move_line.py:15 | Có | 1/1 | invoice_date | - | - | - | - | - |

### `_compute_is_storno`
Decorator: `api.depends('move_id.is_storno')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:318 | Không | - | is_storno | - | - | - | - | - |
| 2 | xb_hr_expense | Tùy chỉnh Xboss | models/account_move_line.py:46 | Có | 1/1 | is_storno | - | - | - | - | - |
| 3 | cc1_approval | Tùy chỉnh Xboss | models/account_move_line.py:8 | Có | 1/1 | is_storno | - | - | - | - | gọi _is_retention_recovery_move_line |
| 4 | hotfix_xb_approval_37 | Tùy chỉnh Xboss | models/account_move_line.py:11 | Không | - | is_storno | - | - | - | - | - |

### `_compute_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:498 | Không | - | name | - | - | - | - | - |
| 2 | xb_account_subscription | Tùy chỉnh Xboss | models/account_move_line.py:51 | Có | 0/2 | name | - | - | - | - | ghi đè chuẩn; gọi _get_subscription_explanation |
| 3 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:508 | Có | 1/3 | name | - | - | - | - | ghi đè chuẩn |
| 4 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move_line.py:30 | Có | 0/3 | name | - | - | - | - | ghi đè chuẩn |

### `_compute_ref`
Decorator: `api.depends('expense_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:323 | Không | - | ref | - | - | - | - | - |
| 2 | xb_account_payment | Tùy chỉnh Xboss | models/account_move_line.py:11 | Có | 1/1 | ref | - | - | - | - | - |
| 3 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_move_line.py:12 | Có | 1/1 | ref | - | - | - | - | - |
| 4 | hotfix_xb_approval_29 | Tùy chỉnh Xboss | models/account_move_line.py:8 | Có | 1/1 | ref | - | - | - | - | - |

### `_compute_tax_key`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:946 | Không | - | tax_key | - | - | - | - | - |
| 2 | hr_expense | Chuẩn Odoo | models/account_move_line.py:30 | Có | 0/1 | tax_key | - | - | - | - | - |
| 3 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:483 | Có | 0/1 | tax_key | - | - | - | - | ghi đè chuẩn; gọi _check_tax_line_negative_amount |
| 4 | xb_account_payment | Tùy chỉnh Xboss | models/account_move_line.py:42 | Có | 2/1 | tax_key | - | - | - | - | ghi đè chuẩn |

### `_compute_totals`
Decorator: `api.depends('quantity', 'discount', 'price_unit', 'tax_ids', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:868 | Không | - | price_subtotal, price_total | - | - | - | - | - |
| 2 | hr_expense | Chuẩn Odoo | models/account_move_line.py:45 | Có | 1/1 | - | - | - | - | - | - |
| 3 | xb_account_adjust | Tùy chỉnh Xboss | models/account_move_line.py:19 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |
| 4 | hotfix_xb_account_adjust_3 | Tùy chỉnh Xboss | models/account_move_line.py:16 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_convert_to_tax_base_line_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3405 | Không | - | - | - | - | - | - | - |
| 2 | hr_expense | Chuẩn Odoo | models/account_move_line.py:50 | Có | 0/2 | extra_context | - | - | - | - | - |
| 3 | xb_account_adjust | Tùy chỉnh Xboss | models/account_move_line.py:11 | Có | 0/3 | extra_context | - | - | - | - | ghi đè chuẩn |
| 4 | hotfix_xb_account_adjust_3 | Tùy chỉnh Xboss | models/account_move_line.py:7 | Có | 0/4 | extra_context | - | - | - | - | ghi đè chuẩn |

### `_apply_price_difference`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/account_move_line.py:32 | Không | - | - | tạo stock.valuation.layer; tạo account.move.line | - | 2 | - | gọi _generate_price_difference_vals,_get_valued_in_moves |
| 2 | xb_stock_account_specific_identification_purchase_stock | Tùy chỉnh Xboss | models/account_move_line.py:7 | Có | 0/4 | - | tạo account.move | - | 1 | - | ghi đè chuẩn |
| 3 | hotfix_xb_product_cost_by_warehouse_specific_identification_2 | Tùy chỉnh Xboss | models/account_move_line.py:17 | Có | 0/4 | - | tạo account.move | - | 1 | - | ghi đè chuẩn |

### `_check_line_total_to_update_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic | Tùy chỉnh Xboss | models/account_move_line.py:128 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_move_line.py:56 | Có | 1/0 | - | - | - | - | - | - |
| 3 | hotfix_account_16 | Tùy chỉnh Xboss | models/account_move_line.py:8 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_compute_serial_no`
Decorator: `api.depends('expense_id', 'expense_id.serial_no')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:328 | Không | - | serial_no | - | - | - | - | - |
| 2 | xb_account_payment | Tùy chỉnh Xboss | models/account_move_line.py:18 | Có | 1/1 | serial_no | - | - | - | - | - |
| 3 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_move_line.py:19 | Có | 1/1 | serial_no | - | - | - | - | - |

### `_get_extra_query_base_tax_line_mapping`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line_tax_details.py:28 | Không | - | - | - | - | - | - | - |
| 2 | hr_expense | Chuẩn Odoo | models/account_move_line.py:57 | Không | - | - | - | - | - | - | **ghi đè không super** |
| 3 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:497 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `_prepare_pdiff_svl_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/account_move_line.py:279 | Không | - | - | - | - | - | - | - |
| 2 | xb_stock_account_specific_identification_purchase_stock | Tùy chỉnh Xboss | models/account_move_line.py:21 | Có | 0/2 | lot_id | - | - | - | - | ghi đè chuẩn |
| 3 | xb_product_cost_by_warehouse_specific_identification | Tùy chỉnh Xboss | models/account_move_line.py:10 | Có | 0/3 | lot_id, stock_move_id | - | - | - | - | ghi đè chuẩn |

### `reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3145 | Không | - | - | - | - | - | - | gọi _reconcile_plan |
| 2 | xb_currency_conversion_diff | Tùy chỉnh Xboss | models/account_move_line.py:8 | Có | 1/0 | - | - | - | 1 | - | ghi đè chuẩn |
| 3 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_move_line.py:32 | Có | 0/2 | analytic_distribution | - | - | - | - | ghi đè chuẩn |

### `set_analytic_distribution_for_total_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic | Tùy chỉnh Xboss | models/account_move_line.py:151 | Không | - | analytic_distribution | - | - | - | - | gọi _is_credit,_is_debit,_is_zero |
| 2 | hotfix_account_11 | Tùy chỉnh Xboss | models/account_move_line.py:10 | Không | - | analytic_distribution | - | - | - | - | **ghi đè không super**; gọi _is_credit,_is_debit,_is_zero |
| 3 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_move_line.py:87 | Không | - | analytic_distribution | - | - | - | - | **ghi đè không super**; gọi _is_credit,_is_debit,_is_zero |

### `_calculate_asset_qty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_move_line.py:117 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_account_asset_2 | Tùy chỉnh Xboss | models/account_move_line.py:41 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_can_use_stock_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/account_move.py:308 | Không | - | - | - | - | - | - | - |
| 2 | stock_landed_costs | Chuẩn Odoo | models/account_move.py:78 | Có | 0/0 | - | - | - | - | - | - |

### `_check_reconciliation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1373 | Không | - | - | - | - | - | You cannot do this modification on a reconciled journal entry. You can just change some non legal fields or you must unreconcile first. Journal Entry (id): %s (%s) | - |
| 2 | base_account_merge | Tùy chỉnh Xboss | models/account_move_line.py:6 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_ctp_account_ids`
Decorator: `api.depends('ctp_aml_ids', 'ctp_aml_ids.account_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:434 | Không | - | ctp_account_ids | - | - | - | - | - |
| 2 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move_line.py:97 | Không | - | ctp_account_ids | - | - | - | - | - |

### `_compute_currency_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:488 | Không | - | currency_id | - | - | - | - | - |
| 2 | cc1_frm | Tùy chỉnh Xboss | models/account_move_line.py:50 | Có | 2/0 | currency_id | - | - | - | - | ghi đè chuẩn |

### `_compute_currency_rate`
Decorator: `api.depends('move_id.manual_currency_rate_active', 'move_id.manual_currency_rate')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:685 | Không | - | currency_rate | - | - | - | - | gọi _get_rate_date |
| 2 | xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | models/account_move_line.py:151 | Có | 2/0 | currency_rate | - | - | - | - | ghi đè chuẩn |

### `_compute_discount_allocation_needed`
Decorator: `api.depends('account_id', 'company_id', 'discount', 'price_unit', 'quantity', 'currency_rate')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1032 | Không | - | discount_allocation_dirty, discount_allocation_needed | - | - | - | - | - |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:338 | Không | - | discount_allocation_dirty, discount_allocation_needed | - | - | - | - | ghi đè chuẩn |

### `_compute_field_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_lock_date | Tùy chỉnh Xboss | models/account_move_line.py:21 | Có | 2/0 | - | - | - | - | - | gọi _get_lock_date_protected_fields |
| 2 | hotfix_xb_account_lock_date_01 | Tùy chỉnh Xboss | models/account_move_line.py:16 | Có | 2/0 | - | - | - | - | - | gọi _get_lock_date_protected_fields |

### `_compute_price_unit`
Decorator: `api.depends('quantity')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:892 | Không | - | price_unit | - | - | - | - | - |
| 2 | account_invoice_pricelist | Tùy chỉnh Xboss | models/account_move.py:73 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _get_price_with_pricelist |

### `_compute_secondary_qty`
Decorator: `api.depends('secondary_uom', 'product_uom_id', 'quantity', 'product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gt_secondary_uom | Tùy chỉnh Xboss | models/account.py:25 | Không | - | secondary_qty, secondary_uom | - | - | - | - | - |
| 2 | xb_product_manufacturer_secondary_uom | Tùy chỉnh Xboss | models/account.py:10 | Có | 0/0 | secondary_qty | - | - | - | - | - |

### `_compute_term_key`
Decorator: `api.depends('is_invoice_deduct', 'is_term_deduct')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1172 | Không | - | term_key | - | - | - | - | - |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:501 | Có | 0/1 | term_key | - | - | - | - | ghi đè chuẩn |

### `_create_analytic_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3213 | Không | - | - | tạo account.analytic.line | - | - | - | gọi _prepare_analytic_lines,_validate_analytic_distribution |
| 2 | xb_account_analytic | Tùy chỉnh Xboss | models/account_move_line.py:18 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_get_attachment_by_record`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3378 | Không | - | - | - | - | - | - | - |
| 2 | hr_expense | Chuẩn Odoo | models/account_move_line.py:24 | Có | 0/0 | - | - | - | - | - | - |

### `_get_attachment_domains`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3365 | Không | - | - | - | - | - | - | - |
| 2 | hr_expense | Chuẩn Odoo | models/account_move_line.py:17 | Có | 0/2 | - | - | - | - | - | - |

### `_get_domain_outstanding_journal_items`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:553 | Không | - | - | - | - | - | - | gọi _get_domain_outstanding_journal_items_extend |
| 2 | xb_approval_project | Tùy chỉnh Xboss | models/account_move_line.py:9 | Có | 0/5 | - | - | - | - | - | - |

### `_get_downpayment_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3565 | Không | - | - | - | - | - | - | - |
| 2 | sale | Chuẩn Odoo | models/account_move_line.py:227 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_exchange_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:2792 | Không | - | - | - | - | - | - | - |
| 2 | stock_account | Chuẩn Odoo | models/account_move.py:343 | Có | 1/0 | - | - | - | - | - | gọi _use_stock_account_for_exchange |

### `_get_exchange_journal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:2789 | Không | - | - | - | - | - | - | - |
| 2 | stock_account | Chuẩn Odoo | models/account_move.py:338 | Có | 1/0 | - | - | - | - | - | gọi _use_stock_account_for_exchange |

### `_get_lock_date_protected_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3461 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_lock_date | Tùy chỉnh Xboss | models/account_move_line.py:16 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_get_stock_valuation_layers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/account_move.py:297 | Không | - | - | - | - | - | - | gọi _get_valued_in_moves |
| 2 | stock_landed_costs | Chuẩn Odoo | models/account_move.py:74 | Có | 0/1 | - | - | - | - | - | - |

### `_get_tax_line_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:312 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_move_line.py:127 | Có | 1/6 | - | - | - | - | - | - |

### `_get_valued_in_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/account_move.py:305 | Không | - | - | - | - | - | - | - |
| 2 | purchase_stock | Chuẩn Odoo | models/account_move_line.py:13 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_inverse_account_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1285 | Không | - | - | - | - | - | - | gọi _conditional_add_to_compute,_inverse_analytic_distribution |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_move_line.py:46 | Có | 0/3 | account_id | - | - | - | - | ghi đè chuẩn |

### `_inverse_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1276 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_move_line.py:16 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn; gọi _set_analytic_distribution_enforce |

### `_inverse_product_id`
Decorator: `api.onchange('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1244 | Không | - | - | - | - | - | - | gọi _conditional_add_to_compute |
| 2 | stock_account | Chuẩn Odoo | models/account_move.py:323 | Có | 0/0 | - | - | - | - | - | - |

### `_onchange_uom_qty`
Decorator: `api.onchange('secondary_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gt_secondary_uom | Tùy chỉnh Xboss | models/account.py:44 | Không | - | quantity | - | - | - | - | - |
| 2 | xb_product_manufacturer_secondary_uom | Tùy chỉnh Xboss | models/account.py:18 | Có | 1/0 | quantity | - | - | - | - | - |

### `_prepare_analytic_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3225 | Không | - | - | - | - | - | - | gọi _prepare_analytic_distribution_line,_round_analytic_distribution_line |
| 2 | sale | Chuẩn Odoo | models/account_move_line.py:24 | Có | 0/4 | so_line | - | - | - | - | - |

### `_prepare_asset_vals_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_move_line.py:122 | Không | - | - | - | - | - | - | gọi _calculate_asset_qty,_prepare_asset_data |
| 2 | xb_stock_asset | Tùy chỉnh Xboss | models/account_move_line.py:9 | Có | 1/0 | - | - | - | - | - | - |

### `_prepare_pdiff_specific_identification_svls`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_stock | Tùy chỉnh Xboss | models/account_move_line.py:217 | Không | - | - | - | - | - | - | - |
| 2 | xb_product_cost_by_warehouse_specific_identification | Tùy chỉnh Xboss | models/account_move_line.py:22 | Có | 0/4 | - | - | - | 2 | - | gọi _prepare_pdiff_svl_vals |

### `_prepare_reconciliation_amls`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:2285 | Không | - | - | - | - | - | - | gọi _prepare_reconciliation_single_partial |
| 2 | account_payment_widget_amount | Tùy chỉnh Xboss | models/account_move_line.py:28 | Có | 2/2 | amount, credit_amount_currency, debit_amount_currency | - | - | - | - | ghi đè chuẩn |

### `_prepare_reconciliation_single_partial`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1977 | Không | - | credit_values, debit_values, exchange_values, partial_values | - | - | - | - | gọi _prepare_move_line_residual_amounts |
| 2 | xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | models/account_move_line.py:157 | Có | 0/3 | credit_values, debit_values | - | - | - | - | ghi đè chuẩn |

### `_query_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/account_move_line.py:118 | Không | - | - | - | - | - | - | - |
| 2 | l10n_vn_xb_account_reports | Tùy chỉnh Xboss | models/account_move_line.py:7 | Có | 4/0 | - | - | - | - | - | - |

### `_reconcile_plan`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:2528 | Không | - | - | - | - | - | - | gọi _optimize_reconciliation_plan,_reconcile_plan_with_sync |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:629 | Có | 2/0 | - | - | - | - | You can only reconcile entries with up to two different partners: %s | ghi đè chuẩn; gọi _optimize_reconciliation_plan |

### `_sale_can_be_reinvoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/account_move_line.py:49 | Không | - | - | - | - | - | - | - |
| 2 | sale_expense | Chuẩn Odoo | models/account_move_line.py:9 | Có | 2/0 | - | - | - | - | - | - |

### `_sale_create_reinvoice_sale_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/account_move_line.py:59 | Không | - | move_line_id | tạo sale.order.line | - | - | The Sales Order %(order)s linked to the Analytic Account %(account)s must be validated before registering expenses.; The Sales Order %(order)s linked to the Analytic Account %(account)s is cancelled.  | gọi _sale_determine_order |
| 2 | sale_expense | Chuẩn Odoo | models/account_move_line.py:39 | Có | 1/2 | - | - | - | - | - | - |

### `_sale_determine_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/account_move_line.py:150 | Không | - | - | - | - | - | - | - |
| 2 | sale_expense | Chuẩn Odoo | models/account_move_line.py:18 | Có | 0/4 | - | - | - | - | - | - |

### `_sale_prepare_sale_line_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/account_move_line.py:172 | Không | - | - | - | - | - | - | - |
| 2 | sale_expense | Chuẩn Odoo | models/account_move_line.py:32 | Có | 0/2 | product_uom_qty | - | - | - | - | - |

### `copy_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1832 | Có | 0/2 | - | - | - | - | - | gọi _copy_data_extend_business_fields |
| 2 | xb_accounting_entry_report_flag | Tùy chỉnh Xboss | models/account_move_line.py:38 | Có | 2/0 | legal_report_off | - | - | 1 | - | ghi đè chuẩn |

### `generate_assets_type_entry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset_tool | Tùy chỉnh Xboss | models/account_move_line.py:16 | Không | - | date, production_lot_id | tạo account.asset.asset | - | - | - | gọi _calculate_asset_qty,_prepare_asset_data |
| 2 | hotfix_asset_related_bill | Tùy chỉnh Xboss | models/account_move_line.py:12 | Không | - | date, production_lot_id | tạo account.asset.asset | - | - | - | **ghi đè không super**; gọi _calculate_asset_qty,_prepare_asset_data |

### `open_reconcile_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3523 | Không | - | - | - | - | - | - | gọi _all_reconciled_lines |
| 2 | xb_currency_conversion_diff | Tùy chỉnh Xboss | models/account_move_line.py:25 | Có | 0/5 | domain | - | - | - | - | ghi đè chuẩn; gọi _reconciled_lines |

### `remove_move_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3149 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_move_line.py:39 | Có | 0/2 | analytic_distribution | - | - | - | - | ghi đè chuẩn |

### `spread_details`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_move_line.py:28 | Không | - | - | - | - | - | - | mở account.spread.invoice.line.link.wizard,account.spread |
| 2 | xb_account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_move_line.py:9 | Có | 0/2 | context | - | - | - | - | - |

### `_add_exchange_difference_cash_basis_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:2940 | Không | - | amount_currency, credit, debit, tax_base_amount | tạo ?; tạo ?; tạo ?; tạo ? | - | - | - | - |

### `_affect_tax_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1361 | Không | - | - | - | - | - | - | - |

### `_all_reconciled_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3361 | Không | - | - | - | - | - | - | gọi _filter_reconciled_by_number,_reconciled_by_number |

### `_calculate_discount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_invoice_pricelist | Tùy chỉnh Xboss | models/account_move.py:83 | Không | - | - | - | - | - | - | - |

### `_check_amls_exigibility_for_reconciliation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:2389 | Không | - | - | - | - | - | You are trying to reconcile some entries that are already reconciled.; You can only reconcile posted entries.; Entries are not from the same account: %s; Entries don't belong to the same company: %s;  | - |

### `_check_caba_non_caba_shared_tags`
Decorator: `api.constrains('tax_ids', 'tax_repartition_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1381 | Không | - | - | - | - | - | Taxes exigible on payment and on invoice cannot be mixed on the same journal item if they share some tag. | - |

### `_check_constrains_account_id_journal_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1296 | Không | - | - | - | - | - | The account %s (%s) is deprecated.; The account selected on your journal entry forces to provide a secondary currency. You should remove the secondary currency on the account.; You cannot use this acc | - |

### `_check_ctp`
Decorator: `api.constrains('cr_ctp_ids', 'dr_ctp_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move_line.py:76 | Không | - | - | - | - | - | An Journal Item must not have both both credit and debit counterparts. It should have either only. | - |

### `_check_edi_line_tax_required`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3509 | Không | - | - | - | - | - | - | - |

### `_check_invoice_line_negative_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:467 | Không | - | - | - | - | - | - | - |

### `_check_legal_report_off`
Decorator: `api.constrains('legal_report_off', 'ctp_aml_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_accounting_entry_report_flag | Tùy chỉnh Xboss | models/account_move_line.py:16 | Không | - | - | - | - | - | You should also exclude journal items off report that are countered with this one. Here are the counterpart of this journal item: %s; You should also include journal items on report that are countered | - |

### `_check_off_balance`
Decorator: `api.constrains('account_id', 'tax_ids', 'tax_line_id', 'reconciled')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1324 | Không | - | - | - | - | - | If you want to use "Off-Balance Sheet" accounts, all the accounts of the journal entry must be of this type; You cannot use taxes on lines with an Off-Balance account; Lines from "Off-Balance Sheet" a | - |

### `_check_product_uom_category_id`
Decorator: `api.constrains('product_uom_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1350 | Không | - | - | - | - | - | The Unit of Measure (UoM) '%s' you have selected for product '%s', is incompatible with its category : %s. | - |

### `_check_reconcile_validity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move_line.py:119 | Không | - | - | - | - | - | To reconcile the entries company should be the same for all entries.; Entries are not from the same account.; Account %s (%s) does not allow reconciliation. First change the configuration of this acco | - |

### `_check_spread_reconcile_validity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_move_line.py:63 | Không | - | - | - | - | - | -; - | - |

### `_check_tax_line_negative_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:478 | Không | - | - | - | - | - | - | - |

### `_check_tax_lock_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1365 | Không | - | - | - | - | - | The operation is refused as it would impact an already issued tax statement. Please change the journal entry date or the tax lock date set in the settings (%s) to proceed. | gọi _affect_tax_report |

### `_check_valid_analytic_distribution_enforce`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_move_line.py:106 | Không | - | - | - | - | - | -; -; -; - | - |

### `_compute_amount_currency`
Decorator: `api.depends('currency_rate', 'balance')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:707 | Không | - | amount_currency | - | - | - | - | - |

### `_compute_amount_residual`
Decorator: `api.depends('debit', 'credit', 'amount_currency', 'account_id', 'currency_id', 'company_id', 'matched_debit_ids', 'matched_credit_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:751 | Không | - | amount_residual, amount_residual_currency, reconciled | - | 1 | - | - | - |

### `_compute_asset_category`
Decorator: `api.depends('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_move_line.py:61 | Không | - | asset_category_id | - | - | - | - | - |

### `_compute_asset_date`
Decorator: `api.depends('asset_category_id', 'move_id.invoice_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_move_line.py:42 | Không | - | asset_end_date, asset_mrr, asset_start_date | - | - | - | The number of depreciations or the period length of your asset category cannot be 0. | - |

### `_compute_attachment`
Decorator: `api.depends('move_id', 'payment_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_accountant | Tùy chỉnh Xboss | models/account_move_line.py:11 | Không | - | move_attachment_ids | - | - | - | - | gọi _get_attachment_domains |

### `_compute_balance`
Decorator: `api.depends('move_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:656 | Không | - | balance | - | - | - | - | - |

### `_compute_countered`
Decorator: `api.depends('ctp_aml_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:448 | Không | - | countered | - | - | - | - | gọi _is_zero |

### `_compute_countered_amt`
Decorator: `api.depends('cr_ctp_ids.countered_amt', 'dr_ctp_ids.countered_amt')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move_line.py:102 | Không | - | countered_amt | - | - | - | - | gọi is_credit,is_debit |

### `_compute_countered_amt_currency`
Decorator: `api.depends('cr_ctp_ids.countered_amt_currency', 'dr_ctp_ids.countered_amt_currency', 'amount_currency')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move_line.py:116 | Không | - | countered_amt_currency | - | - | - | - | gọi is_credit,is_debit |

### `_compute_countered_status`
Decorator: `api.depends('balance', 'countered_amt', 'company_currency_id', 'display_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move_line.py:130 | Không | - | countered_status | - | - | - | - | gọi is_zero |

### `_compute_ctp_aml_ids`
Decorator: `api.depends('cr_ctp_ids.cr_aml_id', 'dr_ctp_ids.dr_aml_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move_line.py:87 | Không | - | ctp_aml_ids | - | - | - | - | gọi is_credit,is_debit |

### `_compute_ctp_ids`
Decorator: `api.depends('dr_ctp_ids', 'cr_ctp_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move_line.py:82 | Không | - | ctp_ids | - | - | - | - | - |

### `_compute_cumulated_balance`
Decorator: `api.depends_context('order_cumulated_balance', 'domain_cumulated_balance')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:715 | Không | - | cumulated_balance | - | 1 | - | - | - |

### `_compute_debit_credit`
Decorator: `api.depends('balance', 'move_id.is_storno')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:675 | Không | - | credit, debit | - | - | - | - | - |

### `_compute_disbursement_code`
Decorator: `api.depends('payment_id.disbursement_code', 'payment_line_id.disbursement_code', 'payment_line_id', 'payment_id.account_payment_line_ids.disbursement_code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_payment_loan | Tùy chỉnh Xboss | models/account_move_line.py:10 | Không | - | disbursement_code | - | - | - | - | - |

### `_compute_discount_allocation_key`
Decorator: `api.depends('account_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1020 | Không | - | discount_allocation_key | - | - | - | - | - |

### `_compute_display_type`
Decorator: `api.depends('move_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:471 | Không | - | display_type | - | - | - | - | - |

### `_compute_document_date`
Decorator: `api.depends('move_id.date', 'move_id.invoice_date', 'move_id.delivery_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:429 | Không | - | document_date | - | - | - | - | - |

### `_compute_einvoice_credit_note_option`
Decorator: `api.depends('move_id.journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move_line.py:18 | Không | - | einvoice_credit_note_option | - | - | - | - | - |

### `_compute_epd_key`
Decorator: `api.depends('tax_ids', 'account_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1085 | Không | - | epd_key | - | - | - | - | - |

### `_compute_epd_needed`
Decorator: `api.depends('move_id.needed_terms', 'account_id', 'analytic_distribution', 'tax_ids', 'tax_tag_ids', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1100 | Không | - | epd_dirty, epd_needed | - | - | - | - | - |

### `_compute_field_readonly`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:379 | Không | - | field_readonly | - | - | - | - | gọi _get_field_readonly |

### `_compute_is_debit`
Decorator: `api.depends('debit')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:397 | Không | - | is_line_debit | - | - | - | - | gọi _is_debit |

### `_compute_is_negative_invl`
Decorator: `api.depends('display_type', 'price_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:471 | Không | - | is_negative_invl | - | - | - | - | gọi _check_invoice_line_negative_amount |

### `_compute_is_refund`
Decorator: `api.depends('move_id.move_type', 'balance', 'tax_repartition_line_id', 'tax_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1152 | Không | - | is_refund | - | - | - | - | - |

### `_compute_landed_cost_for_po_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/account_move_line.py:20 | Không | - | landed_cost_for_po_ids | - | - | - | - | - |

### `_compute_landed_cost_for_stock_picking_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/account_move_line.py:26 | Không | - | landed_cost_for_stock_done_picking_ids, landed_cost_for_stock_picking_ids | - | - | - | - | - |

### `_compute_legal_report_off`
Decorator: `api.depends('move_id.legal_report_off')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_accounting_entry_report_flag | Tùy chỉnh Xboss | models/account_move_line.py:26 | Không | - | legal_report_off | - | - | - | - | - |

### `_compute_name_dependent_without_payment_reference`
Decorator: `api.depends('product_id', 'move_id.description')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_frm | Tùy chỉnh Xboss | models/account_move.py:73 | Có | 3/0 | name | - | - | - | - | gọi _compute_name |

### `_compute_partner_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:483 | Không | - | partner_id | - | - | - | - | - |

### `_compute_payment_date`
Decorator: `api.depends('discount_date', 'date_maturity')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1201 | Không | - | payment_date | - | - | - | - | - |

### `_compute_product_qty_residual`
Decorator: `api.depends('balance', 'quantity')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:402 | Không | - | product_qty_balance, product_qty_credit, product_qty_debit | - | - | - | - | - |

### `_compute_product_uom_id`
Decorator: `api.depends('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:841 | Không | - | product_uom_id | - | - | - | - | - |

### `_compute_quantity`
Decorator: `api.depends('display_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:850 | Không | - | quantity | - | - | - | - | - |

### `_compute_reconcile_extract_display`
Decorator: `api.depends('analytic_account_id', 'move_id.line_ids.analytic_account_id', 'analytic_distribution', 'move_id.invoice_line_ids.analytic_distribution')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_move_line.py:24 | Không | - | reconcile_project_id, reconcile_project_name | - | - | 1 | - | - |

### `_compute_same_currency`
Decorator: `api.depends('currency_id', 'company_currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:702 | Không | - | is_same_currency | - | - | - | - | - |

### `_compute_sequence`
Decorator: `api.depends('display_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:858 | Không | - | sequence | - | - | - | - | - |

### `_compute_spread_check`
Decorator: `api.depends('spread_id', 'move_id.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_move_line.py:19 | Không | - | spread_check | - | - | - | - | - |

### `_compute_subscription_hours`
Decorator: `api.depends('subscription_from', 'subscription_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_subscription | Tùy chỉnh Xboss | models/account_move_line.py:20 | Không | - | subscription_hours | - | - | - | - | - |

### `_compute_tax_description`
Decorator: `api.depends('move_id.tax_description')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_description | Tùy chỉnh Xboss | models/account_move_line.py:10 | Không | - | tax_description | - | - | - | - | - |

### `_compute_tax_ids`
Decorator: `api.depends('product_id', 'product_uom_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:912 | Không | - | tax_ids | - | - | - | - | gọi _get_computed_taxes |

### `_compute_tax_tag_invert`
Decorator: `api.depends('move_id.move_type', 'tax_ids', 'tax_repartition_line_id', 'debit', 'credit', 'tax_tag_ids', 'is_refund', 'move_id.tax_cash_basis_origin_move_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:820 | Không | - | tax_tag_invert | - | - | - | - | - |

### `_compute_transfer_amount_currency`
Decorator: `api.depends('transfer_to_allocation_ids.src_aml_id.move_id.state', 'transfer_to_allocation_ids.amount_currency')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/account_move_line.py:64 | Không | - | to_transfer_amount_currency, transferred_amount_currency | - | - | - | - | - |

### `_compute_transferred_amount`
Decorator: `api.depends('transfer_to_allocation_ids.src_aml_id.move_id.state', 'transfer_to_allocation_ids.amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/account_move_line.py:53 | Không | - | to_transfer_amount, transferred_amount | - | - | - | - | - |

### `_compute_transferred_percentage`
Decorator: `api.depends('transferred_amount', 'balance')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/account_move_line.py:73 | Không | - | transferred_percentage | - | - | - | - | - |

### `_compute_transferred_to_line_ids`
Decorator: `api.depends('transfer_to_allocation_ids.dest_aml_id.parent_state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/account_move_line.py:44 | Không | - | transferred_to_line_ids | - | - | - | - | - |

### `_conditional_add_to_compute`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3549 | Không | - | - | - | - | - | - | - |

### `_constrains_matching_number`
Decorator: `api.constrains('matching_number', 'matched_debit_ids', 'matched_credit_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1422 | Không | - | - | - | - | - | Invalid matching number format; Should have number; A temporary number can not be used in a real matching; Should have partials; Should not be partial number; Should not be full number; Matching numbe | - |

### `_convert_to_tax_line_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3430 | Không | - | - | - | - | - | - | - |

### `_create_aml_counterparts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:530 | Không | - | ctp_aml_ids | - | - | - | - | gọi _is_credit,write |

### `_create_exchange_difference_moves`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:2885 | Không | - | - | tạo account.move | - | - | You have to configure the 'Exchange Gain or Loss Journal' in your company settings, to manage automatically the booking of accounting entries related to differences between exchange rates.; You should | - |

### `_create_reconciliation_partials`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:2769 | Không | - | - | tạo account.partial.reconcile | - | - | - | - |

### `_create_writeoff`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move_line.py:407 | Không | - | amount_currency, credit, currency_id, date, debit, name, partner_id | tạo account.move; tạo ? | - | - | It is mandatory to specify an account and a journal to create a write-off.; Either pass both debit and credit or none. | - |

### `_d_bank_connector_manual_reconcile_selection`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | d_bank_connector | Tùy chỉnh Xboss | models/account_move_line.py:23 | Không | - | - | - | - | - | Select one connector bank suspense item together with the journal items to reconcile.; Select journal items for exactly one bank transaction.; Select only the bank transaction suspense item, not its l | - |

### `_eligible_for_cogs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/account_move.py:279 | Không | - | - | - | - | - | - | - |

### `_field_to_sql`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1850 | Có | 0/1 | - | - | - | - | - | - |

### `_filter_aml_lot_valuation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3512 | Không | - | - | - | - | - | - | - |

### `_filter_reconciled_by_number`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3353 | Không | - | - | - | - | - | - | - |

### `_format_aml_name`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1808 | Không | - | - | - | - | - | - | - |

### `_generate_price_difference_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/account_move_line.py:55 | Không | - | - | - | - | - | - | gọi _prepare_pdiff_aml_vals,_prepare_pdiff_svl_vals |

### `_get_analytic_distribution_enforced`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_move_line.py:43 | Không | - | - | - | - | 1 | - | - |

### `_get_computed_taxes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:920 | Không | - | - | - | - | - | - | - |

### `_get_currency_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_currency_rate | Tùy chỉnh Xboss | models/account_move_line.py:23 | Không | - | - | - | - | - | - | - |

### `_get_currency_exchange_rate_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_currency_rate | Tùy chỉnh Xboss | models/account_move_line.py:7 | Không | - | - | - | - | - | - | - |

### `_get_department_analytic_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/account_move.py:47 | Có | 1/0 | - | - | - | - | - | - |

### `_get_domain_outstanding_journal_items_extend`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:544 | Không | - | - | - | - | - | - | - |

### `_get_dynamic_analytic_plan_field_enforce`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_move_line.py:76 | Không | - | - | - | - | 1 | - | - |

### `_get_epd_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3303 | Không | - | - | - | - | - | - | - |

### `_get_field_readonly`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:384 | Không | - | - | - | - | - | - | - |

### `_get_gross_unit_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/account_move.py:283 | Không | - | - | - | - | - | - | - |

### `_get_integrity_hash_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3326 | Không | - | - | - | - | - | f"hash_version={hash_version} doesn't exist" | - |

### `_get_invoiced_qty_per_product`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3451 | Không | - | - | - | - | - | - | - |

### `_get_move_lines_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move_line.py:333 | Không | - | id, move_id, move_name, move_ref, move_type | - | - | - | - | gọi _prepare_account_move_line_widget_data,_recompute_move_line_data |

### `_get_out_and_not_invoiced_qty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/account_move_line.py:18 | Không | - | - | - | - | - | - | - |

### `_get_price_unit_val_dif_and_relevant_qty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/account_move_line.py:299 | Không | - | - | - | - | - | - | gọi _get_gross_unit_price,_get_out_and_not_invoiced_qty |

### `_get_price_with_pricelist`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_invoice_pricelist | Tùy chỉnh Xboss | models/account_move.py:91 | Không | - | - | - | - | - | - | gọi _calculate_discount,_set_discount |

### `_get_purchase_bill_unit_price_diff`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_stock | Tùy chỉnh Xboss | models/account_move_line.py:220 | Không | - | - | - | - | - | - | gọi _get_gross_unit_price |

### `_get_query_tax_details`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line_tax_details.py:33 | Không | - | - | - | - | - | - | gọi _get_extra_query_base_tax_line_mapping |

### `_get_query_tax_details_from_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line_tax_details.py:10 | Không | - | - | - | - | - | - | gọi _get_query_tax_details |

### `_get_rate_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:697 | Không | - | - | - | - | - | - | - |

### `_get_reconcile_lines_widget_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move_line.py:258 | Không | - | amount, credit, currency_id, debit | - | - | - | - | - |

### `_get_reconciliation_aml_field_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1891 | Không | - | - | - | - | - | - | - |

### `_get_recursive_ctp_amls`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move_line.py:49 | Không | - | - | - | - | - | - | - |

### `_get_subscription_explanation`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_subscription | Tùy chỉnh Xboss | models/account_move_line.py:29 | Không | - | - | - | - | - | - | - |

### `_get_tax_exigible_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3386 | Không | - | - | - | - | - | - | - |

### `_get_to_transfer_amounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/account_move_line.py:80 | Không | - | - | - | - | - | - | - |

### `_has_purchase_bill_price_diff`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_stock | Tùy chỉnh Xboss | models/account_move_line.py:248 | Không | - | - | - | - | - | - | gọi _get_purchase_bill_unit_price_diff |

### `_inverse_amount_currency`
Decorator: `api.onchange('amount_currency', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1251 | Không | - | balance | - | - | - | - | - |

### `_inverse_credit`
Decorator: `api.onchange('credit')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1270 | Không | - | balance, debit | - | - | - | - | - |

### `_inverse_debit`
Decorator: `api.onchange('debit')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1263 | Không | - | balance, credit | - | - | - | - | - |

### `_inverse_partner_id`
Decorator: `api.onchange('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1238 | Không | - | - | - | - | - | - | gọi _conditional_add_to_compute |

### `_is_credit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:441 | Không | - | - | - | - | - | - | - |

### `_is_debit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:438 | Không | - | - | - | - | - | - | - |

### `_is_line_changed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move_line.py:148 | Không | - | - | - | - | - | - | - |

### `_is_retention_recovery_move_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/account_move_line.py:14 | Không | - | - | - | - | - | - | - |

### `_is_zero`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:444 | Không | - | - | - | - | - | - | gọi _is_credit,_is_debit |

### `_l10n_vn_edi_prepend_vietnamese_description_to_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_move_line.py:47 | Không | - | name | - | - | - | - | ref base.lang_vi_VN |

### `_merge_analytic_distribution_multiple_dicts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic | Tùy chỉnh Xboss | models/account_move_line.py:22 | Không | - | last_key | - | - | - | - | - |

### `_onchange_add_account_move_line_id`
Decorator: `api.onchange('add_account_move_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move_line.py:12 | Không | - | - | - | - | - | - | gọi _get_reconcile_lines_widget_data,_prepare_account_move_line_widget_data |

### `_onchange_is_landed_costs_line`
Decorator: `api.onchange('is_landed_costs_line')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_landed_costs | Chuẩn Odoo | models/account_move.py:70 | Không | - | is_landed_costs_line | - | - | - | - | - |

### `_onchange_manual_reconcile_reference`
Decorator: `api.onchange('manual_reference', 'manual_delete')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move_line.py:38 | Không | - | manual_account_id, manual_amount, manual_analytic_distribution, manual_currency_id, manual_delete, manual_journal_id, manual_kind, manual_line_id, manual_move_id, manual_move_type, manual_name, manual | - | - | - | - | gọi _get_reconcile_lines_widget_data |

### `_onchange_manual_reconcile_vals`
Decorator: `api.onchange('manual_account_id', 'manual_partner_id', 'manual_name', 'manual_amount', 'manual_analytic_distribution', 'manual_journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move_line.py:87 | Không | - | partner_id, account_id, amount, analytic_distribution, credit, currency_id, debit, journal_id, kind, name | - | - | - | - | gọi _get_reconcile_lines_widget_data,_is_line_changed |

### `_onchange_manufacturere_id`
Decorator: `api.onchange('manufacturere_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_manufacturer_secondary_uom | Tùy chỉnh Xboss | models/account.py:26 | Không | - | change_secondary_qty | - | - | - | - | - |

### `_onchange_only_one_vat_tax`
Decorator: `api.onchange('tax_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:464 | Không | - | - | - | - | - | - | - |

### `_onchange_product_analytic`
Decorator: `api.onchange('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | el_global_analytic_distribution | Tùy chỉnh Xboss | models/account_move.py:40 | Không | - | analytic_distribution | - | - | - | - | - |

### `_onchange_product_id_landed_costs`
Decorator: `api.onchange('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_landed_costs | Chuẩn Odoo | models/account_move.py:63 | Không | - | is_landed_costs_line | - | - | - | - | - |

### `_onchange_product_uom`
Decorator: `api.onchange('product_uom_id', 'quantity', 'product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gt_secondary_uom | Tùy chỉnh Xboss | models/account.py:39 | Không | - | change_secondary_qty | - | - | - | - | - |

### `_optimize_reconciliation_plan`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:2421 | Không | - | - | - | - | - | - | - |

### `_order_field_to_sql`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1860 | Có | 0/1 | - | - | - | - | - | gọi _field_to_sql |

### `_parse_flush_fnames`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1736 | Không | - | - | - | - | - | - | - |

### `_prepare_account_move_line_widget_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move_line.py:195 | Không | - | original_amount, original_amount_unsigned | - | - | - | - | - |

### `_prepare_analytic_distribution_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3240 | Không | - | - | - | - | - | - | - |

### `_prepare_asset_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_move_line.py:85 | Không | - | analytic_distribution, first_accounting_date | - | - | 1 | - | - |

### `_prepare_counterpart_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move_line.py:143 | Không | - | countered_amt, countered_amt_currency, cr_aml_id, dr_aml_id | - | - | - | The journal item '%s' could not be countered with the journal item %s | gọi is_credit,is_debit |

### `_prepare_create_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1532 | Có | 0/2 | - | - | - | - | - | - |

### `_prepare_ctp_vals_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move_line.py:178 | Không | - | - | - | - | - | - | gọi is_credit,is_debit |

### `_prepare_edi_vals_to_export`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3480 | Không | - | - | - | - | - | - | - |

### `_prepare_exchange_difference_move_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:2797 | Không | - | analytic_distribution | tạo ? | - | - | - | gọi _get_exchange_account,_get_exchange_journal |

### `_prepare_intercomp_invoice_line_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_invoice | Tùy chỉnh Xboss | models/account_move_line.py:9 | Không | - | - | - | - | - | - | - |

### `_prepare_landed_cost_line_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/account_move_line.py:38 | Không | - | for_stock_done_picking_ids | - | - | - | Only Vendor Bills and Vendor Bill Credit Notes (refunds) are supported for landed costs | - |

### `_prepare_line_writeoff`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move_line.py:254 | Không | - | - | - | - | - | - | - |

### `_prepare_move_line_residual_amounts`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1899 | Không | - | - | - | - | - | - | - |

### `_prepare_pdiff_aml_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/account_move_line.py:251 | Không | - | - | - | - | - | - | - |

### `_prepare_reconciliation_plan`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:2352 | Không | - | - | - | - | - | - | gọi _prepare_reconciliation_amls |

### `_prevent_automatic_line_deletion`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1759 | Không | - | - | - | - | - | You cannot delete a tax line as it would impact the tax report; You cannot delete a payable/receivable line as it would not be consistent with the payment terms | - |

### `_recompute_move_line_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move_line.py:377 | Không | - | - | - | - | - | - | gọi _prepare_account_move_line_widget_data |

### `_reconcile_account_move_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move_line.py:387 | Không | - | - | - | - | - | A reconciliation must involve at least 2 move lines. | gọi _create_writeoff |

### `_reconcile_marked`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3153 | Không | - | - | - | - | - | - | - |

### `_reconcile_plan_with_sync`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:2552 | Không | - | - | tạo account.partial.reconcile; tạo account.full.reconcile | - | 2 | - | gọi _create_exchange_difference_moves |

### `_reconcile_post_hook`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:2522 | Không | - | - | - | - | - | - | - |

### `_reconcile_pre_hook`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:2515 | Không | - | - | - | - | - | - | - |

### `_reconciled_by_number`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3342 | Không | - | - | - | - | - | - | - |

### `_reconciled_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3335 | Không | - | - | - | - | - | - | - |

### `_round_analytic_distribution_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3274 | Không | - | - | - | - | - | - | - |

### `_sale_get_invoice_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/account_move_line.py:195 | Không | - | - | - | - | - | - | - |

### `_sanitize_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1515 | Không | - | balance, matching_number | - | - | - | - | - |

### `_search_panel_domain_image`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1865 | Có | 0/6 | - | - | 1 | - | - | - |

### `_search_payment_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1205 | Không | - | - | - | - | - | - | - |

### `_search_reconcile_project_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_move_line.py:65 | Không | - | - | - | - | - | - | gọi _search_reconcile_project_name |

### `_search_reconcile_project_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_move_line.py:79 | Không | - | - | - | - | - | - | - |

### `_set_analytic_distribution_enforce`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_move_line.py:21 | Không | - | - | - | - | 1 | - | gọi write |

### `_set_discount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_invoice_pricelist | Tùy chỉnh Xboss | models/account_move.py:137 | Không | - | - | - | - | - | - | - |

### `_stock_account_get_anglo_saxon_price_unit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/account_move.py:311 | Không | - | - | - | - | - | - | - |

### `_sync_dynamic_analytic_plan_fields_to_enforce`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_move_line.py:80 | Không | - | - | - | - | - | - | gọi _get_analytic_distribution_enforced |

### `_sync_invoice`
Decorator: `contextmanager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1552 | Không | - | amount_currency, balance | - | - | - | - | - |

### `_timesheet_domain_get_invoiced_lines`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/account_move.py:106 | Không | - | - | - | - | - | - | - |

### `_unlink_except_posted`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1753 | Không | - | - | - | - | - | You can't delete a posted journal item. Don’t play games with your accounting records; reset the journal entry to draft before deleting it. | - |

### `_update_purchase_lot_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_sale_stock_auto_create_lot | Tùy chỉnh Xboss | models/account_move_line.py:7 | Không | - | invoice_description | - | - | - | - | - |

### `_update_sale_line_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_sale_stock_auto_create_lot | Tùy chỉnh Xboss | models/account_move_line.py:21 | Không | - | name | - | - | - | - | gọi write |

### `_use_stock_account_for_exchange`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/account_move.py:326 | Không | - | - | - | - | 1 | - | - |

### `_valid_field_parameter`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1748 | Có | 0/0 | - | - | - | - | - | - |

### `_validate_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3180 | Không | - | - | - | - | - | -; - | ref account.view_move_line_tree |

### `action_automatic_entry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3532 | Không | - | - | - | - | - | - | - |

### `action_d_bank_connector_manual_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | d_bank_connector | Tùy chỉnh Xboss | models/account_move_line.py:8 | Không | - | - | - | - | - | - | mở d.bank.connector.transaction; gọi _d_bank_connector_manual_reconcile_selection |

### `action_flag_report_off`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_accounting_entry_report_flag | Tùy chỉnh Xboss | models/account_move_line.py:30 | Không | - | legal_report_off | - | - | - | - | gọi _get_recursive_ctp_amls |

### `action_flag_report_on`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_accounting_entry_report_flag | Tùy chỉnh Xboss | models/account_move_line.py:34 | Không | - | legal_report_off | - | - | - | - | gọi _get_recursive_ctp_amls |

### `action_manual_reference_full_paid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move_line.py:178 | Không | - | - | - | - | - | - | gọi _get_reconcile_lines_widget_data,_prepare_account_move_line_widget_data |

### `action_open_business_doc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3529 | Không | - | - | - | - | - | - | - |

### `action_open_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move_line.py:163 | Không | - | - | - | - | - | - | ref xb_account_reconciliation.account_move_line_view_form_reconcile; mở account.move.line |

### `action_register_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1216 | Không | - | - | - | - | - | - | mở account.payment.register |

### `action_validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_move_line.py:158 | Không | - | - | - | - | - | - | gọi _reconcile_account_move_line |

### `action_view_account_transfer_allocation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/account_move_line.py:107 | Không | - | - | - | - | - | - | - |

### `check_field_access_rights`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1443 | Có | 0/2 | - | - | - | - | - | - |

### `create_auto_spread`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_move_line.py:88 | Không | - | - | - | - | - | Too many auto spread templates (%(len_template)s) matched with the invoice line, %(line_name)s | - |

### `default_get`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1506 | Có | 0/3 | account_id, price_unit, tax_ids | - | - | - | - | - |

### `flush_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1745 | Có | 0/0 | - | - | - | - | - | gọi _parse_flush_fnames |

### `flush_recordset`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1742 | Có | 0/0 | - | - | - | - | - | gọi _parse_flush_fnames |

### `generate_assets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_move_line.py:150 | Không | - | - | tạo account.asset.asset | - | - | - | gọi _prepare_asset_vals_list |

### `get_import_templates`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:3474 | Không | - | - | - | - | - | - | - |

### `get_outstanding_credits`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:594 | Không | - | - | - | - | - | - | gọi _get_domain_outstanding_journal_items |

### `get_outstanding_debits`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:590 | Không | - | - | - | - | - | - | gọi _get_domain_outstanding_journal_items |

### `get_outstanding_journal_items`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:598 | Không | - | - | - | - | - | - | gọi _get_domain_outstanding_journal_items |

### `get_outstanding_to_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_move_line.py:586 | Không | - | - | - | - | - | - | gọi _get_domain_outstanding_journal_items |

### `get_views`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:458 | Có | 0/2 | - | - | - | 1 | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1484 | Có | 5/0 | - | - | - | - | - | - |

### `invalidate_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1450 | Có | 1/0 | - | - | - | - | - | - |

### `invalidate_recordset`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1460 | Có | 1/0 | - | - | - | - | - | - |

### `is_credit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move_line.py:65 | Không | - | - | - | - | - | - | - |

### `is_debit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move_line.py:60 | Không | - | - | - | - | - | - | - |

### `is_zero`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_counterpart | Tùy chỉnh Xboss | model/account_move_line.py:70 | Không | - | - | - | - | - | - | - |

### `search_fetch`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_move_line.py:1470 | Có | 4/0 | - | - | - | - | - | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_account | models/account_move_line.py:151 | `AMLOrigin` | `_compute_all_tax` | `_compute_all_tax` | account.move.line |
| xb_account | models/account_move_line.py:152 | `AMLOrigin` | `_sync_invoice` | `_sync_invoice` | account.move.line |
| xb_account | models/account_move_line.py:153 | `AMLOrigin` | `_convert_to_tax_line_dict` | `_convert_to_tax_line_dict` | account.move.line |
| xb_account | models/account_move_line.py:261 | `AMLOrigin` | `_prepare_exchange_difference_move_vals` | `_prepare_exchange_difference_move_vals` | account.move.line |
| xb_account | models/account_move_line_tax_details.py:496 | `account_AccountMoveLine` | `_get_query_tax_details` | `_get_query_tax_details` | account.move.line |
| hotfix_account_9 | models/account_move_line.py:21 | `PartnerAccountAML` | `_compute_account_id` | `_compute_account_id` | account.move.line |
| xb_hr_expense | models/account_move_line.py:37 | `AMLOriginal` | `_compute_all_tax` | `_compute_all_tax` | account.move.line |
| xb_hr_expense | models/account_move_line.py:38 | `AMLOriginal` | `_compute_tax_key` | `_compute_tax_key` | account.move.line |
| xb_hr_expense | models/account_move_line.py:39 | `AMLOriginal` | `_get_extra_query_base_tax_line_mapping` | `_get_extra_query_base_tax_line_mapping` | account.move.line |
| xb_purchase_stock | models/account_move_line.py:211 | `PurchaseStockAccountMoveLine` | `_generate_price_difference_vals` | `_generate_price_difference_vals` | account.move.line |
| xb_manual_currency_exchange_rate | models/account_move_line.py:143 | `AMLOrigin` | `_compute_price_unit` | `_compute_price_unit` | account.move.line |
| xb_manual_currency_exchange_rate | models/account_move_line.py:144 | `AMLOrigin` | `_prepare_move_line_residual_amounts` | `_prepare_move_line_residual_amounts` | account.move.line |
| cc1_frm | models/account_move_line.py:21 | `PartnerAccountAML` | `_compute_account_id` | `_compute_account_id` | account.move.line |
| cc1_frm | models/account_move_line_origin.py:18 | `AccountMoveLine` | `_prevent_automatic_line_deletion` | `_prevent_automatic_line_deletion` | account.move.line |
| hotfix_xb_account_asset_2 | models/account_move_line.py:35 | `AMLOrigin` | `_prepare_asset_vals_list` | `_prepare_asset_vals_list` | account.move.line |
| xb_account_ipc | models/account_move_line.py:125 | `BaseAccountMoveLine` | `_compute_account_id` | `_compute_account_id` | account.move.line |
| hotfix_account_16 | models/account_move_line_override.py:22 | `AccountMoveLine` | `create` | `create` | account.move.line |
| hotfix_account_16 | models/account_move_line_override.py:23 | `AccountMoveLine` | `write` | `write` | account.move.line |
| xb_hr_expense_compute_price | models/account_move_line.py:13 | `hr_expense_AccountMoveLine` | `_compute_totals` | `_compute_totals` | account.move.line |
| xb_hr_expense_compute_price | models/account_move_line.py:14 | `hr_expense_AccountMoveLine` | `_convert_to_tax_base_line_dict` | `_convert_to_tax_base_line_dict` | account.move.line |
| hotfix_xb_product_cost_by_warehouse_specific_identification_2 | models/account_move_line.py:11 | `XbAccountMoveLine` | `_prepare_pdiff_svl_vals` | `_prepare_pdiff_svl_vals` | account.move.line |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_move_line_select | Journal Items | - | - | {'search_default_account_id': [active_id], 'search_default_posted': 1} | account |
| action_account_moves_all_a | Journal Items | tree,pivot,graph,kanban | [('display_type', 'not in', ('line_section', 'line_note'))] | {'journal_type':'general', 'search_default_group_by_move': 1, 'search_default_posted':1, 'create':0} | account |
| action_account_moves_all_grouped_matching | Journal Items | tree,pivot,graph,kanban | [('display_type', 'not in', ('line_section', 'line_note'))] | {'journal_type':'general', 'search_default_posted':1, 'expand':'1'} | account |
| action_account_moves_journal_sales | Sales | tree,pivot,graph,kanban | [('display_type', 'not in', ('line_section', 'line_note'))] | {'journal_type':'sales', 'search_default_group_by_move': 1, 'search_default_posted':1, 'search_default_sales':1, 'expand': 1} | account |
| action_account_moves_journal_purchase | Purchases | tree,pivot,graph,kanban | [('display_type', 'not in', ('line_section', 'line_note'))] | {'journal_type':'purchase', 'search_default_group_by_move': 1, 'search_default_posted':1, 'search_default_purchases':1, 'expand': 1} | account |
| action_account_moves_journal_bank_cash | Bank and Cash | tree,pivot,graph,kanban | [('display_type', 'not in', ('line_section', 'line_note'))] | {'journal_type':'bank', 'search_default_group_by_move': 1, 'search_default_posted':1, 'search_default_bank':1, 'search_default_cash':1, 'expand': 1} | account |
| action_account_moves_journal_misc | Miscellaneous | tree,pivot,graph,kanban | [('display_type', 'not in', ('line_section', 'line_note'))] | {'journal_type':'general', 'search_default_group_by_move': 1, 'search_default_posted':1, 'search_default_misc_filter':1, 'expand': 1} | account |
| action_account_moves_ledger_partner | Partner Ledger | tree,pivot,graph | [('display_type', 'not in', ('line_section', 'line_note'))] | {'journal_type':'general', 'search_default_group_by_partner': 1, 'search_default_posted':1, 'search_default_trade_payable':1, 'search_default_trade_receivable':1, 'search_default_unreconciled':1} | account |
| action_account_moves_all_tree | Journal Items | - | [('display_type', 'not in', ('line_section', 'line_note'))] | {'search_default_partner_id': [active_id], 'default_partner_id': active_id, 'search_default_posted':1} | account |
| action_account_moves_all | Journal Items | tree,pivot,graph,kanban | [('display_type', 'not in', ('line_section', 'line_note')), ('parent_state', '!=', 'cancel')] | {'journal_type':'general', 'search_default_posted':1} | account |
| action_open_sale_payment_items | Customer Amounts to Settle | tree | [('parent_state', '=', 'posted'), ('date_maturity', '!=', False), ('amount_residual', '>', 0), ('account_id.reconcile', '=', True), ('journal_id.type', '=', 'sale')] | - | account |
| action_open_payment_items | Amounts to Settle | tree | [('parent_state', '=', 'posted'), ('date_maturity', '!=', False), ('amount_residual', '<', 0), ('account_id.reconcile', '=', True), ('journal_id.type', '=', 'purchase')] | - | account |
| action_account_moves_all_spread | Journal Items | tree,pivot,graph,form,kanban | [('display_type', 'not in', ('line_section', 'line_note'))] | {'journal_type':'general', 'search_default_group_by_move': 0, 'search_default_posted':1, 'name_groupby':1} | account_spread_cost_revenue |
| account_move_2_lines_action | Journal Items | tree,pivot,graph,kanban | - | - | xb_account_base |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_account_moves_all | - | - | account.group_account_readonly | account |

## Báo cáo in

không có

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_automatic_entry_change_account | Move to Account | code | account.model_account_move_line | account |
| action_automatic_entry_change_period | Change Period | code | account.model_account_move_line | account |
| action_automatic_entry_change_partner | Change Partner | code | account.model_account_move_line | xb_account_base |
| account_move_line_reconcile_manual_action | Reconcile | code | account.model_account_move_line | xb_account_reconciliation |
| action_server_aml_report_flag_off | Flag Report Off | code | model_account_move_line | xb_accounting_entry_report_flag |
| action_server_aml_report_flag_on | Flag Report On | code | model_account_move_line | xb_accounting_entry_report_flag |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| account_move_line_comp_rule | Entry lines | [('company_id', 'in', company_ids)] | - | - | account |
| account_move_line_see_all | All Journal Items | [(1, '=', 1)] | ['account.group_account_invoice'] | - | account |
| account_invoice_line_rule_portal | Portal Invoice Lines | [('parent_state', 'not in', ('cancel', 'draft')), ('move_id.move_type', 'in', ('out_invoice', 'out_refund', 'in_invoice', 'in_refund')), ('move_id.message_partner_ids','child_of',[user.commercial_part | ['base.group_portal'] | - | account |
| account_move_line_rule_group_readonly | Readonly Move Line | [(1, '=', 1)] | ['account.group_account_readonly'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | account |
| account_move_line_rule_group_invoice | Readonly Move Line | [(1, '=', 1)] | ['account.group_account_invoice'] | - | account |
| hr_expense_team_approver_account_move_line_rule | Expense Team Approver Account Move Line | [('expense_id', '!=', False)] | ['hr_expense.group_hr_expense_team_approver'] | - | hr_expense |
| purchase_user_account_move_line_rule | Purchase User Account Move Line | [('move_id.move_type', 'in', ('in_invoice', 'in_refund', 'in_receipt'))] | ['purchase.group_purchase_user'] | - | purchase |
| account_invoice_line_rule_see_personal | Personal Invoice Lines | [('move_id.move_type', 'in', ('out_invoice', 'out_refund')), '\|', ('move_id.invoice_user_id', '=', user.id), ('move_id.invoice_user_id', '=', False)] | ['sales_team.group_sale_salesman'] | - | sale |
| account_invoice_line_rule_see_all | All Invoice Lines | [('move_id.move_type', 'in', ('out_invoice', 'out_refund'))] | ['sales_team.group_sale_salesman_all_leads'] | - | sale |
| hr_expense_team_approver_account_move_line_rule_new | Expense Team Approver Account Move Line New | ['\|', '\|', ('expense_advance_line_ids', '!=', False), ('expense_id', '!=', False), ('hr_expense_ids', '!=', False)] | ['hr_expense.group_hr_expense_team_approver'] | - | xb_hr_expense_advance_opening |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_manager` | R--- | account |
| `account.group_account_readonly` | R--- | account |
| `account.group_account_invoice` | RWCD | account |
| `base.group_portal` | R--- | account |
| `hr_expense.group_hr_expense_team_approver` | R--- | hr_expense |
| `group_purchase_manager` | RWCD | purchase |
| `group_purchase_user` | RWC- | purchase |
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
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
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
| `purchase.group_purchase_manager` | Administrator | group_purchase_user |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |
| `xb_account_accountant.account.group_account_invoice` | - | - |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `xb_account_asset.account.group_account_manager` | - | group_asset_manager |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_partner_account/models/account_move_line.py:8 _compute_account_id | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | hotfix_xb_partner_account/models/account_move_line.py:7 _compute_account_id | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | xb_account/models/account_move_line.py:497 _get_extra_query_base_tax_line_mapping | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_account_16/models/account_move_line.py:8 _check_line_total_to_update_analytic_distribution | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_account_11/models/account_move_line.py:10 set_analytic_distribution_for_total_lines | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_account_analytic_enforce/models/account_move_line.py:87 set_analytic_distribution_for_total_lines | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_account_asset_2/models/account_move_line.py:41 _calculate_asset_qty | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_asset_related_bill/models/account_move_line.py:12 generate_assets_type_entry | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | xb_account/models/account_move_line.py:151 | Gán thay hàm AMLOrigin._compute_all_tax = _compute_all_tax: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_account/models/account_move_line.py:152 | Gán thay hàm AMLOrigin._sync_invoice = _sync_invoice: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_account/models/account_move_line.py:153 | Gán thay hàm AMLOrigin._convert_to_tax_line_dict = _convert_to_tax_line_dict: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_account/models/account_move_line.py:261 | Gán thay hàm AMLOrigin._prepare_exchange_difference_move_vals = _prepare_exchange_difference_move_vals: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_account/models/account_move_line_tax_details.py:496 | Gán thay hàm account_AccountMoveLine._get_query_tax_details = _get_query_tax_details: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_account_9/models/account_move_line.py:21 | Gán thay hàm PartnerAccountAML._compute_account_id = _compute_account_id: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_expense/models/account_move_line.py:37 | Gán thay hàm AMLOriginal._compute_all_tax = _compute_all_tax: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_expense/models/account_move_line.py:38 | Gán thay hàm AMLOriginal._compute_tax_key = _compute_tax_key: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_expense/models/account_move_line.py:39 | Gán thay hàm AMLOriginal._get_extra_query_base_tax_line_mapping = _get_extra_query_base_tax_line_mapping: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_purchase_stock/models/account_move_line.py:211 | Gán thay hàm PurchaseStockAccountMoveLine._generate_price_difference_vals = _generate_price_difference_vals: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_manual_currency_exchange_rate/models/account_move_line.py:143 | Gán thay hàm AMLOrigin._compute_price_unit = _compute_price_unit: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_manual_currency_exchange_rate/models/account_move_line.py:144 | Gán thay hàm AMLOrigin._prepare_move_line_residual_amounts = _prepare_move_line_residual_amounts: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | cc1_frm/models/account_move_line.py:21 | Gán thay hàm PartnerAccountAML._compute_account_id = _compute_account_id: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | cc1_frm/models/account_move_line_origin.py:18 | Gán thay hàm AccountMoveLine._prevent_automatic_line_deletion = _prevent_automatic_line_deletion: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_xb_account_asset_2/models/account_move_line.py:35 | Gán thay hàm AMLOrigin._prepare_asset_vals_list = _prepare_asset_vals_list: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_account_ipc/models/account_move_line.py:125 | Gán thay hàm BaseAccountMoveLine._compute_account_id = _compute_account_id: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_account_16/models/account_move_line_override.py:22 | Gán thay hàm AccountMoveLine.create = create: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_account_16/models/account_move_line_override.py:23 | Gán thay hàm AccountMoveLine.write = write: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_expense_compute_price/models/account_move_line.py:13 | Gán thay hàm hr_expense_AccountMoveLine._compute_totals = _compute_totals: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_expense_compute_price/models/account_move_line.py:14 | Gán thay hàm hr_expense_AccountMoveLine._convert_to_tax_base_line_dict = _convert_to_tax_base_line_dict: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_xb_product_cost_by_warehouse_specific_identification_2/models/account_move_line.py:11 | Gán thay hàm XbAccountMoveLine._prepare_pdiff_svl_vals = _prepare_pdiff_svl_vals: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | xb_account/models/account_move_line.py:639 unlink | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_advance_opening/models/account_move_line.py:10 unlink | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_accounting_entry_report_flag/models/account_move_line.py:38 copy_data | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_currency_conversion_diff/models/account_move_line.py:8 reconcile | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_account_reconciliation/models/account_move_line.py:163 action_open_reconcile | Tham chiếu cứng: xb_account_reconciliation.account_move_line_view_form_reconcile |
| sudo | Trung bình | xb_stock_account_specific_identification_purchase_stock/models/account_move_line.py:7 _apply_price_difference | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_product_cost_by_warehouse_specific_identification_2/models/account_move_line.py:17 _apply_price_difference | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_product_cost_by_warehouse_specific_identification/models/account_move_line.py:22 _prepare_pdiff_specific_identification_svls | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_account_asset/models/account_move_line.py:85 _prepare_asset_data | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_analytic_enforce/models/account_move_line.py:21 _set_analytic_distribution_enforce | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_analytic_enforce/models/account_move_line.py:43 _get_analytic_distribution_enforced | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_analytic_enforce/models/account_move_line.py:76 _get_dynamic_analytic_plan_field_enforce | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_reconciliation_extract/models/account_move_line.py:24 _compute_reconcile_extract_display | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | l10n_vn_xb_edi/models/account_move_line.py:47 _l10n_vn_edi_prepend_vietnamese_description_to_name | Tham chiếu cứng: base.lang_vi_VN |
| stacked_overrides | Trung bình | _compute_account_id | 9 module Xboss lần lượt ghi đè hàm này (xb_partner_account, hotfix_xb_partner_account, xb_account, xb_refund_account, hotfix_account_9, xb_hr_expense...); chỉ bản cuối và các tầng nó gọi super mới có  |
| stacked_overrides | Trung bình | _compute_all_tax | 4 module Xboss lần lượt ghi đè hàm này (xb_account, xb_account_payment, xb_account_adjust, xb_account_expense_tax_nosync); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _compute_analytic_distribution | 5 module Xboss lần lượt ghi đè hàm này (xb_account_analytic, xb_hr_expense, xb_account_asset, xb_account_analytic_enforce, hrr4_pms); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | create | 6 module Xboss lần lượt ghi đè hàm này (xb_account, xb_account_analytic, xb_account_lock_date, hotfix_xb_account_lock_date_01, xb_account_analytic_enforce, xb_purchase_sale_stock_auto_create_lot); chỉ |
| stacked_overrides | Trung bình | write | 5 module Xboss lần lượt ghi đè hàm này (xb_account, xb_account_analytic, xb_account_analytic_enforce, xb_account_expense_tax_nosync, xb_purchase_sale_stock_auto_create_lot); chỉ bản cuối và các tầng n |
| stacked_overrides | Trung bình | _compute_is_storno | 4 module Xboss lần lượt ghi đè hàm này (xb_account, xb_hr_expense, cc1_approval, hotfix_xb_approval_37); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _compute_ref | 4 module Xboss lần lượt ghi đè hàm này (xb_account, xb_account_payment, xb_hr_expense_employee_advance_request, hotfix_xb_approval_29); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _compute_invoice_date | 4 module Xboss lần lượt ghi đè hàm này (xb_account, xb_account_payment, xb_hr_expense_employee_advance_request, hotfix_xb_approval_29); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| sensitive_button_no_group | Trung bình | xb_account_reconciliation/views/account_move_line_views.xml account_move_line_view_form_reconcile | Nút Validate (action_validate) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_account_reconciliation/views/account_move_line_views.xml account_move_line_view_form_reconcile | Nút Validate (action_validate) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | account_spread_cost_revenue/models/account_move_line.py:8 | Trường spread_id không có trên view nào đã quét |
| field_not_on_view | Thấp | account_spread_cost_revenue/models/account_move_line.py:9 | Trường spread_check không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_accountant/models/account_move_line.py:8 | Trường move_attachment_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/account_move_line.py:9 | Trường reversed_move_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/account_move_line.py:10 | Trường reversed_move_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/account_move_line.py:18 | Trường transferred_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/account_move_line.py:19 | Trường transferred_amount_currency không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/account_move_line.py:20 | Trường transferred_percentage không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/account_move_line.py:21 | Trường to_transfer_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/account_move_line.py:22 | Trường to_transfer_amount_currency không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/account_move_line.py:23 | Trường to_transfer_percentage không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/account_move_line.py:25 | Trường transferred_to_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/account_move_line.py:36 | Trường transferred_from_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_subscription/models/account_move_line.py:9 | Trường subscription_from không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_subscription/models/account_move_line.py:10 | Trường subscription_to không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_subscription/models/account_move_line.py:11 | Trường subscription_hours không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_inter_company_invoice/models/account_move_line.py:7 | Trường inter_comp_invoice_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move_line.py:270 | Trường line_group không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move_line.py:271 | Trường countered không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move_line.py:276 | Trường field_readonly không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move_line.py:278 | Trường document_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move_line.py:282 | Trường is_tax_deduct không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move_line.py:283 | Trường is_negative_invl không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move_line.py:284 | Trường is_invoice_deduct không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move_line.py:285 | Trường is_term_deduct không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move_line.py:288 | Trường is_initial_balance không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move_line.py:289 | Trường is_line_debit không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move_line.py:290 | Trường product_qty_balance không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move_line.py:291 | Trường product_qty_debit không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move_line.py:292 | Trường product_qty_credit không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move_line.py:294 | Trường is_payment_write_off không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move_line.py:295 | Trường payment_counterpart_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_move_line.py:307 | Trường serial_no không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_counterpart/model/account_move_line.py:14 | Trường ctp_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_account_8/models/account_move_line.py:7 | Trường is_flexible_account không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_move_line.py:7 | Trường transfer_model_src_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_auto_transfer/models/account_move_line.py:12 | Trường transfer_model_dest_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_payment/models/account_move_line.py:8 | Trường payment_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_product_manufacturer/models/account.py:18 | Trường product_manufacturer_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_product_manufacturer/models/account.py:19 | Trường manufacturere_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition/models/account_move_line.py:7 | Trường requisition_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/account.py:20 | Trường secondary_qty không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/account.py:21 | Trường secondary_uom không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/account.py:22 | Trường use_secondary_unit không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_progress_billing/models/account_invoice.py:20 | Trường job_cost_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/models/account_move_line.py:16 | Trường asset_start_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/models/account_move_line.py:20 | Trường asset_end_date không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/models/account_move_line.py:24 | Trường asset_mrr không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/models/account_move_line.py:29 | Trường account_asset_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/models/account_move_line.py:35 | Trường account_asset_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_onbehalf_payment/models/account_move_line.py:7 | Trường onbehalf_payment_distribution_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_payment_loan/models/account_move_line.py:7 | Trường disbursement_code không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_landed_cost/models/account_move_line.py:11 | Trường landed_cost_for_po_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_landed_cost/models/account_move_line.py:14 | Trường landed_cost_for_stock_picking_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_landed_cost/models/account_move_line.py:17 | Trường landed_cost_for_stock_done_picking_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | job_costing_profit_loss/models/account_invoice_line.py:9 | Trường customer_job_cost_id không có trên view nào đã quét |
| field_not_on_view | Thấp | job_costing_profit_loss/models/account_invoice_line.py:13 | Trường customer_job_cost_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/account_move_line.py:131 | Trường ipc_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/account_move_line.py:7 | Trường hr_expense_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/account_move_line.py:8 | Trường apr_expense_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_description/models/account_move_line.py:7 | Trường tax_description không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_advance_opening/models/account_move_line.py:8 | Trường expense_advance_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_payment_widget/models/account_move_line.py:7 | Trường apa_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management_foreign_trade/models/account_move.py:83 | Trường cdi_acceptance_source_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_joint_venture_agreement/models/account_move_line.py:7 | Trường is_joint_venture_agreement không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/account_move_line.py:7 | Trường einvoice_credit_note_option không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_costprice/models/account_move.py:8 | Trường anglo_saxon_cost không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_costprice/models/account_move.py:9 | Trường is_already_out không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_costprice/models/account_move.py:11 | Trường warehouse_id không có trên view nào đã quét |
| field_not_on_view | Thấp | hrr4_frm/models/account_move.py:70 | Trường group_analytic_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_accounting_sinvoice/models/account_move_line.py:8 | Trường sinvoice_item_note không có trên view nào đã quét |
| overrides_core | Thông tin | cc1_frm/models/account_move_line.py:50 _compute_currency_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_subscription/models/account_move_line.py:51 _compute_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move_line.py:508 _compute_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_edi/models/account_move_line.py:30 _compute_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_partner_account/models/account_move_line.py:8 _compute_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_partner_account/models/account_move_line.py:7 _compute_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move_line.py:393 _compute_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_refund_account/models/account_move_line.py:7 _compute_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_account_9/models/account_move_line.py:29 _compute_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/account_move_line.py:52 _compute_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_purchase_stock_account/models/account_move_line.py:8 _compute_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_asset/models/account_move_line.py:68 _compute_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_frm/models/account_move_line.py:32 _compute_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_manual_currency_exchange_rate/models/account_move_line.py:151 _compute_currency_rate | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_adjust/models/account_move_line.py:19 _compute_totals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_account_adjust_3/models/account_move_line.py:16 _compute_totals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | account_invoice_pricelist/models/account_move.py:73 _compute_price_unit | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move_line.py:483 _compute_tax_key | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_payment/models/account_move_line.py:42 _compute_tax_key | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move_line.py:489 _compute_all_tax | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_payment/models/account_move_line.py:31 _compute_all_tax | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_adjust/models/account_move_line.py:23 _compute_all_tax | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_expense_tax_nosync/models/account_move_line.py:31 _compute_all_tax | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move_line.py:338 _compute_discount_allocation_needed | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move_line.py:501 _compute_term_key | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_analytic/models/account_move_line.py:10 _compute_analytic_distribution | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/account_move_line.py:60 _compute_analytic_distribution | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_asset/models/account_move_line.py:79 _compute_analytic_distribution | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_analytic_enforce/models/account_move_line.py:12 _compute_analytic_distribution | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hrr4_pms/models/account_move.py:8 _compute_analytic_distribution | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_analytic_enforce/models/account_move_line.py:16 _inverse_analytic_distribution | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/account_move_line.py:46 _inverse_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_account_8/models/account_move_line.py:10 _check_payable_receivable | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/account_move_line.py:71 _check_payable_receivable | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_frm/models/account_move_line.py:47 _check_payable_receivable | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | base_account_merge/models/account_move_line.py:6 _check_reconciliation | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move_line.py:623 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_analytic/models/account_move_line.py:144 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_lock_date/models/account_move_line.py:8 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_account_lock_date_01/models/account_move_line.py:8 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_analytic_enforce/models/account_move_line.py:56 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_sale_stock_auto_create_lot/models/account_move_line.py:36 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move_line.py:660 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_analytic/models/account_move_line.py:136 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_analytic_enforce/models/account_move_line.py:68 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_expense_tax_nosync/models/account_move_line.py:9 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_sale_stock_auto_create_lot/models/account_move_line.py:49 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move_line.py:639 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_counterpart/model/account_move_line.py:40 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_advance_opening/models/account_move_line.py:10 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move_line.py:604 _compute_display_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_counterpart/model/account_move_line.py:340 _compute_display_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_approval_support_change_data/models/account_move_line.py:10 _compute_display_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_accounting_entry_report_flag/models/account_move_line.py:38 copy_data | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_manual_currency_exchange_rate/models/account_move_line.py:157 _prepare_reconciliation_single_partial | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | account_payment_widget_amount/models/account_move_line.py:28 _prepare_reconciliation_amls | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move_line.py:629 _reconcile_plan | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_currency_conversion_diff/models/account_move_line.py:8 reconcile | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/account_move_line.py:32 reconcile | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/account_move_line.py:39 remove_move_reconcile | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_analytic/models/account_move_line.py:18 _create_analytic_lines | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_adjust/models/account_move_line.py:11 _convert_to_tax_base_line_dict | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_account_adjust_3/models/account_move_line.py:7 _convert_to_tax_base_line_dict | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_lock_date/models/account_move_line.py:16 _get_lock_date_protected_fields | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_currency_conversion_diff/models/account_move_line.py:25 open_reconcile_view | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_base/models/account_move_line.py:112 _copy_data_extend_business_fields | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_asset/models/account_move_line.py:162 _copy_data_extend_business_fields | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_move_line.py:497 _get_extra_query_base_tax_line_mapping | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_account_specific_identification_purchase_stock/models/account_move_line.py:7 _apply_price_difference | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_product_cost_by_warehouse_specific_identification_2/models/account_move_line.py:17 _apply_price_difference | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_account_specific_identification_purchase_stock/models/account_move_line.py:21 _prepare_pdiff_svl_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_product_cost_by_warehouse_specific_identification/models/account_move_line.py:10 _prepare_pdiff_svl_vals | Ghi đè hàm chuẩn Odoo |

## Cần xác nhận kỹ thuật

- Module trùng tên trong source (bản Xboss được chọn nếu có): {"base_view_inheritance_extension": ["/Users/macmini/Documents/Code/xboss-odoo/pms-scm-frm/base_view_inheritance_extension", "/Users/macmini/Documents/Code/xboss-odoo/xboss/core/base_view_inheritance_extension"]}

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account (models/account_move_line.py:1604), Chuẩn Odoo, gọi super
  2. xb_account (models/account_move_line.py:623), Tùy chỉnh Xboss, gọi super
  3. xb_account_analytic (models/account_move_line.py:144), Tùy chỉnh Xboss, gọi super
  4. xb_account_lock_date (models/account_move_line.py:8), Tùy chỉnh Xboss, gọi super
  5. hotfix_xb_account_lock_date_01 (models/account_move_line.py:8), Tùy chỉnh Xboss, gọi super
  6. xb_account_analytic_enforce (models/account_move_line.py:56), Tùy chỉnh Xboss, gọi super
  7. xb_purchase_sale_stock_auto_create_lot (models/account_move_line.py:36), Tùy chỉnh Xboss, gọi super
- Tác động phụ: _message_log
- Hàm phụ được gọi: _check_tax_lock_date; _sanitize_vals; _sync_invoice; _get_dynamic_analytic_plan_field_enforce; _update_purchase_lot_description
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Revert reconciliation

- Điểm vào: Revert reconciliation (hàm remove_move_reconcile)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account (models/account_move_line.py:3149), Chuẩn Odoo, không gọi super
  2. xb_hr_expense_employee_advance_request (models/account_move_line.py:39), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### -> View partially reconciled entries

- Điểm vào: -> View partially reconciled entries (hàm open_reconcile_view)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account (models/account_move_line.py:3523), Chuẩn Odoo, không gọi super
  2. xb_currency_conversion_diff (models/account_move_line.py:25), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: _all_reconciled_lines; _reconciled_lines
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### View Transfers

- Điểm vào: View Transfers (hàm action_view_account_transfer_allocation)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_base (models/account_move_line.py:107), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Validate

- Điểm vào: Validate (hàm action_validate)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_reconciliation (models/account_move_line.py:158), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _reconcile_account_move_line
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_manual_reference_full_paid

- Điểm vào: action_manual_reference_full_paid (hàm action_manual_reference_full_paid)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_reconciliation (models/account_move_line.py:178), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _get_reconcile_lines_widget_data; _prepare_account_move_line_widget_data
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Reconcile Selected

- Điểm vào: Reconcile Selected (hàm action_d_bank_connector_manual_reconcile)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. d_bank_connector (models/account_move_line.py:8), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _d_bank_connector_manual_reconcile_selection
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Lưu thay đổi

- Điểm vào: Lưu thay đổi (hàm write)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account (models/account_move_line.py:1639), Chuẩn Odoo, gọi super
  2. xb_account (models/account_move_line.py:660), Tùy chỉnh Xboss, gọi super
  3. xb_account_analytic (models/account_move_line.py:136), Tùy chỉnh Xboss, gọi super
  4. xb_account_analytic_enforce (models/account_move_line.py:68), Tùy chỉnh Xboss, gọi super
  5. xb_account_expense_tax_nosync (models/account_move_line.py:9), Tùy chỉnh Xboss, gọi super
  6. xb_purchase_sale_stock_auto_create_lot (models/account_move_line.py:49), Tùy chỉnh Xboss, gọi super
- Báo lỗi: You cannot use a deprecated account.; You cannot edit the following fields: %s.
The following entries are already hashed:
%s; You cannot modify the taxes related to a posted journal item, you should reset the journal entry to draft to do so.; You are not allowed to change the liquidity account to a different account than the one configured in the journal. Please contact the administrator for assistance.
- Tác động phụ: _message_log
- Hàm phụ được gọi: _check_constrains_account_id_journal_id; _check_reconciliation; _get_integrity_hash_fields; _get_lock_date_protected_fields; _sanitize_vals; _sync_invoice; _check_line_total_to_update_analytic_distribution; _get_dynamic_analytic_plan_field_enforce; _sync_dynamic_analytic_plan_fields_to_enforce; _update_purchase_lot_description
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
