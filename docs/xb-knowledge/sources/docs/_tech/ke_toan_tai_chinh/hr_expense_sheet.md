# Hồ sơ kỹ thuật: `hr.expense.sheet`

Mô tả: Expense Report  
Loại: model  
Kế thừa: `mail.thread.main.attachment`, `mail.activity.mixin`, `attachment.download.mixin`, `analytic.mixin`, `expense.request.mixin`, `workflow.mixin`, `cc1.approval.report.mixin`  
Thuộc tính: _description=Expense Report, _order=accounting_date desc, id desc, _check_company_auto=True

## Số liệu

- Trường: 130 (Xboss 96, chuẩn bị sửa 13)
- Hàm: 285 (ghi đè hàm chuẩn 19, ghi đè không gọi super 37)
- Nút: 61 (Xboss 49); báo cáo 5; cron 0; record rule 7
- Phát hiện: {'Cao': 67, 'Trung bình': 69, 'Thấp': 17, 'Thông tin': 34}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_expense | Chuẩn Odoo | define | models/hr_expense_sheet.py:8 |
| xb_business_trip_management | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| xb_hr_expense | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:49 |
| cc1_parent_account | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:5 |
| hotfix_xb_approval_62 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:6 |
| hotfix_xb_hr_expense | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| sale_expense | Chuẩn Odoo | extend | models/hr_expense_sheet.py:9 |
| xb_hr_expense_analytic | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:6 |
| xb_hr_expense_employee_advance | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| xb_hr_expense_payroll | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:5 |
| xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:102 |
| cc1_approval_report | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:5 |
| hotfix_approval_apr_receivable | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| hotfix_xb_approval_10 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:5 |
| hotfix_xb_approval_13 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:5 |
| hotfix_xb_approval_17 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:6 |
| hotfix_xb_approval_23 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| hotfix_xb_approval_24 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:6 |
| hotfix_xb_approval_25 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:6 |
| hotfix_xb_approval_33 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| hotfix_xb_hr_expense_employee_advance_request_3 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:3 |
| hotfix_xb_hr_expense_employee_advance_request_4 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:6 |
| xb_account_description | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| xb_hr_expense_advance_opening | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:8 |
| hotfix_xb_approval_2 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:6 |
| hotfix_xb_approval_payment_state | Tùy chỉnh Xboss | extend | models/hr_expense_sheet_new.py:4 |
| xb_approval_project | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| xb_hr_expense_payment_widget | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:8 |
| xb_purchase_requisition_request | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:7 |
| xb_workflow_attachment_watermark | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| hotfix_approval_payment_widget | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| hotfix_approval_payment_widget_10 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:6 |
| hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:30 |
| hotfix_approval_payment_widget_4 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| hotfix_approval_payment_widget_5 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| hotfix_approval_payment_widget_6 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| hotfix_approval_payment_widget_8 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:6 |
| hotfix_approval_payment_widget_9 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:6 |
| hotfix_xb_approval_19 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| hotfix_xb_approval_22 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:5 |
| hotfix_xb_approval_60 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| xb_account_approval_loan | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:5 |
| xb_hr_expense_compute_price | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:9 |
| hotfix_approval_payment_widget_3 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:6 |
| hotfix_approval_payment_widget_7 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| hotfix_xb_approval_26 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:5 |
| hotfix_xb_approval_30 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:5 |
| xb_mpr_employee_advance | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:5 |
| xb_subcontractor_contract_advance_payment_request | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:6 |
| cc1_approval | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:39 |
| hotfix_xb_approval_29 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:6 |
| hotfix_xb_workflow_attachment_watermark_2 | Tùy chỉnh Xboss | extend | models/enable_watermark.py:19 |
| hotfix_approval_support_change_data | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:3 |
| hotfix_xb_approval_35 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| hotfix_xb_approval_42 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:22 |
| hotfix_xb_approval_44 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:9 |
| hotfix_xb_approval_46 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:9 |
| hotfix_xb_approval_58 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:6 |
| hotfix_xb_hr_expense_advance_opening_2 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:5 |
| xb_account_adjust | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:6 |
| cc1_joint_venture_agreement | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:10 |
| hotfix_xb_approval_36 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:7 |
| hotfix_xb_hr_expense_emp_adv_request_2 | Tùy chỉnh Xboss | extend | model/hr_expense_sheet.py:4 |
| xb_account_unique_ref | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:6 |
| hotfix_jva_1 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:190 |
| hotfix_xb_approval_37 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:8 |
| hotfix_xb_approval_49 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:5 |
| hotfix_xb_approval_50 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:9 |
| hotfix_xb_approval_52 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:5 |
| hotfix_xb_approval_53 | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:7 |
| hrr4_approval | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:4 |
| xb_account_approval_invoice_auto_fetch | Tùy chỉnh Xboss | extend | models/hr_expense_sheet.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Expense Report Summary | `name` | Char | Chuẩn Odoo | True | - | - | - | - | hr_expense:54 | - |
| Expense Lines | `expense_line_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.expense | hr_expense:55 | - |
| Number of Expenses | `nb_expense` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_nb_expense` | - | hr_expense:60 | - |
| Status | `state` | Selection | Chuẩn Odoo | True | True | draft | compute `_compute_state` (lưu) | `draft` = To Submit; `submit` = Submitted; `approve` = Approved; `post` = Posted; `done` = Done; `cancel` = Refused | hr_expense:61 | - |
| - | `approval_state` | Selection | Chuẩn Odoo | - | - | - | - | `submit` = Submitted; `approve` = Approved; `cancel` = Refused | hr_expense:78 | - |
| Approval Date | `approval_date` | Datetime | Chuẩn Odoo | - | True | - | - | - | hr_expense:86 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | True | True | lambda self: self.env.company | - | res.company | hr_expense:87 | - |
| Employee | `employee_id` | Many2one | Chuẩn bị ghi đè | True | False | _default_employee_id | - | hr.employee | hr_expense:94 | xb_hr_expense, hotfix_xb_hr_expense |
| Department | `department_id` | Many2one | Chuẩn bị ghi đè | - | False | - | compute `_compute_department_id` (lưu) | hr.department | hr_expense:105 | cc1_approval |
| Manager | `user_id` | Many2one | Chuẩn bị ghi đè | - | True | - | compute `_compute_from_employee_id` (lưu) | res.users | hr_expense:112 | cc1_approval |
| Categories | `product_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_product_ids` | product.product | hr_expense:120 | - |
| Total | `total_amount` | Monetary | Chuẩn bị ghi đè | - | True | - | compute `_compute_amount` (lưu) | - | hr_expense:129 | xb_hr_expense_employee_advance_request |
| Untaxed Amount | `untaxed_amount` | Monetary | Chuẩn bị ghi đè | - | True | - | compute `_compute_amount` (lưu) | - | hr_expense:135 | xb_hr_expense_employee_advance_request |
| Taxes | `total_tax_amount` | Monetary | Chuẩn bị ghi đè | - | True | - | compute `_compute_amount` (lưu) | - | hr_expense:140 | xb_hr_expense_employee_advance_request |
| Amount Due | `amount_residual` | Monetary | Chuẩn bị ghi đè | - | True | - | compute `_compute_amount_residual_new` (lưu) | - | hr_expense:145 | xb_hr_expense_employee_advance_request |
| Currency | `currency_id` | Many2one | Chuẩn Odoo | - | True | - | compute `_compute_currency_id` (lưu) | res.currency | hr_expense:150 | - |
| Report Company Currency | `company_currency_id` | Many2one | Chuẩn bị ghi đè | - | True | - | compute `_compute_company_currency_id` (lưu) | res.currency | hr_expense:155 | cc1_approval |
| Handle lines with different currencies | `is_multiple_currency` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_multiple_currency` | - | hr_expense:160 | - |
| Payment Status | `payment_state` | Selection | Chuẩn bị ghi đè | - | True | - | compute `_compute_payment_state_new` (lưu) | `lambda self: self.env['account.move']._fields['payment_state']._description_selection(self.env)` | hr_expense:166 | xb_hr_expense_employee_advance_request, hotfix_xb_approval_payment_state |
| Paid By | `payment_mode` | Selection | Chuẩn bị ghi đè | - | True | - | compute `_compute_payment_mode` (lưu) | `own_account` = Employee; `company_account` = Company | hr_expense:173 | cc1_approval |
| Journal | `employee_journal_id` | Many2one | Chuẩn Odoo | - | - | _default_journal_id | - | account.journal | hr_expense:179 | - |
| - | `selectable_payment_method_line_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_selectable_payment_method_line_ids` | account.payment.method.line | hr_expense:187 | - |
| Payment Method | `payment_method_line_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_payment_method_line_id` (lưu) | account.payment.method.line | hr_expense:191 | - |
| Attachments of expenses | `attachment_ids` | One2many | Chuẩn Odoo | - | - | - | - | ir.attachment | hr_expense:198 | - |
| Accounting Date | `accounting_date` | Date | Chuẩn bị ghi đè | - | - | - | - | - | hr_expense:205 | xb_hr_expense |
| Journal Entries | `account_move_ids` | One2many | Chuẩn bị ghi đè | - | True | - | - | account.move | hr_expense:206 | xb_hr_expense |
| Number of Journal Entries | `nb_account_move` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_nb_account_move` | - | hr_expense:210 | - |
| Journal | `journal_id` | Many2one | Chuẩn bị ghi đè | - | False | - | compute `_compute_journal_id` (lưu) | account.journal | hr_expense:211 | cc1_approval |
| Can Reset | `can_reset` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_can_reset` | - | hr_expense:219 | - |
| Can Approve | `can_approve` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_can_approve` | - | hr_expense:220 | - |
| Cannot Approve Reason | `cannot_approve_reason` | Char | Chuẩn Odoo | - | - | - | compute `_compute_can_approve` | - | hr_expense:221 | - |
| Expense Lines Are Editable By Current User | `is_editable` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_editable` | - | hr_expense:222 | - |
| Business Trip Request | `business_trip_request_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | employee.business.trip.request | xb_business_trip_management:7 | - |
| Payments | `payment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.payment | xb_hr_expense:72 | - |
| Payments Count | `payments_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_payments_count` | - | xb_hr_expense:73 | - |
| Has Invoice | `has_invoice` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_expense_has_invoice` (lưu) | - | xb_hr_expense:74 | cc1_approval |
| Vendor Bill Journal | `vendor_bill_journal_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self._default_vendor_bill_journal_id() | - | account.journal | xb_hr_expense:75 | - |
| Invisible Payment | `invisible_payment` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_invisible_payment` (lưu) | - | xb_hr_expense:77 | - |
| Document Count | `documents_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_document_ids` | - | xb_hr_expense:78 | - |
| Code | `code` | Char | Tùy chỉnh Xboss | - | - | / | - | - | xb_hr_expense:79 | - |
| Responsible | `responsible_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_hr_expense:80 | - |
| Note | `note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense:82 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_expense:83 | - |
| Partner Recognition | `partner_recognition_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_partner_recognition_id` (lưu) | res.partner | xb_hr_expense:90 | - |
| Work Contact | `work_contact_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `employee_id.work_contact_id` | res.partner | xb_hr_expense:91 | - |
| - | `sale_order_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_sale_order_count` | - | sale_expense:12 | - |
| Has Reimbursed | `has_reimbursed_by_payslip_expense` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_reimbursed_by_payslip_expense` | - | xb_hr_expense_payroll:8 | - |
| Payslips | `payslip_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_payslip_ids` (lưu) | hr.payslip | xb_hr_expense_payroll:10 | - |
| Payslips Count | `payslips_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_payslips_count` | - | xb_hr_expense_payroll:11 | - |
| Total Approved Amount | `approved_amount` | Monetary | Tùy chỉnh Xboss | - | True | - | compute `_compute_approved_amount` (lưu) | - | xb_hr_expense_employee_advance_request:106 | - |
| Auto-complete | `outstanding_line_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | account.move.line | xb_hr_expense_employee_advance_request:108 | - |
| - | `available_outstanding_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_available_outstanding_line_ids` | account.move.line | xb_hr_expense_employee_advance_request:109 | - |
| Advance Lines | `advance_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.expense.advance.line | xb_hr_expense_employee_advance_request:111 | - |
| Auto-Complete Advance | `auto_advance_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | employee.advance | xb_hr_expense_employee_advance_request:112 | - |
| - | `available_advance_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_available_advance_line_ids` | employee.advance | xb_hr_expense_employee_advance_request:114 | - |
| - | `workflow_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `expense_workflow_id.type` | - | xb_hr_expense_employee_advance_request:116 | - |
| Balance Amount | `balance_amount` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_balance_amount` (lưu) | - | xb_hr_expense_employee_advance_request:118 | - |
| Balance Amount (Displaying) | `balance_amount_display` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_balance_amount` (lưu) | - | xb_hr_expense_employee_advance_request:119 | - |
| Balance Amount (II - I) | `balance_negative_amount` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_balance_amount` (lưu) | - | xb_hr_expense_employee_advance_request:120 | - |
| Return Amount | `return_amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_expense_employee_advance_request:122 | - |
| Extra Payment Amount | `payment_amount` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_amount` (lưu) | - | xb_hr_expense_employee_advance_request:123 | - |
| Transfer Amount | `transfer_amount` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_transfer_amount` (lưu) | - | xb_hr_expense_employee_advance_request:124 | - |
| Employee Advance Reconcile | `advance_reconcile_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | employee.advance.reconcile | xb_hr_expense_employee_advance_request:125 | - |
| Main Attachments | `main_attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_additional_attachment_ids` | ir.attachment | xb_hr_expense_employee_advance_request:127 | - |
| Additional Attachments | `additional_attachment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_additional_attachment_ids` | ir.attachment | xb_hr_expense_employee_advance_request:128 | - |
| Allocated Payments | `allocation_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.payment.allocation.line | xb_hr_expense_employee_advance_request:129 | - |
| Auto-complete | `auto_purchase_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | purchase.order | xb_hr_expense_employee_advance_request:131 | - |
| - | `available_purchase_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_available_purchase_line_ids` | purchase.order | xb_hr_expense_employee_advance_request:132 | - |
| Is Multi Partner | `is_mutli_partner` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_mutli_partner` | - | xb_hr_expense_employee_advance_request:134 | - |
| Is Duplicate Expense | `is_duplicate_expense` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_duplicate_expense` | - | xb_hr_expense_employee_advance_request:135 | - |
| Business Plan | `project_analytic_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_project_analytic_ids` (lưu) | account.analytic.account | xb_hr_expense_employee_advance_request:137 | - |
| Settle via Payables (331) | `use_account_payable` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_use_account_payable` | - | xb_hr_expense_employee_advance_request:140 | - |
| Purchase Count | `purchase_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_purchase_count` | - | xb_hr_expense_employee_advance_request:143 | - |
| Subcontractor Count | `subcontractor_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_purchase_count` | - | xb_hr_expense_employee_advance_request:144 | - |
| Misc Entry Count | `misc_entry_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_misc_entry_count` | - | xb_hr_expense_employee_advance_request:145 | - |
| Vendor Bill Count | `vendor_bill_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_misc_entry_count` | - | xb_hr_expense_employee_advance_request:146 | - |
| Customer Invoice Count | `customer_invoice_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_misc_entry_count` | - | xb_hr_expense_employee_advance_request:147 | - |
| Journal Items Count | `journal_items_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_journal_items_in_entries` | - | xb_hr_expense_employee_advance_request:148 | - |
| Number of Journal Entries | `nb_account_move_ref` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_nb_account_move_ref` | - | xb_hr_expense_employee_advance_request:153 | hotfix_xb_approval_23 |
| - | `workflow_mode` | Selection | Tùy chỉnh Xboss | - | - | - | related `expense_workflow_id.workflow_mode` | - | xb_hr_expense_employee_advance_request:158 | - |
| Is Advance Exceeding Paid Amount | `is_advance_exceeding_paid_amount` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_advance_exceeding_paid_amount` (lưu) | - | xb_hr_expense_employee_advance_request:159 | - |
| Auto-Complete Advance Union | `advance_union_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | employee.advance.union | xb_hr_expense_advance_opening:11 | - |
| Items Union | `available_advance_union_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_available_advance_union_line_ids` | employee.advance.union | xb_hr_expense_advance_opening:13 | - |
| Outstanding Items by Assigned Projects | `outstanding_by_project` | Boolean | Tùy chỉnh Xboss | - | - | - | related `expense_workflow_id.outstanding_by_project` | - | xb_approval_project:7 | - |
| - | `outstanding_credits_debits_widget` | Binary | Tùy chỉnh Xboss | - | - | - | compute `_compute_payments_widget_to_reconcile_info` | - | xb_hr_expense_payment_widget:12 | hotfix_approval_payment_widget_2 |
| - | `has_outstanding` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_payments_widget_to_reconcile_info` | - | xb_hr_expense_payment_widget:17 | hotfix_approval_payment_widget_2 |
| - | `payments_widget` | Binary | Tùy chỉnh Xboss | - | - | - | compute `_compute_payments_widget_reconciled_info` | - | xb_hr_expense_payment_widget:21 | hotfix_approval_payment_widget_2 |
| Auto-Complete Requisition Purchase | `requisition_purchase_union_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | purchase.order.requisition.union | xb_purchase_requisition_request:10 | - |
| PR PO Union | `available_requisition_purchase_union_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_available_requisition_purchase_union_ids` | purchase.order.requisition.union | xb_purchase_requisition_request:12 | - |
| Blanket Count | `blanket_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_blanket_count` | - | xb_purchase_requisition_request:13 | - |
| Is Payment Order Created | `is_payment_order_created` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_approval_payment_widget_5:7 | - |
| - | `payment_accountant_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | related `expense_workflow_id.payment_accountant_ids` | res.users | hotfix_xb_approval_19:7 | - |
| Disbursements | `disbursement_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | re.loan.note.disbursement | xb_account_approval_loan:8 | - |
| - | `loan_disbursement_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_loan_disbursement_count` | - | xb_account_approval_loan:9 | - |
| Material Purchase Requisition Count | `mpr_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_mpr_count` | - | xb_mpr_employee_advance:8 | - |
| Job Sheet Count | `job_sheet_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_mpr_count` | - | xb_mpr_employee_advance:9 | - |
| Job Cost Line Count | `job_cost_line_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_job_cost_line_count` | - | xb_mpr_employee_advance:10 | - |
| Is Unplanned | `is_unplanned` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_mpr_employee_advance:11 | - |
| Job Cost Sheets Domain | `domain_jcs_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_domain_jcs_ids` | job.costing | xb_mpr_employee_advance:12 | - |
| Job Cost Lines Domain | `domain_jcl_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_domain_jcl_ids` | job.cost.line | xb_mpr_employee_advance:13 | - |
| Initial Advance? | `initial_advance` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_subcontractor_contract_advance_payment_request:9 | - |
| Payment Reference | `payment_reference` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_reference` | - | xb_subcontractor_contract_advance_payment_request:11 | - |
| Lastest Payment Date | `lastest_payment_date` | Date | Tùy chỉnh Xboss | - | - | - | compute `_compute_lastest_payment_date` | - | xb_subcontractor_contract_advance_payment_request:13 | - |
| Paid Amount | `paid_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_paid_amount` | - | xb_subcontractor_contract_advance_payment_request:15 | - |
| Allow Direct Payable Payment | `allow_direct_payable_payment` | Boolean | Tùy chỉnh Xboss | - | - | - | related `expense_workflow_id.allow_direct_payable_payment` | - | cc1_approval:52 | hotfix_xb_hr_expense_emp_adv_request_2 |
| Is Financial Support | `is_financial_support` | Boolean | Tùy chỉnh Xboss | - | - | - | related `expense_workflow_id.is_financial_support` | - | cc1_approval:54 | - |
| Allow Retention | `allow_retention` | Boolean | Tùy chỉnh Xboss | - | - | - | related `expense_workflow_id.allow_retention` | - | cc1_approval:55 | - |
| Allow Recovery | `allow_recovery` | Boolean | Tùy chỉnh Xboss | - | - | - | related `expense_workflow_id.allow_recovery` | - | cc1_approval:56 | - |
| Retention Amount | `retention_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_retention_amount` (lưu) | - | cc1_approval:57 | - |
| Recovery Amount | `recovery_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_recovery_amount` (lưu) | - | cc1_approval:58 | - |
| Account Summary | `preview_move_data` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_preview_move_data` | - | cc1_approval:59 | - |
| Allow Payable Recognition | `allow_payable_recognition` | Boolean | Tùy chỉnh Xboss | - | - | - | related `expense_workflow_id.allow_payable_recognition` | - | cc1_approval:61 | - |
| Display Recognition in Draft | `display_recognition_in_draft` | Boolean | Tùy chỉnh Xboss | - | - | - | related `expense_workflow_id.display_recognition_in_draft` | - | cc1_approval:62 | hotfix_xb_hr_expense_advance_opening_2 |
| Domain Partner Recognition | `domain_partner_recognition_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | related `expense_workflow_id.partner_recognition_ids` | res.partner | cc1_approval:63 | - |
| Reimbursement Amount | `jva_reimbursement_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | cc1_joint_venture_agreement:13 | - |
| Total Operating Cost | `jva_operating_cost` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_jva_amounts` (lưu) | - | cc1_joint_venture_agreement:14 | - |
| Total Construction Support Cost | `jva_construction_support_cost` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_jva_amounts` (lưu) | - | cc1_joint_venture_agreement:15 | - |
| Total Paid Amount | `jva_paid_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_jva_amounts` (lưu) | - | cc1_joint_venture_agreement:16 | - |
| Total Remain Amount | `jva_remain_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_jva_amounts` (lưu) | - | cc1_joint_venture_agreement:17 | - |
| Construction Support Cost Lines | `construction_support_cost_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.expense | cc1_joint_venture_agreement:18 | hotfix_xb_approval_53 |
| Total Advance Amount | `jva_total_advance_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_jva_total_advance_amount` | - | cc1_joint_venture_agreement:20 | hotfix_jva_1 |
| - | `display_warning_duplicate_ref` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_duplicated_ref_ids` | - | xb_account_unique_ref:9 | - |
| - | `duplicated_ref_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_duplicated_ref_ids` | hr.expense.sheet | xb_account_unique_ref:10 | - |
| - | `duplicated_payment_ref_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_duplicated_ref_ids` | account.payment | xb_account_unique_ref:11 | - |
| - | `duplicated_bill_ref_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_duplicated_ref_ids` | account.move | xb_account_unique_ref:12 | - |
| Force Pass Unique Ref | `force_pass_unique_ref` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_unique_ref:13 | - |
| Contract Due Date | `contract_due_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | hrr4_approval:7 | - |
| Subcontractor Job | `subcontractor_job_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | hrr4_approval:8 | - |
| - | `workflow_config_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `expense_workflow_id.type` | - | hrr4_approval:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_hr_expense |
| `additional_attachment_ids` | compute | - | xb_hr_expense_employee_advance_request |
| `advance_line_ids` | onchange | ['auto_advance_id'] | xb_hr_expense_employee_advance_request _onchange_auto_advance_id |
| `advance_line_ids` | onchange | ['advance_union_id'] | xb_hr_expense_advance_opening _onchange_advance_union_id |
| `advance_union_id` | onchange | ['advance_union_id'] | xb_hr_expense_advance_opening _onchange_advance_union_id |
| `allow_direct_payable_payment` | related | expense_workflow_id.allow_direct_payable_payment | - |
| `allow_payable_recognition` | related | expense_workflow_id.allow_payable_recognition | - |
| `allow_recovery` | related | expense_workflow_id.allow_recovery | - |
| `allow_retention` | related | expense_workflow_id.allow_retention | - |
| `amount_residual` | compute | ['allocation_line_ids.payment_ids.state', 'approved_amount', 'payment_amount', 'return_amount', 'allocation_line_ids.payment_ids.state', 'approved_amount', 'payment_amount', 'return_amount', 'allocati | xb_hr_expense_payment_widget |
| `approved_amount` | compute | ['expense_line_ids.approved_amount'] | xb_hr_expense_employee_advance_request |
| `auto_advance_id` | onchange | ['auto_advance_id'] | xb_hr_expense_employee_advance_request _onchange_auto_advance_id |
| `auto_purchase_id` | onchange | ['auto_purchase_id'] | xb_hr_expense_employee_advance_request _onchange_auto_purchase_id |
| `available_advance_line_ids` | compute | ['employee_id', 'expense_workflow_id', 'currency_id', 'company_id', 'advance_line_ids'] | xb_hr_expense_employee_advance_request |
| `available_advance_union_line_ids` | compute | ['employee_id', 'expense_workflow_id', 'currency_id', 'company_id', 'advance_line_ids', 'partner_id', 'company_id', 'employee_id', 'expense_workflow_id', 'currency_id', 'company_id', 'advance_line_ids | xb_approval_project |
| `available_outstanding_line_ids` | compute | ['partner_id', 'company_id', 'expense_line_ids', 'expense_line_ids.vendor_id', 'partner_id', 'company_id', 'expense_line_ids', 'expense_line_ids.vendor_id', 'partner_id', 'company_id', 'expense_line_i | cc1_joint_venture_agreement |
| `available_purchase_line_ids` | compute | ['partner_id', 'expense_workflow_id', 'currency_id', 'company_id', 'expense_line_ids'] | xb_hr_expense_employee_advance_request |
| `available_requisition_purchase_union_ids` | compute | ['partner_id', 'expense_workflow_id', 'currency_id', 'company_id', 'expense_line_ids'] | xb_purchase_requisition_request |
| `balance_amount` | compute | ['expense_workflow_id', 'advance_line_ids', 'approved_amount'] | xb_hr_expense_employee_advance_request |
| `balance_amount_display` | compute | ['expense_workflow_id', 'advance_line_ids', 'approved_amount'] | xb_hr_expense_employee_advance_request |
| `balance_negative_amount` | compute | ['expense_workflow_id', 'advance_line_ids', 'approved_amount'] | xb_hr_expense_employee_advance_request |
| `blanket_count` | compute | - | xb_purchase_requisition_request |
| `can_approve` | compute | ['uid', 'employee_id'] | hr_expense |
| `can_reset` | compute | ['employee_id'] | hr_expense |
| `cannot_approve_reason` | compute | ['uid', 'employee_id'] | hr_expense |
| `code` | field_default | / | xb_hr_expense |
| `company_currency_id` | compute | ['company_id', 'expense_workflow_id'] | cc1_approval |
| `company_id` | field_default | lambda self: self.env.company | hr_expense |
| `construction_support_cost_ids` | onchange | ['outstanding_line_id'] | hotfix_jva_1 _onchange_outstanding_line_id |
| `currency_id` | compute | ['expense_line_ids.currency_id', 'company_currency_id'] | cc1_approval |
| `customer_invoice_count` | compute | - | hotfix_xb_hr_expense_employee_advance_request_3 |
| `department_id` | action_context | active_id | hr_expense action_hr_expense_sheet_department_filtered |
| `department_id` | compute | ['employee_id'] | cc1_approval |
| `display_recognition_in_draft` | related | expense_workflow_id.display_recognition_in_draft | - |
| `display_warning_duplicate_ref` | compute | - | xb_account_unique_ref |
| `documents_count` | compute | - | xb_hr_expense |
| `domain_jcl_ids` | compute | ['advance_line_ids'] | xb_mpr_employee_advance |
| `domain_jcs_ids` | compute | ['advance_line_ids'] | xb_mpr_employee_advance |
| `domain_partner_recognition_ids` | related | expense_workflow_id.partner_recognition_ids | - |
| `duplicated_bill_ref_ids` | compute | - | xb_account_unique_ref |
| `duplicated_payment_ref_ids` | compute | - | xb_account_unique_ref |
| `duplicated_ref_ids` | compute | - | xb_account_unique_ref |
| `employee_id` | field_default | _default_employee_id | hotfix_xb_hr_expense |
| `employee_journal_id` | field_default | _default_journal_id | hr_expense |
| `employee_journal_id` | default_get | - | xb_hr_expense |
| `expense_line_ids` | onchange | ['auto_purchase_id'] | xb_hr_expense_employee_advance_request _onchange_auto_purchase_id |
| `expense_line_ids` | onchange | ['requisition_purchase_union_id'] | xb_purchase_requisition_request _onchange_requisition_purchase_union_id |
| `force_pass_unique_ref` | field_default | - | xb_account_unique_ref |
| `has_invoice` | onchange | ['expense_workflow_id', 'allow_direct_payable_payment'] | hotfix_xb_hr_expense_emp_adv_request_2 _onchange_expense_workflow_id |
| `has_invoice` | compute | ['expense_workflow_id'] | cc1_approval |
| `has_outstanding` | compute | - | hotfix_approval_payment_widget_7 |
| `has_reimbursed_by_payslip_expense` | compute | ['expense_line_ids.reimbursed_in_payslip', 'state'] | xb_hr_expense_payroll |
| `initial_advance` | field_default | - | xb_subcontractor_contract_advance_payment_request |
| `invisible_payment` | compute | ['expense_line_ids.reimbursed_in_payslip'] | xb_hr_expense_payroll |
| `is_advance_exceeding_paid_amount` | compute | ['expense_workflow_id', 'expense_workflow_id.type', 'expense_workflow_id.workflow_mode', 'advance_line_ids', 'advance_line_ids.residual_amount', 'total_amount'] | xb_hr_expense_employee_advance_request |
| `is_duplicate_expense` | compute | ['expense_line_ids.vendor_id', 'expense_line_ids.reference', 'expense_line_ids.duplicate_expense_ids'] | xb_hr_expense_employee_advance_request |
| `is_editable` | compute | ['uid', 'employee_id', 'user_id', 'state', 'uid', 'employee_id', 'user_id', 'state'] | xb_hr_expense |
| `is_financial_support` | related | expense_workflow_id.is_financial_support | - |
| `is_multiple_currency` | compute | ['expense_line_ids.currency_id'] | hr_expense |
| `is_mutli_partner` | compute | - | xb_hr_expense_employee_advance_request |
| `job_cost_line_count` | compute | ['expense_line_ids.job_cost_line_id'] | xb_mpr_employee_advance |
| `job_sheet_count` | compute | - | xb_mpr_employee_advance |
| `journal_id` | compute | ['employee_journal_id', 'payment_method_line_id', 'payment_mode', 'employee_journal_id', 'payment_method_line_id', 'has_invoice', 'company_id', 'employee_journal_id', 'payment_method_line_id', 'expens | cc1_approval |
| `journal_items_count` | compute | - | xb_hr_expense_employee_advance_request |
| `jva_construction_support_cost` | compute | ['expense_line_ids.total_amount_currency', 'expense_line_ids.jva_type', 'expense_line_ids.jva_paid_amount', 'expense_line_ids.jva_remain_amount', 'expense_line_ids.total_amount_currency', 'expense_lin | hotfix_xb_approval_53 |
| `jva_operating_cost` | compute | ['expense_line_ids.total_amount_currency', 'expense_line_ids.jva_type', 'expense_line_ids.jva_paid_amount', 'expense_line_ids.jva_remain_amount', 'expense_line_ids.total_amount_currency', 'expense_lin | hotfix_xb_approval_53 |
| `jva_paid_amount` | compute | ['expense_line_ids.total_amount_currency', 'expense_line_ids.jva_type', 'expense_line_ids.jva_paid_amount', 'expense_line_ids.jva_remain_amount', 'expense_line_ids.total_amount_currency', 'expense_lin | hotfix_xb_approval_53 |
| `jva_remain_amount` | compute | ['expense_line_ids.total_amount_currency', 'expense_line_ids.jva_type', 'expense_line_ids.jva_paid_amount', 'expense_line_ids.jva_remain_amount', 'expense_line_ids.total_amount_currency', 'expense_lin | hotfix_xb_approval_53 |
| `jva_total_advance_amount` | compute | - | hotfix_jva_1 |
| `lastest_payment_date` | compute | ['payment_ids.state', 'payment_ids.date', 'allocation_line_ids.payment_ids.state', 'allocation_line_ids.payment_ids.date'] | xb_subcontractor_contract_advance_payment_request |
| `loan_disbursement_count` | compute | ['disbursement_ids'] | xb_account_approval_loan |
| `mail_auto_subscribe_no_notify` | create_override | - | hr_expense |
| `mail_create_nosubscribe` | create_override | - | hr_expense |
| `main_attachment_ids` | compute | - | xb_hr_expense_employee_advance_request |
| `message_main_attachment_id` | compute | ['expense_line_ids.attachment_ids'] | hr_expense |
| `misc_entry_count` | compute | - | hotfix_xb_hr_expense_employee_advance_request_3 |
| `mpr_count` | compute | - | xb_mpr_employee_advance |
| `nb_account_move` | compute | ['account_move_ids'] | xb_hr_expense |
| `nb_account_move_ref` | compute | ['lambda self: self._nb_account_move_ref_depends()', 'lambda self: self._nb_account_move_ref_depends()'] | hotfix_xb_approval_23 |
| `nb_expense` | compute | ['expense_line_ids'] | hr_expense |
| `outstanding_by_project` | related | expense_workflow_id.outstanding_by_project | - |
| `outstanding_credits_debits_widget` | compute | - | hotfix_approval_payment_widget_7 |
| `outstanding_line_id` | onchange | ['outstanding_line_id'] | hotfix_jva_1 _onchange_outstanding_line_id |
| `paid_amount` | compute | ['payment_ids.amount', 'payment_ids.state', 'payment_ids.date', 'payment_ids.currency_id', 'payment_ids.payment_type', 'allocation_line_ids.payment_ids.amount', 'allocation_line_ids.payment_ids.state' | xb_subcontractor_contract_advance_payment_request |
| `partner_recognition_id` | compute | ['payment_mode', 'work_contact_id'] | xb_hr_expense |
| `payment_accountant_ids` | related | expense_workflow_id.payment_accountant_ids | - |
| `payment_amount` | compute | ['balance_amount', 'expense_workflow_id', 'balance_amount', 'expense_workflow_id', 'is_joint_venture_agreement', 'jva_reimbursement_amount'] | cc1_joint_venture_agreement |
| `payment_method_line_id` | compute | ['selectable_payment_method_line_ids'] | hr_expense |
| `payment_mode` | compute | ['expense_workflow_id', 'expense_workflow_id.paid_by'] | cc1_approval |
| `payment_reference` | compute | ['payment_ids', 'payment_ids.name', 'payment_ids.state', 'allocation_line_ids.payment_ids', 'allocation_line_ids.payment_ids.name', 'allocation_line_ids.payment_ids.state'] | xb_subcontractor_contract_advance_payment_request |
| `payment_state` | compute | ['allocation_line_ids.payment_ids.state', 'approved_amount', 'account_move_ids.state', 'payment_amount', 'return_amount', 'allocation_line_ids.payment_ids.state', 'approved_amount', 'account_move_ids. | hotfix_approval_payment_widget_10 |
| `payments_count` | compute | ['payment_ids'] | xb_hr_expense |
| `payments_widget` | compute | ['approved_amount', 'approved_amount'] | hotfix_approval_payment_widget_2 |
| `payslip_ids` | compute | ['expense_line_ids.hr_payslip_id'] | xb_hr_expense_payroll |
| `payslips_count` | compute | ['payslip_ids'] | xb_hr_expense_payroll |
| `preview_move_data` | compute | - | hotfix_xb_approval_58 |
| `product_ids` | compute | ['expense_line_ids'] | hr_expense |
| `project_analytic_ids` | compute | ['expense_line_ids.analytic_distribution', 'expense_workflow_id', 'expense_line_ids.original_analytic_account_ids'] | xb_hr_expense_employee_advance_request |
| `purchase_count` | compute | - | xb_hr_expense_employee_advance_request |
| `recovery_amount` | compute | ['expense_line_ids.operation_type', 'expense_line_ids.total_amount_currency'] | cc1_approval |
| `requisition_purchase_union_id` | onchange | ['requisition_purchase_union_id'] | xb_purchase_requisition_request _onchange_requisition_purchase_union_id |
| `retention_amount` | compute | ['expense_line_ids.operation_type', 'expense_line_ids.total_amount_currency'] | cc1_approval |
| `sale_order_count` | compute | - | sale_expense |
| `selectable_payment_method_line_ids` | compute | ['company_id'] | hr_expense |
| `state` | field_default | draft | hr_expense |
| `state` | compute | ['account_move_ids', 'payment_state', 'approval_state', 'amount_residual', 'account_move_ids.state'] | xb_hr_expense |
| `subcontractor_count` | compute | - | xb_hr_expense_employee_advance_request |
| `total_amount` | compute | ['expense_line_ids.total_amount', 'expense_line_ids.tax_amount', 'expense_line_ids.total_amount', 'expense_line_ids.tax_amount', 'expense_line_ids.untaxed_amount_currency', 'expense_line_ids.tax_amoun | xb_account_adjust |
| `total_tax_amount` | compute | ['expense_line_ids.total_amount', 'expense_line_ids.tax_amount', 'expense_line_ids.total_amount', 'expense_line_ids.tax_amount', 'expense_line_ids.untaxed_amount_currency', 'expense_line_ids.tax_amoun | xb_account_adjust |
| `transfer_amount` | compute | ['balance_amount', 'return_amount', 'expense_workflow_id'] | xb_hr_expense_employee_advance_request |
| `untaxed_amount` | compute | ['expense_line_ids.total_amount', 'expense_line_ids.tax_amount', 'expense_line_ids.total_amount', 'expense_line_ids.tax_amount', 'expense_line_ids.untaxed_amount_currency', 'expense_line_ids.tax_amoun | xb_account_adjust |
| `use_account_payable` | compute | ['has_invoice', 'has_invoice'] | hotfix_xb_approval_42 |
| `user_id` | compute | ['employee_id', 'employee_id.department_id'] | hr_expense |
| `vendor_bill_count` | compute | - | hotfix_xb_hr_expense_employee_advance_request_3 |
| `vendor_bill_journal_id` | field_default | lambda self: self._default_vendor_bill_journal_id() | xb_hr_expense |
| `work_contact_id` | related | employee_id.work_contact_id | - |
| `workflow_config_type` | related | expense_workflow_id.type | - |
| `workflow_mode` | related | expense_workflow_id.workflow_mode | - |
| `workflow_type` | related | expense_workflow_id.type | - |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_auto_advance_id` | auto_advance_id | advance_line_ids, auto_advance_id | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:457 |
| `_onchange_partner_id` | partner_id, mode_payment | - | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:465 |
| `_onchange_outstanding_line_id` | outstanding_line_id | construction_support_cost_ids, outstanding_line_id | hotfix_jva_1/models/hr_expense_sheet.py:247 |
| `_onchange_auto_purchase_id` | auto_purchase_id | auto_purchase_id, expense_line_ids | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1059 |
| `_onchange_advance_union_id` | advance_union_id | advance_line_ids, advance_union_id | xb_hr_expense_advance_opening/models/hr_expense_sheet.py:106 |
| `_onchange_requisition_purchase_union_id` | requisition_purchase_union_id | expense_line_ids, requisition_purchase_union_id | xb_purchase_requisition_request/models/hr_expense_sheet.py:48 |
| `_onchange_employee_id` | employee_id | - | cc1_approval/models/hr_expense_sheet.py:188 |
| `_onchange_expense_workflow_id` | expense_workflow_id, allow_direct_payable_payment | has_invoice | hotfix_xb_hr_expense_emp_adv_request_2/model/hr_expense_sheet.py:11 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `nb_expense` | `_compute_nb_expense` | Không | expense_line_ids | hr_expense/models/hr_expense_sheet.py:364 |
| `state` | `_compute_state` | Có | account_move_ids, payment_state, approval_state, amount_residual, account_move_ids.state | xb_hr_expense/models/hr_expense_sheet.py:220 |
| `department_id` | `_compute_department_id` | Có | employee_id | cc1_approval/models/hr_expense_sheet.py:146 |
| `user_id` | `_compute_from_employee_id` | Có | employee_id, employee_id.department_id | hr_expense/models/hr_expense_sheet.py:379 |
| `product_ids` | `_compute_product_ids` | Không | expense_line_ids | hr_expense/models/hr_expense_sheet.py:425 |
| `total_amount` | `_compute_amount` | Có | expense_line_ids.total_amount, expense_line_ids.tax_amount, expense_line_ids.total_amount, expense_line_ids.tax_amount, expense_line_ids.untaxed_amount_currency, expense_line_ids.tax_amount_currency,  | xb_account_adjust/models/hr_expense_sheet.py:12 |
| `untaxed_amount` | `_compute_amount` | Có | expense_line_ids.total_amount, expense_line_ids.tax_amount, expense_line_ids.total_amount, expense_line_ids.tax_amount, expense_line_ids.untaxed_amount_currency, expense_line_ids.tax_amount_currency,  | xb_account_adjust/models/hr_expense_sheet.py:12 |
| `total_tax_amount` | `_compute_amount` | Có | expense_line_ids.total_amount, expense_line_ids.tax_amount, expense_line_ids.total_amount, expense_line_ids.tax_amount, expense_line_ids.untaxed_amount_currency, expense_line_ids.tax_amount_currency,  | xb_account_adjust/models/hr_expense_sheet.py:12 |
| `amount_residual` | `_compute_amount_residual_new` | Có | allocation_line_ids.payment_ids.state, approved_amount, payment_amount, return_amount, allocation_line_ids.payment_ids.state, approved_amount, payment_amount, return_amount, allocation_line_ids.move_l | xb_hr_expense_payment_widget/models/hr_expense_sheet.py:280 |
| `currency_id` | `_compute_currency_id` | Có | expense_line_ids.currency_id, company_currency_id | cc1_approval/models/hr_expense_sheet.py:178 |
| `company_currency_id` | `_compute_company_currency_id` | Có | company_id, expense_workflow_id | cc1_approval/models/hr_expense_sheet.py:152 |
| `is_multiple_currency` | `_compute_is_multiple_currency` | Không | expense_line_ids.currency_id | hr_expense/models/hr_expense_sheet.py:324 |
| `payment_state` | `_compute_payment_state_new` | Có | allocation_line_ids.payment_ids.state, approved_amount, account_move_ids.state, payment_amount, return_amount, allocation_line_ids.payment_ids.state, approved_amount, account_move_ids.state, payment_a | hotfix_approval_payment_widget_10/models/hr_expense_sheet.py:14 |
| `payment_mode` | `_compute_payment_mode` | Có | expense_workflow_id, expense_workflow_id.paid_by | cc1_approval/models/hr_expense_sheet.py:160 |
| `selectable_payment_method_line_ids` | `_compute_selectable_payment_method_line_ids` | Không | company_id | hr_expense/models/hr_expense_sheet.py:281 |
| `payment_method_line_id` | `_compute_payment_method_line_id` | Có | selectable_payment_method_line_ids | hr_expense/models/hr_expense_sheet.py:268 |
| `message_main_attachment_id` | `_compute_main_attachment` | Có | expense_line_ids.attachment_ids | hr_expense/models/hr_expense_sheet.py:305 |
| `nb_account_move` | `_compute_nb_account_move` | Không | account_move_ids | xb_hr_expense/models/hr_expense_sheet.py:198 |
| `journal_id` | `_compute_journal_id` | Có | employee_journal_id, payment_method_line_id, payment_mode, employee_journal_id, payment_method_line_id, has_invoice, company_id, employee_journal_id, payment_method_line_id, expense_workflow_id | cc1_approval/models/hr_expense_sheet.py:202 |
| `can_reset` | `_compute_can_reset` | Không | employee_id | hr_expense/models/hr_expense_sheet.py:330 |
| `can_approve` | `_compute_can_approve` | Không | uid, employee_id | hr_expense/models/hr_expense_sheet.py:337 |
| `cannot_approve_reason` | `_compute_can_approve` | Không | uid, employee_id | hr_expense/models/hr_expense_sheet.py:337 |
| `is_editable` | `_compute_is_editable` | Không | uid, employee_id, user_id, state, uid, employee_id, user_id, state | xb_hr_expense/models/hr_expense_sheet.py:624 |
| `payments_count` | `_compute_payments_count` | Không | payment_ids | xb_hr_expense/models/hr_expense_sheet.py:203 |
| `has_invoice` | `_compute_expense_has_invoice` | Có | expense_workflow_id | cc1_approval/models/hr_expense_sheet.py:141 |
| `invisible_payment` | `_compute_invisible_payment` | Có | expense_line_ids.reimbursed_in_payslip | xb_hr_expense_payroll/models/hr_expense_sheet.py:31 |
| `documents_count` | `_compute_document_ids` | Không | - | xb_hr_expense/models/hr_expense_sheet.py:123 |
| `partner_recognition_id` | `_compute_partner_recognition_id` | Có | payment_mode, work_contact_id | xb_hr_expense/models/hr_expense_sheet.py:94 |
| `sale_order_count` | `_compute_sale_order_count` | Không | - | sale_expense/models/hr_expense_sheet.py:14 |
| `has_reimbursed_by_payslip_expense` | `_compute_has_reimbursed_by_payslip_expense` | Không | expense_line_ids.reimbursed_in_payslip, state | xb_hr_expense_payroll/models/hr_expense_sheet.py:24 |
| `payslip_ids` | `_compute_payslip_ids` | Có | expense_line_ids.hr_payslip_id | xb_hr_expense_payroll/models/hr_expense_sheet.py:14 |
| `payslips_count` | `_compute_payslips_count` | Không | payslip_ids | xb_hr_expense_payroll/models/hr_expense_sheet.py:19 |
| `approved_amount` | `_compute_approved_amount` | Có | expense_line_ids.approved_amount | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:594 |
| `available_outstanding_line_ids` | `_compute_available_outstanding_line_ids` | Không | partner_id, company_id, expense_line_ids, expense_line_ids.vendor_id, partner_id, company_id, expense_line_ids, expense_line_ids.vendor_id, partner_id, company_id, expense_line_ids, expense_line_ids.v | cc1_joint_venture_agreement/models/hr_expense_sheet.py:64 |
| `available_advance_line_ids` | `_compute_available_advance_line_ids` | Không | employee_id, expense_workflow_id, currency_id, company_id, advance_line_ids | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:397 |
| `balance_amount` | `_compute_balance_amount` | Có | expense_workflow_id, advance_line_ids, approved_amount | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:493 |
| `balance_amount_display` | `_compute_balance_amount` | Có | expense_workflow_id, advance_line_ids, approved_amount | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:493 |
| `balance_negative_amount` | `_compute_balance_amount` | Có | expense_workflow_id, advance_line_ids, approved_amount | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:493 |
| `payment_amount` | `_compute_payment_amount` | Có | balance_amount, expense_workflow_id, balance_amount, expense_workflow_id, is_joint_venture_agreement, jva_reimbursement_amount | cc1_joint_venture_agreement/models/hr_expense_sheet.py:56 |
| `transfer_amount` | `_compute_transfer_amount` | Có | balance_amount, return_amount, expense_workflow_id | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:473 |
| `main_attachment_ids` | `_compute_additional_attachment_ids` | Không | - | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:391 |
| `additional_attachment_ids` | `_compute_additional_attachment_ids` | Không | - | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:391 |
| `available_purchase_line_ids` | `_compute_available_purchase_line_ids` | Không | partner_id, expense_workflow_id, currency_id, company_id, expense_line_ids | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:409 |
| `is_mutli_partner` | `_compute_is_mutli_partner` | Không | - | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:383 |
| `is_duplicate_expense` | `_compute_is_duplicate_expense` | Không | expense_line_ids.vendor_id, expense_line_ids.reference, expense_line_ids.duplicate_expense_ids | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:368 |
| `project_analytic_ids` | `_compute_project_analytic_ids` | Có | expense_line_ids.analytic_distribution, expense_workflow_id, expense_line_ids.original_analytic_account_ids | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:352 |
| `use_account_payable` | `_compute_use_account_payable` | Không | has_invoice, has_invoice | hotfix_xb_approval_42/models/hr_expense_sheet.py:26 |
| `purchase_count` | `_compute_purchase_count` | Không | - | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:330 |
| `subcontractor_count` | `_compute_purchase_count` | Không | - | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:330 |
| `misc_entry_count` | `_compute_misc_entry_count` | Không | - | hotfix_xb_hr_expense_employee_advance_request_3/models/hr_expense_sheet.py:16 |
| `vendor_bill_count` | `_compute_misc_entry_count` | Không | - | hotfix_xb_hr_expense_employee_advance_request_3/models/hr_expense_sheet.py:16 |
| `customer_invoice_count` | `_compute_misc_entry_count` | Không | - | hotfix_xb_hr_expense_employee_advance_request_3/models/hr_expense_sheet.py:16 |
| `journal_items_count` | `_compute_journal_items_in_entries` | Không | - | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:324 |
| `nb_account_move_ref` | `_compute_nb_account_move_ref` | Không | lambda self: self._nb_account_move_ref_depends(), lambda self: self._nb_account_move_ref_depends() | hotfix_xb_approval_23/models/hr_expense_sheet.py:15 |
| `is_advance_exceeding_paid_amount` | `_compute_is_advance_exceeding_paid_amount` | Có | expense_workflow_id, expense_workflow_id.type, expense_workflow_id.workflow_mode, advance_line_ids, advance_line_ids.residual_amount, total_amount | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:162 |
| `available_advance_union_line_ids` | `_compute_available_advance_union_line_ids` | Không | employee_id, expense_workflow_id, currency_id, company_id, advance_line_ids, partner_id, company_id, employee_id, expense_workflow_id, currency_id, company_id, advance_line_ids, partner_id, company_id | xb_approval_project/models/hr_expense_sheet.py:49 |
| `outstanding_credits_debits_widget` | `_compute_payments_widget_to_reconcile_info` | Không | - | hotfix_approval_payment_widget_7/models/hr_expense_sheet.py:8 |
| `has_outstanding` | `_compute_payments_widget_to_reconcile_info` | Không | - | hotfix_approval_payment_widget_7/models/hr_expense_sheet.py:8 |
| `payments_widget` | `_compute_payments_widget_reconciled_info` | Không | approved_amount, approved_amount | hotfix_approval_payment_widget_2/models/hr_expense_sheet.py:156 |
| `available_requisition_purchase_union_ids` | `_compute_available_requisition_purchase_union_ids` | Không | partner_id, expense_workflow_id, currency_id, company_id, expense_line_ids | xb_purchase_requisition_request/models/hr_expense_sheet.py:35 |
| `blanket_count` | `_compute_blanket_count` | Không | - | xb_purchase_requisition_request/models/hr_expense_sheet.py:15 |
| `loan_disbursement_count` | `_compute_loan_disbursement_count` | Không | disbursement_ids | xb_account_approval_loan/models/hr_expense_sheet.py:12 |
| `mpr_count` | `_compute_mpr_count` | Không | - | xb_mpr_employee_advance/models/hr_expense_sheet.py:30 |
| `job_sheet_count` | `_compute_mpr_count` | Không | - | xb_mpr_employee_advance/models/hr_expense_sheet.py:30 |
| `job_cost_line_count` | `_compute_job_cost_line_count` | Không | expense_line_ids.job_cost_line_id | xb_mpr_employee_advance/models/hr_expense_sheet.py:26 |
| `domain_jcs_ids` | `_compute_domain_jcs_ids` | Không | advance_line_ids | xb_mpr_employee_advance/models/hr_expense_sheet.py:16 |
| `domain_jcl_ids` | `_compute_domain_jcl_ids` | Không | advance_line_ids | xb_mpr_employee_advance/models/hr_expense_sheet.py:21 |
| `payment_reference` | `_compute_payment_reference` | Không | payment_ids, payment_ids.name, payment_ids.state, allocation_line_ids.payment_ids, allocation_line_ids.payment_ids.name, allocation_line_ids.payment_ids.state | xb_subcontractor_contract_advance_payment_request/models/hr_expense_sheet.py:25 |
| `lastest_payment_date` | `_compute_lastest_payment_date` | Không | payment_ids.state, payment_ids.date, allocation_line_ids.payment_ids.state, allocation_line_ids.payment_ids.date | xb_subcontractor_contract_advance_payment_request/models/hr_expense_sheet.py:44 |
| `paid_amount` | `_compute_paid_amount` | Không | payment_ids.amount, payment_ids.state, payment_ids.date, payment_ids.currency_id, payment_ids.payment_type, allocation_line_ids.payment_ids.amount, allocation_line_ids.payment_ids.state, allocation_li | xb_subcontractor_contract_advance_payment_request/models/hr_expense_sheet.py:36 |
| `retention_amount` | `_compute_retention_amount` | Có | expense_line_ids.operation_type, expense_line_ids.total_amount_currency | cc1_approval/models/hr_expense_sheet.py:71 |
| `recovery_amount` | `_compute_recovery_amount` | Có | expense_line_ids.operation_type, expense_line_ids.total_amount_currency | cc1_approval/models/hr_expense_sheet.py:76 |
| `preview_move_data` | `_compute_preview_move_data` | Không | - | hotfix_xb_approval_58/models/hr_expense_sheet.py:10 |
| `jva_operating_cost` | `_compute_jva_amounts` | Có | expense_line_ids.total_amount_currency, expense_line_ids.jva_type, expense_line_ids.jva_paid_amount, expense_line_ids.jva_remain_amount, expense_line_ids.total_amount_currency, expense_line_ids.jva_ty | hotfix_xb_approval_53/models/hr_expense_sheet.py:19 |
| `jva_construction_support_cost` | `_compute_jva_amounts` | Có | expense_line_ids.total_amount_currency, expense_line_ids.jva_type, expense_line_ids.jva_paid_amount, expense_line_ids.jva_remain_amount, expense_line_ids.total_amount_currency, expense_line_ids.jva_ty | hotfix_xb_approval_53/models/hr_expense_sheet.py:19 |
| `jva_paid_amount` | `_compute_jva_amounts` | Có | expense_line_ids.total_amount_currency, expense_line_ids.jva_type, expense_line_ids.jva_paid_amount, expense_line_ids.jva_remain_amount, expense_line_ids.total_amount_currency, expense_line_ids.jva_ty | hotfix_xb_approval_53/models/hr_expense_sheet.py:19 |
| `jva_remain_amount` | `_compute_jva_amounts` | Có | expense_line_ids.total_amount_currency, expense_line_ids.jva_type, expense_line_ids.jva_paid_amount, expense_line_ids.jva_remain_amount, expense_line_ids.total_amount_currency, expense_line_ids.jva_ty | hotfix_xb_approval_53/models/hr_expense_sheet.py:19 |
| `jva_total_advance_amount` | `_compute_jva_total_advance_amount` | Không | - | hotfix_jva_1/models/hr_expense_sheet.py:195 |
| `display_warning_duplicate_ref` | `_compute_duplicated_ref_ids` | Không | - | xb_account_unique_ref/models/hr_expense_sheet.py:15 |
| `duplicated_ref_ids` | `_compute_duplicated_ref_ids` | Không | - | xb_account_unique_ref/models/hr_expense_sheet.py:15 |
| `duplicated_payment_ref_ids` | `_compute_duplicated_ref_ids` | Không | - | xb_account_unique_ref/models/hr_expense_sheet.py:15 |
| `duplicated_bill_ref_ids` | `_compute_duplicated_ref_ids` | Không | - | xb_account_unique_ref/models/hr_expense_sheet.py:15 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_payment_mode` | expense_line_ids | All expenses in an expense report must have the same "paid by" criteria. | hr_expense/models/hr_expense_sheet.py:418 |
| `_check_employee` | expense_line_ids, employee_id | You cannot add expenses of another employee. | hr_expense/models/hr_expense_sheet.py:430 |
| `_check_expense_lines_company` | expense_line_ids, company_id | An expense report must contain only lines from the same company. | hr_expense/models/hr_expense_sheet.py:436 |
| `_unlink_except_posted_or_paid` | - | You cannot delete a posted or paid expense. | hr_expense/models/hr_expense_sheet.py:484 |
| `_check_total_amount` | total_amount, state | The total payment request amount must be greater than zero. Please check again. | xb_hr_expense/models/hr_expense_sheet.py:154 |
| `_unlink_except_account_move_id_or_payment_ids` | - | You cannot delete the expense '%s' which has been posted once entry '%s'! | xb_hr_expense/models/hr_expense_sheet.py:577 |
| `_check_expense_line_ids_exists` | expense_line_ids | Expense report must have at least one expense | xb_hr_expense_payroll/models/hr_expense_sheet.py:68 |
| `_check_approved_amount` | approved_amount, state | The total approved amount must be greater than zero. Please check again. | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1451 |
| `_check_reimbursement_exceeding_advance` | expense_workflow_id, advance_line_ids, expense_line_ids | The total paid amount cannot exceed the total advance amount. | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1457 |
| `_check_unique_code_cross_models` | code | The code '%s' already exists in the system. Please check again.; The code '%s' already exists in Advance. Please check again. | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1464 |
| `_unlink_except_number_generated` | - | You cannot delete this document because a document number has already been generated. Please archive it instead of deleting. | cc1_approval/models/hr_expense_sheet.py:169 |
| `_check_jva_reimbursement_amount` | jva_reimbursement_amount, jva_paid_amount | - | hotfix_xb_approval_49/models/hr_expense_sheet.py:10 |
| SQL `journal_id_required_posted` | CHECK((state IN ('post', 'done') AND journal_id IS NOT NULL) OR (state NOT IN ('post', 'done'))) | The journal must be set on posted expense | hr_expense/models/hr_expense_sheet.py:8 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Submit to Manager | `action_submit_sheet` | object | state != 'draft' | - | - | hr_expense |
| Approve | `action_approve_expense_sheets` | object | not can_approve or state != 'submit' | - | - | hr_expense |
| Post Journal Entries | `action_sheet_move_create` | object | state != 'approve' | account.group_account_invoice | - | hr_expense |
| Register Payment | `action_register_payment` | object | payment_mode == 'company_account' or state not in ('post', 'done') or payment_state in ('paid', 'in_payment') | account.group_account_invoice | - | hr_expense |
| Refuse | `action_refuse_expense_sheets` | object | state not in ('submit', 'approve') | hr_expense.group_hr_expense_team_approver | - | hr_expense |
| Reset to Draft | `action_reset_approval_expense_sheets` | object | not can_reset or state not in ('submit', 'cancel', 'approve') | - | - | hr_expense |
| Reset to Draft | `action_reset_expense_sheets` | object | state != 'post' | account.group_account_readonly,account.group_account_invoice | - | hr_expense |
| - | `action_open_account_moves` | object | state not in ['post', 'done'] or nb_account_move == 0 | account.group_account_invoice | - | hr_expense |
| - | `action_open_expense_view` | object | nb_expense == 0 | - | - | hr_expense |
| - | `action_get_attachment_view` | object | nb_attachment == 0 | - | - | hr_expense |
| Cancel | `action_cancel` | object | state not in ('post', 'done') | account.group_account_user | - | xb_hr_expense |
| - | `action_open_account_moves_custom` | object | nb_account_move == 0 | account.group_account_invoice | - | xb_hr_expense |
| Post Journal Entries | `action_sheet_move_create_custom` | object | state != 'approve' | account.group_account_invoice | - | xb_hr_expense |
| - | `action_open_expense_view` | - | - | - | - | xb_hr_expense |
| Documents | `action_open_attachments` | object | documents_count == 0 | - | - | xb_hr_expense |
| - | `action_view_payments` | object | payments_count == 0 | account.group_account_readonly,account.group_account_user | - | xb_hr_expense |
| - | `update_analytic_distribution` | object | state != 'draft' | analytic.group_analytic_accounting | - | xb_hr_expense |
| - | `action_open_expense_view` | - | - | - | - | sale_expense |
| - | `action_open_sale_orders` | object | sale_order_count == 0 | - | - | sale_expense |
| Register Advance Payment | `action_register_advance_payment` | object | state != 'post' or invisible_payment | account.group_account_invoice | - | xb_hr_expense_employee_advance |
| - | `action_view_payslips` | object | payslips_count == 0 | xb_hr_payroll.group_hr_payroll_user | - | xb_hr_expense_payroll |
| View Duplicate | `action_view_expense_duplicate` | object | - | - | - | xb_hr_expense_employee_advance_request |
| - | `action_open_vendor_bills_required_documents` | object | nb_account_move_ref == 0 or workflow_type != 'vendor' | account.group_account_invoice | - | xb_hr_expense_employee_advance_request |
| - | `action_open_purchase_order` | object | purchase_count == 0 | - | - | xb_hr_expense_employee_advance_request |
| - | `action_open_subcontractor_contract` | object | subcontractor_count == 0 | - | - | xb_hr_expense_employee_advance_request |
| - | `action_open_vendor_bills` | object | vendor_bill_count == 0 | - | - | xb_hr_expense_employee_advance_request |
| - | `action_open_customer_invoices` | object | customer_invoice_count == 0 | - | - | xb_hr_expense_employee_advance_request |
| - | `action_open_journal_items` | object | journal_items_count == 0 | account.group_account_user | - | xb_hr_expense_employee_advance_request |
| - | `action_open_misc_entries` | object | misc_entry_count == 0 | - | - | xb_hr_expense_employee_advance_request |
| - | `unlink` | object | - | - | - | xb_hr_expense_employee_advance_request |
| Adjust Approved Amount | `action_adjust_approved_amount` | object | not is_display_adjust_amount_button | xb_hr_expense_employee_advance_request.group_approval_adjust_amount | - | xb_hr_expense_employee_advance_request |
| Allocate Payments | `action_allocate_payment` | object | not is_display_allocation_payment_button | xb_hr_expense_employee_advance_request.group_approval_allocation_payments | - | xb_hr_expense_employee_advance_request |
| Create Payment | `action_quick_create_payment` | object | not is_display_create_payment_button | account.group_account_invoice,account.group_account_readonly | - | xb_hr_expense_employee_advance_request |
| Create Payment | `create_payment` | object | not is_create_payment | - | - | xb_hr_expense_employee_advance_request |
| Export List Attachment Files | `action_open_download_attachment` | object | - | - | - | xb_hr_expense_employee_advance_request |
| Download ZIP File | `action_open_download_attachment` | object | - | - | - | xb_hr_expense_employee_advance_request |
| - | `action_open_employee_advance_reconcile` | object | not advance_reconcile_ids | - | - | xb_hr_expense_employee_advance_request |
| Outstanding Bills | `action_get_outstanding_entries` | object | - | - | - | xb_hr_expense_employee_advance_request |
| - | `action_view_project_analytics` | object | - | - | - | xb_hr_expense_employee_advance_request |
| - | `action_open_vendor_bills_required_documents` | object | nb_account_move_ref == 0 or workflow_type != 'vendor' | account.group_account_invoice | - | hotfix_xb_approval_23 |
| Reconcile | `action_reconcile` | object | not to_reconcile | - | - | xb_hr_expense_payment_widget |
| Remove | `action_remove_existed_payment` | object | not is_existed_payment or payment_state != 'draft' | - | - | xb_hr_expense_payment_widget |
| Reconcile | `set_workflow_close` | object | not is_display_close_adv_req_button | - | - | xb_hr_expense_payment_widget |
| - | `action_open_blanket_order` | object | blanket_count == 0 | - | - | xb_purchase_requisition_request |
| Remove | `action_remove_existed_payment` | object | not is_existed_payment or payment_state != 'draft' | - | - | hotfix_approval_payment_widget_2 |
| - | `action_view_loan_disbursements` | object | loan_disbursement_count == 0 | re_loan.group_loan_user | - | xb_account_approval_loan |
| Create Disbursement | `action_create_disbursement` | object | not is_create_disbursement | re_loan.group_loan_user | - | xb_account_approval_loan |
| Add Disbursement | `action_add_disbursement` | object | not is_create_disbursement or not has_unlinked_disbursement | re_loan.group_loan_user | - | xb_account_approval_loan |
| - | `action_open_material_purchase_requisition` | object | mpr_count == 0 | - | - | xb_mpr_employee_advance |
| - | `action_open_job_cost_sheet` | object | job_sheet_count == 0 | - | - | xb_mpr_employee_advance |
| - | `action_open_job_cost_lines` | object | job_cost_line_count == 0 | - | - | xb_mpr_employee_advance |
| - | `unlink` | object | - | - | - | cc1_approval |
| Outstanding Bills | `action_get_outstanding_entries` | object | - | - | - | cc1_joint_venture_agreement |
| - | `unlink` | object | - | - | - | cc1_joint_venture_agreement |
| one of those expenses | `open_duplicated_ref_view` | object | not duplicated_ref_ids or not id | - | - | xb_account_unique_ref |
| one of those bills | `open_duplicated_ref_view` | object | not duplicated_bill_ref_ids or not id | - | - | xb_account_unique_ref |
| one of those payments | `open_duplicated_ref_view` | object | not duplicated_payment_ref_ids or not id | - | - | xb_account_unique_ref |
| Outstanding Bills | `action_get_outstanding_entries` | object | - | - | - | hotfix_jva_1 |
| - | `unlink` | object | - | - | - | hotfix_jva_1 |
| Get Bills | `action_get_bills` | object | workflow_type != 'reimbursement' or state != 'draft' | - | - | xb_account_approval_invoice_auto_fetch |
| Get Bills | `action_get_bills` | object | - | - | - | xb_account_approval_invoice_auto_fetch |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_payments_widget_to_reconcile_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/hr_expense_sheet.py:41 | Không | - | has_outstanding, outstanding_credits_debits_widget | - | - | 1 | - | - |
| 2 | hotfix_approval_payment_widget | Tùy chỉnh Xboss | models/hr_expense_sheet.py:8 | Không | - | has_outstanding, outstanding_credits_debits_widget | - | - | 1 | - | - |
| 3 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:45 | Không | - | has_outstanding, outstanding_credits_debits_widget | - | - | 1 | - | - |
| 4 | hotfix_approval_payment_widget_4 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:8 | Không | - | has_outstanding, outstanding_credits_debits_widget | - | - | 1 | - | - |
| 5 | hotfix_approval_payment_widget_5 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:10 | Không | - | has_outstanding, outstanding_credits_debits_widget | - | - | 1 | - | - |
| 6 | hotfix_approval_payment_widget_6 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:8 | Không | - | has_outstanding, outstanding_credits_debits_widget | - | - | 1 | - | - |
| 7 | hotfix_approval_payment_widget_9 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:9 | Không | - | has_outstanding, outstanding_credits_debits_widget | - | - | 1 | - | - |
| 8 | hotfix_approval_payment_widget_3 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:9 | Không | - | has_outstanding, outstanding_credits_debits_widget | - | - | 1 | - | - |
| 9 | hotfix_approval_payment_widget_7 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:8 | Không | - | has_outstanding, outstanding_credits_debits_widget | - | - | 1 | - | - |

### `_prepare_expense_value_from_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:864 | Không | - | - | - | - | 1 | - | gọi _get_outstanding_invoice_description,_get_outstanding_invoice_product,_get_outstanding_invoice_ref |
| 2 | hotfix_xb_approval_10 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:8 | Có | 0/2 | accounting_date, date | - | - | - | - | - |
| 3 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense_sheet.py:12 | Có | 0/3 | price_unit | - | - | - | - | - |
| 4 | hotfix_xb_approval_26 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:8 | Có | 0/2 | original_amount, price_unit | - | - | - | - | - |
| 5 | hotfix_xb_approval_44 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:135 | Có | 0/2 | original_amount, price_unit | - | - | - | - | - |
| 6 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:250 | Có | 0/2 | jva_type | - | - | - | - | - |
| 7 | hotfix_jva_1 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:284 | Có | 0/2 | jva_type | - | - | - | - | - |

### `_get_allowed_amount_to_allocate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:747 | Không | - | - | - | - | - | - | gọi _get_payment_amount |
| 2 | hotfix_xb_approval_13 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:9 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _get_payment_amount |
| 3 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/hr_expense_sheet.py:288 | Có | 0/2 | - | - | - | - | - | - |
| 4 | xb_account_approval_loan | Tùy chỉnh Xboss | models/hr_expense_sheet.py:16 | Có | 0/1 | - | - | - | - | - | - |
| 5 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:278 | Có | 2/0 | - | - | - | - | - | gọi _get_payment_amount |
| 6 | hotfix_jva_1 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:213 | Có | 2/0 | - | - | - | - | - | gọi _get_payment_amount |

### `sheet_get_account_payable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1347 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/hr_expense_sheet.py:27 | Có | 1/2 | - | - | - | - | - | - |
| 3 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:38 | Có | 1/2 | - | - | - | - | - | - |
| 4 | hotfix_approval_payment_widget_6 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:99 | Có | 0/2 | - | - | - | - | - | - |
| 5 | hotfix_approval_payment_widget_7 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:99 | Có | 0/2 | - | - | - | - | - | - |
| 6 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:194 | Có | 1/2 | - | - | - | - | - | - |

### `_compute_available_outstanding_line_ids`
Decorator: `api.depends('partner_id', 'company_id', 'expense_line_ids', 'expense_line_ids.vendor_id', 'is_joint_venture_agreement', 'workflow_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:575 | Không | - | available_outstanding_line_ids | - | - | - | - | gọi _get_outstanding_options,_get_zero_refund_outstanding_line_ids |
| 2 | hotfix_approval_apr_receivable | Tùy chỉnh Xboss | models/hr_expense_sheet.py:9 | Không | - | available_outstanding_line_ids | - | - | - | - | - |
| 3 | xb_approval_project | Tùy chỉnh Xboss | models/hr_expense_sheet.py:44 | Có | 0/0 | - | - | - | - | - | - |
| 4 | hotfix_xb_approval_22 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:10 | Không | - | available_outstanding_line_ids | - | - | - | - | - |
| 5 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:64 | Có | 1/1 | available_outstanding_line_ids | - | - | - | - | gọi _get_outstanding_options |

### `_get_sheet_paid_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:248 | Không | - | - | - | - | - | - | gọi _get_sheet_payment_ids |
| 2 | hotfix_xb_approval_payment_state | Tùy chỉnh Xboss | models/hr_expense_sheet_new.py:15 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _get_sheet_payment_ids |
| 3 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/hr_expense_sheet.py:283 | Có | 0/2 | - | - | - | - | - | - |
| 4 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:287 | Có | 2/0 | - | - | - | - | - | gọi _get_sheet_payment_ids |
| 5 | hotfix_jva_1 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:222 | Có | 2/0 | - | - | - | - | - | gọi _get_sheet_payment_ids |

### `_prepare_misc_entry_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:373 | Không | - | attachment_ids, currency_id, date, expense_line_ids, invoice_date, journal_id, line_ids, move_type, partner_id | tạo ?; tạo ?; tạo ?; tạo ? | - | - | No journal found for invalid miscellaneous entry. Please contact the administrator to configure. | gọi _get_journal_invalid,_prepare_bills_vals,_prepare_misc_entry_ctp_vals,_prepare_move_vals |
| 2 | hotfix_xb_approval_62 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:10 | Không | - | attachment_ids, currency_id, date, expense_line_ids, invoice_date, journal_id, line_ids, move_type, partner_id | tạo ?; tạo ?; tạo ?; tạo ? | - | - | No journal found for invalid miscellaneous entry. Please contact the administrator to configure. | **ghi đè không super**; gọi _get_journal_invalid,_prepare_bills_vals,_prepare_misc_entry_ctp_vals,_prepare_move_vals |
| 3 | hotfix_xb_approval_29 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:20 | Không | - | attachment_ids, currency_id, date, expense_line_ids, invoice_date, line_ids, move_type, partner_id | tạo ?; tạo ? | - | - | - | **ghi đè không super**; gọi _prepare_bills_vals,_prepare_move_vals |
| 4 | hotfix_xb_approval_36 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:11 | Không | - | attachment_ids, currency_id, date, expense_line_ids, invoice_date, line_ids, move_type, partner_id | tạo ?; tạo ?; tạo ? | - | - | - | **ghi đè không super**; gọi _get_expense_vendor_account_payable_id,_get_expense_vendor_partner_payable_id,_prepare_bills_vals,_prepare_move_vals |
| 5 | hotfix_xb_approval_37 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:12 | Không | - | attachment_ids, currency_id, date, expense_line_ids, invoice_date, line_ids, move_type, partner_id | tạo ?; tạo ?; tạo ? | - | - | - | **ghi đè không super**; gọi _get_expense_vendor_account_payable_id,_get_expense_vendor_partner_payable_id,_prepare_bills_vals,_prepare_move_vals |

### `action_submit_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:536 | Không | - | - | - | - | - | - | gọi _do_submit |
| 2 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/hr_expense_sheet.py:54 | Có | 1/0 | - | - | - | - | Expense Sheet cannot include both Reimbursed in Payslip and Normally | ghi đè chuẩn |
| 3 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1335 | Có | 6/0 | - | - | - | - | - | ghi đè chuẩn; gọi _check_advance_lines_cancelled,_check_advance_lines_link,_validate_analytic_distribution,check_advance_amount_over_purchase_amount,check_payment_amount_over_entries_amount,check_reim |
| 4 | xb_account_adjust | Tùy chỉnh Xboss | models/hr_expense_sheet.py:72 | Có | 1/0 | - | - | - | - | You entered a tax amount but did not select a tax. Please select a tax before continuing.; You entered an amount but did not enter the unit price. Please enter the unit price before continuing. | ghi đè chuẩn |
| 5 | xb_account_unique_ref | Tùy chỉnh Xboss | models/hr_expense_sheet.py:58 | Có | 2/0 | - | - | - | - | The Bill Reference must be unique within the current fiscal year. Please verify it before posting. | ghi đè chuẩn |

### `_compute_preview_move_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:87 | Không | - | preview_move_data | - | - | 1 | - | gọi _get_journal_entries_summary |
| 2 | hotfix_xb_approval_44 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:13 | Không | - | preview_move_data | - | - | - | - | gọi _get_journal_entries_summary |
| 3 | hotfix_xb_approval_46 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:12 | Không | - | preview_move_data | - | - | - | - | gọi _get_journal_entries_summary |
| 4 | hotfix_xb_approval_58 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:10 | Không | - | preview_move_data | - | - | - | - | gọi _get_journal_entries_summary |

### `_do_create_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:688 | Không | - | message_main_attachment_id | tạo account.move; tạo account.payment | - | - | - | gọi activity_update |
| 2 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:323 | Có | 1/0 | - | - | - | - | Note: Use `_do_create_moves()` method if you want to use Odoo's logic, use `_do_create_moves_custom()` method if you want to use VN logic | ghi đè chuẩn |
| 3 | sale_expense | Chuẩn Odoo | models/hr_expense_sheet.py:113 | Có | 1/0 | analytic_distribution | - | - | - | - | - |
| 4 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1021 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn |

### `_get_employee_advance_account_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:646 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1133 | Có | 0/2 | - | - | - | - | - | - |
| 3 | hotfix_xb_approval_25 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:10 | Không | - | - | - | - | - | - | **ghi đè không super** |
| 4 | hotfix_xb_approval_29 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:10 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_expense_vendor_account_payable_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:659 | Không | - | - | - | - | - | - | gọi _get_employee_advance_account_id |
| 2 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:216 | Có | 2/0 | - | - | - | - | - | - |
| 3 | hotfix_xb_approval_35 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:8 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _get_employee_advance_account_id |
| 4 | hotfix_xb_approval_42 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:72 | Có | 2/0 | - | - | - | - | - | - |

### `_get_journal_entries_summary`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:80 | Không | - | - | - | - | - | - | - |
| 2 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:84 | Có | 0/2 | - | - | - | - | - | - |
| 3 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:311 | Có | 1/2 | - | - | - | - | - | - |
| 4 | hotfix_jva_1 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:199 | Có | 1/2 | - | - | - | - | - | - |

### `_get_sheet_to_payment_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:270 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_approval_payment_state | Tùy chỉnh Xboss | models/hr_expense_sheet_new.py:31 | Không | - | - | - | - | - | - | **ghi đè không super** |
| 3 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:272 | Có | 2/0 | - | - | - | - | - | - |
| 4 | hotfix_jva_1 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:207 | Có | 2/0 | - | - | - | - | - | - |

### `_postprocess_create_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:334 | Không | - | description, payment_reference | - | - | - | - | - |
| 2 | hotfix_xb_approval_33 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:7 | Có | 0/2 | description, payment_reference | - | - | - | - | - |
| 3 | xb_account_description | Tùy chỉnh Xboss | models/hr_expense_sheet.py:7 | Có | 0/2 | tax_description | - | - | - | - | - |
| 4 | xb_account_adjust | Tùy chỉnh Xboss | models/hr_expense_sheet.py:18 | Có | 7/0 | line_ids | - | - | - | - | - |

### `_prepare_bills_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:725 | Không | - | - | tạo ?; tạo ? | - | 3 | - | gọi _prepare_move_vals |
| 2 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:341 | Có | 0/2 | description, payment_reference | - | - | - | - | ghi đè chuẩn |
| 3 | hotfix_xb_approval_33 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:15 | Có | 0/2 | description, payment_reference | - | - | - | - | ghi đè chuẩn |
| 4 | xb_account_description | Tùy chỉnh Xboss | models/hr_expense_sheet.py:14 | Có | 0/2 | tax_description | - | - | - | - | ghi đè chuẩn |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:457 | Có | 2/2 | mail_auto_subscribe_no_notify, mail_create_nosubscribe | tạo ? | - | - | - | - |
| 2 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:116 | Có | 0/2 | code | tạo ? | - | - | - | ghi đè chuẩn |
| 3 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:229 | Có | 1/0 | - | tạo ? | - | - | - | ghi đè chuẩn; gọi _strip_construction_support_cost_ids |
| 4 | hotfix_xb_approval_52 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:24 | Có | 1/0 | - | tạo ? | - | - | - | ghi đè chuẩn; gọi _strip_construction_support_cost_ids |

### `js_assign_outstanding_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/hr_expense_sheet.py:219 | Không | - | amount, comment, is_existed_payment, move_line_id, payment_id, payment_ids | tạo account.payment.allocation.line | - | - | The amount to allocate is greater than the remaining amount of the request. | gọi set_workflow_close,write |
| 2 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:123 | Không | - | comment, is_existed_payment, move_line_id, payment_id, payment_ids | tạo account.payment.allocation.line | - | - | The amount to allocate is greater than the remaining amount of the request. | **ghi đè không super** |
| 3 | hotfix_approval_payment_widget_8 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:9 | Không | - | comment, is_existed_payment, move_line_id, payment_id, payment_ids | tạo account.payment.allocation.line | - | - | The amount to allocate is greater than the remaining amount of the request. | **ghi đè không super** |
| 4 | hotfix_xb_approval_53 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:44 | Không | - | comment, is_existed_payment, move_line_id, payment_id, payment_ids | tạo account.payment.allocation.line | - | - | The amount to allocate is greater than the remaining amount of the request. | **ghi đè không super** |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:467 | Có | 1/0 | - | - | - | - | You don't have the rights to bypass the validation process of this expense report. | gọi _check_can_approve,_check_can_refuse |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1389 | Có | 2/3 | - | - | - | - | - | ghi đè chuẩn; gọi _update_advance_allocated_amount,check_advance_amount_over_purchase_amount,check_payment_amount_over_entries_amount,check_reimbursement_amount_over_advance_amount |
| 3 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:234 | Có | 1/0 | expense_line_ids | - | - | - | - | ghi đè chuẩn; gọi _strip_construction_support_cost_ids |
| 4 | hotfix_xb_approval_52 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:29 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn; gọi _strip_construction_support_cost_ids |

### `_compute_amount`
Decorator: `api.depends('expense_line_ids.total_amount', 'expense_line_ids.tax_amount', 'expense_line_ids.untaxed_amount_currency', 'expense_line_ids.tax_amount_currency', 'expense_line_ids.total_amount_currency')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:231 | Không | - | total_amount, total_tax_amount, untaxed_amount | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:173 | Không | - | total_amount, total_tax_amount, untaxed_amount | - | - | - | - | ghi đè chuẩn |
| 3 | xb_account_adjust | Tùy chỉnh Xboss | models/hr_expense_sheet.py:12 | Không | - | total_amount, total_tax_amount, untaxed_amount | - | - | - | - | ghi đè chuẩn |

### `_compute_display_name`
Decorator: `api.depends_context('display_short_code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:929 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_approval_30 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:9 | Có | 0/0 | - | - | - | - | - | - |
| 3 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:209 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_from_account_move_ids`
Decorator: `api.depends('allocation_line_ids.payment_ids', 'allocation_line_ids.payment_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:238 | Không | - | amount_residual, payment_state | - | - | - | - | - |
| 2 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:160 | Có | 1/1 | amount_residual | - | - | - | - | ghi đè chuẩn |
| 3 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:388 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_journal_id`
Decorator: `api.depends('employee_journal_id', 'payment_method_line_id', 'expense_workflow_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:273 | Không | - | journal_id | - | - | - | - | - |
| 2 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:176 | Không | - | journal_id | - | - | - | - | ghi đè chuẩn |
| 3 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:202 | Có | 1/1 | journal_id | - | - | - | - | ghi đè chuẩn |

### `_compute_payment_state_new`
Decorator: `api.depends('allocation_line_ids.payment_ids.state', 'approved_amount', 'account_move_ids.state', 'payment_amount', 'return_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:286 | Không | - | payment_state | - | - | - | - | - |
| 2 | hotfix_xb_approval_payment_state | Tùy chỉnh Xboss | models/hr_expense_sheet_new.py:39 | Không | - | payment_state | - | - | - | - | - |
| 3 | hotfix_approval_payment_widget_10 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:14 | Không | - | payment_state | - | - | - | - | - |

### `_do_create_moves_custom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:433 | Không | - | - | tạo account.move; tạo account.move; tạo account.move; tạo account.move | - | - | Some expenses have not had their 'Vendor' entered. Please enter 'Vendor' for all expenditures !; Journal %s is not a miscellaneous journal. Please select a miscellaneous journal. | - |
| 2 | hotfix_xb_approval_17 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:10 | Không | - | journal_id, move_type | tạo account.move | - | - | - | **ghi đè không super** |
| 3 | hotfix_xb_approval_29 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:54 | Không | - | journal_id, move_type | tạo account.move; tạo account.move | - | - | - | **ghi đè không super** |

### `_do_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:658 | Không | - | approval_state | - | - | 1 | - | gọi write |
| 2 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:135 | Có | 0/1 | tax_ids | - | - | - | - | ghi đè chuẩn |
| 3 | hotfix_xb_hr_expense_emp_adv_request_2 | Tùy chỉnh Xboss | model/hr_expense_sheet.py:18 | Có | 0/1 | tax_ids | - | - | - | - | ghi đè chuẩn |

### `_filter_advance_union_line_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_advance_opening | Tùy chỉnh Xboss | models/hr_expense_sheet.py:15 | Không | - | - | - | - | - | - | - |
| 2 | xb_approval_project | Tùy chỉnh Xboss | models/hr_expense_sheet.py:33 | Có | 0/2 | - | - | - | 1 | - | - |
| 3 | hotfix_xb_hr_expense_advance_opening_2 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:10 | Có | 2/0 | - | - | - | - | - | - |

### `_onchange_outstanding_line_id`
Decorator: `api.onchange('outstanding_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:852 | Không | - | expense_line_ids, outstanding_line_id | - | - | - | - | gọi _check_invoice_in_other_sheets,_check_invoice_not_in_sheet,_get_reference_document_from_source,_prepare_expense_value_from_invoice |
| 2 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:257 | Có | 0/0 | construction_support_cost_ids, outstanding_line_id | - | - | - | - | gọi _check_invoice_in_other_sheets,_check_invoice_not_in_sheet,_get_reference_document_from_source,_prepare_expense_value_from_invoice |
| 3 | hotfix_jva_1 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:247 | Có | 0/0 | construction_support_cost_ids, outstanding_line_id | - | - | - | - | gọi _check_invoice_in_other_sheets,_check_invoice_not_in_sheet,_get_reference_document_from_source,_prepare_expense_value_from_invoice |

### `_pre_update_move_vals_before_create`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:276 | Không | - | is_storno, price_unit, quantity | - | - | - | - | - |
| 2 | xb_account_adjust | Tùy chỉnh Xboss | models/hr_expense_sheet.py:63 | Có | 0/2 | price_subtotal, price_total | - | - | - | - | - |
| 3 | hotfix_xb_approval_37 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:69 | Không | - | is_storno | - | - | - | - | **ghi đè không super** |

### `action_register_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:565 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance | Tùy chỉnh Xboss | models/hr_expense_sheet.py:55 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:708 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn; gọi action_approve_expense_sheets,action_sheet_move_create_custom |

### `check_advance_amount_over_purchase_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1252 | Không | - | - | - | - | 1 | The total advance amount (%s) cannot be greater than the purchase amount (%s). | - |
| 2 | hotfix_xb_approval_24 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:10 | Không | - | - | - | - | 1 | The total advance amount (%s) cannot be greater than the purchase amount (%s). | **ghi đè không super** |
| 3 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:145 | Có | 0/2 | - | - | - | - | The total advance amount (%s) cannot be greater than the blanket order amount (%s). | - |

### `get_context_to_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:545 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1368 | Có | 0/2 | auto_post_transfer_partner, force_automatic_entry_wizard_total_amount, force_groupby_multi_partner | - | - | - | - | - |
| 3 | hotfix_xb_approval_42 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:29 | Có | 0/2 | auto_post_transfer_partner, default_total_amount, force_automatic_entry_wizard_total_amount, force_groupby_multi_partner | - | - | - | - | - |

### `is_multiple_vendors`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:637 | Không | - | - | - | - | - | - | gọi get_vendor_to_allocate |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:999 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi get_vendor_to_allocate |
| 3 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:208 | Có | 1/0 | - | - | - | - | - | - |

### `_check_can_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:631 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1104 | Có | 0/2 | - | - | - | - | You cannot approve this request because some of the bills are still in draft state. | ghi đè chuẩn |

### `_check_can_create_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:645 | Không | - | - | - | - | - | You can only generate accounting entry for approved expense(s).; Please specify an expense journal in order to generate accounting entries.; The work email of some employees is missing. Please add it  | - |
| 2 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:271 | Có | 0/1 | - | - | - | - | Some expenses have not had their 'Accounting Date' entered. Please enter 'Accounting Date' for all expenditures before post reporting! | ghi đè chuẩn |

### `_check_vendor_not_config_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:427 | Không | - | - | - | - | - | Vendor %s have not had their 'Account Payable' entered. Please enter 'Account Payable' ! | gọi _get_expense_lines_to_invoice |
| 2 | cc1_parent_account | Tùy chỉnh Xboss | models/hr_expense_sheet.py:8 | Có | 0/4 | - | - | - | - | Account Payable of Vendor %s is configured as view only ! | gọi _get_expense_lines_to_invoice |

### `_compute_amount_residual_new`
Decorator: `api.depends('allocation_line_ids.payment_ids.state', 'approved_amount', 'payment_amount', 'return_amount', 'allocation_line_ids.move_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:237 | Không | - | amount_residual | - | - | - | - | gọi _get_sheet_paid_amount,_get_sheet_to_payment_amount |
| 2 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/hr_expense_sheet.py:280 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_available_advance_union_line_ids`
Decorator: `api.depends('employee_id', 'expense_workflow_id', 'currency_id', 'company_id', 'advance_line_ids', 'partner_id', 'company_id', 'analytic_distribution')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_advance_opening | Tùy chỉnh Xboss | models/hr_expense_sheet.py:33 | Không | - | available_advance_union_line_ids | - | - | - | - | gọi _filter_advance_union_line_ids,_load_employee_advance_auto_domain |
| 2 | xb_approval_project | Tùy chỉnh Xboss | models/hr_expense_sheet.py:49 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_currency_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:316 | Không | - | currency_id | - | - | - | - | - |
| 2 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:178 | Có | 1/1 | currency_id | - | - | - | - | ghi đè chuẩn |

### `_compute_invisible_payment`
Decorator: `api.depends('expense_line_ids.reimbursed_in_payslip')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:215 | Không | - | invisible_payment | - | - | - | - | - |
| 2 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/hr_expense_sheet.py:31 | Có | 0/2 | invisible_payment | - | - | - | - | - |

### `_compute_is_editable`
Decorator: `api.depends_context('uid')`, `api.depends('employee_id', 'user_id', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:386 | Không | - | is_editable | - | - | - | - | - |
| 2 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:624 | Không | - | is_editable | - | - | - | - | ghi đè chuẩn |

### `_compute_jva_amounts`
Decorator: `api.depends('expense_line_ids.total_amount_currency', 'expense_line_ids.jva_type', 'expense_line_ids.jva_paid_amount', 'expense_line_ids.jva_remain_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:32 | Không | - | jva_construction_support_cost, jva_operating_cost, jva_paid_amount, jva_remain_amount | - | - | - | - | - |
| 2 | hotfix_xb_approval_53 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:19 | Không | - | jva_construction_support_cost, jva_operating_cost, jva_paid_amount, jva_remain_amount | - | - | - | - | - |

### `_compute_jva_total_advance_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:22 | Không | - | jva_total_advance_amount | - | - | - | - | - |
| 2 | hotfix_jva_1 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:195 | Không | - | jva_total_advance_amount | - | - | - | - | - |

### `_compute_misc_entry_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:308 | Không | - | customer_invoice_count, misc_entry_count, vendor_bill_count | - | - | - | - | gọi _get_move_ids_from_reference_ipc |
| 2 | hotfix_xb_hr_expense_employee_advance_request_3 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:16 | Có | 0/1 | misc_entry_count | - | - | - | - | - |

### `_compute_nb_account_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:369 | Không | - | nb_account_move | - | - | - | - | - |
| 2 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:198 | Không | - | nb_account_move | - | - | - | - | ghi đè chuẩn |

### `_compute_nb_account_move_ref`
Decorator: `api.depends(lambda self: self._nb_account_move_ref_depends())`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:195 | Không | - | nb_account_move_ref | - | - | - | - | gọi _get_reference_ids_from_requirement_documents,_nb_account_move_ref_depends |
| 2 | hotfix_xb_approval_23 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:15 | Không | - | nb_account_move_ref | - | - | - | - | gọi _nb_account_move_ref_depends |

### `_compute_payment_amount`
Decorator: `api.depends('balance_amount', 'expense_workflow_id', 'is_joint_venture_agreement', 'jva_reimbursement_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:483 | Không | - | payment_amount | - | - | - | - | - |
| 2 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:56 | Có | 1/1 | payment_amount | - | - | - | - | - |

### `_compute_payments_widget_reconciled_info`
Decorator: `api.depends('approved_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/hr_expense_sheet.py:135 | Không | - | payments_widget | - | - | 1 | - | - |
| 2 | hotfix_approval_payment_widget_2 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:156 | Không | - | payments_widget | - | - | 1 | - | - |

### `_compute_state`
Decorator: `api.depends('amount_residual', 'account_move_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:293 | Không | - | state | - | - | - | - | - |
| 2 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:220 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_use_account_payable`
Decorator: `api.depends('has_invoice')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:343 | Không | - | use_account_payable | - | - | - | - | - |
| 2 | hotfix_xb_approval_42 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:26 | Có | 0/0 | - | - | - | - | - | - |

### `_create_joint_venture_payable_transfer_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:165 | Không | - | - | tạo account.automatic.entry.wizard | - | 2 | Corresponding account is not set for the workflow. Please contact the administrator. | gọi _get_default_employee_journal_id,_get_employee_advance_account_id |
| 2 | hotfix_xb_approval_50 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:13 | Không | - | ref | tạo account.automatic.entry.wizard | - | 2 | Corresponding account is not set for the workflow. Please contact the administrator. | **ghi đè không super**; gọi _get_default_employee_journal_id,_get_employee_advance_account_id |

### `_create_payable_transfer_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:557 | Không | - | expense_sheet_id | tạo account.automatic.entry.wizard | - | 2 | - | gọi _get_default_employee_journal_id,_get_employee_advance_account_id,get_context_to_transfer |
| 2 | hotfix_xb_approval_42 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:53 | Không | - | expense_sheet_id | tạo account.automatic.entry.wizard | - | 2 | - | **ghi đè không super**; gọi _get_default_employee_journal_id,_get_employee_advance_account_id,get_context_to_transfer |

### `_do_create_joint_venture_payable_transfer_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:94 | Không | - | expense_sheet_id, ref | tạo account.move | - | 1 | - | message_post |
| 2 | hotfix_xb_approval_50 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:62 | Không | - | expense_sheet_id, ref | tạo account.move | - | 1 | - | **ghi đè không super**; message_post |

### `_do_create_payable_transfer_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:531 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_approval_42 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:39 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_generate_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:110 | Không | - | - | - | - | - | - | số CT hr.expense.sheet |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1009 | Có | 1/0 | - | - | - | - | - | - |

### `_get_attachment_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:592 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:619 | Có | 1/0 | - | - | - | - | - | - |

### `_get_expense_account_destination`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:769 | Không | - | - | - | - | 2 | No work contact found for the employee %s, please configure one. | - |
| 2 | hotfix_xb_approval_2 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:9 | Không | - | - | - | - | 3 | No work contact found for the employee %s, please configure one. | **ghi đè không super**; ghi đè chuẩn |

### `_get_expense_lines_to_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:331 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1016 | Có | 0/2 | - | - | - | - | - | - |

### `_get_expense_vendor_partner_payable_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:656 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_approval_36 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:66 | Không | - | - | - | - | 1 | - | **ghi đè không super** |

### `_get_journal_invalid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:369 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1445 | Có | 1/0 | - | - | - | - | - | - |

### `_get_matched_credit_to_check_over_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1266 | Không | - | - | - | - | 1 | - | - |
| 2 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/hr_expense_sheet.py:302 | Có | 0/1 | - | - | - | - | - | - |

### `_get_matched_debit_to_check_over_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1263 | Không | - | - | - | - | 1 | - | - |
| 2 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/hr_expense_sheet.py:298 | Có | 0/1 | - | - | - | - | - | - |

### `_get_outstanding_options`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:540 | Không | - | - | - | - | - | - | - |
| 2 | xb_approval_project | Tùy chỉnh Xboss | models/hr_expense_sheet.py:10 | Có | 0/7 | outstanding_by_project | - | - | - | - | - |

### `_get_partner_payable_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:652 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1142 | Có | 0/2 | - | - | - | - | - | - |

### `_get_payment_misc_lines_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:280 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_approval_payment_widget_10 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:9 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_reference_document_from_source`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1110 | Không | - | - | - | - | - | - | - |
| 2 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:102 | Có | 3/0 | - | - | - | - | - | - |

### `_get_sheet_payment_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:243 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_approval_payment_state | Tùy chỉnh Xboss | models/hr_expense_sheet_new.py:10 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_zero_refund_outstanding_line_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:549 | Không | - | - | - | - | 1 | - | gọi _get_outstanding_options |
| 2 | hotfix_xb_hr_expense_employee_advance_request_4 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:12 | Không | - | - | - | - | 1 | - | **ghi đè không super**; gọi _get_outstanding_options |

### `_is_enable_watermark_attachment_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_attachment_watermark | Tùy chỉnh Xboss | models/hr_expense_sheet.py:7 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_workflow_attachment_watermark_2 | Tùy chỉnh Xboss | models/enable_watermark.py:22 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_is_zero_refund_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:546 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_hr_expense_employee_advance_request_4 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:9 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_nb_account_move_ref_depends`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:179 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_approval_23 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:9 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_prepare_bills_vals_custom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:285 | Không | - | attachment_ids, currency_id, date, expense_line_ids, invoice_date, is_storno, line_ids, move_type, partner_id, ref, serial_no | tạo ?; tạo ? | - | - | - | gọi _pre_update_move_vals_before_create,_prepare_bills_vals,_prepare_move_vals |
| 2 | hotfix_xb_approval_62 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:65 | Không | - | attachment_ids, currency_id, date, expense_line_ids, invoice_date, is_storno, line_ids, move_type, partner_id, ref, serial_no | tạo ?; tạo ? | - | - | - | **ghi đè không super**; gọi _pre_update_move_vals_before_create,_prepare_bills_vals,_prepare_move_vals |

### `_prepare_expense_value_from_purchase`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1071 | Không | - | - | - | - | 1 | - | ref xb_hr_expense_employee_advance_request.vendor_advance_product |
| 2 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense_sheet.py:19 | Có | 0/3 | price_unit | - | - | - | - | - |

### `_prepare_expense_value_from_purchase_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:61 | Không | - | purchase_id, requisition_id | - | - | 1 | - | ref xb_hr_expense_employee_advance_request.vendor_advance_product |
| 2 | xb_hr_expense_compute_price | Tùy chỉnh Xboss | models/hr_expense_sheet.py:26 | Có | 0/3 | price_unit | - | - | - | - | - |

### `_prepare_misc_entry_ctp_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:351 | Không | - | - | - | - | - | - | gọi _get_expense_vendor_account_payable_id,_get_expense_vendor_partner_payable_id |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1436 | Có | 0/2 | amount_currency | - | - | - | - | - |

### `_should_keep_construction_support_cost_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:213 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_approval_52 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:8 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_strip_construction_support_cost_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:220 | Không | - | - | - | - | - | - | gọi _should_keep_construction_support_cost_ids |
| 2 | hotfix_xb_approval_52 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:15 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _should_keep_construction_support_cost_ids |

### `action_open_account_moves_required_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:220 | Không | - | - | - | - | - | - | gọi _get_reference_ids_from_requirement_documents |
| 2 | hotfix_xb_approval_23 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:24 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `action_open_customer_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:206 | Không | - | - | - | - | - | - | gọi _get_move_ids_from_reference_ipc |
| 2 | hotfix_xb_hr_expense_employee_advance_request_3 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:25 | Có | 1/6 | - | - | - | - | - | gọi _get_move_ids_from_reference_ipc |

### `action_open_misc_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1212 | Không | - | - | - | - | - | - | gọi _get_move_ids_from_reference_ipc |
| 2 | hotfix_xb_hr_expense_employee_advance_request_3 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:6 | Có | 1/4 | - | - | - | - | - | - |

### `action_open_vendor_bills_required_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:228 | Không | - | - | - | - | - | - | gọi _get_reference_ids_from_requirement_documents |
| 2 | hotfix_xb_approval_23 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:37 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `action_reset_expense_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:561 | Không | - | - | - | - | - | - | gọi _do_reset_approval,_do_reverse_moves |
| 2 | sale_expense | Chuẩn Odoo | models/hr_expense_sheet.py:86 | Có | 0/2 | - | - | - | - | - | gọi _sale_expense_reset_sol_quantities |

### `action_sheet_move_create`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:557 | Không | - | - | - | - | - | - | gọi _check_can_create_move,_do_create_moves |
| 2 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/hr_expense_sheet.py:60 | Có | 0/4 | state | - | - | 1 | - | ghi đè chuẩn |

### `action_sheet_move_create_custom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:266 | Không | - | - | - | - | - | - | gọi _check_can_create_move,_do_create_moves_custom |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1155 | Có | 0/2 | - | - | - | - | - | gọi action_reconcile_employee_advance |

### `check_auto_post_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:666 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1246 | Có | 0/2 | - | - | - | - | - | - |

### `check_payment_amount_over_open_entries_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_approval_24 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:20 | Không | - | - | - | - | 2 | The total payment amount (%s) cannot be greater than the open entries amount (%s). | - |
| 2 | hotfix_jva_1 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:262 | Có | 0/3 | - | - | - | 2 | The total payment amount (%s) cannot be greater than the open entries amount (%s). | - |

### `get_journal_items_to_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:526 | Không | - | - | - | - | - | - | gọi _get_employee_advance_account_id |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1358 | Có | 0/2 | - | - | - | 1 | - | - |

### `get_vendor_to_allocate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:643 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1006 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `set_to_paid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:623 | Không | - | state | - | - | - | - | gọi write |
| 2 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/hr_expense_sheet.py:37 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `sheet_get_journal_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:194 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/hr_expense_sheet.py:34 | Có | 0/3 | - | - | - | - | - | - |

### `update_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:101 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_analytic | Tùy chỉnh Xboss | models/hr_expense_sheet.py:63 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_approval_report_get_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval_report | Tùy chỉnh Xboss | models/hr_expense_sheet.py:9 | Không | - | - | - | - | - | - | - |

### `_check_advance_entries_posted_for_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1321 | Không | - | - | - | - | - | Cannot create payment. Advance document %s is not in Posted status. Please check and complete the document before continuing.; Cannot create payment. No posted advance document found for %s. Please ch | - |

### `_check_advance_in_other_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:434 | Không | - | - | - | - | - | Your selected advance already added in another expense sheet: {} | gọi _get_advance_in_other_sheets |

### `_check_advance_lines_cancelled`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1313 | Không | - | - | - | - | - | The advance has been cancelled: %s | - |

### `_check_advance_lines_link`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1307 | Không | - | - | - | - | - | Invalid advances due to missing links, please check again. | - |

### `_check_advance_union_in_other_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_advance_opening | Tùy chỉnh Xboss | models/hr_expense_sheet.py:126 | Không | - | - | - | - | - | Your selected advance already added in another expense sheet: {} | gọi _get_advance_union_in_other_sheets |

### `_check_approved_amount`
Decorator: `api.constrains('approved_amount', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1451 | Không | - | - | - | - | - | The total approved amount must be greater than zero. Please check again. | - |

### `_check_can_refuse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:636 | Không | - | - | - | - | - | - | - |

### `_check_can_reset_approval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:641 | Không | - | - | - | - | - | Only HR Officers or the concerned employee can reset to draft. | - |

### `_check_employee`
Decorator: `api.constrains('expense_line_ids', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:430 | Không | - | - | - | - | - | You cannot add expenses of another employee. | - |

### `_check_expense_line_ids_exists`
Decorator: `api.constrains('expense_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/hr_expense_sheet.py:68 | Không | - | - | - | - | - | Expense report must have at least one expense | - |

### `_check_expense_lines_company`
Decorator: `api.constrains('expense_line_ids', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:436 | Không | - | - | - | - | - | An expense report must contain only lines from the same company. | - |

### `_check_invoice_in_other_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:822 | Không | - | - | - | - | - | Your selected bills already added in another request: {} | gọi _get_invoice_in_other_sheets |

### `_check_invoice_not_in_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:816 | Không | - | - | - | - | - | - | - |

### `_check_jva_reimbursement_amount`
Decorator: `api.constrains('jva_reimbursement_amount', 'jva_paid_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_approval_49 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:10 | Không | - | - | - | - | - | - | - |

### `_check_payment_deadline`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1172 | Không | - | - | - | - | 1 | The payment deadline must be greater than the minimum payment cycle days (%s days) from today. | - |

### `_check_payment_mode`
Decorator: `api.constrains('expense_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:418 | Không | - | - | - | - | - | All expenses in an expense report must have the same "paid by" criteria. | - |

### `_check_purchase_in_other_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1035 | Không | - | - | - | - | - | Your selected purchase already added in another request: {} | gọi _get_purchase_in_other_sheets |

### `_check_purchase_not_in_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1029 | Không | - | - | - | - | - | - | - |

### `_check_purchase_requisition_in_other_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:134 | Không | - | - | - | - | - | Your selected purchase or blanket order already added in another request: {} | gọi _get_purchase_requisition_in_other_sheets |

### `_check_purchase_requisition_not_in_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:111 | Không | - | - | - | - | - | - | - |

### `_check_reimbursement_advance_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1162 | Không | - | - | - | - | - | All advances must use the same advance account. Please contact the support team.; You may only perform a reimbursement for a partner. Please check the partners you have selected in the advance payment | - |

### `_check_reimbursement_exceeding_advance`
Decorator: `api.constrains('expense_workflow_id', 'advance_line_ids', 'expense_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1457 | Không | - | - | - | - | - | The total paid amount cannot exceed the total advance amount. | - |

### `_check_state_moves_and_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:583 | Không | - | - | - | - | 1 | You must cancel all invoices and payments of the expense sheet, before you reset to draft or cancel that expense sheet '%s' | - |

### `_check_total_amount`
Decorator: `api.constrains('total_amount', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:154 | Không | - | - | - | - | - | The total payment request amount must be greater than zero. Please check again. | - |

### `_check_unique_code_cross_models`
Decorator: `api.constrains('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1464 | Không | - | - | - | - | 2 | The code '%s' already exists in the system. Please check again.; The code '%s' already exists in Advance. Please check again. | - |

### `_check_valid_expense_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1427 | Không | - | - | - | - | - | - | - |

### `_compute_accounting_date`
Decorator: `api.depends('account_move_ids.date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:374 | Không | - | accounting_date | - | - | - | - | - |

### `_compute_additional_attachment_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:391 | Không | - | additional_attachment_ids, main_attachment_ids | - | - | - | - | gọi _get_additional_attachment_ids,_get_attachment_ids |

### `_compute_approved_amount`
Decorator: `api.depends('expense_line_ids.approved_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:594 | Không | - | approved_amount | - | - | - | - | - |

### `_compute_available_advance_line_ids`
Decorator: `api.depends('employee_id', 'expense_workflow_id', 'currency_id', 'company_id', 'advance_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:397 | Không | - | available_advance_line_ids | - | - | - | - | gọi _load_employee_advance_domain |

### `_compute_available_purchase_line_ids`
Decorator: `api.depends('partner_id', 'expense_workflow_id', 'currency_id', 'company_id', 'expense_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:409 | Không | - | available_purchase_line_ids | - | - | - | - | gọi _load_purchase_domain |

### `_compute_available_requisition_purchase_union_ids`
Decorator: `api.depends('partner_id', 'expense_workflow_id', 'currency_id', 'company_id', 'expense_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:35 | Không | - | available_requisition_purchase_union_ids | - | - | - | - | gọi _load_purchase_requisition_domain |

### `_compute_balance_amount`
Decorator: `api.depends('expense_workflow_id', 'advance_line_ids', 'approved_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:493 | Không | - | balance_amount, balance_amount_display, balance_negative_amount | - | - | - | - | - |

### `_compute_blanket_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:15 | Không | - | blanket_count | - | - | - | - | - |

### `_compute_can_approve`
Decorator: `api.depends_context('uid')`, `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:337 | Không | - | can_approve, cannot_approve_reason | - | - | - | - | - |

### `_compute_can_reset`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:330 | Không | - | can_reset | - | - | - | - | - |

### `_compute_company_currency_id`
Decorator: `api.depends('company_id', 'expense_workflow_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:152 | Không | - | company_currency_id | - | - | - | - | - |

### `_compute_department_id`
Decorator: `api.depends('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:146 | Không | - | department_id | - | - | - | - | - |

### `_compute_document_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:123 | Không | - | documents_count | - | - | - | - | gọi _get_additional_attachment_ids,_get_attachment_ids |

### `_compute_domain_jcl_ids`
Decorator: `api.depends('advance_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/hr_expense_sheet.py:21 | Không | - | domain_jcl_ids | - | - | - | - | - |

### `_compute_domain_jcs_ids`
Decorator: `api.depends('advance_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/hr_expense_sheet.py:16 | Không | - | domain_jcs_ids | - | - | - | - | - |

### `_compute_duplicated_ref_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_unique_ref | Tùy chỉnh Xboss | models/hr_expense_sheet.py:15 | Không | - | display_warning_duplicate_ref, duplicated_bill_ref_ids, duplicated_payment_ref_ids, duplicated_ref_ids | - | - | - | - | - |

### `_compute_expense_has_invoice`
Decorator: `api.depends('expense_workflow_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:141 | Không | - | has_invoice | - | - | - | - | - |

### `_compute_from_employee_id`
Decorator: `api.depends('employee_id', 'employee_id.department_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:379 | Không | - | department_id, user_id | - | - | - | - | - |

### `_compute_has_invoice`
Decorator: `api.depends('expense_line_ids', 'expense_line_ids.to_invoice')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:208 | Không | - | has_invoice | - | - | - | - | - |

### `_compute_has_reimbursed_by_payslip_expense`
Decorator: `api.depends('expense_line_ids.reimbursed_in_payslip', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/hr_expense_sheet.py:24 | Không | - | has_reimbursed_by_payslip_expense | - | - | - | - | - |

### `_compute_is_advance_exceeding_paid_amount`
Decorator: `api.depends('expense_workflow_id', 'expense_workflow_id.type', 'expense_workflow_id.workflow_mode', 'advance_line_ids', 'advance_line_ids.residual_amount', 'total_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:162 | Không | - | is_advance_exceeding_paid_amount | - | - | - | - | - |

### `_compute_is_duplicate_expense`
Decorator: `api.depends('expense_line_ids.vendor_id', 'expense_line_ids.reference', 'expense_line_ids.duplicate_expense_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:368 | Không | - | is_duplicate_expense | - | - | - | - | - |

### `_compute_is_multiple_currency`
Decorator: `api.depends('expense_line_ids.currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:324 | Không | - | is_multiple_currency | - | - | - | - | - |

### `_compute_is_mutli_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:383 | Không | - | is_mutli_partner | - | - | - | - | - |

### `_compute_job_cost_line_count`
Decorator: `api.depends('expense_line_ids.job_cost_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/hr_expense_sheet.py:26 | Không | - | job_cost_line_count | - | - | - | - | - |

### `_compute_journal_items_in_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:324 | Không | - | journal_items_count | - | - | - | - | - |

### `_compute_lastest_payment_date`
Decorator: `api.depends('payment_ids.state', 'payment_ids.date', 'allocation_line_ids.payment_ids.state', 'allocation_line_ids.payment_ids.date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_subcontractor_contract_advance_payment_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:44 | Không | - | lastest_payment_date | - | - | - | - | gọi sheet_get_payment_ids |

### `_compute_loan_disbursement_count`
Decorator: `api.depends('disbursement_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/hr_expense_sheet.py:12 | Không | - | loan_disbursement_count | - | - | - | - | - |

### `_compute_main_attachment`
Decorator: `api.depends('expense_line_ids.attachment_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:305 | Không | - | message_main_attachment_id | - | - | - | - | - |

### `_compute_mpr_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/hr_expense_sheet.py:30 | Không | - | job_sheet_count, mpr_count | - | - | - | - | - |

### `_compute_nb_expense`
Decorator: `api.depends('expense_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:364 | Không | - | nb_expense | - | - | - | - | - |

### `_compute_paid_amount`
Decorator: `api.depends('payment_ids.amount', 'payment_ids.state', 'payment_ids.date', 'payment_ids.currency_id', 'payment_ids.payment_type', 'allocation_line_ids.payment_ids.amount', 'allocation_line_ids.payment_ids.state', 'allocation_line_ids.payment_ids.date', 'allocation_line_ids.payment_ids.currency_id', 'allocation_line_ids.payment_ids.payment_type', 'currency_id', 'company_id', 'expense_workflow_id', 'balance_amount', 'return_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_subcontractor_contract_advance_payment_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:36 | Không | - | paid_amount | - | - | - | - | gọi _get_sheet_paid_amount |

### `_compute_partner_recognition_id`
Decorator: `api.depends('payment_mode', 'work_contact_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:94 | Không | - | partner_recognition_id | - | - | - | - | - |

### `_compute_payment_method_line_id`
Decorator: `api.depends('selectable_payment_method_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:268 | Không | - | payment_method_line_id | - | - | - | - | - |

### `_compute_payment_mode`
Decorator: `api.depends('expense_workflow_id', 'expense_workflow_id.paid_by')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:160 | Không | - | payment_mode | - | - | - | - | - |

### `_compute_payment_reference`
Decorator: `api.depends('payment_ids', 'payment_ids.name', 'payment_ids.state', 'allocation_line_ids.payment_ids', 'allocation_line_ids.payment_ids.name', 'allocation_line_ids.payment_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_subcontractor_contract_advance_payment_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:25 | Không | - | payment_reference | - | - | - | - | gọi sheet_get_payment_ids |

### `_compute_payments_count`
Decorator: `api.depends('payment_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:203 | Không | - | payments_count | - | - | - | - | gọi sheet_get_payment_ids |

### `_compute_payslip_ids`
Decorator: `api.depends('expense_line_ids.hr_payslip_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/hr_expense_sheet.py:14 | Không | - | payslip_ids | - | - | - | - | - |

### `_compute_payslips_count`
Decorator: `api.depends('payslip_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/hr_expense_sheet.py:19 | Không | - | payslips_count | - | - | - | - | - |

### `_compute_product_ids`
Decorator: `api.depends('expense_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:425 | Không | - | product_ids | - | - | - | - | - |

### `_compute_project_analytic_ids`
Decorator: `api.depends('expense_line_ids.analytic_distribution', 'expense_workflow_id', 'expense_line_ids.original_analytic_account_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:352 | Không | - | project_analytic_ids | - | - | 1 | - | - |

### `_compute_purchase_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:330 | Không | - | purchase_count, subcontractor_count | - | - | - | - | - |

### `_compute_recovery_amount`
Decorator: `api.depends('expense_line_ids.operation_type', 'expense_line_ids.total_amount_currency')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:76 | Không | - | recovery_amount | - | - | - | - | - |

### `_compute_retention_amount`
Decorator: `api.depends('expense_line_ids.operation_type', 'expense_line_ids.total_amount_currency')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:71 | Không | - | retention_amount | - | - | - | - | - |

### `_compute_sale_order_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_expense | Chuẩn Odoo | models/hr_expense_sheet.py:14 | Không | - | sale_order_count | - | - | - | - | - |

### `_compute_selectable_payment_method_line_ids`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:281 | Không | - | selectable_payment_method_line_ids | - | - | - | - | - |

### `_compute_transfer_amount`
Decorator: `api.depends('balance_amount', 'return_amount', 'expense_workflow_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:473 | Không | - | transfer_amount | - | - | - | - | - |

### `_create_retention_recovery_entry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:319 | Không | - | - | tạo account.move | - | - | Retention journal is not set for workflow. Please contact administrator to set it.; Recovery journal is not set for workflow. Please contact administrator to set it. | - |

### `_default_employee_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:35 | Không | - | - | - | - | - | - | - |

### `_default_journal_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:39 | Không | - | - | - | - | - | - | gọi default_get |

### `_default_vendor_bill_journal_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:61 | Không | - | - | - | - | - | - | - |

### `_do_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:662 | Không | - | approval_date, approval_state, user_id | - | - | - | - | gọi activity_update |

### `_do_create_recovery_entry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:352 | Không | - | - | - | - | - | - | gọi _create_retention_recovery_entry |

### `_do_create_retention_entry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:349 | Không | - | - | - | - | - | - | gọi _create_retention_recovery_entry |

### `_do_refuse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:675 | Không | - | approval_state | - | - | - | You cannot cancel an expense sheet linked to a journal entry | message_post_with_source; gọi activity_update |

### `_do_reset_approval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:671 | Không | - | accounting_date, approval_state | - | - | 1 | - | gọi activity_update |

### `_do_reverse_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:712 | Không | - | - | - | - | 1 | - | - |

### `_filter_role_user_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:640 | Có | 0/2 | - | - | - | - | - | - |

### `_get_additional_attachment_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:614 | Có | 0/2 | - | - | - | - | - | - |

### `_get_advance_in_other_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:444 | Không | - | - | - | - | - | - | - |

### `_get_advance_lines_sorted`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1377 | Không | - | - | - | - | - | - | - |

### `_get_advance_union_in_other_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_advance_opening | Tùy chỉnh Xboss | models/hr_expense_sheet.py:113 | Không | - | - | - | - | - | - | - |

### `_get_all_reconciled_expense_partials`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/hr_expense_sheet.py:205 | Không | - | - | - | - | - | - | - |

### `_get_allocation_line_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/hr_expense_sheet.py:293 | Có | 0/2 | - | - | - | - | - | - |

### `_get_approved_amount_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:228 | Không | - | - | - | - | - | - | - |

### `_get_attachment_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:598 | Có | 0/3 | - | - | - | - | - | - |

### `_get_common_employee_advance_auto_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_advance_opening | Tùy chỉnh Xboss | models/hr_expense_sheet.py:42 | Không | - | - | - | - | - | - | - |

### `_get_common_employee_advance_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:506 | Không | - | - | - | - | - | - | - |

### `_get_default_employee_journal_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:649 | Không | - | - | - | - | - | - | - |

### `_get_default_payment_amount_by_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:756 | Không | - | - | - | - | - | - | - |

### `_get_expense_id_by_invoice_item`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:768 | Không | - | - | - | - | - | - | - |

### `_get_invoice_in_other_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:832 | Không | - | apr_move_line_id.id, expense.move_line_id.id | - | - | - | - | - |

### `_get_mail_thread_data_attachments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:618 | Có | 0/1 | - | - | - | - | - | gọi _get_attachment_ids |

### `_get_move_ids_from_reference_ipc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:200 | Không | - | - | - | - | - | - | gọi _get_reference_ids_from_requirement_documents |

### `_get_move_lines_to_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:934 | Không | - | - | - | - | - | - | gọi _get_advance_lines_sorted,_get_employee_advance_account_id |

### `_get_outstanding_invoice_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:925 | Không | - | - | - | - | - | - | - |

### `_get_outstanding_invoice_product`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:917 | Không | - | - | - | - | - | - | ref xb_hr_expense_employee_advance_request.vendor_product_product |

### `_get_outstanding_invoice_ref`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:922 | Không | - | - | - | - | - | - | - |

### `_get_payment_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:726 | Không | - | - | - | - | - | - | gọi sheet_get_payment_ids |

### `_get_purchase_in_other_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1045 | Không | - | - | - | - | - | - | - |

### `_get_purchase_requisition_in_other_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:119 | Không | - | - | - | - | - | - | - |

### `_get_reference_ids_from_requirement_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:184 | Không | - | - | - | - | - | - | - |

### `_get_responsible_for_approval`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:760 | Không | - | - | - | - | - | - | - |

### `_get_retention_recovery_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:222 | Không | - | - | - | - | - | - | - |

### `_get_sale_order_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_expense | Chuẩn Odoo | models/hr_expense_sheet.py:18 | Không | - | - | - | - | - | - | - |

### `_get_view`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_subcontractor_contract_advance_payment_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:51 | Có | 0/3 | - | - | - | - | - | ref xb_subcontractor_contract_advance_payment_request.view_hr_expense_sheet_tree |

### `_get_workflow_signing_date_pattern`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval_report | Tùy chỉnh Xboss | models/hr_expense_sheet.py:28 | Không | - | - | - | - | - | - | - |

### `_load_employee_advance_auto_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_advance_opening | Tùy chỉnh Xboss | models/hr_expense_sheet.py:48 | Không | - | - | - | - | - | - | gọi _get_common_employee_advance_auto_domain |

### `_load_employee_advance_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:524 | Không | - | - | - | - | - | - | gọi _get_common_employee_advance_domain |

### `_load_purchase_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:513 | Không | - | - | - | - | - | - | - |

### `_load_purchase_requisition_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:26 | Không | - | - | - | - | - | - | - |

### `_load_records_create`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_analytic | Tùy chỉnh Xboss | models/hr_expense_sheet.py:9 | Có | 1/0 | - | - | - | 1 | - | - |

### `_message_auto_subscribe_followers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:507 | Có | 0/2 | - | - | - | - | - | - |

### `_onchange_advance_union_id`
Decorator: `api.onchange('advance_union_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_advance_opening | Tùy chỉnh Xboss | models/hr_expense_sheet.py:106 | Không | - | advance_line_ids, advance_union_id | - | - | - | - | gọi _check_advance_union_in_other_sheets,_prepare_advance_union_line_vals |

### `_onchange_auto_advance_id`
Decorator: `api.onchange('auto_advance_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:457 | Không | - | advance_line_ids, auto_advance_id | - | - | - | - | gọi _check_advance_in_other_sheets,_prepare_advance_line_vals |

### `_onchange_auto_purchase_id`
Decorator: `api.onchange('auto_purchase_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1059 | Không | - | auto_purchase_id, expense_line_ids | - | - | - | - | gọi _check_purchase_in_other_sheets,_check_purchase_not_in_sheet,_get_reference_document_from_source,_prepare_expense_value_from_purchase |

### `_onchange_employee_id`
Decorator: `api.onchange('employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:188 | Không | - | - | - | - | 1 | - | - |

### `_onchange_expense_workflow_id`
Decorator: `api.onchange('expense_workflow_id', 'allow_direct_payable_payment')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_hr_expense_emp_adv_request_2 | Tùy chỉnh Xboss | model/hr_expense_sheet.py:11 | Có | 0/1 | has_invoice | - | - | - | - | - |

### `_onchange_partner_id`
Decorator: `api.onchange('partner_id', 'mode_payment')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:465 | Không | - | - | - | - | - | - | - |

### `_onchange_requisition_purchase_union_id`
Decorator: `api.onchange('requisition_purchase_union_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:48 | Không | - | expense_line_ids, requisition_purchase_union_id | - | - | - | - | gọi _check_purchase_requisition_in_other_sheets,_check_purchase_requisition_not_in_sheet,_get_reference_document_from_source,_prepare_expense_value_from_purchase_requisition |

### `_prepare_advance_line_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:420 | Không | - | - | - | - | - | - | - |

### `_prepare_advance_union_line_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_advance_opening | Tùy chỉnh Xboss | models/hr_expense_sheet.py:82 | Không | - | - | - | - | - | - | - |

### `_prepare_move_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:746 | Không | - | - | - | - | - | - | - |

### `_prepare_retention_recovery_move_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:245 | Không | - | - | tạo ?; tạo ?; tạo ?; tạo ? | - | - | Account Payable is not set for partner %s | gọi _get_approved_amount_balance,_get_expense_vendor_account_payable_id,_prepare_move_vals |

### `_read_format`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:451 | Có | 1/0 | - | - | - | - | - | - |

### `_report_get_sorted_expense_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval_report | Tùy chỉnh Xboss | models/hr_expense_sheet.py:12 | Không | - | - | - | - | - | - | - |

### `_sale_expense_reset_sol_quantities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_expense | Chuẩn Odoo | models/hr_expense_sheet.py:82 | Không | - | product_uom_qty, qty_delivered | - | - | - | - | gọi _get_sale_order_lines |

### `_search_product_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:442 | Không | - | - | - | - | - | - | - |

### `_set_has_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:347 | Không | - | has_invoice | - | - | - | - | - |

### `_track_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:493 | Có | 5/0 | - | - | - | - | - | ref hr_expense.mt_expense_reset,hr_expense.mt_expense_approved,hr_expense.mt_expense_refused,hr_expense.mt_expense_paid,hr_expense.mt_expense_entry_delete |

### `_unlink_except_account_move_id_or_payment_ids`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:577 | Không | - | - | - | - | 1 | You cannot delete the expense '%s' which has been posted once entry '%s'! | - |

### `_unlink_except_number_generated`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:169 | Không | - | - | - | - | - | You cannot delete this document because a document number has already been generated. Please archive it instead of deleting. | - |

### `_unlink_except_posted_or_paid`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:484 | Không | - | - | - | - | - | You cannot delete a posted or paid expense. | - |

### `_update_advance_allocated_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1380 | Không | - | allocated_amount | - | - | - | - | gọi _get_advance_lines_sorted,write |

### `_validate_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:756 | Không | - | - | - | - | - | - | - |

### `action_approve_expense_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:539 | Không | - | - | - | - | - | - | gọi _check_can_approve,_do_approve,_validate_analytic_distribution |

### `action_auto_reconcile_payment_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1414 | Không | - | - | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:256 | Không | - | - | - | - | - | - | mở hr.expense.refuse.wizard; gọi _check_state_moves_and_payments |

### `action_create_employee_advance_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:945 | Không | - | - | tạo employee.advance.reconcile | - | - | - | gọi _get_move_lines_to_reconcile |

### `action_get_bills`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_invoice_auto_fetch | Tùy chỉnh Xboss | models/hr_expense_sheet.py:8 | Không | - | - | - | - | - | - | - |

### `action_get_outstanding_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:771 | Không | - | expense_line_ids, context | - | - | - | You must select a partner before you can use 'Get Outstanding Bills' ! Or you must select one buy one bill.; You must select a company before you can use 'Get Outstanding Bills' ! | gọi _check_invoice_in_other_sheets,_get_expense_id_by_invoice_item,_get_invoice_in_other_sheets,_get_outstanding_options,_get_zero_refund_outstanding_line_ids,_is_zero_refund_line |

### `action_open_account_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:593 | Không | - | domain, name, res_id, view_mode, views | - | - | - | - | - |

### `action_open_account_moves_custom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:223 | Không | - | context, domain, res_id, views | - | - | - | - | ref account.view_move_form; gọi sheet_get_journal_entries |

### `action_open_approval_support_change_data_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_approval_support_change_data | Tùy chỉnh Xboss | models/hr_expense_sheet.py:6 | Không | - | - | - | - | - | - | - |

### `action_open_attachments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:599 | Không | - | - | - | - | - | - | ref xb_hr_expense.ir_attachment_view_search_inherit_hr_expense,xb_hr_expense.ir_attachment_hr_expense_list_view; mở ir.attachment; gọi _get_attachment_domain |

### `action_open_blanket_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:19 | Không | - | - | - | - | - | - | - |

### `action_open_employee_advance_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:979 | Không | - | - | - | - | - | - | - |

### `action_open_expense_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:575 | Không | - | - | - | - | - | - | mở hr.expense,hr.expense |

### `action_open_job_cost_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/hr_expense_sheet.py:49 | Không | - | - | - | - | - | - | - |

### `action_open_job_cost_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/hr_expense_sheet.py:42 | Không | - | - | - | - | - | - | - |

### `action_open_journal_items`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1236 | Không | - | - | - | - | - | - | - |

### `action_open_material_purchase_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/hr_expense_sheet.py:35 | Không | - | - | - | - | - | - | - |

### `action_open_purchase_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1192 | Không | - | - | - | - | - | - | - |

### `action_open_sale_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_expense | Chuẩn Odoo | models/hr_expense_sheet.py:91 | Không | - | - | - | - | - | - | ref sale.view_order_tree,sale.view_order_form,sale.view_order_form; mở sale.order,sale.order |

### `action_open_subcontractor_contract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1202 | Không | - | - | - | - | - | - | - |

### `action_open_vendor_bills`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1225 | Không | - | - | - | - | - | - | gọi _get_move_ids_from_reference_ipc |

### `action_reconcile_employee_advance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:960 | Không | - | - | - | - | - | - | gọi _get_advance_lines_sorted,_get_move_lines_to_reconcile |

### `action_refuse_expense_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:549 | Không | - | - | - | - | - | - | gọi _check_can_refuse |

### `action_register_advance_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance | Tùy chỉnh Xboss | models/hr_expense_sheet.py:7 | Không | - | - | tạo account.advance.payment.register | - | - | - | mở account.advance.payment.register; gọi action_approve_expense_sheets,action_sheet_move_create_custom |

### `action_reimbursement_register_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:989 | Không | - | - | - | - | - | - | - |

### `action_remove_reconcile_employee_advance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:970 | Không | - | - | - | - | - | - | gọi _get_move_lines_to_reconcile |

### `action_reset_approval_expense_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:553 | Không | - | - | - | - | - | - | gọi _check_can_reset_approval,_do_reset_approval |

### `action_set_to_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:631 | Không | - | approval_state, state | - | - | - | - | gọi write |

### `action_view_expense_duplicate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:376 | Không | - | - | - | - | - | - | - |

### `action_view_loan_disbursements`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_approval_loan | Tùy chỉnh Xboss | models/hr_expense_sheet.py:21 | Không | - | res_id, views | - | - | - | - | - |

### `action_view_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:245 | Không | - | domain, res_id, views | - | - | - | - | ref account.view_account_payment_form; gọi sheet_get_payment_ids |

### `action_view_payslips`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payroll | Tùy chỉnh Xboss | models/hr_expense_sheet.py:42 | Không | - | domain, res_id, views | - | - | - | - | ref xb_hr_payroll.view_hr_payslip_form |

### `action_view_project_analytics`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1473 | Không | - | - | - | - | - | - | - |

### `activity_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:515 | Không | - | - | - | - | 1 | - | activity_feedback,activity_schedule,activity_unlink |

### `auto_generate_advance_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance | Tùy chỉnh Xboss | models/hr_expense_sheet.py:66 | Không | - | - | - | - | - | - | - |

### `check_payment_amount_over_entries_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1269 | Không | - | - | - | - | 2 | The total payment amount (%s) cannot be greater than the entries amount (%s). | gọi _get_matched_credit_to_check_over_amount,_get_matched_debit_to_check_over_amount |

### `check_reimbursement_amount_over_advance_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1299 | Không | - | - | - | - | - | The residual amount of the advance request %s is less than 0. Please review the related settlement requests or create an additional advance to continue the settlement process | - |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:55 | Có | 2/0 | - | - | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:130 | Có | 0/6 | employee_journal_id | - | - | - | - | - |

### `expense_workflow_allowed_update_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1405 | Không | - | - | - | - | - | - | - |

### `get_joint_venture_journal_items_to_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/hr_expense_sheet.py:90 | Không | - | - | - | - | - | - | - |

### `get_report_zip_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:670 | Không | - | - | - | - | - | - | - |

### `get_view_action_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval_report | Tùy chỉnh Xboss | models/hr_expense_sheet.py:17 | Không | - | - | - | - | - | - | - |

### `get_views`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval_report | Tùy chỉnh Xboss | models/hr_expense_sheet.py:21 | Có | 0/2 | - | - | - | - | - | - |

### `js_remove_outstanding_partial`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_payment_widget | Tùy chỉnh Xboss | models/hr_expense_sheet.py:268 | Không | - | - | - | - | - | - | - |

### `open_duplicated_ref_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_unique_ref | Tùy chỉnh Xboss | models/hr_expense_sheet.py:43 | Không | - | - | - | - | - | - | - |

### `set_to_posted`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/hr_expense_sheet.py:627 | Không | - | state | - | - | - | - | gọi write |

### `set_workflow_close`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_approval_60 | Tùy chỉnh Xboss | models/hr_expense_sheet.py:8 | Không | - | - | - | - | - | - | - |

### `sheet_get_payment_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense | Tùy chỉnh Xboss | models/hr_expense_sheet.py:242 | Không | - | - | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_approval | Tùy chỉnh Xboss | models/hr_expense_sheet.py:174 | Có | 1/0 | - | - | - | - | - | - |

### `workflow_button_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:1183 | Có | 2/0 | - | - | - | - | - | gọi _check_payment_deadline,_check_reimbursement_advance_lines |

### `workflow_button_wizard_action_prepare_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | models/hr_expense_sheet.py:646 | Có | 0/4 | default_amount_to_payment, default_communication, default_company_id, default_currency_id, default_hide_invalid_invoice, default_line_ids | - | - | - | - | gọi _get_allocation_line_ids,_get_allowed_amount_to_allocate,_get_default_payment_amount_by_partner,get_vendor_to_allocate,is_multiple_vendors |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| just_workflow_engine | models/base.py:340 | `BM` | `workflow_button_action` | `workflow_button_action` | - |
| xb_hr_expense | models/hr_expense_sheet.py:45 | `HrExpenseSheetOrigin` | `_compute_state` | `_compute_state` | hr.expense.sheet |
| xb_hr_expense | models/hr_expense_sheet.py:46 | `HrExpenseSheetOrigin` | `_get_expense_account_destination` | `_get_expense_account_destination` | hr.expense.sheet |
| xb_hr_expense | models/hr_expense_sheet.py:710 | `HrExpenseSheetOrigin` | `_do_create_moves` | `_do_create_moves` | hr.expense.sheet |
| xb_hr_expense_employee_advance_request | models/hr_expense_sheet.py:96 | `HrExpenseSheetOrigin` | `_compute_from_account_move_ids` | `_compute_from_account_move_ids` | hr.expense.sheet |
| xb_hr_expense_employee_advance_request | models/hr_expense_sheet.py:97 | `HrExpenseSheetOrigin` | `_prepare_bills_vals` | `_prepare_bills_vals` | hr.expense.sheet |
| xb_hr_expense_employee_advance_request | models/hr_expense_sheet.py:98 | `HrExpenseSheetOrigin` | `action_register_payment` | `action_register_payment` | hr.expense.sheet |
| xb_hr_expense_employee_advance_request | models/hr_expense_sheet.py:99 | `HrExpenseSheetOrigin` | `action_approve_expense_sheets` | `action_approve_expense_sheets` | hr.expense.sheet |
| hotfix_xb_approval_7 | models/hr_expense_sheet.py:20 | `HrExpenseSheet` | `_compute_from_account_move_ids` | `_compute_from_account_move_ids` | hr.expense.sheet |
| hotfix_xb_hr_expense_employee_advance_request_4 | models/hr_expense_sheet.py:104 | `HrExpenseSheetOrigin` | `_compute_available_outstanding_line_ids` | `_compute_available_outstanding_line_ids` | hr.expense.sheet |
| hotfix_xb_hr_expense_employee_advance_request_4 | models/hr_expense_sheet.py:105 | `HrExpenseSheetOrigin` | `action_get_outstanding_entries` | `action_get_outstanding_entries` | hr.expense.sheet |
| hotfix_xb_approval_payment_state | models/hr_expense_sheet.py:39 | `HrExpenseSheet` | `_compute_state` | `_compute_state` | hr.expense.sheet |
| hotfix_xb_approval_payment_state | models/hr_expense_sheet.py:40 | `HrExpenseSheet` | `_compute_from_account_move_ids` | `_compute_from_account_move_ids` | hr.expense.sheet |
| hotfix_xb_approval_payment_state | models/hr_expense_sheet_hotfix.py:11 | `HrExpenseSheet` | `_compute_from_account_move_ids` | `_compute_from_account_move_ids` | - |
| hotfix_xb_approval_payment_state | models/hr_expense_sheet_origin.py:52 | `HrExpenseSheet` | `_compute_state` | `_compute_state` | hr.expense.sheet |
| hotfix_xb_approval_payment_state | models/hr_expense_sheet_origin.py:53 | `HrExpenseSheet` | `_compute_from_account_move_ids` | `_compute_from_account_move_ids` | hr.expense.sheet |
| hotfix_approval_payment_widget_2 | models/hr_expense_sheet.py:27 | `HrExpenseSheetOrigin` | `_get_sheet_paid_amount` | `_get_sheet_paid_amount` | hr.expense.sheet |
| cc1_approval | models/hr_expense_sheet.py:33 | `HrExpenseSheetOrigin` | `write` | `write` | hr.expense.sheet |
| cc1_approval | models/hr_expense_sheet.py:34 | `HrExpenseSheetOrigin` | `_compute_from_employee_id` | `_compute_from_employee_id` | hr.expense.sheet |
| cc1_approval | models/hr_expense_sheet.py:35 | `HrExpenseSheetOrigin` | `activity_update` | `activity_update` | hr.expense.sheet |
| cc1_approval | models/hr_expense_sheet.py:36 | `HrExpenseSheetOrigin` | `_compute_can_approve` | `_compute_can_approve` | hr.expense.sheet |
| hotfix_xb_approval_42 | models/hr_expense_sheet.py:19 | `HrExpenseSheetBase` | `get_context_to_transfer` | `get_context_to_transfer` | hr.expense.sheet |
| hotfix_jva_1 | models/hr_expense_sheet.py:181 | `BaseHrExpenseSheet` | `_compute_available_outstanding_line_ids` | `_compute_available_outstanding_line_ids` | hr.expense.sheet |
| hotfix_jva_1 | models/hr_expense_sheet.py:182 | `BaseHrExpenseSheet` | `_do_create_moves_custom` | `_do_create_moves_custom` | hr.expense.sheet |
| hotfix_jva_1 | models/hr_expense_sheet.py:183 | `BaseHrExpenseSheet` | `write` | `write` | hr.expense.sheet |
| hotfix_jva_1 | models/hr_expense_sheet.py:184 | `BaseHrExpenseSheet` | `_compute_payment_amount` | `_compute_payment_amount` | hr.expense.sheet |
| hotfix_jva_1 | models/hr_expense_sheet.py:185 | `BaseHrExpenseSheet` | `get_joint_venture_journal_items_to_transfer` | `get_joint_venture_journal_items_to_transfer` | hr.expense.sheet |
| hotfix_jva_1 | models/hr_expense_sheet.py:186 | `BaseHrExpenseSheet` | `_do_create_joint_venture_payable_transfer_moves` | `_do_create_joint_venture_payable_transfer_moves` | hr.expense.sheet |
| hotfix_jva_1 | models/hr_expense_sheet.py:187 | `BaseHrExpenseSheet` | `_create_joint_venture_payable_transfer_move` | `_create_joint_venture_payable_transfer_move` | hr.expense.sheet |
| hotfix_xb_approval_53 | models/expense_sheet_adjust.py:49 | `HrExpenseSheet` | `_postprocess_create_move` | `_postprocess_create_move` | hr.expense.sheet |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_hr_expense_sheet_my_all | My Reports | tree,kanban,form,pivot,graph,activity | - | {'search_default_my_reports': 1, 'search_default_not_refused_reports': 1} | hr_expense |
| action_hr_expense_sheet_all | All Reports | tree,kanban,form,pivot,graph | [] | { 'searchpanel_default_state': ["draft", "submit", "approve", "post", "done"] } | hr_expense |
| action_hr_expense_account | Employee Expenses | tree,kanban,form,pivot,graph | [] | {                 'search_default_approved': 1,                 'search_default_to_post': 1,             } | hr_expense |
| action_hr_expense_sheet_all_all | All Expense Reports | graph,pivot,tree,kanban,form | [] | - | hr_expense |
| action_hr_expense_sheet_department_to_approve | Expense Reports to Approve | tree,kanban,form,pivot,graph | - | { 'searchpanel_default_state': ["submit"] } | hr_expense |
| action_hr_expense_sheet_department_filtered | Expense Reports Analysis | graph,pivot | - | {                 'search_default_department_id': [active_id],                 'default_department_id': active_id} | hr_expense |
| action_advance_payment_request | Advance Payment Request | tree,form | - | - | xb_subcontractor_contract_advance_payment_request |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_expense_sheet_my_reports | My Reports | menu_hr_expense_my_expenses | - | hr_expense |
| menu_hr_expense_report | Expense Reports | menu_hr_expense_root | account.group_account_user,hr_expense.group_hr_expense_team_approver | hr_expense |
| menu_hr_expense_account_employee_expenses | Employee Expenses | account.menu_finance_payables | hr_expense.group_hr_expense_user | hr_expense |
| menu_hr_expense_report | Expense Reports | xb_hr_expense.menu_finance_advance_expense_rfp | account.group_account_user,hr_expense.group_hr_expense_team_approver | xb_hr_expense_employee_advance_request |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_hr_expense_sheet | Expenses Report | qweb-pdf | hr_expense.report_expense_sheet | - | hr_expense |
| action_report_expense_sheet_img | Expense Report Image | qweb-pdf | hr_expense.report_expense_sheet_img | - | hr_expense |
| payment_request_report | BM.02TT - Payment Request Report | qweb-pdf | cc1_approval_report.template_payment_request_report | - | cc1_approval_report |
| payment_advance_request_report | BM.03TT - Payment Advance Request Report | qweb-pdf | cc1_approval_report.template_payment_advance_request_report | - | cc1_approval_report |
| sheet_advance_request_report | BM.01TT - Advance Request Report | qweb-pdf | cc1_approval_report.template_sheet_advance_request_report | - | cc1_approval_report |

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_download_zip_attachment | Download ZIP File | code | xb_hr_expense.model_hr_expense_sheet | xb_hr_expense |
| action_print_attachment_report | Export List Attachment Files | code | xb_hr_expense.model_hr_expense_sheet | xb_hr_expense |
| approval_support_change_data_wizard_action_server | Approval Support Change Data | code | hr_expense.model_hr_expense_sheet | hotfix_approval_support_change_data |

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| ir_rule_hr_expense_sheet_manager | Manager Expense Sheet | [(1, '=', 1)] | ['account.group_account_user', 'hr_expense.group_hr_expense_user'] | - | hr_expense |
| ir_rule_hr_expense_sheet_approver | Approver Expense Sheet | ['\|', '\|', '\|', '\|',                 ('employee_id.user_id', '=', user.id),                 ('employee_id.department_id.manager_id.user_id', '=', user.id),                 ('employee_id.parent_id. | ['hr_expense.group_hr_expense_team_approver'] | - | hr_expense |
| ir_rule_hr_expense_sheet_employee | Employee Expense Sheet | [('employee_id.user_id', '=', user.id), ('state', '=', 'draft')] | ['base.group_user'] | - | hr_expense |
| ir_rule_hr_expense_sheet_employee_not_draft | Employee can't modify expense sheet that is not in draft state | [('employee_id.user_id', '=', user.id), ('state', '!=', 'draft')] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | hr_expense |
| hr_expense_report_comp_rule | Expense Report multi company rule | [('company_id', 'in', company_ids)] | - | - | hr_expense |
| hr_expense_sheet_rule_internal_user | Employee - Own Documents Only | ['\|', ('responsible_id', '=', user.id), ('message_partner_ids', 'in', user.partner_id.ids)] | ['base.group_user'] | - | xb_hr_expense |
| ir_rule_hr_expense_sheet_loan_user_read | Loan user: read loan-linked payment requests | ['\|',              ('disbursement_ids', '!=', False),              ('allocation_line_ids.loan_note_id', '!=', False)] | ['re_loan.group_loan_user'] | {'read': 'True', 'write': 'False', 'create': 'False', 'unlink': 'False'} | xb_account_approval_loan |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | RWCD | hr_expense |
| `hr_expense.group_hr_expense_team_approver` | RWCD | hr_expense |
| `hr_expense.group_hr_expense_manager` | RWCD | hr_expense |
| `re_loan.group_loan_user` | R--- | xb_account_approval_loan |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `hr_expense.group_hr_expense_team_approver` | Team Approver | base.group_user |
| `hr_expense.group_hr_expense_user` | All Approver | hr_expense.group_hr_expense_team_approver |
| `hr_expense.group_hr_expense_manager` | Administrator | hr_expense.group_hr_expense_user |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hotfix_xb_approval_2/models/hr_expense_sheet.py:9 _get_expense_account_destination | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_expense_analytic/models/hr_expense_sheet.py:63 update_analytic_distribution | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_37/models/hr_expense_sheet.py:69 _pre_update_move_vals_before_create | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_62/models/hr_expense_sheet.py:65 _prepare_bills_vals_custom | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_62/models/hr_expense_sheet.py:10 _prepare_misc_entry_vals | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_29/models/hr_expense_sheet.py:20 _prepare_misc_entry_vals | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_36/models/hr_expense_sheet.py:11 _prepare_misc_entry_vals | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_37/models/hr_expense_sheet.py:12 _prepare_misc_entry_vals | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_17/models/hr_expense_sheet.py:10 _do_create_moves_custom | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_29/models/hr_expense_sheet.py:54 _do_create_moves_custom | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_42/models/hr_expense_sheet.py:39 _do_create_payable_transfer_moves | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_42/models/hr_expense_sheet.py:53 _create_payable_transfer_move | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:999 is_multiple_vendors | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1006 get_vendor_to_allocate | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_25/models/hr_expense_sheet.py:10 _get_employee_advance_account_id | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_29/models/hr_expense_sheet.py:10 _get_employee_advance_account_id | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_36/models/hr_expense_sheet.py:66 _get_expense_vendor_partner_payable_id | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_35/models/hr_expense_sheet.py:8 _get_expense_vendor_account_payable_id | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_23/models/hr_expense_sheet.py:9 _nb_account_move_ref_depends | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_23/models/hr_expense_sheet.py:24 action_open_account_moves_required_documents | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_23/models/hr_expense_sheet.py:37 action_open_vendor_bills_required_documents | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_payment_state/models/hr_expense_sheet_new.py:10 _get_sheet_payment_ids | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_payment_state/models/hr_expense_sheet_new.py:15 _get_sheet_paid_amount | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_payment_state/models/hr_expense_sheet_new.py:31 _get_sheet_to_payment_amount | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_approval_payment_widget_10/models/hr_expense_sheet.py:9 _get_payment_misc_lines_ids | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_hr_expense_employee_advance_request_4/models/hr_expense_sheet.py:9 _is_zero_refund_line | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_hr_expense_employee_advance_request_4/models/hr_expense_sheet.py:12 _get_zero_refund_outstanding_line_ids | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_13/models/hr_expense_sheet.py:9 _get_allowed_amount_to_allocate | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_24/models/hr_expense_sheet.py:10 check_advance_amount_over_purchase_amount | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_approval_payment_widget_2/models/hr_expense_sheet.py:123 js_assign_outstanding_line | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_approval_payment_widget_8/models/hr_expense_sheet.py:9 js_assign_outstanding_line | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_53/models/hr_expense_sheet.py:44 js_assign_outstanding_line | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_workflow_attachment_watermark_2/models/enable_watermark.py:22 _is_enable_watermark_attachment_view | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_50/models/hr_expense_sheet.py:62 _do_create_joint_venture_payable_transfer_moves | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_50/models/hr_expense_sheet.py:13 _create_joint_venture_payable_transfer_move | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_52/models/hr_expense_sheet.py:8 _should_keep_construction_support_cost_ids | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_approval_52/models/hr_expense_sheet.py:15 _strip_construction_support_cost_ids | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | just_workflow_engine/models/base.py:340 | Gán thay hàm BM.workflow_button_action = workflow_button_action: thay toàn bộ hàm, không theo thứ tự kế thừa (chưa xác định được model của class, cần kiểm tay) |
| monkey_patch | Cao | xb_hr_expense/models/hr_expense_sheet.py:45 | Gán thay hàm HrExpenseSheetOrigin._compute_state = _compute_state: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_expense/models/hr_expense_sheet.py:46 | Gán thay hàm HrExpenseSheetOrigin._get_expense_account_destination = _get_expense_account_destination: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_expense/models/hr_expense_sheet.py:710 | Gán thay hàm HrExpenseSheetOrigin._do_create_moves = _do_create_moves: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:96 | Gán thay hàm HrExpenseSheetOrigin._compute_from_account_move_ids = _compute_from_account_move_ids: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:97 | Gán thay hàm HrExpenseSheetOrigin._prepare_bills_vals = _prepare_bills_vals: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:98 | Gán thay hàm HrExpenseSheetOrigin.action_register_payment = action_register_payment: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:99 | Gán thay hàm HrExpenseSheetOrigin.action_approve_expense_sheets = action_approve_expense_sheets: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_xb_approval_7/models/hr_expense_sheet.py:20 | Gán thay hàm HrExpenseSheet._compute_from_account_move_ids = _compute_from_account_move_ids: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_xb_hr_expense_employee_advance_request_4/models/hr_expense_sheet.py:104 | Gán thay hàm HrExpenseSheetOrigin._compute_available_outstanding_line_ids = _compute_available_outstanding_line_ids: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_xb_hr_expense_employee_advance_request_4/models/hr_expense_sheet.py:105 | Gán thay hàm HrExpenseSheetOrigin.action_get_outstanding_entries = action_get_outstanding_entries: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_xb_approval_payment_state/models/hr_expense_sheet.py:39 | Gán thay hàm HrExpenseSheet._compute_state = _compute_state: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_xb_approval_payment_state/models/hr_expense_sheet.py:40 | Gán thay hàm HrExpenseSheet._compute_from_account_move_ids = _compute_from_account_move_ids: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_xb_approval_payment_state/models/hr_expense_sheet_hotfix.py:11 | Gán thay hàm HrExpenseSheet._compute_from_account_move_ids = _compute_from_account_move_ids: thay toàn bộ hàm, không theo thứ tự kế thừa (chưa xác định được model của class, cần kiểm tay) |
| monkey_patch | Cao | hotfix_xb_approval_payment_state/models/hr_expense_sheet_origin.py:52 | Gán thay hàm HrExpenseSheet._compute_state = _compute_state: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_xb_approval_payment_state/models/hr_expense_sheet_origin.py:53 | Gán thay hàm HrExpenseSheet._compute_from_account_move_ids = _compute_from_account_move_ids: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_approval_payment_widget_2/models/hr_expense_sheet.py:27 | Gán thay hàm HrExpenseSheetOrigin._get_sheet_paid_amount = _get_sheet_paid_amount: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | cc1_approval/models/hr_expense_sheet.py:33 | Gán thay hàm HrExpenseSheetOrigin.write = write: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | cc1_approval/models/hr_expense_sheet.py:34 | Gán thay hàm HrExpenseSheetOrigin._compute_from_employee_id = _compute_from_employee_id: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | cc1_approval/models/hr_expense_sheet.py:35 | Gán thay hàm HrExpenseSheetOrigin.activity_update = activity_update: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | cc1_approval/models/hr_expense_sheet.py:36 | Gán thay hàm HrExpenseSheetOrigin._compute_can_approve = _compute_can_approve: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_xb_approval_42/models/hr_expense_sheet.py:19 | Gán thay hàm HrExpenseSheetBase.get_context_to_transfer = get_context_to_transfer: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_jva_1/models/hr_expense_sheet.py:181 | Gán thay hàm BaseHrExpenseSheet._compute_available_outstanding_line_ids = _compute_available_outstanding_line_ids: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_jva_1/models/hr_expense_sheet.py:182 | Gán thay hàm BaseHrExpenseSheet._do_create_moves_custom = _do_create_moves_custom: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_jva_1/models/hr_expense_sheet.py:183 | Gán thay hàm BaseHrExpenseSheet.write = write: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_jva_1/models/hr_expense_sheet.py:184 | Gán thay hàm BaseHrExpenseSheet._compute_payment_amount = _compute_payment_amount: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_jva_1/models/hr_expense_sheet.py:185 | Gán thay hàm BaseHrExpenseSheet.get_joint_venture_journal_items_to_transfer = get_joint_venture_journal_items_to_transfer: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_jva_1/models/hr_expense_sheet.py:186 | Gán thay hàm BaseHrExpenseSheet._do_create_joint_venture_payable_transfer_moves = _do_create_joint_venture_payable_transfer_moves: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_jva_1/models/hr_expense_sheet.py:187 | Gán thay hàm BaseHrExpenseSheet._create_joint_venture_payable_transfer_move = _create_joint_venture_payable_transfer_move: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_xb_approval_53/models/expense_sheet_adjust.py:49 | Gán thay hàm HrExpenseSheet._postprocess_create_move = _postprocess_create_move: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | xb_hr_expense_payroll/models/hr_expense_sheet.py:60 action_sheet_move_create | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_approval_2/models/hr_expense_sheet.py:9 _get_expense_account_destination | Chạy quyền hệ thống (3 chỗ) |
| env_ref | Trung bình | xb_hr_expense/models/hr_expense_sheet.py:223 action_open_account_moves_custom | Tham chiếu cứng: account.view_move_form |
| env_ref | Trung bình | xb_hr_expense/models/hr_expense_sheet.py:245 action_view_payments | Tham chiếu cứng: account.view_account_payment_form |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1358 get_journal_items_to_transfer | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense/models/hr_expense_sheet.py:557 _create_payable_transfer_move | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | hotfix_xb_approval_42/models/hr_expense_sheet.py:53 _create_payable_transfer_move | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_expense/models/hr_expense_sheet.py:577 _unlink_except_account_move_id_or_payment_ids | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense/models/hr_expense_sheet.py:583 _check_state_moves_and_payments | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_expense/models/hr_expense_sheet.py:599 action_open_attachments | Tham chiếu cứng: xb_hr_expense.ir_attachment_view_search_inherit_hr_expense, xb_hr_expense.ir_attachment_hr_expense_list_view |
| sudo | Trung bình | hotfix_xb_approval_36/models/hr_expense_sheet.py:66 _get_expense_vendor_partner_payable_id | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_analytic/models/hr_expense_sheet.py:9 _load_records_create | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_expense_payroll/models/hr_expense_sheet.py:42 action_view_payslips | Tham chiếu cứng: xb_hr_payroll.view_hr_payslip_form |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:352 _compute_project_analytic_ids | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:549 _get_zero_refund_outstanding_line_ids | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_hr_expense_employee_advance_request_4/models/hr_expense_sheet.py:12 _get_zero_refund_outstanding_line_ids | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:864 _prepare_expense_value_from_invoice | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:917 _get_outstanding_invoice_product | Tham chiếu cứng: xb_hr_expense_employee_advance_request.vendor_product_product |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1071 _prepare_expense_value_from_purchase | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1071 _prepare_expense_value_from_purchase | Tham chiếu cứng: xb_hr_expense_employee_advance_request.vendor_advance_product |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1172 _check_payment_deadline | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1252 check_advance_amount_over_purchase_amount | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_approval_24/models/hr_expense_sheet.py:10 check_advance_amount_over_purchase_amount | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1263 _get_matched_debit_to_check_over_amount | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1266 _get_matched_credit_to_check_over_amount | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1269 check_payment_amount_over_entries_amount | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1464 _check_unique_code_cross_models | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | hotfix_xb_approval_24/models/hr_expense_sheet.py:20 check_payment_amount_over_open_entries_amount | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | hotfix_jva_1/models/hr_expense_sheet.py:262 check_payment_amount_over_open_entries_amount | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_approval_project/models/hr_expense_sheet.py:33 _filter_advance_union_line_ids | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_payment_widget/models/hr_expense_sheet.py:41 _compute_payments_widget_to_reconcile_info | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_approval_payment_widget/models/hr_expense_sheet.py:8 _compute_payments_widget_to_reconcile_info | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_approval_payment_widget_2/models/hr_expense_sheet.py:45 _compute_payments_widget_to_reconcile_info | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_approval_payment_widget_4/models/hr_expense_sheet.py:8 _compute_payments_widget_to_reconcile_info | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_approval_payment_widget_5/models/hr_expense_sheet.py:10 _compute_payments_widget_to_reconcile_info | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_approval_payment_widget_6/models/hr_expense_sheet.py:8 _compute_payments_widget_to_reconcile_info | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_approval_payment_widget_9/models/hr_expense_sheet.py:9 _compute_payments_widget_to_reconcile_info | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_approval_payment_widget_3/models/hr_expense_sheet.py:9 _compute_payments_widget_to_reconcile_info | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_approval_payment_widget_7/models/hr_expense_sheet.py:8 _compute_payments_widget_to_reconcile_info | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_payment_widget/models/hr_expense_sheet.py:135 _compute_payments_widget_reconciled_info | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_approval_payment_widget_2/models/hr_expense_sheet.py:156 _compute_payments_widget_reconciled_info | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_purchase_requisition_request/models/hr_expense_sheet.py:61 _prepare_expense_value_from_purchase_requisition | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_purchase_requisition_request/models/hr_expense_sheet.py:61 _prepare_expense_value_from_purchase_requisition | Tham chiếu cứng: xb_hr_expense_employee_advance_request.vendor_advance_product |
| env_ref | Trung bình | xb_subcontractor_contract_advance_payment_request/models/hr_expense_sheet.py:51 _get_view | Tham chiếu cứng: xb_subcontractor_contract_advance_payment_request.view_hr_expense_sheet_tree |
| sudo | Trung bình | cc1_approval/models/hr_expense_sheet.py:87 _compute_preview_move_data | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_approval/models/hr_expense_sheet.py:188 _onchange_employee_id | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_joint_venture_agreement/models/hr_expense_sheet.py:94 _do_create_joint_venture_payable_transfer_moves | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_approval_50/models/hr_expense_sheet.py:62 _do_create_joint_venture_payable_transfer_moves | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_joint_venture_agreement/models/hr_expense_sheet.py:165 _create_joint_venture_payable_transfer_move | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | hotfix_xb_approval_50/models/hr_expense_sheet.py:13 _create_joint_venture_payable_transfer_move | Chạy quyền hệ thống (2 chỗ) |
| stacked_overrides | Trung bình | action_submit_sheet | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_expense_payroll, xb_hr_expense_employee_advance_request, xb_account_adjust, xb_account_unique_ref); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _postprocess_create_move | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_expense, hotfix_xb_approval_33, xb_account_description, xb_account_adjust); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _prepare_misc_entry_vals | 5 module Xboss lần lượt ghi đè hàm này (xb_hr_expense, hotfix_xb_approval_62, hotfix_xb_approval_29, hotfix_xb_approval_36, hotfix_xb_approval_37); chỉ bản cuối và các tầng nó gọi super mới có hiệu lự |
| stacked_overrides | Trung bình | _get_employee_advance_account_id | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_expense, xb_hr_expense_employee_advance_request, hotfix_xb_approval_25, hotfix_xb_approval_29); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _get_expense_vendor_account_payable_id | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_expense, cc1_approval, hotfix_xb_approval_35, hotfix_xb_approval_42); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _get_sheet_paid_amount | 5 module Xboss lần lượt ghi đè hàm này (xb_hr_expense_employee_advance_request, hotfix_xb_approval_payment_state, xb_hr_expense_payment_widget, cc1_joint_venture_agreement, hotfix_jva_1); chỉ bản cuối |
| stacked_overrides | Trung bình | _get_sheet_to_payment_amount | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_expense_employee_advance_request, hotfix_xb_approval_payment_state, cc1_joint_venture_agreement, hotfix_jva_1); chỉ bản cuối và các tầng nó gọi super mới  |
| stacked_overrides | Trung bình | _compute_available_outstanding_line_ids | 5 module Xboss lần lượt ghi đè hàm này (xb_hr_expense_employee_advance_request, hotfix_approval_apr_receivable, xb_approval_project, hotfix_xb_approval_22, cc1_joint_venture_agreement); chỉ bản cuối v |
| stacked_overrides | Trung bình | _get_allowed_amount_to_allocate | 6 module Xboss lần lượt ghi đè hàm này (xb_hr_expense_employee_advance_request, hotfix_xb_approval_13, xb_hr_expense_payment_widget, xb_account_approval_loan, cc1_joint_venture_agreement, hotfix_jva_1 |
| stacked_overrides | Trung bình | _prepare_expense_value_from_invoice | 7 module Xboss lần lượt ghi đè hàm này (xb_hr_expense_employee_advance_request, hotfix_xb_approval_10, xb_hr_expense_compute_price, hotfix_xb_approval_26, hotfix_xb_approval_44, cc1_joint_venture_agre |
| stacked_overrides | Trung bình | sheet_get_account_payable | 6 module Xboss lần lượt ghi đè hàm này (xb_hr_expense_employee_advance_request, xb_hr_expense_payment_widget, hotfix_approval_payment_widget_2, hotfix_approval_payment_widget_6, hotfix_approval_paymen |
| stacked_overrides | Trung bình | _compute_payments_widget_to_reconcile_info | 9 module Xboss lần lượt ghi đè hàm này (xb_hr_expense_payment_widget, hotfix_approval_payment_widget, hotfix_approval_payment_widget_2, hotfix_approval_payment_widget_4, hotfix_approval_payment_widget |
| stacked_overrides | Trung bình | js_assign_outstanding_line | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_expense_payment_widget, hotfix_approval_payment_widget_2, hotfix_approval_payment_widget_8, hotfix_xb_approval_53); chỉ bản cuối và các tầng nó gọi super  |
| stacked_overrides | Trung bình | _get_journal_entries_summary | 4 module Xboss lần lượt ghi đè hàm này (cc1_approval, cc1_joint_venture_agreement, cc1_joint_venture_agreement, hotfix_jva_1); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _compute_preview_move_data | 4 module Xboss lần lượt ghi đè hàm này (cc1_approval, hotfix_xb_approval_44, hotfix_xb_approval_46, hotfix_xb_approval_58); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| sensitive_button_no_group | Trung bình | xb_hr_expense_employee_advance_request/views/hr_expense_sheet_views.xml view_hr_expense_sheet_form | Nút unlink (unlink) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | cc1_approval/views/hr_expense_sheet_views.xml cc1_view_hr_expense_sheet_form | Nút unlink (unlink) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | cc1_joint_venture_agreement/views/hr_expense_sheet_views.xml view_hr_expense_sheet_form_inherit | Nút unlink (unlink) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | hotfix_jva_1/views/hr_expense_sheet_views.xml view_hr_expense_sheet_form_inherit | Nút unlink (unlink) không giới hạn nhóm trên view |
| todo_debug | Thấp | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:184 _get_reference_ids_from_requirement_documents | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:756 _get_default_payment_amount_by_partner | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:864 _prepare_expense_value_from_invoice | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1252 check_advance_amount_over_purchase_amount | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1269 check_payment_amount_over_entries_amount | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | hotfix_jva_1/models/hr_expense_sheet.py:262 check_payment_amount_over_open_entries_amount | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_business_trip_management/models/hr_expense_sheet.py:7 | Trường business_trip_request_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense/models/hr_expense_sheet.py:75 | Trường vendor_bill_journal_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_payroll/models/hr_expense_sheet.py:10 | Trường payslip_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:159 | Trường is_advance_exceeding_paid_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_approval_project/models/hr_expense_sheet.py:7 | Trường outstanding_by_project không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_payment_widget/models/hr_expense_sheet.py:17 | Trường has_outstanding không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_xb_approval_19/models/hr_expense_sheet.py:7 | Trường payment_accountant_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_approval_loan/models/hr_expense_sheet.py:8 | Trường disbursement_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_joint_venture_agreement/models/hr_expense_sheet.py:16 | Trường jva_paid_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_joint_venture_agreement/models/hr_expense_sheet.py:17 | Trường jva_remain_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_unique_ref/models/hr_expense_sheet.py:13 | Trường force_pass_unique_ref không có trên view nào đã quét |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:173 _compute_amount | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_adjust/models/hr_expense_sheet.py:12 _compute_amount | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/hr_expense_sheet.py:160 _compute_from_account_move_ids | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:388 _compute_from_account_move_ids | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/hr_expense_sheet.py:176 _compute_journal_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_approval/models/hr_expense_sheet.py:202 _compute_journal_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/hr_expense_sheet.py:220 _compute_state | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_approval/models/hr_expense_sheet.py:178 _compute_currency_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/hr_expense_sheet.py:198 _compute_nb_account_move | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/hr_expense_sheet.py:624 _compute_is_editable | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/hr_expense_sheet.py:116 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_joint_venture_agreement/models/hr_expense_sheet.py:229 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_approval_52/models/hr_expense_sheet.py:24 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1389 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_joint_venture_agreement/models/hr_expense_sheet.py:234 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_approval_52/models/hr_expense_sheet.py:29 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_payroll/models/hr_expense_sheet.py:54 action_submit_sheet | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1335 action_submit_sheet | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_adjust/models/hr_expense_sheet.py:72 action_submit_sheet | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_unique_ref/models/hr_expense_sheet.py:58 action_submit_sheet | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_payroll/models/hr_expense_sheet.py:60 action_sheet_move_create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance/models/hr_expense_sheet.py:55 action_register_payment | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:708 action_register_payment | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_payroll/models/hr_expense_sheet.py:37 set_to_paid | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1104 _check_can_approve | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/hr_expense_sheet.py:271 _check_can_create_move | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_approval/models/hr_expense_sheet.py:135 _do_submit | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_hr_expense_emp_adv_request_2/model/hr_expense_sheet.py:18 _do_submit | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/hr_expense_sheet.py:323 _do_create_moves | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_employee_advance_request/models/hr_expense_sheet.py:1021 _do_create_moves | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense/models/hr_expense_sheet.py:341 _prepare_bills_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_approval_33/models/hr_expense_sheet.py:15 _prepare_bills_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_description/models/hr_expense_sheet.py:14 _prepare_bills_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_approval_2/models/hr_expense_sheet.py:9 _get_expense_account_destination | Ghi đè hàm chuẩn Odoo |

## Cần xác nhận kỹ thuật

- Module trùng tên trong source (bản Xboss được chọn nếu có): {"base_view_inheritance_extension": ["/Users/macmini/Documents/Code/xboss-odoo/pms-scm-frm/base_view_inheritance_extension", "/Users/macmini/Documents/Code/xboss-odoo/xboss/core/base_view_inheritance_extension"]}
- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: oris_hub, re_loan, re_loan_account, re_loan_dossier

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Submit to Manager

- Điểm vào: Submit to Manager (hàm action_submit_sheet)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. hr_expense (models/hr_expense_sheet.py:536), Chuẩn Odoo, không gọi super
  2. xb_hr_expense_payroll (models/hr_expense_sheet.py:54), Tùy chỉnh Xboss, gọi super
  3. xb_hr_expense_employee_advance_request (models/hr_expense_sheet.py:1335), Tùy chỉnh Xboss, gọi super
  4. xb_account_adjust (models/hr_expense_sheet.py:72), Tùy chỉnh Xboss, gọi super
  5. xb_account_unique_ref (models/hr_expense_sheet.py:58), Tùy chỉnh Xboss, gọi super
- Báo lỗi: Expense Sheet cannot include both Reimbursed in Payslip and Normally; You entered a tax amount but did not select a tax. Please select a tax before continuing.; You entered an amount but did not enter the unit price. Please enter the unit price before continuing.; The Bill Reference must be unique within the current fiscal year. Please verify it before posting.
- Hàm phụ được gọi: _do_submit; _check_advance_lines_cancelled; _check_advance_lines_link; _validate_analytic_distribution; check_advance_amount_over_purchase_amount; check_payment_amount_over_entries_amount; check_reimbursement_amount_over_advance_amount
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### update_analytic_distribution

- Điểm vào: update_analytic_distribution (hàm update_analytic_distribution)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_expense (models/hr_expense_sheet.py:101), Tùy chỉnh Xboss, không gọi super
  2. xb_hr_expense_analytic (models/hr_expense_sheet.py:63), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Post Journal Entries

- Điểm vào: Post Journal Entries (hàm action_sheet_move_create_custom)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_expense (models/hr_expense_sheet.py:266), Tùy chỉnh Xboss, không gọi super
  2. xb_hr_expense_employee_advance_request (models/hr_expense_sheet.py:1155), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: _check_can_create_move; _do_create_moves_custom; action_reconcile_employee_advance
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Register Payment

- Điểm vào: Register Payment (hàm action_register_payment)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. hr_expense (models/hr_expense_sheet.py:565), Chuẩn Odoo, không gọi super
  2. xb_hr_expense_employee_advance (models/hr_expense_sheet.py:55), Tùy chỉnh Xboss, gọi super
  3. xb_hr_expense_employee_advance_request (models/hr_expense_sheet.py:708), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: action_approve_expense_sheets; action_sheet_move_create_custom
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_open_vendor_bills_required_documents

- Điểm vào: action_open_vendor_bills_required_documents (hàm action_open_vendor_bills_required_documents)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_expense_employee_advance_request (models/hr_expense_sheet.py:228), Tùy chỉnh Xboss, không gọi super
  2. hotfix_xb_approval_23 (models/hr_expense_sheet.py:37), Tùy chỉnh Xboss, không gọi super, ghi đè không gọi super
- Hàm phụ được gọi: _get_reference_ids_from_requirement_documents
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_open_misc_entries

- Điểm vào: action_open_misc_entries (hàm action_open_misc_entries)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_expense_employee_advance_request (models/hr_expense_sheet.py:1212), Tùy chỉnh Xboss, không gọi super
  2. hotfix_xb_hr_expense_employee_advance_request_3 (models/hr_expense_sheet.py:6), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: _get_move_ids_from_reference_ipc
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_open_customer_invoices

- Điểm vào: action_open_customer_invoices (hàm action_open_customer_invoices)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_expense_employee_advance_request (models/hr_expense_sheet.py:206), Tùy chỉnh Xboss, không gọi super
  2. hotfix_xb_hr_expense_employee_advance_request_3 (models/hr_expense_sheet.py:25), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: _get_move_ids_from_reference_ipc
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Register Advance Payment

- Điểm vào: Register Advance Payment (hàm action_register_advance_payment)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_hr_expense_employee_advance (models/hr_expense_sheet.py:7), Tùy chỉnh Xboss, không gọi super
- Tạo bản ghi: account.advance.payment.register
- Hàm phụ được gọi: action_approve_expense_sheets; action_sheet_move_create_custom
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
