# Hồ sơ kỹ thuật: `account.payment`

Mô tả: Payments  
Loại: model  
Kế thừa: `mail.thread.main.attachment`, `mail.activity.mixin`, `analytic.mixin`  
Ủy quyền (_inherits): `account.move` qua `move_id`  
Thuộc tính: _description=Payments, _order=date desc, name desc, _check_company_auto=True

## Số liệu

- Trường: 98 (Xboss 57, chuẩn bị sửa 6)
- Hàm: 156 (ghi đè hàm chuẩn 18, ghi đè không gọi super 10)
- Nút: 24 (Xboss 9); báo cáo 23; cron 0; record rule 1
- Phát hiện: {'Cao': 23, 'Trung bình': 30, 'Thấp': 16, 'Thông tin': 59}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/account_payment.py:7 |
| account | Chuẩn Odoo | extend | populate/account_payment.py:14 |
| account_payment | Chuẩn Odoo | extend | models/account_payment.py:7 |
| hr_expense | Chuẩn Odoo | extend | models/account_payment.py:8 |
| xb_account_base | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| xb_bank_currency_rate | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| xb_account | Tùy chỉnh Xboss | extend | models/account_payment.py:194 |
| xb_currency_conversion_diff | Tùy chỉnh Xboss | extend | models/account_payment.py:7 |
| xb_hr_account | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| xb_purchase_order_advance | Tùy chỉnh Xboss | extend | models/account_payment.py:6 |
| l10n_vn_xb | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| xb_account_analytic | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| xb_account_lock_date | Tùy chỉnh Xboss | extend | models/account_payment.py:5 |
| xb_account_payment | Tùy chỉnh Xboss | extend | models/account_payment.py:6 |
| xb_hr_expense | Tùy chỉnh Xboss | extend | models/account_payment.py:18 |
| xb_loan_management | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| xb_purchase_requisition | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| cc1_parent_account | Tùy chỉnh Xboss | extend | models/account_payment.py:6 |
| sh_register_payment_so_po | Tùy chỉnh Xboss | extend | models/payment.py:6 |
| xb_account_onbehalf_payment | Tùy chỉnh Xboss | extend | models/account_payment.py:6 |
| xb_account_payment_loan | Tùy chỉnh Xboss | extend | models/account_payment.py:5 |
| xb_account_reports | Tùy chỉnh Xboss | extend | models/account_payment.py:8 |
| xb_hr_employee_advance | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| xb_loan_extend | Tùy chỉnh Xboss | extend | models/account_payment.py:7 |
| xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | extend | models/account_payment.py:93 |
| xb_parent_account | Tùy chỉnh Xboss | extend | models/account_payment.py:7 |
| hotfix_parent_account_2 | Tùy chỉnh Xboss | extend | models/account_payment.py:6 |
| hotfix_xb_account_reports_10 | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| hotfix_xb_account_reports_2 | Tùy chỉnh Xboss | extend | models/account_payment.py:5 |
| hotfix_xb_account_reports_4 | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| hotfix_xb_account_reports_5 | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| hotfix_xb_account_reports_7 | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| hotfix_xb_account_reports_8 | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| xb_account_onbehalf_payment_currency_conversion_diff | Tùy chỉnh Xboss | extend | models/account_payment.py:6 |
| xb_foreign_trade_import | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| xb_hr_expense_employee_advance | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| hotfix_account_12 | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| hotfix_account_18 | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| hotfix_xb_account_reports_9 | Tùy chỉnh Xboss | extend | models/account_payment.py:3 |
| xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | extend | models/account_payment.py:29 |
| hotfix_approval_draft_entries | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| xb_workflow_request | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| hotfix_payment_alternative_beneficiary | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| hotfix_payment_internal_transfer_direct | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| hotfix_xb_account_reports_3 | Tùy chỉnh Xboss | extend | models/account_payment.py:5 |
| xb_account_approval_loan | Tùy chỉnh Xboss | extend | models/account_payment.py:7 |
| hotfix_xb_account_approval_loan | Tùy chỉnh Xboss | extend | models/account_payment.py:8 |
| hotfix_xb_approval_42 | Tùy chỉnh Xboss | extend | models/account_payment.py:4 |
| hotfix_xb_approval_63 | Tùy chỉnh Xboss | extend | models/account_payment.py:42 |
| hotfix_xb_approval_64 | Tùy chỉnh Xboss | extend | models/account_payment.py:6 |
| xb_account_unique_ref | Tùy chỉnh Xboss | extend | models/account_payment.py:5 |
| hotfix_xb_approval_65 | Tùy chỉnh Xboss | extend | models/account_payment.py:6 |
| hrr4_frm | Tùy chỉnh Xboss | extend | models/account_payment_line.py:14 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Journal Entry | `move_id` | Many2one | Chuẩn Odoo | True | True | - | - | account.move | account:16 | - |
| Is Reconciled | `is_reconciled` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_reconciliation_status` (lưu) | - | account:22 | - |
| Is Matched With a Bank Statement | `is_matched` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_reconciliation_status` (lưu) | - | account:24 | - |
| - | `available_partner_bank_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_available_partner_bank_ids` | res.partner.bank | account:26 | - |
| Recipient Bank Account | `partner_bank_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_partner_bank_id` (lưu) | res.partner.bank | account:30 | - |
| Internal Transfer | `is_internal_transfer` | Boolean | Chuẩn bị ghi đè | - | False | - | - | - | account:37 | xb_account |
| QR Code URL | `qr_code` | Html | Chuẩn Odoo | - | - | - | compute `_compute_qr_code` | - | account:41 | - |
| - | `paired_internal_transfer_payment_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.payment | account:43 | - |
| Payment Method | `payment_method_line_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_payment_method_line_id` (lưu) | account.payment.method.line | account:49 | - |
| - | `available_payment_method_line_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_payment_method_line_fields` | account.payment.method.line | account:59 | - |
| Method | `payment_method_id` | Many2one | Chuẩn Odoo | - | - | - | related `payment_method_line_id.payment_method_id` | - | account:61 | - |
| - | `available_journal_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_available_journal_ids` | account.journal | account:67 | - |
| - | `amount` | Monetary | Chuẩn bị ghi đè | - | False | - | compute `_compute_payment_amount` (lưu) | - | account:73 | xb_account |
| Payment Type | `payment_type` | Selection | Chuẩn Odoo | True | - | inbound | - | `outbound` = Send; `inbound` = Receive | account:74 | - |
| - | `partner_type` | Selection | Chuẩn bị ghi đè | True | False | customer | compute `_compute_partner_type` (lưu) | `customer` = Customer; `supplier` = Vendor | account:78 | xb_account, xb_hr_account |
| Payment Reference (Memo) | `payment_reference` | Char | Chuẩn bị ghi đè | - | False | - | compute `_compute_payment_reference` (lưu) | - | account:82 | xb_account |
| Currency | `currency_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_currency_id` (lưu) | res.currency | account:84 | - |
| Customer/Vendor | `partner_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_partner_id` (lưu) | res.partner | account:89 | - |
| Outstanding Account | `outstanding_account_id` | Many2one | Chuẩn bị ghi đè | - | - | - | compute `_compute_outstanding_account_id` (lưu) | account.account | account:97 | xb_account |
| Destination Account | `destination_account_id` | Many2one | Chuẩn bị ghi đè | - | False | - | compute `_compute_destination_account_id` (lưu) | account.account | account:104 | xb_account |
| Destination Journal | `destination_journal_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.journal | account:111 | - |
| Reconciled Invoices | `reconciled_invoice_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_stat_buttons_from_reconciliation` | account.move | account:119 | - |
| # Reconciled Invoices | `reconciled_invoices_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_stat_buttons_from_reconciliation` | - | account:122 | - |
| - | `reconciled_invoices_type` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_stat_buttons_from_reconciliation` | `credit_note` = Credit Note; `invoice` = Invoice | account:126 | - |
| Reconciled Bills | `reconciled_bill_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_stat_buttons_from_reconciliation` | account.move | account:129 | - |
| # Reconciled Bills | `reconciled_bills_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_stat_buttons_from_reconciliation` | - | account:132 | - |
| Reconciled Statement Lines | `reconciled_statement_line_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_stat_buttons_from_reconciliation` | account.bank.statement.line | account:134 | - |
| # Reconciled Statement Lines | `reconciled_statement_lines_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_stat_buttons_from_reconciliation` | - | account:140 | - |
| - | `payment_method_code` | Char | Chuẩn Odoo | - | - | - | related `payment_method_line_id.code` | - | account:146 | - |
| - | `show_partner_bank_account` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_require_partner_bank` | - | account:150 | - |
| - | `require_partner_bank_account` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_require_partner_bank` | - | account:153 | - |
| - | `country_code` | Char | Chuẩn Odoo | - | - | - | related `company_id.account_fiscal_country_id.code` | - | account:155 | - |
| - | `amount_signed` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_amount_signed` | - | account:156 | - |
| - | `amount_company_currency_signed` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_amount_company_currency_signed` (lưu) | - | account:159 | - |
| Payment Transaction | `payment_transaction_id` | Many2one | Chuẩn Odoo | - | True | - | - | payment.transaction | account_payment:11 | - |
| Saved Payment Token | `payment_token_id` | Many2one | Chuẩn Odoo | - | - | - | - | payment.token | account_payment:17 | - |
| - | `amount_available_for_refund` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_amount_available_for_refund` | - | account_payment:22 | - |
| - | `suitable_payment_token_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_suitable_payment_token_ids` | payment.token | account_payment:25 | - |
| - | `use_electronic_payment_method` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_use_electronic_payment_method` | - | account_payment:31 | - |
| Source Payment | `source_payment_id` | Many2one | Chuẩn Odoo | - | True | - | related `payment_transaction_id.source_transaction_id.payment_id` | account.payment | account_payment:36 | - |
| Refunds Count | `refunds_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_refunds_count` | - | account_payment:45 | - |
| Internal Notes | `comment` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:198 | - |
| Outstanding Journal Items | `counterpart_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.payment.counterpart | xb_account:199 | - |
| Allow Get Outstanding | `is_allow_get_outstanding` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_allow_get_outstanding` | - | xb_account:200 | - |
| Auto-complete | `outstanding_line_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | account.move.line | xb_account:201 | - |
| - | `available_outstanding_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_available_outstanding_line_ids` | account.move.line | xb_account:202 | - |
| Payment Type | `payment_type_line_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_payment_type_line_id` (lưu) | account.payment.type.line | xb_account:205 | - |
| - | `available_payment_type_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_type_line_fields` | account.payment.type.line | xb_account:207 | - |
| Type | `payment_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `payment_type_line_id.payment_type_id` | - | xb_account:208 | - |
| Reference | `ref` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:217 | - |
| Count Outstanding | `count_counterpart` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_count_counterpart` | - | xb_account:219 | - |
| Beneficiary | `beneficiary_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_beneficiary_id` (lưu) | res.partner | xb_account:221 | hotfix_payment_alternative_beneficiary |
| Beneficiary Account Number | `beneficiary_bank_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_beneficiary_bank_id` (lưu) | res.partner.bank | xb_account:223 | hotfix_payment_alternative_beneficiary |
| Is Alternative Beneficiary | `is_alternative_beneficiary` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_alternative_beneficiary` (lưu) | - | xb_account:225 | hotfix_payment_alternative_beneficiary |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.employee | xb_hr_account:8 | - |
| Purchases Orders | `purchase_order_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | purchase.order | xb_purchase_order_advance:9 | - |
| No. of Origin | `no_of_origin` | Char | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_xb:7 | - |
| Recipient / Payer | `recipient_payer` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_recipient_payer` (lưu) | - | l10n_vn_xb:9 | - |
| Payment Details | `account_payment_line_ids` | One2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_account_payment_line_ids` (lưu) | account.payment.line | xb_account_payment:10 | - |
| Show Payment Lines | `use_payment_lines` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_use_payment_lines` | - | xb_account_payment:21 | - |
| Suggest Lines | `suggest_lines` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_payment:26 | - |
| Is Direct | `is_internal_direct` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_payment:33 | hotfix_payment_internal_transfer_direct |
| Borrow Contract | `loan_borrow_order_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | loan.borrowing.order | xb_loan_management:7 | - |
| Lending Contract | `loan_lend_order_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | loan.lending.order | xb_loan_management:8 | - |
| Purchase Requisition | `requisition_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.requisition | xb_purchase_requisition:7 | - |
| - | `sale_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sale.order | sh_register_payment_so_po:9 | - |
| - | `purchase_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.order | sh_register_payment_so_po:10 | - |
| On-Behalf Payment | `onbehalf_payment` | Boolean | Tùy chỉnh Xboss | - | False | - | - | - | xb_account_onbehalf_payment:9 | - |
| On-behalf payment distribution | `onbehalf_payment_distribution_ids` | One2many | Tùy chỉnh Xboss | - | False | - | - | account.payment.onbehalf.distribution | xb_account_onbehalf_payment:17 | - |
| On-behalf Account | `onbehalf_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_onbehalf_account_id` (lưu) | account.account | xb_account_onbehalf_payment:26 | - |
| Has Valid On-behalf Payment Distributions | `has_valid_onbehalf_payment_distributions` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_valid_onbehalf_payment_distributions` | - | xb_account_onbehalf_payment:31 | - |
| On-behalf Payback Status | `onbehalf_payback_state` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_onbehalf_payback_state` (lưu) | `not_paid` = Not Paid; `partially_paid` = Partially Paid; `paid` = Fully Paid | xb_account_onbehalf_payment:41 | - |
| Disbursement Code | `disbursement_code` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_disbursement_code` (lưu) | - | xb_account_payment_loan:8 | xb_account_approval_loan |
| Beneficiary Address | `beneficiary_address` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_beneficiary_address` (lưu) | - | xb_account_reports:11 | hotfix_xb_account_reports_5 |
| Employee Advance | `employee_advance_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | employee.advance | xb_hr_employee_advance:7 | - |
| Employee Advance Reconcile | `employee_advance_reconcile_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | employee.advance.reconcile | xb_hr_employee_advance:8 | - |
| Advice line | `loan_advice_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | re.loan.bank.advice.line | xb_loan_extend:10 | - |
| Bank debit advice | `loan_advice_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `loan_advice_line_id.advice_id` | re.loan.bank.advice | xb_loan_extend:13 | - |
| Generated from a bank debit advice | `loan_advice_generated` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_extend:17 | - |
| Apply Manual Exchange | `manual_currency_rate_active` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_manual_currency_exchange_rate:97 | - |
| Rate | `manual_currency_rate` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_manual_currency_exchange_rate:98 | - |
| Is Display Manual Currency | `is_display_manual_currency` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_display_manual_currency` | - | xb_manual_currency_exchange_rate:99 | - |
| Expense Payment Mode | `expense_payment_mode` | Selection | Tùy chỉnh Xboss | - | - | - | related `expense_sheet_id.payment_mode` | - | xb_hr_expense_employee_advance:7 | - |
| Is Ready Payment | `is_request_ready` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:38 | - |
| Allocation Lines | `allocation_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.payment.allocation.line | xb_hr_expense_employee_advance_request:40 | - |
| - | `approval_ref` | Reference | Tùy chỉnh Xboss | - | - | - | compute `_compute_approval_ref` (lưu) | `_selection_res_reference` | xb_hr_expense_employee_advance_request:41 | - |
| Payments | `apa_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.payment.allocation.line | xb_hr_expense_employee_advance_request:42 | - |
| - | `workflow_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `expense_sheet_id.workflow_type` | - | xb_hr_expense_employee_advance_request:44 | - |
| Is Linked to Request Payment | `is_linked_apr` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_linked_apr` (lưu) | - | xb_workflow_request:7 | - |
| Loan Disbursement | `disbursement_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | re.loan.note.disbursement | xb_account_approval_loan:10 | - |
| From Loan Disbursement | `is_disbursement` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_disbursement` | - | xb_account_approval_loan:14 | - |
| - | `loan_disbursement_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_loan_disbursement_count` | - | xb_account_approval_loan:19 | - |
| - | `display_warning_duplicate_ref` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_duplicated_ref_ids` | - | xb_account_unique_ref:8 | - |
| - | `duplicated_ref_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_duplicated_ref_ids` | account.payment | xb_account_unique_ref:9 | - |
| - | `duplicated_expense_ref_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_duplicated_ref_ids` | hr.expense.sheet | xb_account_unique_ref:10 | - |
| - | `duplicated_bill_ref_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_duplicated_ref_ids` | account.move | xb_account_unique_ref:11 | - |
| Force Pass Unique Ref | `force_pass_unique_ref` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_unique_ref:12 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_payment_line_ids` | onchange | ['partner_id', 'payment_type', 'suggest_lines', 'currency_id', 'company_id'] | xb_account_payment _compute_account_payment_line_ids |
| `account_payment_line_ids` | compute | - | xb_account_payment |
| `amount` | onchange | ['purchase_order_ids', 'currency_id', 'date'] | xb_purchase_order_advance _onchange_purchase_order_ids |
| `amount` | onchange | ['partner_id'] | xb_purchase_order_advance _onchange_partner_id_po |
| `amount` | onchange | ['partner_type'] | xb_purchase_order_advance _onchange_partner_type_with_po |
| `amount` | onchange | ['account_payment_line_ids'] | xb_account_payment _onchange_account_payment_line_ids |
| `amount` | compute | ['counterpart_ids.allocate'] | xb_account |
| `amount_available_for_refund` | compute | - | account_payment |
| `amount_company_currency_signed` | compute | ['amount_total_signed', 'payment_type'] | account |
| `amount_signed` | compute | ['amount', 'payment_type'] | account |
| `approval_ref` | compute | ['apa_line_ids'] | xb_hr_expense_employee_advance_request |
| `available_journal_ids` | compute | ['payment_type'] | account |
| `available_outstanding_line_ids` | compute | ['payment_type', 'partner_id', 'company_id', 'destination_account_id', 'counterpart_ids'] | xb_account |
| `available_partner_bank_ids` | compute | ['partner_id', 'company_id', 'payment_type', 'destination_journal_id', 'is_internal_transfer'] | account |
| `available_payment_method_line_ids` | compute | ['payment_type', 'journal_id', 'currency_id'] | account |
| `available_payment_type_line_ids` | compute | ['payment_type', 'journal_id'] | xb_account |
| `beneficiary_address` | compute | ['beneficiary_bank_id', 'beneficiary_id', 'beneficiary_bank_id', 'beneficiary_id'] | hotfix_xb_account_reports_5 |
| `beneficiary_bank_id` | compute | ['payment_type', 'partner_bank_id', 'beneficiary_id', 'payment_type', 'partner_bank_id', 'beneficiary_id', 'is_internal_transfer', 'destination_journal_id', 'payment_type', 'partner_bank_id', 'benefic | hotfix_payment_internal_transfer_direct |
| `beneficiary_id` | compute | ['payment_type', 'partner_id', 'payment_type', 'partner_id', 'is_internal_transfer', 'destination_journal_id', 'payment_type', 'partner_id', 'payment_type', 'partner_id', 'is_internal_transfer', 'dest | hotfix_payment_internal_transfer_direct |
| `count_counterpart` | compute | - | xb_account |
| `counterpart_ids` | onchange | ['outstanding_line_id'] | xb_account _onchange_get_outstanding_auto_complete |
| `country_code` | related | company_id.account_fiscal_country_id.code | - |
| `create_onbehalf_payment_write_off` | compute | ['has_valid_onbehalf_payment_distributions', 'onbehalf_account_id', 'destination_account_id'] | xb_account_onbehalf_payment |
| `currency_id` | onchange | ['purchase_order_ids', 'currency_id', 'date'] | xb_purchase_order_advance _onchange_purchase_order_ids |
| `currency_id` | compute | ['journal_id'] | account |
| `description` | create_override | - | hrr4_frm |
| `destination_account_id` | compute | ['journal_id', 'partner_id', 'partner_type', 'is_internal_transfer', 'destination_journal_id', 'journal_id', 'partner_id', 'partner_type', 'is_internal_transfer', 'destination_journal_id', 'payment_ty | hotfix_xb_approval_42 |
| `disbursement_code` | compute | ['disbursement_id', 'disbursement_id.name', 'disbursement_id.note_id', 'disbursement_id.note_id.reference_number', 'disbursement_id.note_id.name'] | xb_account_approval_loan |
| `display_warning_duplicate_ref` | compute | - | xb_account_unique_ref |
| `duplicated_bill_ref_ids` | compute | - | xb_account_unique_ref |
| `duplicated_expense_ref_ids` | compute | - | xb_account_unique_ref |
| `duplicated_ref_ids` | compute | - | xb_account_unique_ref |
| `expense_payment_mode` | related | expense_sheet_id.payment_mode | - |
| `force_pass_unique_ref` | field_default | - | xb_account_unique_ref |
| `has_valid_onbehalf_payment_distributions` | compute | ['onbehalf_payment', 'onbehalf_payment_distribution_ids.amount'] | xb_account_onbehalf_payment |
| `is_allow_get_outstanding` | compute | ['destination_account_id', 'destination_account_id', 'destination_account_id', 'employee_advance_id', 'destination_account_id', 'employee_advance_id', 'expense_sheet_id'] | xb_hr_expense_employee_advance_request |
| `is_alternative_beneficiary` | compute | ['beneficiary_id', 'partner_id', 'payment_type', 'beneficiary_id', 'partner_id', 'payment_type'] | hotfix_payment_alternative_beneficiary |
| `is_disbursement` | compute | ['disbursement_id'] | xb_account_approval_loan |
| `is_display_manual_currency` | compute | ['currency_id'] | xb_manual_currency_exchange_rate |
| `is_linked_apr` | compute | ['move_id.expense_sheet_id', 'apa_line_ids'] | xb_workflow_request |
| `is_matched` | compute | ['move_id.line_ids.amount_residual', 'move_id.line_ids.amount_residual_currency', 'move_id.line_ids.account_id'] | account |
| `is_reconciled` | compute | ['move_id.line_ids.amount_residual', 'move_id.line_ids.amount_residual_currency', 'move_id.line_ids.account_id'] | account |
| `journal_id` | create_override | - | account |
| `line_ids` | create_override | - | xb_account_onbehalf_payment |
| `loan_advice_id` | related | loan_advice_line_id.advice_id | - |
| `loan_disbursement_count` | compute | ['disbursement_id', 'account_payment_line_ids.disbursement_id'] | xb_account_approval_loan |
| `manual_currency_rate_active` | onchange | ['currency_id'] | xb_manual_currency_exchange_rate _onchange_check_manual_currency_rate_active |
| `manual_currency_rate_active` | onchange | ['manual_currency_rate_active', 'currency_id'] | xb_manual_currency_exchange_rate check_currency_id |
| `move_journal_types` | action_context | ('bank' | account action_account_payments |
| `move_journal_types` | action_context | ('bank' | account action_account_payments_payable |
| `move_journal_types` | action_context | ('bank' | xb_hr_account account_payments_employee_receivables |
| `move_journal_types` | action_context | ('bank' | xb_hr_account account_payments_employee_payables |
| `move_type` | create_override | - | account |
| `onbehalf_account_id` | compute | ['onbehalf_payment', 'partner_id'] | xb_account_onbehalf_payment |
| `onbehalf_payback_state` | compute | ['onbehalf_payment', 'onbehalf_payment_distribution_ids.payback_state'] | xb_account_onbehalf_payment |
| `onbehalf_payment_distribution_ids` | onchange | ['onbehalf_payment'] | xb_account_onbehalf_payment _onchange_onbehalf_payment |
| `outstanding_account_id` | compute | ['journal_id', 'payment_type', 'payment_method_line_id'] | account |
| `outstanding_line_id` | onchange | ['outstanding_line_id'] | xb_account _onchange_get_outstanding_auto_complete |
| `partner_bank_id` | compute | ['available_partner_bank_ids', 'journal_id'] | account |
| `partner_id` | onchange | ['purchase_order_ids', 'currency_id', 'date'] | xb_purchase_order_advance _onchange_purchase_order_ids |
| `partner_id` | compute | ['is_internal_transfer', 'partner_type', 'employee_id'] | xb_hr_account |
| `partner_type` | field_default | customer | xb_hr_account |
| `partner_type` | action_context | 'customer' | account action_account_payments |
| `partner_type` | action_context | 'supplier' | account action_account_payments_payable |
| `partner_type` | action_context | 'employee' | xb_hr_account account_payments_employee_receivables |
| `partner_type` | action_context | 'employee' | xb_hr_account account_payments_employee_payables |
| `partner_type` | compute | ['destination_account_id', 'payment_type'] | xb_account |
| `payment_method_code` | related | payment_method_line_id.code | - |
| `payment_method_id` | related | payment_method_line_id.payment_method_id | - |
| `payment_method_line_id` | compute | ['available_payment_method_line_ids'] | account |
| `payment_reference` | compute | ['counterpart_ids'] | xb_account |
| `payment_token_id` | onchange | ['partner_id', 'payment_method_line_id', 'journal_id'] | account_payment _onchange_set_payment_token_id |
| `payment_type` | field_default | inbound | account |
| `payment_type` | action_context | 'inbound' | account action_account_payments |
| `payment_type` | action_context | 'outbound' | account action_account_payments_payable |
| `payment_type` | action_context | 'outbound' | account action_account_payments_transfer |
| `payment_type` | action_context | 'inbound' | xb_hr_account account_payments_employee_receivables |
| `payment_type` | action_context | 'outbound' | xb_hr_account account_payments_employee_payables |
| `payment_type_id` | related | payment_type_line_id.payment_type_id | - |
| `payment_type_line_id` | compute | ['available_payment_type_line_ids', 'is_internal_transfer'] | xb_account |
| `purchase_order_ids` | onchange | ['partner_id'] | xb_purchase_order_advance _onchange_partner_id_po |
| `purchase_order_ids` | onchange | ['partner_type'] | xb_purchase_order_advance _onchange_partner_type_with_po |
| `qr_code` | compute | ['partner_bank_id', 'amount', 'ref', 'currency_id', 'journal_id', 'move_id.state', 'payment_method_line_id', 'payment_type'] | account |
| `recipient_payer` | compute | ['partner_id'] | l10n_vn_xb |
| `reconciled_bill_ids` | compute | ['move_id.line_ids.matched_debit_ids', 'move_id.line_ids.matched_credit_ids'] | account |
| `reconciled_bills_count` | compute | ['move_id.line_ids.matched_debit_ids', 'move_id.line_ids.matched_credit_ids'] | account |
| `reconciled_invoice_ids` | compute | ['move_id.line_ids.matched_debit_ids', 'move_id.line_ids.matched_credit_ids'] | account |
| `reconciled_invoices_count` | compute | ['move_id.line_ids.matched_debit_ids', 'move_id.line_ids.matched_credit_ids'] | account |
| `reconciled_invoices_type` | compute | ['move_id.line_ids.matched_debit_ids', 'move_id.line_ids.matched_credit_ids'] | account |
| `reconciled_statement_line_ids` | compute | ['move_id.line_ids.matched_debit_ids', 'move_id.line_ids.matched_credit_ids'] | account |
| `reconciled_statement_lines_count` | compute | ['move_id.line_ids.matched_debit_ids', 'move_id.line_ids.matched_credit_ids'] | account |
| `refunds_count` | compute | - | account_payment |
| `require_partner_bank_account` | compute | ['payment_method_code'] | account |
| `show_partner_bank_account` | compute | ['payment_method_code'] | account |
| `source_payment_id` | related | payment_transaction_id.source_transaction_id.payment_id | - |
| `suitable_payment_token_ids` | compute | ['payment_method_line_id'] | account_payment |
| `use_electronic_payment_method` | compute | ['payment_method_line_id'] | account_payment |
| `use_payment_lines` | compute | ['is_internal_transfer', 'counterpart_ids', 'onbehalf_payment', 'is_internal_transfer', 'employee_advance_id', 'is_internal_transfer', 'employee_advance_id', 'expense_sheet_id'] | xb_hr_expense_employee_advance_request |
| `workflow_type` | related | expense_sheet_id.workflow_type | - |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_journal_date` | posted_before, state, journal_id, date | - | account/models/account_payment.py:678 |
| `_onchange_set_payment_token_id` | partner_id, payment_method_line_id, journal_id | payment_token_id | account_payment/models/account_payment.py:108 |
| `_onchange_get_outstanding_auto_complete` | outstanding_line_id | counterpart_ids, outstanding_line_id | xb_account/models/account_payment.py:393 |
| `_onchange_purchase_order_ids` | purchase_order_ids, currency_id, date | amount, currency_id, partner_id | xb_purchase_order_advance/models/account_payment.py:12 |
| `_onchange_partner_id_po` | partner_id | amount, purchase_order_ids | xb_purchase_order_advance/models/account_payment.py:21 |
| `_onchange_partner_type_with_po` | partner_type | amount, purchase_order_ids | xb_purchase_order_advance/models/account_payment.py:27 |
| `_compute_account_payment_line_ids` | partner_id, payment_type, suggest_lines, currency_id, company_id | account_payment_line_ids | xb_account_payment/models/account_payment.py:94 |
| `_onchange_account_payment_line_ids` | account_payment_line_ids | amount | xb_account_payment/models/account_payment.py:99 |
| `_onchange_onbehalf_payment` | onbehalf_payment | onbehalf_payment_distribution_ids | xb_account_onbehalf_payment/models/account_payment.py:93 |
| `_onchange_check_manual_currency_rate_active` | currency_id | manual_currency_rate_active | xb_manual_currency_exchange_rate/models/account_payment.py:116 |
| `check_currency_id` | manual_currency_rate_active, currency_id | manual_currency_rate_active | xb_manual_currency_exchange_rate/models/account_payment.py:121 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `is_reconciled` | `_compute_reconciliation_status` | Có | move_id.line_ids.amount_residual, move_id.line_ids.amount_residual_currency, move_id.line_ids.account_id | account/models/account_payment.py:367 |
| `is_matched` | `_compute_reconciliation_status` | Có | move_id.line_ids.amount_residual, move_id.line_ids.amount_residual_currency, move_id.line_ids.account_id | account/models/account_payment.py:367 |
| `available_partner_bank_ids` | `_compute_available_partner_bank_ids` | Không | partner_id, company_id, payment_type, destination_journal_id, is_internal_transfer | account/models/account_payment.py:427 |
| `partner_bank_id` | `_compute_partner_bank_id` | Có | available_partner_bank_ids, journal_id | account/models/account_payment.py:438 |
| `qr_code` | `_compute_qr_code` | Không | partner_bank_id, amount, ref, currency_id, journal_id, move_id.state, payment_method_line_id, payment_type | account/models/account_payment.py:555 |
| `payment_method_line_id` | `_compute_payment_method_line_id` | Có | available_payment_method_line_ids | account/models/account_payment.py:454 |
| `available_payment_method_line_ids` | `_compute_payment_method_line_fields` | Không | payment_type, journal_id, currency_id | account/models/account_payment.py:470 |
| `available_journal_ids` | `_compute_available_journal_ids` | Không | payment_type | account/models/account_payment.py:478 |
| `amount` | `_compute_payment_amount` | Có | counterpart_ids.allocate | xb_account/models/account_payment.py:286 |
| `partner_type` | `_compute_partner_type` | Có | destination_account_id, payment_type | xb_account/models/account_payment.py:294 |
| `payment_reference` | `_compute_payment_reference` | Có | counterpart_ids | xb_account/models/account_payment.py:278 |
| `currency_id` | `_compute_currency_id` | Có | journal_id | account/models/account_payment.py:500 |
| `partner_id` | `_compute_partner_id` | Có | is_internal_transfer, partner_type, employee_id | xb_hr_account/models/account_payment.py:11 |
| `outstanding_account_id` | `_compute_outstanding_account_id` | Có | journal_id, payment_type, payment_method_line_id | account/models/account_payment.py:515 |
| `destination_account_id` | `_compute_destination_account_id` | Có | journal_id, partner_id, partner_type, is_internal_transfer, destination_journal_id, journal_id, partner_id, partner_type, is_internal_transfer, destination_journal_id, payment_type_line_id, counterpar | hotfix_xb_approval_42/models/account_payment.py:7 |
| `reconciled_invoice_ids` | `_compute_stat_buttons_from_reconciliation` | Không | move_id.line_ids.matched_debit_ids, move_id.line_ids.matched_credit_ids | account/models/account_payment.py:582 |
| `reconciled_invoices_count` | `_compute_stat_buttons_from_reconciliation` | Không | move_id.line_ids.matched_debit_ids, move_id.line_ids.matched_credit_ids | account/models/account_payment.py:582 |
| `reconciled_invoices_type` | `_compute_stat_buttons_from_reconciliation` | Không | move_id.line_ids.matched_debit_ids, move_id.line_ids.matched_credit_ids | account/models/account_payment.py:582 |
| `reconciled_bill_ids` | `_compute_stat_buttons_from_reconciliation` | Không | move_id.line_ids.matched_debit_ids, move_id.line_ids.matched_credit_ids | account/models/account_payment.py:582 |
| `reconciled_bills_count` | `_compute_stat_buttons_from_reconciliation` | Không | move_id.line_ids.matched_debit_ids, move_id.line_ids.matched_credit_ids | account/models/account_payment.py:582 |
| `reconciled_statement_line_ids` | `_compute_stat_buttons_from_reconciliation` | Không | move_id.line_ids.matched_debit_ids, move_id.line_ids.matched_credit_ids | account/models/account_payment.py:582 |
| `reconciled_statement_lines_count` | `_compute_stat_buttons_from_reconciliation` | Không | move_id.line_ids.matched_debit_ids, move_id.line_ids.matched_credit_ids | account/models/account_payment.py:582 |
| `show_partner_bank_account` | `_compute_show_require_partner_bank` | Không | payment_method_code | account/models/account_payment.py:402 |
| `require_partner_bank_account` | `_compute_show_require_partner_bank` | Không | payment_method_code | account/models/account_payment.py:402 |
| `amount_signed` | `_compute_amount_signed` | Không | amount, payment_type | account/models/account_payment.py:419 |
| `amount_company_currency_signed` | `_compute_amount_company_currency_signed` | Có | amount_total_signed, payment_type | account/models/account_payment.py:413 |
| `amount_available_for_refund` | `_compute_amount_available_for_refund` | Không | - | account_payment/models/account_payment.py:49 |
| `suitable_payment_token_ids` | `_compute_suitable_payment_token_ids` | Không | payment_method_line_id | account_payment/models/account_payment.py:72 |
| `use_electronic_payment_method` | `_compute_use_electronic_payment_method` | Không | payment_method_line_id | account_payment/models/account_payment.py:85 |
| `refunds_count` | `_compute_refunds_count` | Không | - | account_payment/models/account_payment.py:92 |
| `is_allow_get_outstanding` | `_compute_is_allow_get_outstanding` | Không | destination_account_id, destination_account_id, destination_account_id, employee_advance_id, destination_account_id, employee_advance_id, expense_sheet_id | xb_hr_expense_employee_advance_request/models/account_payment.py:151 |
| `available_outstanding_line_ids` | `_compute_available_outstanding_line_ids` | Không | payment_type, partner_id, company_id, destination_account_id, counterpart_ids | xb_account/models/account_payment.py:312 |
| `payment_type_line_id` | `_compute_payment_type_line_id` | Có | available_payment_type_line_ids, is_internal_transfer | xb_account/models/account_payment.py:323 |
| `available_payment_type_line_ids` | `_compute_payment_type_line_fields` | Không | payment_type, journal_id | xb_account/models/account_payment.py:341 |
| `count_counterpart` | `_compute_count_counterpart` | Không | - | xb_account/models/account_payment.py:265 |
| `beneficiary_id` | `_compute_beneficiary_id` | Có | payment_type, partner_id, payment_type, partner_id, is_internal_transfer, destination_journal_id, payment_type, partner_id, payment_type, partner_id, is_internal_transfer, destination_journal_id | hotfix_payment_internal_transfer_direct/models/account_payment.py:27 |
| `beneficiary_bank_id` | `_compute_beneficiary_bank_id` | Có | payment_type, partner_bank_id, beneficiary_id, payment_type, partner_bank_id, beneficiary_id, is_internal_transfer, destination_journal_id, payment_type, partner_bank_id, beneficiary_id, payment_type, | hotfix_payment_internal_transfer_direct/models/account_payment.py:38 |
| `is_alternative_beneficiary` | `_compute_is_alternative_beneficiary` | Có | beneficiary_id, partner_id, payment_type, beneficiary_id, partner_id, payment_type | hotfix_payment_alternative_beneficiary/models/account_payment.py:15 |
| `recipient_payer` | `_compute_recipient_payer` | Có | partner_id | l10n_vn_xb/models/account_payment.py:13 |
| `account_payment_line_ids` | `_compute_account_payment_line_ids` | Có | - | xb_account_payment/models/account_payment.py:94 |
| `use_payment_lines` | `_compute_use_payment_lines` | Không | is_internal_transfer, counterpart_ids, onbehalf_payment, is_internal_transfer, employee_advance_id, is_internal_transfer, employee_advance_id, expense_sheet_id | xb_hr_expense_employee_advance_request/models/account_payment.py:144 |
| `onbehalf_account_id` | `_compute_onbehalf_account_id` | Có | onbehalf_payment, partner_id | xb_account_onbehalf_payment/models/account_payment.py:116 |
| `has_valid_onbehalf_payment_distributions` | `_compute_has_valid_onbehalf_payment_distributions` | Không | onbehalf_payment, onbehalf_payment_distribution_ids.amount | xb_account_onbehalf_payment/models/account_payment.py:70 |
| `create_onbehalf_payment_write_off` | `_compute_create_onbehalf_payment_write_off` | Không | has_valid_onbehalf_payment_distributions, onbehalf_account_id, destination_account_id | xb_account_onbehalf_payment/models/account_payment.py:75 |
| `onbehalf_payback_state` | `_compute_onbehalf_payback_state` | Có | onbehalf_payment, onbehalf_payment_distribution_ids.payback_state | xb_account_onbehalf_payment/models/account_payment.py:80 |
| `disbursement_code` | `_compute_disbursement_code` | Có | disbursement_id, disbursement_id.name, disbursement_id.note_id, disbursement_id.note_id.reference_number, disbursement_id.note_id.name | xb_account_approval_loan/models/account_payment.py:74 |
| `beneficiary_address` | `_compute_beneficiary_address` | Có | beneficiary_bank_id, beneficiary_id, beneficiary_bank_id, beneficiary_id | hotfix_xb_account_reports_5/models/account_payment.py:16 |
| `is_display_manual_currency` | `_compute_is_display_manual_currency` | Không | currency_id | xb_manual_currency_exchange_rate/models/account_payment.py:111 |
| `approval_ref` | `_compute_approval_ref` | Có | apa_line_ids | xb_hr_expense_employee_advance_request/models/account_payment.py:47 |
| `is_linked_apr` | `_compute_is_linked_apr` | Có | move_id.expense_sheet_id, apa_line_ids | xb_workflow_request/models/account_payment.py:10 |
| `is_disbursement` | `_compute_is_disbursement` | Không | disbursement_id | xb_account_approval_loan/models/account_payment.py:32 |
| `loan_disbursement_count` | `_compute_loan_disbursement_count` | Không | disbursement_id, account_payment_line_ids.disbursement_id | xb_account_approval_loan/models/account_payment.py:40 |
| `display_warning_duplicate_ref` | `_compute_duplicated_ref_ids` | Không | - | xb_account_unique_ref/models/account_payment.py:14 |
| `duplicated_ref_ids` | `_compute_duplicated_ref_ids` | Không | - | xb_account_unique_ref/models/account_payment.py:14 |
| `duplicated_expense_ref_ids` | `_compute_duplicated_ref_ids` | Không | - | xb_account_unique_ref/models/account_payment.py:14 |
| `duplicated_bill_ref_ids` | `_compute_duplicated_ref_ids` | Không | - | xb_account_unique_ref/models/account_payment.py:14 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_payment_method_line_id` | payment_method_line_id | Please define a payment method line on your payment.; The selected payment method is not available for this payment, please select the payment method again. | account/models/account_payment.py:689 |
| `_check_constrains_partner_with_po` | purchase_order_ids | The partner on payment '%s' and the purchase order should be the same. | xb_purchase_order_advance/models/account_payment.py:33 |
| `_check_account_payment_line_ids` | account_payment_line_ids, amount | Payment Amount of the payment %s must be equal to the summary of its lines amount | xb_account_payment/models/account_payment.py:110 |
| `_check_total_onbehalf_distribution` | onbehalf_payment_distribution_ids, amount, currency_id | The total on-behalf payment amount must not be greater than the payment amount. | xb_account_onbehalf_payment/models/account_payment.py:49 |
| `_check_onbehalf_payment_onbehalf_distribution` | onbehalf_payment, onbehalf_payment_distribution_ids | You checked the On-Behalf Payment option but did not specify a partner of which the payment was made on-behalf. Please specify one. | xb_account_onbehalf_payment/models/account_payment.py:56 |
| `_check_manual_currency_rate` | manual_currency_rate | Exchange Rate Field is required , Please fill that.; Exchange Rate Field is not valid, Please fill that with a positive value. | xb_manual_currency_exchange_rate/models/account_payment.py:102 |
| `_check_counterpart_same_expense_request_ids` | counterpart_ids | A payment requisition for this bill is already in process. Please refrain from creating a duplicate payment. | xb_hr_expense_employee_advance_request/models/account_payment.py:108 |
| SQL `check_amount_not_negative` | CHECK(amount >= 0.0) | The payment amount cannot be negative. | account/models/account_payment.py:7 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `action_post` | object | - | - | - | account |
| Confirm | `action_post` | object | state != 'draft' | - | - | account |
| Reset To Draft | `action_draft` | object | not show_reset_to_draft_button | account.group_account_invoice | - | account |
| Cancel | `action_cancel` | object | not id or state != 'draft' | - | - | account |
| Request Cancel | `button_request_cancel` | object | state != 'posted' or show_reset_to_draft_button or not need_cancel_request | account.group_account_invoice | - | account |
| Mark as Sent | `mark_as_sent` | object | state != 'posted' or is_move_sent or payment_method_code != 'manual' | - | - | account |
| Unmark as Sent | `unmark_as_sent` | object | state != 'posted' or not is_move_sent or payment_method_code != 'manual' | - | - | account |
| - | `action_open_destination_journal` | object | - | - | - | account |
| - | `button_open_invoices` | object | reconciled_invoices_count == 0 | - | - | account |
| - | `button_open_bills` | object | reconciled_bills_count == 0 | - | - | account |
| - | `button_open_statement_lines` | object | reconciled_statement_lines_count == 0 | - | - | account |
| - | `button_open_journal_entry` | object | - | account.group_account_user,account.group_account_readonly | - | account |
| Refund | `action_refund_wizard` | object | amount_available_for_refund <= 0 | account.group_account_invoice | - | account_payment |
| - | `action_view_refunds` | object | refunds_count == 0 | - | - | account_payment |
| - | `action_open_expense_report` | object | not expense_sheet_id | - | - | hr_expense |
| Get Outstanding | `action_get_outstanding_entries` | object | - | - | - | xb_account |
| Add | `%(action_add_po_to_payment)d` | action | state != 'posted' | - | - | xb_purchase_order_advance |
| Transfers | `action_view_transfer_moves` | object | {'invisible': [('transfer_moves_count', '<=', 0)]} | account.group_account_user,account.group_account_readonly | - | xb_account_onbehalf_payment |
| Generate Number | `action_force_generate_number` | object | state != 'draft' or not move_id or name not in (False, '/') | - | Are you sure you want to generate the number for this payment? Please ensure Payment date and Journal are set correctly. | xb_account_reports |
| - | `action_view_loan_disbursements` | object | loan_disbursement_count == 0 | re_loan.group_loan_user | - | xb_account_approval_loan |
| Generate Number | `action_force_generate_number` | object | state != 'draft' or not move_id or name not in (False, '/') | - | Are you sure you want to generate the number for this payment ? Please ensure Payment date and Journal are set correctly. | hotfix_xb_approval_63 |
| one of those bills | `open_duplicated_ref_view` | object | not duplicated_bill_ref_ids or not id | - | - | xb_account_unique_ref |
| one of those payments | `open_duplicated_ref_view` | object | not duplicated_ref_ids or not id | - | - | xb_account_unique_ref |
| one of those expenses | `open_duplicated_ref_view` | object | not duplicated_expense_ref_ids or not id | - | - | xb_account_unique_ref |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `action_post`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:982 | Không | - | - | - | - | - | To record payments with %s, the recipient bank account must be manually validated. You should go on the partner bank account in order to validate it. | - |
| 2 | account_payment | Chuẩn Odoo | models/account_payment.py:123 | Có | 2/7 | - | - | - | 1 | - | - |
| 3 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:366 | Có | 1/2 | - | - | - | - | Internal Transfer must partner is company and vice versa.; Reference have been delete ! Please choose other reference to pay ! | ghi đè chuẩn |
| 4 | xb_currency_conversion_diff | Tùy chỉnh Xboss | models/account_payment.py:107 | Có | 1/3 | ref | tạo account.move | - | - | - | ghi đè chuẩn; gọi _get_unreconciled_payment_move_lines_domain |
| 5 | xb_hr_account | Tùy chỉnh Xboss | models/account_payment.py:34 | Có | 1/0 | employee_id | - | - | - | - | ghi đè chuẩn |
| 6 | xb_account_lock_date | Tùy chỉnh Xboss | models/account_payment.py:8 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 7 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:399 | Có | 1/2 | - | - | - | - | You cannot post a payment with both payment lines and counterparty lines. Remove the lines in payment lines or counterparty lines before posting. | ghi đè chuẩn |
| 8 | cc1_parent_account | Tùy chỉnh Xboss | models/account_payment.py:14 | Có | 1/0 | - | - | - | 1 | - | ghi đè chuẩn; gọi check_post_parent_account |
| 9 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:157 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |
| 10 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/account_payment.py:10 | Có | 0/1 | state | - | - | - | - | ghi đè chuẩn; gọi _reconcile_employee_advance_reconcile |
| 11 | xb_loan_extend | Tùy chỉnh Xboss | models/account_payment.py:59 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 12 | xb_parent_account | Tùy chỉnh Xboss | models/account_payment.py:15 | Có | 1/0 | - | - | - | 1 | - | ghi đè chuẩn; gọi check_post_parent_account |
| 13 | hotfix_parent_account_2 | Tùy chỉnh Xboss | models/account_payment.py:14 | Có | 1/0 | - | - | - | 1 | - | ghi đè chuẩn; gọi check_post_parent_account |
| 14 | xb_foreign_trade_import | Tùy chỉnh Xboss | models/account_payment.py:7 | Có | 0/2 | - | - | - | 1 | - | ghi đè chuẩn |
| 15 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment.py:89 | Có | 0/5 | analytic_distribution | - | - | - | - | ghi đè chuẩn; gọi expense_sheet_to_reconcile |
| 16 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:93 | Có | 2/2 | - | - | - | - | - | ghi đè chuẩn; gọi _check_disbursement_payment_amount,_check_disbursement_ready_to_post |
| 17 | xb_account_unique_ref | Tùy chỉnh Xboss | models/account_payment.py:57 | Có | 2/0 | - | - | - | - | The Bill Reference must be unique within the current fiscal year. Please verify it before posting. | ghi đè chuẩn |

### `_fillpdf_get_document_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_payment.py:45 | Không | - | - | - | - | - | - | gọi _get_currency_iso4217_name_for_report,_get_seq_no_for_report,_get_str_currency_for_report,_get_str_currency_not_symbol_for_report |
| 2 | hotfix_xb_account_reports_10 | Tùy chỉnh Xboss | models/account_payment.py:7 | Có | 0/2 | beneficiary_address | - | - | - | - | - |
| 3 | hotfix_xb_account_reports_2 | Tùy chỉnh Xboss | models/account_payment.py:8 | Có | 0/4 | beneficiary_bank, sender_address, sender_bank, sender_branch, sender_name | - | - | - | - | - |
| 4 | hotfix_xb_account_reports_4 | Tùy chỉnh Xboss | models/account_payment.py:7 | Có | 0/2 | general_number | - | - | - | - | - |
| 5 | hotfix_xb_account_reports_5 | Tùy chỉnh Xboss | models/account_payment.py:23 | Có | 1/2 | beneficiary_address | - | - | - | - | - |
| 6 | hotfix_xb_account_reports_7 | Tùy chỉnh Xboss | models/account_payment.py:7 | Có | 0/4 | sender_bank_city | - | - | - | - | - |
| 7 | hotfix_xb_account_reports_8 | Tùy chỉnh Xboss | models/account_payment.py:7 | Có | 0/2 | beneficiary_address | - | - | - | - | - |
| 8 | hotfix_xb_account_reports_9 | Tùy chỉnh Xboss | models/account_payment.py:8 | Có | 1/12 | beneficiary_bank, beneficiary_bank_branch, beneficiary_branch, sender_bank, sender_bank_branch, sender_branch | - | - | - | - | - |
| 9 | hotfix_xb_account_reports_3 | Tùy chỉnh Xboss | models/account_payment.py:8 | Có | 0/6 | beneficiary_acc_no, beneficiary_address, beneficiary_bank, beneficiary_bank_city, beneficiary_branch, beneficiary_id_issued_date, beneficiary_id_no, beneficiary_id_place, beneficiary_name, transfer_in | - | - | - | - | - |

### `_compute_destination_account_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:527 | Không | - | destination_account_id | - | - | - | - | - |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:353 | Có | 1/4 | destination_account_id | - | - | - | - | ghi đè chuẩn; gọi _synchronize_to_moves |
| 3 | xb_hr_account | Tùy chỉnh Xboss | models/account_payment.py:17 | Có | 1/1 | destination_account_id | - | - | - | - | ghi đè chuẩn |
| 4 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:426 | Có | 1/2 | destination_account_id | - | - | - | - | ghi đè chuẩn |
| 5 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment.py:166 | Có | 1/1 | destination_account_id | - | - | - | - | ghi đè chuẩn |
| 6 | hotfix_payment_internal_transfer_direct | Tùy chỉnh Xboss | models/account_payment.py:15 | Có | 1/1 | destination_account_id | - | - | - | - | ghi đè chuẩn |
| 7 | hotfix_xb_approval_42 | Tùy chỉnh Xboss | models/account_payment.py:7 | Có | 1/1 | destination_account_id | - | - | - | - | ghi đè chuẩn |

### `_synchronize_to_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:880 | Không | - | currency_id, line_ids, partner_bank_id, partner_id | tạo ?; tạo ? | - | - | - | gọi _get_trigger_fields_to_synchronize |
| 2 | hr_expense | Chuẩn Odoo | models/account_payment.py:32 | Có | 2/0 | - | - | - | - | You cannot do this modification since the payment is linked to an expense report. | gọi _get_trigger_fields_to_synchronize |
| 3 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:349 | Có | 6/0 | line_ids | - | - | - | - | ghi đè chuẩn; gọi _get_multi_line_payment_domain |
| 4 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:139 | Có | 4/0 | line_ids | - | - | - | - | ghi đè chuẩn; gọi _filter_for_onbehalf_payments |
| 5 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment.py:120 | Có | 1/0 | - | - | - | - | This payment was linked to an payment request. You are not allowed to adjust the payment amount to exceed the previously allocated amount !; This payment was linked to an payment request. You are not  | ghi đè chuẩn |
| 6 | hrr4_frm | Tùy chỉnh Xboss | models/account_payment_line.py:17 | Có | 2/3 | description | - | - | - | - | ghi đè chuẩn; gọi _get_trigger_fields_to_synchronize |

### `_get_trigger_fields_to_synchronize`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:874 | Không | - | - | - | - | - | - | - |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:493 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:388 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |
| 4 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:99 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |
| 5 | xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | models/account_payment.py:145 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |

### `_seek_for_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:178 | Không | - | - | - | - | - | - | gọi _get_valid_liquidity_accounts,_get_valid_payment_account_types |
| 2 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:366 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_hr_expense | Tùy chỉnh Xboss | models/account_payment.py:21 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn |
| 4 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:123 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn |
| 5 | hotfix_account_12 | Tùy chỉnh Xboss | models/account_payment.py:7 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:711 | Có | 3/3 | journal_id, move_type | tạo ?; tạo ? | - | - | - | - |
| 2 | xb_account_analytic | Tùy chỉnh Xboss | models/account_payment.py:8 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 3 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:145 | Có | 4/2 | - | tạo ?; tạo ? | - | - | The journal entry %s reached an invalid state relative to its payment. To be consistent, the journal entry must always contains: - one journal item involving the outstanding payment/receipts account.  | ghi đè chuẩn |
| 4 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:174 | Có | 0/2 | line_ids | tạo ? | - | - | - | ghi đè chuẩn |
| 5 | hrr4_frm | Tùy chỉnh Xboss | models/account_payment_line.py:31 | Có | 0/2 | description | tạo ? | - | - | - | ghi đè chuẩn |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:760 | Có | 0/2 | - | - | - | - | - | gọi _synchronize_to_moves |
| 2 | xb_purchase_order_advance | Tùy chỉnh Xboss | models/account_payment.py:38 | Có | 2/2 | - | - | - | - | - | ghi đè chuẩn; gọi _message_track_purchase_order_ids |
| 3 | xb_loan_extend | Tùy chỉnh Xboss | models/account_payment.py:38 | Có | 1/0 | - | - | - | - | Payment %s was created from a bank debit advice. Its currency stays the currency of that advice.; Payment %(p)s was created from a bank debit advice for %(a)s. Change the principal and interest on the | ghi đè chuẩn |
| 4 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:195 | Có | 0/4 | - | - | - | - | - | ghi đè chuẩn |
| 5 | hotfix_xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:38 | Có | 0/4 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_beneficiary_bank_id`
Decorator: `api.depends('payment_type', 'partner_bank_id', 'beneficiary_id', 'is_internal_transfer', 'destination_journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:244 | Không | - | beneficiary_bank_id | - | - | - | - | - |
| 2 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:47 | Có | 1/1 | beneficiary_bank_id | - | - | - | - | - |
| 3 | hotfix_payment_alternative_beneficiary | Tùy chỉnh Xboss | models/account_payment.py:30 | Không | - | beneficiary_bank_id | - | - | - | - | - |
| 4 | hotfix_payment_internal_transfer_direct | Tùy chỉnh Xboss | models/account_payment.py:38 | Có | 1/1 | beneficiary_bank_id | - | - | - | - | - |

### `_compute_beneficiary_id`
Decorator: `api.depends('payment_type', 'partner_id', 'is_internal_transfer', 'destination_journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:237 | Không | - | beneficiary_id | - | - | - | - | - |
| 2 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:36 | Có | 1/1 | beneficiary_id | - | - | - | - | - |
| 3 | hotfix_payment_alternative_beneficiary | Tùy chỉnh Xboss | models/account_payment.py:23 | Không | - | beneficiary_id | - | - | - | - | - |
| 4 | hotfix_payment_internal_transfer_direct | Tùy chỉnh Xboss | models/account_payment.py:27 | Có | 1/1 | beneficiary_id | - | - | - | - | - |

### `_compute_is_allow_get_outstanding`
Decorator: `api.depends('destination_account_id', 'employee_advance_id', 'expense_sheet_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:270 | Không | - | is_allow_get_outstanding | - | - | - | - | - |
| 2 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:103 | Có | 1/1 | is_allow_get_outstanding | - | - | - | - | - |
| 3 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/account_payment.py:49 | Có | 1/1 | is_allow_get_outstanding | - | - | - | - | - |
| 4 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment.py:151 | Có | 1/1 | is_allow_get_outstanding | - | - | - | - | - |

### `_compute_use_payment_lines`
Decorator: `api.depends('is_internal_transfer', 'employee_advance_id', 'expense_sheet_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:62 | Không | - | use_payment_lines | - | - | - | - | - |
| 2 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:65 | Có | 0/1 | - | - | - | - | - | - |
| 3 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/account_payment.py:42 | Có | 0/2 | use_payment_lines | - | - | - | - | - |
| 4 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment.py:144 | Có | 0/2 | use_payment_lines | - | - | - | - | - |

### `_create_paired_internal_transfer_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:932 | Không | - | paired_internal_transfer_payment_id | - | - | - | - | message_post |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:540 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:57 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |
| 4 | hotfix_payment_internal_transfer_direct | Tùy chỉnh Xboss | models/account_payment.py:9 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_prepare_move_line_default_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:287 | Không | - | - | - | - | - | You can't create a new payment without an outstanding payments/receipts account set either on the company or the %s payment method in the %s journal. | gọi _get_counterpart_aml_display_name_list,_get_liquidity_aml_display_name_list |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:424 | Có | 0/6 | is_payment_write_off, payment_counterpart_id, tmp_type | - | - | - | - | ghi đè chuẩn; gọi _convert_payment_amount_to_company |
| 3 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:118 | Có | 2/3 | - | - | - | - | - | ghi đè chuẩn |
| 4 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:103 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |

### `_synchronize_from_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:791 | Không | - | amount, currency_id, destination_account_id, partner_id, partner_type, payment_type | - | - | - | A payment must always belongs to a bank or cash journal.; Journal Entry %s is not valid. In order to proceed, the journal items must include one and only one outstanding payments/receipts account.; Jo | gọi write |
| 2 | hr_expense | Chuẩn Odoo | models/account_payment.py:23 | Có | 1/0 | - | - | - | - | - | - |
| 3 | xb_hr_account | Tùy chỉnh Xboss | models/account_payment.py:40 | Có | 0/3 | partner_type | - | - | - | - | ghi đè chuẩn |
| 4 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:277 | Có | 6/0 | - | - | - | - | - | ghi đè chuẩn; gọi _get_multi_line_payment_domain |

### `action_force_generate_number`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_payment.py:136 | Không | - | name, posted_before | - | - | 1 | - | message_post; gọi write |
| 2 | hotfix_xb_approval_63 | Tùy chỉnh Xboss | models/account_payment.py:45 | Không | - | name, posted_before | - | - | - | - | **ghi đè không super**; message_post; gọi write |
| 3 | hotfix_xb_approval_64 | Tùy chỉnh Xboss | models/account_payment.py:10 | Không | - | posted_before | - | - | 1 | - | **ghi đè không super**; message_post; gọi write |
| 4 | hotfix_xb_approval_65 | Tùy chỉnh Xboss | models/account_payment.py:10 | Không | - | posted_before | - | - | 1 | - | **ghi đè không super**; message_post; gọi write |

### `_get_option_other_liquidity_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:556 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:441 | Có | 0/2 | - | - | - | - | - | - |
| 3 | hotfix_account_18 | Tùy chỉnh Xboss | models/account_payment.py:8 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:995 | Không | - | - | - | - | - | - | - |
| 2 | xb_currency_conversion_diff | Tùy chỉnh Xboss | models/account_payment.py:146 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:163 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:1002 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:167 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment.py:157 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn |

### `check_post_parent_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_parent_account | Tùy chỉnh Xboss | models/account_payment.py:9 | Không | - | - | - | - | - | You cannot post a transaction to a view only account. | - |
| 2 | xb_parent_account | Tùy chỉnh Xboss | models/account_payment.py:10 | Không | - | - | - | - | - | You cannot post a transaction to a view only account. | **ghi đè không super** |
| 3 | hotfix_parent_account_2 | Tùy chỉnh Xboss | models/account_payment.py:9 | Không | - | - | - | - | - | You cannot post a transaction to a view only account. | **ghi đè không super** |

### `_check_disbursement_ready_to_post`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:107 | Không | - | - | - | - | - | Cannot post %(p)s: disbursement %(d)s must be bank-approved before posting. | - |
| 2 | hotfix_xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:11 | Không | - | - | - | - | - | Cannot post %(p)s: disbursement %(d)s must be bank-approved before posting. | **ghi đè không super** |

### `_compute_beneficiary_address`
Decorator: `api.depends('beneficiary_bank_id', 'beneficiary_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_payment.py:19 | Không | - | beneficiary_address | - | - | - | - | - |
| 2 | hotfix_xb_account_reports_5 | Tùy chỉnh Xboss | models/account_payment.py:16 | Không | - | beneficiary_address | - | - | - | - | - |

### `_compute_is_alternative_beneficiary`
Decorator: `api.depends('beneficiary_id', 'partner_id', 'payment_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:229 | Không | - | is_alternative_beneficiary | - | - | - | - | - |
| 2 | hotfix_payment_alternative_beneficiary | Tùy chỉnh Xboss | models/account_payment.py:15 | Không | - | is_alternative_beneficiary | - | - | - | - | - |

### `_compute_partner_id`
Decorator: `api.depends('partner_type', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:505 | Không | - | partner_id | - | - | - | - | - |
| 2 | xb_hr_account | Tùy chỉnh Xboss | models/account_payment.py:11 | Có | 0/1 | partner_id | - | - | 1 | - | ghi đè chuẩn |

### `_convert_payment_amount_to_company`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:413 | Không | - | - | - | - | - | - | - |
| 2 | xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | models/account_payment.py:156 | Có | 4/0 | - | - | - | - | - | gọi _get_manual_currency_rate |

### `_get_aml_default_display_map`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:220 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_account | Tùy chỉnh Xboss | models/account_payment.py:26 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_get_aml_default_display_name_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:228 | Không | - | - | - | - | - | - | gọi _get_aml_default_display_map |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:510 | Có | 0/2 | res.index(data) | - | - | - | - | ghi đè chuẩn |

### `_get_counterpart_aml_display_name_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:275 | Không | - | - | - | - | - | - | gọi _get_aml_default_display_name_list |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:524 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |

### `_get_liquidity_aml_display_name_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:258 | Không | - | - | - | - | - | - | gọi _get_aml_default_display_name_list |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:497 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn |

### `_get_unreconciled_payment_move_lines_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_currency_conversion_diff | Tùy chỉnh Xboss | models/account_payment.py:95 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_onbehalf_payment_currency_conversion_diff | Tùy chỉnh Xboss | models/account_payment.py:18 | Có | 1/2 | - | - | - | - | - | gọi _filter_for_onbehalf_payments |

### `_get_valid_payment_account_types`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:175 | Không | - | - | - | - | - | - | - |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:407 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_mark_linked_disbursements_disbursed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:123 | Không | - | - | - | - | 1 | - | - |
| 2 | hotfix_xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:27 | Không | - | - | - | - | 1 | - | **ghi đè không super** |

### `_prepare_currency_conversion_diff_move_lines_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_currency_conversion_diff | Tùy chỉnh Xboss | models/account_payment.py:47 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_onbehalf_payment_currency_conversion_diff | Tùy chỉnh Xboss | models/account_payment.py:9 | Có | 0/3 | account_id | - | - | - | - | - |

### `_sync_disbursement_from_draft_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:207 | Không | - | - | - | - | 1 | - | - |
| 2 | hotfix_xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:50 | Không | - | - | - | - | 1 | - | **ghi đè không super** |

### `expense_sheet_to_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment.py:56 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_approval_draft_entries | Tùy chỉnh Xboss | models/account_payment.py:8 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_amount_in_disbursement_currency`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:134 | Không | - | - | - | - | - | - | - |

### `_calculate_advance_payment_amount_residual_with_po`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_order_advance | Tùy chỉnh Xboss | models/account_payment.py:87 | Không | - | - | - | - | - | - | - |

### `_check_account_payment_line_ids`
Decorator: `api.constrains('account_payment_line_ids', 'amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:110 | Không | - | - | - | - | - | Payment Amount of the payment %s must be equal to the summary of its lines amount | - |

### `_check_constrains_partner_with_po`
Decorator: `api.constrains('purchase_order_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_order_advance | Tùy chỉnh Xboss | models/account_payment.py:33 | Không | - | - | - | - | - | The partner on payment '%s' and the purchase order should be the same. | - |

### `_check_counterpart_same_expense_request_ids`
Decorator: `api.constrains('counterpart_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment.py:108 | Không | - | - | - | - | - | A payment requisition for this bill is already in process. Please refrain from creating a duplicate payment. | - |

### `_check_disbursement_payment_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:164 | Không | - | - | - | - | - | Cannot post: total Outgoing Payments (%(t)s %(c)s) would exceed disbursement %(d)s amount (%(a)s %(c)s). | gọi _contribution_amount_for_disbursement |

### `_check_manual_currency_rate`
Decorator: `api.constrains('manual_currency_rate')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | models/account_payment.py:102 | Không | - | - | - | - | - | Exchange Rate Field is required , Please fill that.; Exchange Rate Field is not valid, Please fill that with a positive value. | - |

### `_check_onbehalf_payment_onbehalf_distribution`
Decorator: `api.constrains('onbehalf_payment', 'onbehalf_payment_distribution_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:56 | Không | - | - | - | - | - | You checked the On-Behalf Payment option but did not specify a partner of which the payment was made on-behalf. Please specify one. | - |

### `_check_payment_method_line_id`
Decorator: `api.constrains('payment_method_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:689 | Không | - | - | - | - | - | Please define a payment method line on your payment.; The selected payment method is not available for this payment, please select the payment method again. | - |

### `_check_total_onbehalf_distribution`
Decorator: `api.constrains('onbehalf_payment_distribution_ids', 'amount', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:49 | Không | - | - | - | - | - | The total on-behalf payment amount must not be greater than the payment amount. | - |

### `_compute_account_payment_line_ids`
Decorator: `api.onchange('partner_id', 'payment_type', 'suggest_lines', 'currency_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:94 | Không | - | account_payment_line_ids | - | - | - | - | gọi _get_suggest_payment_lines |

### `_compute_amount_available_for_refund`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_payment.py:49 | Không | - | amount_available_for_refund | - | - | 1 | - | - |

### `_compute_amount_company_currency_signed`
Decorator: `api.depends('amount_total_signed', 'payment_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:413 | Không | - | amount_company_currency_signed | - | - | - | - | - |

### `_compute_amount_signed`
Decorator: `api.depends('amount', 'payment_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:419 | Không | - | amount_signed | - | - | - | - | - |

### `_compute_analytic_distribution`
Decorator: `api.depends('employee_advance_id', 'expense_sheet_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment.py:131 | Có | 0/2 | - | - | - | - | - | - |

### `_compute_approval_ref`
Decorator: `api.depends('apa_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment.py:47 | Không | - | approval_ref | - | - | - | - | - |

### `_compute_available_journal_ids`
Decorator: `api.depends('payment_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:478 | Không | - | available_journal_ids | - | - | - | - | - |

### `_compute_available_outstanding_line_ids`
Decorator: `api.depends('payment_type', 'partner_id', 'company_id', 'destination_account_id', 'counterpart_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:312 | Không | - | available_outstanding_line_ids | - | - | - | - | - |

### `_compute_available_partner_bank_ids`
Decorator: `api.depends('partner_id', 'company_id', 'payment_type', 'destination_journal_id', 'is_internal_transfer')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:427 | Không | - | available_partner_bank_ids | - | - | - | - | - |

### `_compute_count_counterpart`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:265 | Không | - | count_counterpart | - | - | - | - | - |

### `_compute_create_onbehalf_payment_write_off`
Decorator: `api.depends('has_valid_onbehalf_payment_distributions', 'onbehalf_account_id', 'destination_account_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:75 | Không | - | create_onbehalf_payment_write_off | - | - | - | - | - |

### `_compute_currency_id`
Decorator: `api.depends('journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:500 | Không | - | currency_id | - | - | - | - | - |

### `_compute_disbursement_code`
Decorator: `api.depends('disbursement_id', 'disbursement_id.name', 'disbursement_id.note_id', 'disbursement_id.note_id.reference_number', 'disbursement_id.note_id.name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:74 | Không | - | disbursement_code | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('move_id.name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:774 | Không | - | - | - | - | - | - | - |

### `_compute_duplicated_ref_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_unique_ref | Tùy chỉnh Xboss | models/account_payment.py:14 | Không | - | display_warning_duplicate_ref, duplicated_bill_ref_ids, duplicated_expense_ref_ids, duplicated_ref_ids | - | - | - | - | - |

### `_compute_has_valid_onbehalf_payment_distributions`
Decorator: `api.depends('onbehalf_payment', 'onbehalf_payment_distribution_ids.amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:70 | Không | - | has_valid_onbehalf_payment_distributions | - | - | - | - | - |

### `_compute_is_disbursement`
Decorator: `api.depends('disbursement_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:32 | Không | - | is_disbursement | - | - | - | - | - |

### `_compute_is_display_manual_currency`
Decorator: `api.depends('currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | models/account_payment.py:111 | Không | - | is_display_manual_currency | - | - | - | - | - |

### `_compute_is_internal_transfer`
Decorator: `api.depends('partner_id', 'journal_id', 'destination_journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:447 | Không | - | is_internal_transfer | - | - | - | - | - |

### `_compute_is_linked_apr`
Decorator: `api.depends('move_id.expense_sheet_id', 'apa_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request | Tùy chỉnh Xboss | models/account_payment.py:10 | Không | - | is_linked_apr | - | - | - | - | - |

### `_compute_loan_disbursement_count`
Decorator: `api.depends('disbursement_id', 'account_payment_line_ids.disbursement_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:40 | Không | - | loan_disbursement_count | - | - | - | - | - |

### `_compute_onbehalf_account_id`
Decorator: `api.depends('onbehalf_payment', 'partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:116 | Không | - | onbehalf_account_id | - | - | - | - | gọi _filter_for_onbehalf_payments |

### `_compute_onbehalf_payback_state`
Decorator: `api.depends('onbehalf_payment', 'onbehalf_payment_distribution_ids.payback_state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:80 | Không | - | onbehalf_payback_state | - | - | - | - | - |

### `_compute_outstanding_account_id`
Decorator: `api.depends('journal_id', 'payment_type', 'payment_method_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:515 | Không | - | outstanding_account_id | - | - | - | - | - |

### `_compute_partner_bank_id`
Decorator: `api.depends('available_partner_bank_ids', 'journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:438 | Không | - | partner_bank_id | - | - | - | - | - |

### `_compute_partner_type`
Decorator: `api.depends('destination_account_id', 'payment_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:294 | Không | - | partner_type | - | - | - | - | - |

### `_compute_payment_amount`
Decorator: `api.depends('counterpart_ids.allocate')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:286 | Không | - | amount | - | - | - | - | - |

### `_compute_payment_method_line_fields`
Decorator: `api.depends('payment_type', 'journal_id', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:470 | Không | - | available_payment_method_line_ids | - | - | - | - | - |

### `_compute_payment_method_line_id`
Decorator: `api.depends('available_payment_method_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:454 | Không | - | payment_method_line_id | - | - | - | - | - |

### `_compute_payment_reference`
Decorator: `api.depends('counterpart_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:278 | Không | - | payment_reference | - | - | - | - | - |

### `_compute_payment_type_line_fields`
Decorator: `api.depends('payment_type', 'journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:341 | Không | - | available_payment_type_line_ids | - | - | - | - | - |

### `_compute_payment_type_line_id`
Decorator: `api.depends('available_payment_type_line_ids', 'is_internal_transfer')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:323 | Không | - | payment_type_line_id | - | - | - | - | ref xb_account.apt_internal_transfer_line |

### `_compute_qr_code`
Decorator: `api.depends('partner_bank_id', 'amount', 'ref', 'currency_id', 'journal_id', 'move_id.state', 'payment_method_line_id', 'payment_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:555 | Không | - | qr_code | - | - | - | - | - |

### `_compute_recipient_payer`
Decorator: `api.depends('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/account_payment.py:13 | Không | - | recipient_payer | - | - | - | - | - |

### `_compute_reconciliation_status`
Decorator: `api.depends('move_id.line_ids.amount_residual', 'move_id.line_ids.amount_residual_currency', 'move_id.line_ids.account_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:367 | Không | - | is_matched, is_reconciled | - | - | - | - | - |

### `_compute_refunds_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_payment.py:92 | Không | - | refunds_count | - | - | - | - | - |

### `_compute_show_require_partner_bank`
Decorator: `api.depends('payment_method_code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:402 | Không | - | require_partner_bank_account, show_partner_bank_account | - | - | - | - | gọi _get_method_codes_needing_bank_account,_get_method_codes_using_bank_account |

### `_compute_stat_buttons_from_reconciliation`
Decorator: `api.depends('move_id.line_ids.matched_debit_ids', 'move_id.line_ids.matched_credit_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:582 | Không | - | reconciled_bill_ids, reconciled_bills_count, reconciled_invoice_ids, reconciled_invoices_count, reconciled_invoices_type, reconciled_statement_line_ids, reconciled_statement_lines_count | - | 2 | - | - | - |

### `_compute_suitable_payment_token_ids`
Decorator: `api.depends('payment_method_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_payment.py:72 | Không | - | suitable_payment_token_ids | - | - | 1 | - | - |

### `_compute_use_electronic_payment_method`
Decorator: `api.depends('payment_method_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_payment.py:85 | Không | - | use_electronic_payment_method | - | - | - | - | - |

### `_contribution_amount_for_disbursement`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:147 | Không | - | - | - | - | - | - | - |

### `_create_payment_transaction`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_payment.py:182 | Không | - | payment_transaction_id | tạo payment.transaction | - | - | A payment transaction with reference %s already exists.; A token is required to create a new payment transaction. | - |

### `_creation_message`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/account_payment.py:39 | Có | 2/0 | - | - | - | - | - | - |

### `_filter_for_onbehalf_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:136 | Không | - | - | - | - | - | - | - |

### `_get_currency_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_currency_rate | Tùy chỉnh Xboss | models/account_payment.py:7 | Không | - | - | - | - | - | - | - |

### `_get_currency_iso4217_name_for_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_payment.py:39 | Không | - | - | - | - | - | - | - |

### `_get_linked_disbursements`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:44 | Không | - | - | - | - | - | - | - |

### `_get_manual_currency_rate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | models/account_payment.py:149 | Không | - | - | - | - | - | - | - |

### `_get_method_codes_needing_bank_account`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:398 | Không | - | - | - | - | - | - | - |

### `_get_method_codes_using_bank_account`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:394 | Không | - | - | - | - | - | - | - |

### `_get_multi_line_payment_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:271 | Không | - | - | - | - | - | - | - |

### `_get_payment_method_codes_to_exclude`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:494 | Không | - | - | - | - | - | - | - |

### `_get_payment_receipt_report_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:959 | Không | - | - | - | - | - | - | - |

### `_get_payment_refund_wizard_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_payment.py:224 | Không | - | - | - | - | - | - | - |

### `_get_payment_transaction_diff`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_currency_conversion_diff | Tùy chỉnh Xboss | models/account_payment.py:10 | Không | - | - | - | - | - | - | - |

### `_get_reconciled_statement_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/account_payment.py:20 | Không | - | - | - | - | - | - | - |

### `_get_seq_no_for_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:550 | Không | - | - | - | - | - | - | - |

### `_get_str_currency_for_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_payment.py:25 | Không | - | - | - | - | - | - | - |

### `_get_str_currency_not_symbol_for_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_payment.py:33 | Không | - | - | - | - | - | - | - |

### `_get_suggest_payment_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:66 | Không | - | - | - | - | - | - | - |

### `_get_valid_liquidity_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:208 | Không | - | - | - | - | - | - | - |

### `_inverse_disbursement_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:85 | Không | - | disbursement_code | - | - | - | - | - |

### `_message_mail_after_hook`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:778 | Có | 1/0 | res_id, res_model | - | - | - | - | - |

### `_message_track_purchase_order_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_order_advance | Tùy chỉnh Xboss | models/account_payment.py:50 | Không | - | - | - | - | - | - | message_post |

### `_must_delete_all_expense_payments`
Decorator: `ondelete(at_uninstall=True)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/account_payment.py:47 | Không | - | - | - | - | - | You cannot delete only some payments linked to an expense report. All payments must be deleted at the same time. | - |

### `_onchange_account_payment_line_ids`
Decorator: `api.onchange('account_payment_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:99 | Không | - | amount | - | - | - | - | - |

### `_onchange_check_manual_currency_rate_active`
Decorator: `api.onchange('currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | models/account_payment.py:116 | Không | - | manual_currency_rate_active | - | - | - | - | - |

### `_onchange_get_outstanding_auto_complete`
Decorator: `api.onchange('outstanding_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:393 | Không | - | counterpart_ids, outstanding_line_id | - | - | - | - | gọi _prepare_counterpart_line |

### `_onchange_journal_date`
Decorator: `api.onchange('posted_before', 'state', 'journal_id', 'date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:678 | Không | - | - | - | - | - | - | - |

### `_onchange_onbehalf_payment`
Decorator: `api.onchange('onbehalf_payment')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_onbehalf_payment | Tùy chỉnh Xboss | models/account_payment.py:93 | Không | - | onbehalf_payment_distribution_ids | - | - | - | - | - |

### `_onchange_partner_id_po`
Decorator: `api.onchange('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_order_advance | Tùy chỉnh Xboss | models/account_payment.py:21 | Không | - | amount, purchase_order_ids | - | - | - | - | - |

### `_onchange_partner_type_with_po`
Decorator: `api.onchange('partner_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_order_advance | Tùy chỉnh Xboss | models/account_payment.py:27 | Không | - | amount, purchase_order_ids | - | - | - | - | - |

### `_onchange_purchase_order_ids`
Decorator: `api.onchange('purchase_order_ids', 'currency_id', 'date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_order_advance | Tùy chỉnh Xboss | models/account_payment.py:12 | Không | - | amount, currency_id, partner_id | - | - | - | - | gọi _calculate_advance_payment_amount_residual_with_po |

### `_onchange_set_payment_token_id`
Decorator: `api.onchange('partner_id', 'payment_method_line_id', 'journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_payment.py:108 | Không | - | payment_token_id | - | - | 1 | - | - |

### `_populate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | populate/account_payment.py:124 | Có | 0/3 | - | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | populate/account_payment.py:27 | Không | - | - | - | - | - | - | gọi _get_method_codes_needing_bank_account |

### `_prepare_counterpart_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:400 | Không | - | allocate | - | - | - | - | - |

### `_prepare_currency_conversion_diff_move_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_currency_conversion_diff | Tùy chỉnh Xboss | models/account_payment.py:72 | Không | - | date | - | - | - | You should configure the 'Currency Conversion Difference Journal' in the accounting settings, to manage automatically the booking of accounting entries related to differences between currency conversi | gọi _prepare_currency_conversion_diff_move_lines_data |

### `_prepare_payment_transaction_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_payment.py:200 | Không | - | - | - | - | - | - | - |

### `_reconcile_employee_advance_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_advance | Tùy chỉnh Xboss | models/account_payment.py:21 | Không | - | - | - | - | - | - | - |

### `_selection_res_reference`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/account_payment.py:32 | Không | - | - | - | - | 1 | - | - |

### `_synchronize_multi_line_from_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:171 | Không | - | account_payment_line_ids, amount, currency_id, move_line_ids, partner_id, partner_type, payment_type | - | - | - | A payment must always belongs to a bank or cash journal.; The journal entry %s reached an invalid state relative to its payment. To be consistent, the journal entry must always have only one journal i | gọi _seek_for_lines,write |

### `_synchronize_multi_line_to_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:293 | Không | - | currency_id, line_ids, partner_bank_id, partner_id | - | - | - | The journal entry %s reached an invalid state relative to its payment. To be consistent, the journal entry must always contains: - one journal item involving the outstanding payment/receipts account.  | gọi _get_trigger_fields_to_synchronize,_prepare_move_line_default_vals,_seek_for_lines |

### `_uses_loan_advice_split`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/account_payment.py:34 | Không | - | - | - | - | - | - | gọi _xb_loan_advice_line |

### `_validate_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:392 | Không | - | - | - | - | - | - | - |

### `_xb_disbursement_notes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/account_payment.py:74 | Không | - | - | - | - | 1 | - | - |

### `_xb_loan_advice_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/account_payment.py:24 | Không | - | - | - | - | 1 | - | - |

### `_xb_remember_note_loan_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_loan_extend | Tùy chỉnh Xboss | models/account_payment.py:64 | Không | - | - | - | - | - | - | - |

### `action_get_outstanding_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:381 | Không | - | counterpart_ids | - | - | - | - | gọi _prepare_counterpart_line |

### `action_open_destination_journal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:1092 | Không | - | - | - | - | - | - | - |

### `action_open_expense_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/account_payment.py:11 | Không | - | - | - | - | - | - | mở hr.expense.sheet |

### `action_refund_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_payment.py:152 | Không | - | - | - | - | - | - | mở payment.refund.wizard |

### `action_view_loan_disbursements`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/account_payment.py:51 | Không | - | res_id, views | - | - | - | - | gọi _get_linked_disbursements |

### `action_view_refunds`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_payment.py:162 | Không | - | - | - | - | - | - | - |

### `action_view_transfer_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_base | Tùy chỉnh Xboss | models/account_payment.py:7 | Không | - | - | - | - | - | - | ref account.view_move_form |

### `button_open_bills`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:1030 | Không | - | domain, res_id, view_mode | - | - | - | - | - |

### `button_open_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:1006 | Không | - | domain, res_id, view_mode | - | - | - | - | - |

### `button_open_journal_entry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:1078 | Không | - | - | - | - | - | - | mở account.move |

### `button_open_statement_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:1054 | Không | - | domain, res_id, view_mode | - | - | - | - | - |

### `button_request_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:999 | Không | - | - | - | - | - | - | - |

### `check_currency_id`
Decorator: `api.onchange('manual_currency_rate_active', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | models/account_payment.py:121 | Không | - | manual_currency_rate_active | - | - | - | Company currency and Payment currency same, You can not add manual Exchange rate for same currency. | - |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_currency_rate | Tùy chỉnh Xboss | models/account_payment.py:34 | Có | 0/2 | - | - | - | - | - | - |

### `copy_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_payment.py:543 | Có | 0/2 | payment_reference | - | - | - | - | - |

### `custom_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_payment.py:130 | Có | 0/2 | - | - | - | - | - | gọi _fillpdf_get_document_values |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_manual_currency_exchange_rate | Tùy chỉnh Xboss | models/account_payment.py:129 | Có | 0/5 | - | - | - | - | - | - |

### `mark_as_sent`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:976 | Không | - | is_move_sent | - | - | - | - | gọi write |

### `new`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:703 | Có | 0/2 | - | - | - | - | - | - |

### `open_duplicated_ref_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_unique_ref | Tùy chỉnh Xboss | models/account_payment.py:42 | Không | - | - | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:766 | Có | 1/2 | - | - | - | - | - | - |

### `unmark_as_sent`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_payment.py:979 | Không | - | is_move_sent | - | - | - | - | gọi write |

### `update_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_payment | Tùy chỉnh Xboss | models/account_payment.py:417 | Không | - | analytic_distribution | - | - | - | - | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_account | models/account_payment.py:189 | `AccountPaymentBase` | `_get_valid_liquidity_accounts` | `_get_valid_liquidity_accounts` | account.payment |
| xb_account | models/account_payment.py:190 | `AccountPaymentBase` | `_synchronize_to_moves` | `_synchronize_to_moves` | account.payment |
| xb_account | models/account_payment.py:191 | `AccountPaymentBase` | `_synchronize_from_moves` | `_synchronize_from_moves` | account.payment |
| xb_hr_expense | models/account_payment.py:15 | `AccountPaymentBase` | `_synchronize_to_moves` | `_synchronize_to_moves` | account.payment |
| xb_manual_currency_exchange_rate | models/account_payment.py:90 | `AccountPaymentBase` | `_prepare_move_line_default_vals` | `_prepare_move_line_default_vals` | account.payment |
| cc1_frm | models/account_payment.py:36 | `AccountPayment` | `_seek_for_lines` | `_seek_for_lines` | account.payment |
| xb_hr_expense_employee_advance_request | models/account_payment.py:25 | `AccountPaymentOrigin` | `_must_delete_all_expense_payments` | `_must_delete_all_expense_payments` | account.payment |
| xb_hr_expense_employee_advance_request | models/account_payment.py:26 | `AccountPaymentOrigin` | `_synchronize_from_moves` | `_synchronize_from_moves` | account.payment |
| hotfix_approval_draft_entries | models/account_payment_request.py:26 | `AccountPayment` | `action_post` | `action_post` | account.payment |
| hotfix_xb_account_approval_loan | models/account_payment.py:92 | `BaseAccountPayment` | `action_post` | `action_post` | account.payment |
| cc1_approval | models/account_payment.py:18 | `AccountPayment` | `_compute_partner_id` | `_compute_partner_id` | account.payment |
| hotfix_xb_approval_63 | models/account_payment.py:38 | `PaymentOrigin` | `action_post` | `action_post` | account.payment |
| hotfix_xb_approval_63 | models/account_payment.py:39 | `PaymentOrigin` | `_compute_analytic_distribution` | `_compute_analytic_distribution` | account.payment |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_account_all_payments | Payments | tree,kanban,form,graph,activity | - | - | account |
| action_account_payments | Customer Payments | tree,kanban,form,graph,activity | - | {                 'default_payment_type': 'inbound',                 'default_partner_type': 'customer',                 'search_default_inbound_filter': 1,                 'default_move_journal_types | account |
| action_account_payments_payable | Vendor Payments | tree,kanban,form,graph,activity | - | {                 'default_payment_type': 'outbound',                 'default_partner_type': 'supplier',                 'search_default_outbound_filter': 1,                 'default_move_journal_typ | account |
| action_account_payments_transfer | Internal Transfers | tree,kanban,form,graph | [] | {'default_payment_type': 'outbound', 'search_default_transfers_filter': 1, 'display_account_trust': True} | account |
| account_payments_employee_receivables | Receivables Payments | tree,kanban,form,graph | - | {             'default_payment_type': 'inbound',             'default_partner_type': 'employee',             'search_default_employee_inbound_filter': 1,             'default_move_journal_types': ('ba | xb_hr_account |
| account_payments_employee_payables | Payables Payments | tree,kanban,form,graph | - | {             'default_payment_type': 'outbound',             'default_partner_type': 'employee',             'search_default_employee_outbound_filter': 1,             'default_move_journal_types': (' | xb_hr_account |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_account_payments_receivable | Payments | - | - | account |
| menu_action_account_payments_payable | Payments | - | - | account |
| account.menu_action_account_payments_receivable | Incoming Payments | menu_finance_payment | - | xb_account |
| account.menu_action_account_payments_payable | Outgoing Payments | menu_finance_payment | - | xb_account |
| menu_action_account_payments_transfer | Internal Transfers | menu_finance_payment | - | xb_account |
| account_payments_employee_receivables_menu | - | menu_finance_employee_root | - | xb_hr_account |
| account_payments_employee_payables_menu | - | menu_finance_employee_root | - | xb_hr_account |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_payment_receipt | Payment Receipt | qweb-pdf | account.report_payment_receipt | - | account |
| act_report_account_payment | Payment Receipt (Template 01-TT/02-TT) | qweb-pdf | l10n_vn_xb.report_account_payment | l10n_vn_xb.report_paperformat_template_paperformat_portrait | l10n_vn_xb |
| action_print_unc_dungchung_a5_template_pdf | UNC chung (BIDV, SHB, VCB, VTB) (A5) | fillpdf | unc_dungchung_a5_template_pdf | - | xb_account_reports |
| action_print_unc_agribank_a4_template_pdf | UNC - Agribank (A4) | fillpdf | unc_agribank_a4_template_pdf | - | xb_account_reports |
| action_print_unc_bidv_a5_template_pdf | UNC - BIDV (A5) | fillpdf | unc_bidv_a5_template_pdf | - | xb_account_reports |
| action_print_unc_bv_bank_a5_template_pdf | UNC - BVBank (A5) | fillpdf | unc_bv_bank_a5_template_pdf | - | xb_account_reports |
| action_print_unc_mb_bank_a5_template_pdf | UNC - MB Bank (A5) | fillpdf | unc_mb_bank_a5_template_pdf | - | xb_account_reports |
| action_print_unc_mbv_a5_template_pdf | UNC - MBV (A5) | fillpdf | unc_mbv_a5_template_pdf | - | xb_account_reports |
| action_print_unc_nam_a_bank_a4_template_pdf | UNC - Nam A Bank (A4) | fillpdf | unc_nam_a_bank_a4_template_pdf | - | xb_account_reports |
| action_print_unc_ocb_a5_template_pdf | UNC - OCB (A5) | fillpdf | unc_ocb_a5_template_pdf | - | xb_account_reports |
| action_print_unc_pg_bank_a5_template_pdf | UNC - PGBank (A5) | fillpdf | unc_pg_bank_a5_template_pdf | - | xb_account_reports |
| action_print_unc_sacombank_a4_template_pdf | UNC - Sacombank (A4) | fillpdf | unc_sacombank_a4_template_pdf | - | xb_account_reports |
| action_print_unc_shb_a5_template_pdf | UNC - SHB (A5) | fillpdf | unc_shb_a5_template_pdf | - | xb_account_reports |
| action_print_unc_techcombank_a5_template_pdf | UNC - Techcombank (A5) | fillpdf | unc_techcombank_a5_template_pdf | - | xb_account_reports |
| action_print_unc_tpbank_a5_template_pdf | UNC - TPBank (A5) | fillpdf | unc_tpbank_a5_template_pdf | - | xb_account_reports |
| action_print_unc_vcb_a5_template_pdf | UNC - Vietcombank (A5) | fillpdf | unc_vcb_a5_template_pdf | - | xb_account_reports |
| action_print_unc_vietinbank_a5_template_pdf | UNC - Vietinbank (A5) | fillpdf | unc_vietinbank_a5_template_pdf | - | xb_account_reports |
| action_print_unc_vib_a4_template_pdf | UNC - VIB (A4) | fillpdf | unc_vib_a4_template_pdf | - | xb_account_reports |
| action_print_unc_vp_bank_a5_template_pdf | UNC - VPBank (A5) | fillpdf | unc_vp_bank_a5_template_pdf | - | xb_account_reports |
| action_print_unc_ivb_a4_template_pdf | UNC - Indovina (A4) | fillpdf | unc_ivb_a4_template_pdf | - | xb_account_reports |
| action_print_unc_ncb_a5_template_pdf | UNC - NCB (A5) | fillpdf | unc_ncb_a5_template_pdf | - | xb_account_reports |
| report_phieu_chi_pdf | Phiếu Chi | controller | cc1_frm.phieu_chi_payment | - | cc1_frm |
| report_phieu_thu_pdf | Phiếu Thu | controller | cc1_frm.phieu_thu_payment | - | cc1_frm |

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_account_confirm_payments | Post Payments | code | account.model_account_payment | account |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| mail_template_data_payment_receipt | Payment: Payment Receipt | {{ object.company_id.name }} Payment Receipt (Ref {{ object.name or 'n/a' }}) | - | {{ object.partner_id.id }} | account |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| account_payment_comp_rule | Account payment company rule | [('company_id', 'in', company_ids)] | - | - | account |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_readonly` | R--- | account |
| `account.group_account_invoice` | RWCD | account |
| `sales_team.group_sale_salesman` | R--- | sh_register_payment_so_po |
| `purchase.group_purchase_user` | R--- | sh_register_payment_so_po |
| `re_loan.group_loan_user` | R--- | xb_account_approval_loan |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `sales_team.group_sale_salesman` | User: Own Documents Only | base.group_user |
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_invoice` | Billing | base.group_user |
| `purchase.group_purchase_user` | User | base.group_user |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_invoice` | - | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hotfix_account_18/models/account_payment.py:8 _get_option_other_liquidity_accounts | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_parent_account/models/account_payment.py:10 check_post_parent_account | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_parent_account_2/models/account_payment.py:9 check_post_parent_account | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_63/models/account_payment.py:45 action_force_generate_number | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_64/models/account_payment.py:10 action_force_generate_number | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_65/models/account_payment.py:10 action_force_generate_number | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_approval_draft_entries/models/account_payment.py:8 expense_sheet_to_reconcile | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_account_approval_loan/models/account_payment.py:11 _check_disbursement_ready_to_post | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_account_approval_loan/models/account_payment.py:27 _mark_linked_disbursements_disbursed | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_account_approval_loan/models/account_payment.py:50 _sync_disbursement_from_draft_payment | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | xb_account/models/account_payment.py:189 | Gán thay hàm AccountPaymentBase._get_valid_liquidity_accounts = _get_valid_liquidity_accounts: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_account/models/account_payment.py:190 | Gán thay hàm AccountPaymentBase._synchronize_to_moves = _synchronize_to_moves: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_account/models/account_payment.py:191 | Gán thay hàm AccountPaymentBase._synchronize_from_moves = _synchronize_from_moves: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_expense/models/account_payment.py:15 | Gán thay hàm AccountPaymentBase._synchronize_to_moves = _synchronize_to_moves: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_manual_currency_exchange_rate/models/account_payment.py:90 | Gán thay hàm AccountPaymentBase._prepare_move_line_default_vals = _prepare_move_line_default_vals: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | cc1_frm/models/account_payment.py:36 | Gán thay hàm AccountPayment._seek_for_lines = _seek_for_lines: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_expense_employee_advance_request/models/account_payment.py:25 | Gán thay hàm AccountPaymentOrigin._must_delete_all_expense_payments = _must_delete_all_expense_payments: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_expense_employee_advance_request/models/account_payment.py:26 | Gán thay hàm AccountPaymentOrigin._synchronize_from_moves = _synchronize_from_moves: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_approval_draft_entries/models/account_payment_request.py:26 | Gán thay hàm AccountPayment.action_post = action_post: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_xb_account_approval_loan/models/account_payment.py:92 | Gán thay hàm BaseAccountPayment.action_post = action_post: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | cc1_approval/models/account_payment.py:18 | Gán thay hàm AccountPayment._compute_partner_id = _compute_partner_id: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_xb_approval_63/models/account_payment.py:38 | Gán thay hàm PaymentOrigin.action_post = action_post: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_xb_approval_63/models/account_payment.py:39 | Gán thay hàm PaymentOrigin._compute_analytic_distribution = _compute_analytic_distribution: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | xb_hr_account/models/account_payment.py:11 _compute_partner_id | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_parent_account/models/account_payment.py:14 action_post | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_parent_account/models/account_payment.py:15 action_post | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_parent_account_2/models/account_payment.py:14 action_post | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_foreign_trade_import/models/account_payment.py:7 action_post | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_account_base/models/account_payment.py:7 action_view_transfer_moves | Tham chiếu cứng: account.view_move_form |
| env_ref | Trung bình | xb_account/models/account_payment.py:323 _compute_payment_type_line_id | Tham chiếu cứng: xb_account.apt_internal_transfer_line |
| sudo | Trung bình | xb_account_reports/models/account_payment.py:136 action_force_generate_number | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_approval_64/models/account_payment.py:10 action_force_generate_number | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_approval_65/models/account_payment.py:10 action_force_generate_number | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_loan_extend/models/account_payment.py:24 _xb_loan_advice_line | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_loan_extend/models/account_payment.py:74 _xb_disbursement_notes | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/account_payment.py:32 _selection_res_reference | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_approval_loan/models/account_payment.py:123 _mark_linked_disbursements_disbursed | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_account_approval_loan/models/account_payment.py:27 _mark_linked_disbursements_disbursed | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_approval_loan/models/account_payment.py:207 _sync_disbursement_from_draft_payment | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_account_approval_loan/models/account_payment.py:50 _sync_disbursement_from_draft_payment | Chạy quyền hệ thống (1 chỗ) |
| stacked_overrides | Trung bình | _seek_for_lines | 4 module Xboss lần lượt ghi đè hàm này (xb_account_payment, xb_hr_expense, xb_account_onbehalf_payment, hotfix_account_12); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _compute_destination_account_id | 6 module Xboss lần lượt ghi đè hàm này (xb_account, xb_hr_account, xb_account_payment, xb_hr_expense_employee_advance_request, hotfix_payment_internal_transfer_direct, hotfix_xb_approval_42); chỉ bản  |
| stacked_overrides | Trung bình | create | 4 module Xboss lần lượt ghi đè hàm này (xb_account_analytic, xb_account_payment, xb_account_onbehalf_payment, hrr4_frm); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | write | 4 module Xboss lần lượt ghi đè hàm này (xb_purchase_order_advance, xb_loan_extend, xb_account_approval_loan, hotfix_xb_account_approval_loan); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _get_trigger_fields_to_synchronize | 4 module Xboss lần lượt ghi đè hàm này (xb_account, xb_account_payment, xb_account_onbehalf_payment, xb_manual_currency_exchange_rate); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _synchronize_to_moves | 4 module Xboss lần lượt ghi đè hàm này (xb_account_payment, xb_account_onbehalf_payment, xb_hr_expense_employee_advance_request, hrr4_frm); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | action_post | 15 module Xboss lần lượt ghi đè hàm này (xb_account, xb_currency_conversion_diff, xb_hr_account, xb_account_lock_date, xb_account_payment, cc1_parent_account...); chỉ bản cuối và các tầng nó gọi super |
| stacked_overrides | Trung bình | _compute_beneficiary_id | 4 module Xboss lần lượt ghi đè hàm này (xb_account, xb_account_payment, hotfix_payment_alternative_beneficiary, hotfix_payment_internal_transfer_direct); chỉ bản cuối và các tầng nó gọi super mới có h |
| stacked_overrides | Trung bình | _compute_beneficiary_bank_id | 4 module Xboss lần lượt ghi đè hàm này (xb_account, xb_account_payment, hotfix_payment_alternative_beneficiary, hotfix_payment_internal_transfer_direct); chỉ bản cuối và các tầng nó gọi super mới có h |
| stacked_overrides | Trung bình | _compute_is_allow_get_outstanding | 4 module Xboss lần lượt ghi đè hàm này (xb_account, xb_account_payment, xb_hr_employee_advance, xb_hr_expense_employee_advance_request); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _compute_use_payment_lines | 4 module Xboss lần lượt ghi đè hàm này (xb_account_payment, xb_account_onbehalf_payment, xb_hr_employee_advance, xb_hr_expense_employee_advance_request); chỉ bản cuối và các tầng nó gọi super mới có h |
| stacked_overrides | Trung bình | _fillpdf_get_document_values | 9 module Xboss lần lượt ghi đè hàm này (xb_account_reports, hotfix_xb_account_reports_10, hotfix_xb_account_reports_2, hotfix_xb_account_reports_4, hotfix_xb_account_reports_5, hotfix_xb_account_repor |
| stacked_overrides | Trung bình | action_force_generate_number | 4 module Xboss lần lượt ghi đè hàm này (xb_account_reports, hotfix_xb_approval_63, hotfix_xb_approval_64, hotfix_xb_approval_65); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| todo_debug | Thấp | xb_account_onbehalf_payment/models/account_payment.py:167 action_draft | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_account_payment/models/account_payment.py:26 | Trường suggest_lines không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/account_payment.py:7 | Trường loan_borrow_order_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_loan_management/models/account_payment.py:8 | Trường loan_lend_order_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition/models/account_payment.py:7 | Trường requisition_id không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_register_payment_so_po/models/payment.py:9 | Trường sale_id không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_register_payment_so_po/models/payment.py:10 | Trường purchase_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_onbehalf_payment/models/account_payment.py:26 | Trường onbehalf_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_onbehalf_payment/models/account_payment.py:36 | Trường create_onbehalf_payment_write_off không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_employee_advance/models/account_payment.py:8 | Trường employee_advance_reconcile_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance/models/account_payment.py:7 | Trường expense_payment_mode không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/account_payment.py:38 | Trường is_request_ready không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/account_payment.py:40 | Trường allocation_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/account_payment.py:42 | Trường apa_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_workflow_request/models/account_payment.py:7 | Trường is_linked_apr không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_unique_ref/models/account_payment.py:12 | Trường force_pass_unique_ref không có trên view nào đã quét |
| overrides_core | Thông tin | xb_account/models/account_payment.py:407 _get_valid_payment_account_types | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_payment/models/account_payment.py:366 _seek_for_lines | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/account_payment.py:21 _seek_for_lines | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_onbehalf_payment/models/account_payment.py:123 _seek_for_lines | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_account_12/models/account_payment.py:7 _seek_for_lines | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_account/models/account_payment.py:26 _get_aml_default_display_map | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_payment.py:510 _get_aml_default_display_name_list | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_payment.py:497 _get_liquidity_aml_display_name_list | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_payment.py:524 _get_counterpart_aml_display_name_list | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_payment.py:424 _prepare_move_line_default_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_payment/models/account_payment.py:118 _prepare_move_line_default_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_onbehalf_payment/models/account_payment.py:103 _prepare_move_line_default_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_account/models/account_payment.py:11 _compute_partner_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_payment.py:353 _compute_destination_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_account/models/account_payment.py:17 _compute_destination_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_payment/models/account_payment.py:426 _compute_destination_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/account_payment.py:166 _compute_destination_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_payment_internal_transfer_direct/models/account_payment.py:15 _compute_destination_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_approval_42/models/account_payment.py:7 _compute_destination_account_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_analytic/models/account_payment.py:8 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_payment/models/account_payment.py:145 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_onbehalf_payment/models/account_payment.py:174 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hrr4_frm/models/account_payment_line.py:31 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_order_advance/models/account_payment.py:38 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_loan_extend/models/account_payment.py:38 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_approval_loan/models/account_payment.py:195 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_account_approval_loan/models/account_payment.py:38 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_account/models/account_payment.py:40 _synchronize_from_moves | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_payment/models/account_payment.py:277 _synchronize_from_moves | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_payment.py:493 _get_trigger_fields_to_synchronize | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_payment/models/account_payment.py:388 _get_trigger_fields_to_synchronize | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_onbehalf_payment/models/account_payment.py:99 _get_trigger_fields_to_synchronize | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_manual_currency_exchange_rate/models/account_payment.py:145 _get_trigger_fields_to_synchronize | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_payment/models/account_payment.py:349 _synchronize_to_moves | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_onbehalf_payment/models/account_payment.py:139 _synchronize_to_moves | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/account_payment.py:120 _synchronize_to_moves | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hrr4_frm/models/account_payment_line.py:17 _synchronize_to_moves | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_payment.py:540 _create_paired_internal_transfer_payment | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_payment/models/account_payment.py:57 _create_paired_internal_transfer_payment | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_payment_internal_transfer_direct/models/account_payment.py:9 _create_paired_internal_transfer_payment | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_payment.py:366 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_currency_conversion_diff/models/account_payment.py:107 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_account/models/account_payment.py:34 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_lock_date/models/account_payment.py:8 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_payment/models/account_payment.py:399 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_parent_account/models/account_payment.py:14 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_onbehalf_payment/models/account_payment.py:157 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_employee_advance/models/account_payment.py:10 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_loan_extend/models/account_payment.py:59 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_parent_account/models/account_payment.py:15 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_parent_account_2/models/account_payment.py:14 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade_import/models/account_payment.py:7 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/account_payment.py:89 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_approval_loan/models/account_payment.py:93 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_unique_ref/models/account_payment.py:57 action_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_currency_conversion_diff/models/account_payment.py:146 action_cancel | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_onbehalf_payment/models/account_payment.py:163 action_cancel | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_onbehalf_payment/models/account_payment.py:167 action_draft | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/account_payment.py:157 action_draft | Ghi đè hàm chuẩn Odoo |

## Cần xác nhận kỹ thuật

- Module trùng tên trong source (bản Xboss được chọn nếu có): {"base_view_inheritance_extension": ["/Users/macmini/Documents/Code/xboss-odoo/pms-scm-frm/base_view_inheritance_extension", "/Users/macmini/Documents/Code/xboss-odoo/xboss/core/base_view_inheritance_extension"]}
- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: re_loan, re_loan_account, re_loan_dossier

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Confirm

- Điểm vào: Confirm (hàm action_post)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account (models/account_payment.py:982), Chuẩn Odoo, không gọi super
  2. account_payment (models/account_payment.py:123), Chuẩn Odoo, gọi super
  3. xb_account (models/account_payment.py:366), Tùy chỉnh Xboss, gọi super
  4. xb_currency_conversion_diff (models/account_payment.py:107), Tùy chỉnh Xboss, gọi super
  5. xb_hr_account (models/account_payment.py:34), Tùy chỉnh Xboss, gọi super
  6. xb_account_lock_date (models/account_payment.py:8), Tùy chỉnh Xboss, gọi super
  7. xb_account_payment (models/account_payment.py:399), Tùy chỉnh Xboss, gọi super
  8. cc1_parent_account (models/account_payment.py:14), Tùy chỉnh Xboss, gọi super
  9. xb_account_onbehalf_payment (models/account_payment.py:157), Tùy chỉnh Xboss, gọi super
  10. xb_hr_employee_advance (models/account_payment.py:10), Tùy chỉnh Xboss, gọi super
  11. xb_loan_extend (models/account_payment.py:59), Tùy chỉnh Xboss, gọi super
  12. xb_parent_account (models/account_payment.py:15), Tùy chỉnh Xboss, gọi super
  13. hotfix_parent_account_2 (models/account_payment.py:14), Tùy chỉnh Xboss, gọi super
  14. xb_foreign_trade_import (models/account_payment.py:7), Tùy chỉnh Xboss, gọi super
  15. xb_hr_expense_employee_advance_request (models/account_payment.py:89), Tùy chỉnh Xboss, gọi super
  16. xb_account_approval_loan (models/account_payment.py:93), Tùy chỉnh Xboss, gọi super
  17. xb_account_unique_ref (models/account_payment.py:57), Tùy chỉnh Xboss, gọi super
- Trường được gán: employee_id
- Tạo bản ghi: account.move
- Báo lỗi: To record payments with %s, the recipient bank account must be manually validated. You should go on the partner bank account in order to validate it.; Internal Transfer must partner is company and vice versa.; Reference have been delete ! Please choose other reference to pay !; You cannot post a payment with both payment lines and counterparty lines. Remove the lines in payment lines or counterparty lines before posting.; The Bill Reference must be unique within the current fiscal year. Please verify it before posting.
- Hàm phụ được gọi: _get_unreconciled_payment_move_lines_domain; check_post_parent_account; _reconcile_employee_advance_reconcile; expense_sheet_to_reconcile; _check_disbursement_payment_amount; _check_disbursement_ready_to_post
- Chạy quyền hệ thống (sudo) ở: account_payment:123, cc1_parent_account:14, xb_parent_account:15, hotfix_parent_account_2:14, xb_foreign_trade_import:7
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Generate Number

- Điểm vào: Generate Number (hàm action_force_generate_number)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_reports (models/account_payment.py:136), Tùy chỉnh Xboss, không gọi super
  2. hotfix_xb_approval_63 (models/account_payment.py:45), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
  3. hotfix_xb_approval_64 (models/account_payment.py:10), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
  4. hotfix_xb_approval_65 (models/account_payment.py:10), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
- Tác động phụ: message_post
- Hàm phụ được gọi: write
- Chạy quyền hệ thống (sudo) ở: xb_account_reports:136, hotfix_xb_approval_64:10, hotfix_xb_approval_65:10
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Reset To Draft

- Điểm vào: Reset To Draft (hàm action_draft)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account (models/account_payment.py:1002), Chuẩn Odoo, không gọi super
  2. xb_account_onbehalf_payment (models/account_payment.py:167), Tùy chỉnh Xboss, gọi super
  3. xb_hr_expense_employee_advance_request (models/account_payment.py:157), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm action_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account (models/account_payment.py:995), Chuẩn Odoo, không gọi super
  2. xb_currency_conversion_diff (models/account_payment.py:146), Tùy chỉnh Xboss, gọi super
  3. xb_account_onbehalf_payment (models/account_payment.py:163), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account (models/account_payment.py:711), Chuẩn Odoo, gọi super
  2. xb_account_analytic (models/account_payment.py:8), Tùy chỉnh Xboss, gọi super
  3. xb_account_payment (models/account_payment.py:145), Tùy chỉnh Xboss, gọi super
  4. xb_account_onbehalf_payment (models/account_payment.py:174), Tùy chỉnh Xboss, gọi super
  5. hrr4_frm (models/account_payment_line.py:31), Tùy chỉnh Xboss, gọi super
- Báo lỗi: The journal entry %s reached an invalid state relative to its payment.
To be consistent, the journal entry must always contains:
- one journal item involving the outstanding payment/receipts account.
- one or more journal items involving a receivable/payable account.

- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Get Outstanding

- Điểm vào: Get Outstanding (hàm action_get_outstanding_entries)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account (models/account_payment.py:381), Tùy chỉnh Xboss, không gọi super
- Trường được gán: counterpart_ids
- Hàm phụ được gọi: _prepare_counterpart_line
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### one of those bills

- Điểm vào: one of those bills (hàm open_duplicated_ref_view)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_unique_ref (models/account_payment.py:42), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Transfers

- Điểm vào: Transfers (hàm action_view_transfer_moves)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_base (models/account_payment.py:7), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
