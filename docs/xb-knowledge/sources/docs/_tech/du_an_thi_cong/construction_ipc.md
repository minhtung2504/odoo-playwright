# Hồ sơ kỹ thuật: `construction.ipc`

Mô tả: Interim Payment Certificate  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `portal.mixin`, `analytic.mixin`  
Thuộc tính: _description=Interim Payment Certificate, _order=id desc

## Số liệu

- Trường: 134 (Xboss 134, chuẩn bị sửa 0)
- Hàm: 128 (ghi đè hàm chuẩn 0, ghi đè không gọi super 3)
- Nút: 43 (Xboss 43); báo cáo 6; cron 0; record rule 2
- Phát hiện: {'Cao': 5, 'Trung bình': 3, 'Thấp': 11, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | define | models/ipc.py:6 |
| sale_customer_contract_odoo | Tùy chỉnh Xboss | extend | models/ipc.py:6 |
| purchase_subcontractor_contract_odoo | Tùy chỉnh Xboss | extend | models/vendor_ipc.py:6 |
| odoo_customer_vendor_ipc | Tùy chỉnh Xboss | extend | models/ipc.py:6 |
| xb_account_ipc | Tùy chỉnh Xboss | extend | models/construction_ipc.py:28 |
| cc1_ipc_report | Tùy chỉnh Xboss | extend | models/ipc.py:4 |
| hotfix_xb_account_ipc | Tùy chỉnh Xboss | extend | models/construction_ipc.py:6 |
| hotfix_xb_account_ipc_6 | Tùy chỉnh Xboss | extend | models/construction_ipc.py:4 |
| hotfix_xb_account_ipc_7 | Tùy chỉnh Xboss | extend | models/construction_ipc.py:4 |
| hotfix_xb_account_ipc_9 | Tùy chỉnh Xboss | extend | models/construction_ipc.py:3 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/construction_ipc.py:5 |
| cc1_ipc_summary_review | Tùy chỉnh Xboss | extend | models/construction_ipc.py:6 |
| ipc_interim_payment_certificates_portal | Tùy chỉnh Xboss | extend | models/ipc.py:5 |
| xb_job_costing_management_foreign_trade | Tùy chỉnh Xboss | extend | models/construction_ipc.py:10 |
| xb_job_deliverable | Tùy chỉnh Xboss | extend | models/construction_ipc.py:3 |
| xb_workflow_request_ipc | Tùy chỉnh Xboss | extend | models/construction_ipc.py:5 |
| hrr4_pms | Tùy chỉnh Xboss | extend | models/construction_ipc.py:6 |
| xb_account_aggregated_tax | Tùy chỉnh Xboss | extend | models/ipc.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Vendor Bill Count | `vendor_bill_count` | Integer | Tùy chỉnh Xboss | - | True | 0 | compute `_compute_vendor_bill_count` | - | ipc_interim_payment_certificates_odoo:41 | - |
| Purchase Order Count | `purchase_order_count` | Integer | Tùy chỉnh Xboss | - | True | 0 | compute `_compute_parchase_order_count` | - | ipc_interim_payment_certificates_odoo:48 | - |
| IPC Number | `name` | Char | Tùy chỉnh Xboss | True | - | New | - | - | ipc_interim_payment_certificates_odoo:55 | - |
| Project | `project_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | project.project | ipc_interim_payment_certificates_odoo:60 | - |
| IPC Type | `ipc_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_ipc_type_id` (lưu) | ipc.type | ipc_interim_payment_certificates_odoo:66 | xb_account_ipc |
| Contractor / SubContractor | `contractor_id` | Many2one | Tùy chỉnh Xboss | False | - | - | - | res.partner | ipc_interim_payment_certificates_odoo:71 | odoo_customer_vendor_ipc |
| Acceptance Certificate Date | `date` | Date | Tùy chỉnh Xboss | False | - | fields.Date.today | - | - | ipc_interim_payment_certificates_odoo:77 | xb_account_ipc |
| BOQ Lines | `boq_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | construction.ipc.line | ipc_interim_payment_certificates_odoo:82 | - |
| Total Amount | `total_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_show` (lưu) | - | ipc_interim_payment_certificates_odoo:88 | xb_account_ipc |
| Retention Amount | `retention_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_retention_amount` (lưu) | - | ipc_interim_payment_certificates_odoo:93 | xb_account_ipc |
| Net Payable Amount | `net_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_net_total` (lưu) | - | ipc_interim_payment_certificates_odoo:98 | - |
| Description | `description` | Html | Tùy chỉnh Xboss | - | - | - | - | - | ipc_interim_payment_certificates_odoo:103 | - |
| Analytic Account | `analytic_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.account | ipc_interim_payment_certificates_odoo:106 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | ipc_interim_payment_certificates_odoo:110 | - |
| Advance Recovery | `advance_recovery_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | ipc_interim_payment_certificates_odoo:117 | - |
| Previous Certified Amount | `previous_certified_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_previous_certified_amount` (lưu) | - | ipc_interim_payment_certificates_odoo:120 | - |
| Cumulative Certified Amount | `cumulative_certified_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_cumulative_certified_amount` (lưu) | - | ipc_interim_payment_certificates_odoo:125 | - |
| Site Engineer | `site_user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | ipc_interim_payment_certificates_odoo:130 | - |
| Approver | `approve_user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | ipc_interim_payment_certificates_odoo:135 | - |
| Status | `custom_status` | Many2one | Tùy chỉnh Xboss | - | - | _default_stage | - | ipc.stage | ipc_interim_payment_certificates_odoo:141 | - |
| Tags | `tag_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | ipc.tag | ipc_interim_payment_certificates_odoo:152 | - |
| Responsible | `user_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.user | - | res.users | ipc_interim_payment_certificates_odoo:157 | - |
| Internal Notes | `notes` | Text | Tùy chỉnh Xboss | - | - | - | - | - | ipc_interim_payment_certificates_odoo:162 | - |
| Option | `ipc_option_type` | Selection | Tùy chỉnh Xboss | - | - | - | - | `vendor_bill` = Create Vendor Bill; `purchase_order` = Create Purchase Order | ipc_interim_payment_certificates_odoo:166 | odoo_customer_vendor_ipc |
| - | `stage_readonly` | Boolean | Tùy chỉnh Xboss | - | - | - | related `custom_status.stage_readonly` | - | ipc_interim_payment_certificates_odoo:173 | - |
| - | `show_po_vendor_bill` | Boolean | Tùy chỉnh Xboss | - | - | - | related `custom_status.show_po_vendor_bill` | - | ipc_interim_payment_certificates_odoo:177 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | ipc_interim_payment_certificates_odoo:181 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | True | lambda self: self.env.user.company_id.currency_id.id | - | res.currency | ipc_interim_payment_certificates_odoo:184 | - |
| Project Manager | `project_manager_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | ipc_interim_payment_certificates_odoo:190 | - |
| Job Order | `custom_task_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | ipc_interim_payment_certificates_odoo:194 | - |
| Is Cancel | `is_cancel` | Boolean | Tùy chỉnh Xboss | - | - | - | related `custom_status.is_cancel` | - | ipc_interim_payment_certificates_odoo:198 | xb_account_ipc |
| Retention Product | `retention_product_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.product | ipc_interim_payment_certificates_odoo:202 | - |
| Retention (%) | `retention_percent` | Float | Tùy chỉnh Xboss | - | - | - | - | - | ipc_interim_payment_certificates_odoo:206 | - |
| Advance Recovery Product | `advance_product_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.product | ipc_interim_payment_certificates_odoo:209 | - |
| Customer Advance Payment | `customer_advance_payment` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_customer_advance_payment` (lưu) | - | sale_customer_contract_odoo:9 | odoo_customer_vendor_ipc |
| Subcontractor Advance Payment | `vendor_advance_payment` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_subcontractor_advance_payment` (lưu) | - | purchase_subcontractor_contract_odoo:9 | odoo_customer_vendor_ipc |
| Customer | `customer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | odoo_customer_vendor_ipc:10 | - |
| Sale Contract | `sale_order_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sale.order | odoo_customer_vendor_ipc:14 | xb_account_ipc, hrr4_pms |
| Subcontractor Contract | `purchase_order_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.order | odoo_customer_vendor_ipc:24 | hrr4_pms |
| Penalty Amount | `penalty_amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | odoo_customer_vendor_ipc:30 | - |
| Penalty Reason | `penalty_reason` | Char | Tùy chỉnh Xboss | - | - | - | - | - | odoo_customer_vendor_ipc:33 | - |
| - | `is_customer_ipc` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | odoo_customer_vendor_ipc:36 | - |
| Customer Invoice Count | `customer_inv_count` | Integer | Tùy chỉnh Xboss | - | True | 0 | compute `_compute_customer_inv_count` | - | odoo_customer_vendor_ipc:42 | - |
| Deductions | `deduction_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | construction.ipc.deduction | odoo_customer_vendor_ipc:59 | - |
| Advance Payment Deduction Terms | `deduct_terms` | Selection | Tùy chỉnh Xboss | - | - | - | - | `first` = Deduct from First Payment; `perc_wise` = Deduct Gradually % wise from Each Payment; `last` = Deduct from Last Payment; `any` = Deduct with any Payment | odoo_customer_vendor_ipc:64 | - |
| Advance Payment deduction Percentage | `advance_deduct_percentage` | Float | Tùy chỉnh Xboss | - | - | - | - | - | odoo_customer_vendor_ipc:71 | - |
| Advance Payment Percentage | `advance_pay_percentage` | Float | Tùy chỉnh Xboss | - | - | - | - | - | odoo_customer_vendor_ipc:74 | - |
| Advance Recovery Completed | `advance_recovery_completed` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_advance_recovery_completed` (lưu) | - | odoo_customer_vendor_ipc:77 | - |
| Total Contract Amount | `total_contract_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_financial_fields` (lưu) | - | odoo_customer_vendor_ipc:85 | - |
| Invoice to Date Amount | `invoice_to_date_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_financial_fields` (lưu) | - | odoo_customer_vendor_ipc:93 | - |
| Remaining Progress Billing | `remaining_progress_billing` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_financial_fields` (lưu) | - | odoo_customer_vendor_ipc:101 | - |
| Previously Invoiced Due | `previously_invoiced_due` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_financial_fields` (lưu) | - | odoo_customer_vendor_ipc:109 | - |
| Current Invoice Amount | `current_invoice_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_financial_fields` (lưu) | - | odoo_customer_vendor_ipc:117 | - |
| Less Paid Amount | `less_paid_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_financial_fields` (lưu) | - | odoo_customer_vendor_ipc:125 | - |
| Total Due Amount | `total_due_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_financial_fields` (lưu) | - | odoo_customer_vendor_ipc:133 | - |
| Analytic Distribution | `analytic_distribution` | Json | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:32 | - |
| Tax | `tax_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.tax | xb_account_ipc:39 | - |
| Is Approved | `is_approved` | Boolean | Tùy chỉnh Xboss | - | - | - | related `custom_status.is_approved` | - | xb_account_ipc:47 | - |
| Is Paid | `is_paid` | Boolean | Tùy chỉnh Xboss | - | - | - | related `custom_status.is_paid` | - | xb_account_ipc:49 | - |
| - | `invoice_status` | Selection | Tùy chỉnh Xboss | - | False | no | compute `_compute_invoice_status` (lưu) | `no` = Nothing to Invoice; `to_invoice` = To Invoice; `invoiced` = Fully Invoiced | xb_account_ipc:50 | - |
| Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | - | True | - | compute `_compute_journal_id` (lưu) | account.journal | xb_account_ipc:58 | - |
| Recoveries | `recovery_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | construction.ipc.recovery | xb_account_ipc:59 | - |
| Retentions | `retention_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | construction.ipc.retention | xb_account_ipc:60 | - |
| Display Create Retention | `display_create_manual_entries` | Boolean | Tùy chỉnh Xboss | - | - | - | related `custom_status.display_create_manual_entries` | - | xb_account_ipc:61 | - |
| Is Created Entries | `is_created_entries` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_created_entries` | - | xb_account_ipc:62 | - |
| Payment Milestone | `payment_milestone` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:63 | - |
| Start Date | `start_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:64 | - |
| End Date | `end_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:65 | - |
| Acceptance Certificate Number | `acceptance_cert_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:67 | - |
| IPC Adjustment Amount | `ipc_adjusment_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:69 | - |
| Final IPC Amount | `final_ipc_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_final_ipc_amount` (lưu) | - | xb_account_ipc:70 | - |
| Recovery Amount | `recovery_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_recovery_amount` (lưu) | - | xb_account_ipc:71 | - |
| Cumulative Recovery Amount | `cumulative_recovery_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_cumulative_recovery_amount` | - | xb_account_ipc:72 | - |
| Deduction Amount | `deduction_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_deduction_amount` (lưu) | - | xb_account_ipc:73 | - |
| Total Amount Untaxed | `total_amount_untaxed` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_show` (lưu) | - | xb_account_ipc:77 | - |
| Total Amount Tax | `total_amount_tax` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_show` (lưu) | - | xb_account_ipc:78 | - |
| - | `tax_totals` | Binary | Tùy chỉnh Xboss | - | - | - | compute `_compute_tax_totals` | - | xb_account_ipc:80 | - |
| Summary Amount Table | `summary_amount_table_html` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_summary_amount_table_html` | - | xb_account_ipc:82 | - |
| Previous Payment Amount | `previous_payment_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:84 | - |
| Current Payment Amount | `current_payment_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_current_payment_amount` (lưu) | - | xb_account_ipc:85 | - |
| Cumulative Payment Amount | `cumulative_payment_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_cumulative_payment_amount` | - | xb_account_ipc:86 | - |
| Contract and Appendix Untaxed Amount | `contract_appendix_amount_untaxed` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:88 | - |
| Contract and Appendix Tax Amount | `contract_appendix_amount_tax` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:89 | - |
| Contract and Appendix Total Amount | `contract_appendix_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:90 | - |
| Payment Amount Table | `payment_amount_table_html` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_amount_table_html` | - | xb_account_ipc:92 | - |
| Executed Value (Before VAT) | `executed_value_before_vat_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | executed.value.before.vat | xb_account_ipc:94 | - |
| Executed Value (VAT) | `executed_value_vat_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | executed.value.vat | xb_account_ipc:95 | - |
| Executed Value (After VAT) | `executed_value_after_vat_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | executed.value.after.vat | xb_account_ipc:96 | - |
| Executed Value (Before VAT) | `executed_value_before_vat_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_executed_value_before_vat_amount` | - | xb_account_ipc:98 | - |
| Executed Value (VAT) | `executed_value_vat_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_executed_value_vat_amount` | - | xb_account_ipc:100 | - |
| Executed Value (After VAT) | `executed_value_after_vat_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_executed_value_after_vat_amount` | - | xb_account_ipc:102 | - |
| Journal Entries | `move_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.move | xb_account_ipc:105 | - |
| Journal Entries Count | `move_ids_count_move_type_entry` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_move_ids_count` | - | xb_account_ipc:106 | - |
| Vendor Credit Note Count | `vendor_credit_note_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_credit_note_count` | - | xb_account_ipc:107 | hotfix_xb_account_ipc_9 |
| Customer Credit Note Count | `customer_credit_note_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_credit_note_count` | - | xb_account_ipc:108 | hotfix_xb_account_ipc_9 |
| Payment Type | `payment_type` | Selection | Tùy chỉnh Xboss | - | - | progress | - | `interim` = Interim Payment; `interim_recovery` = Interim Payment Recovery; `variation` = Variation Payment; `progress` = Progress Payment; `progress_value_adjustment` = Progress Value Adjustment | xb_account_ipc:110 | - |
| Include Interim Payment? | `include_interim_payment` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_ipc:117 | - |
| Include Variation Payment? | `include_variation_payment` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_ipc:118 | - |
| Advance Percentage | `advance_percentage` | Float | Tùy chỉnh Xboss | - | - | 0.0 | - | - | xb_account_ipc:119 | - |
| Interim Payment IPC | `interim_payment_ipc_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | construction.ipc | xb_account_ipc:121 | - |
| Interim Payment IPCs | `interim_payment_ipc_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | construction.ipc | xb_account_ipc:122 | - |
| Adjusted IPC | `adjusted_ipc_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | construction.ipc | xb_account_ipc:128 | - |
| Variation Payment IPCs | `variation_payment_ipc_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | construction.ipc | xb_account_ipc:130 | - |
| Interim Payment Recovery IPCs | `interim_payment_recovery_ipc_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | construction.ipc | xb_account_ipc:135 | - |
| - | `variation_payment_ipc_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_linked_ipc_count` | - | xb_account_ipc:139 | - |
| - | `interim_payment_ipc_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_linked_ipc_count` | - | xb_account_ipc:140 | - |
| - | `interim_payment_recovery_ipc_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_linked_ipc_count` | - | xb_account_ipc:141 | - |
| - | `contract_ref_no` | Char | Tùy chỉnh Xboss | - | - | - | related `purchase_order_id.contract_ref_no` | - | xb_account_ipc:142 | - |
| Adjustment Amount | `adjustment_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_show` (lưu) | - | xb_account_ipc:143 | - |
| Total Adjustment Amount | `total_adjustment_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_total_show` (lưu) | - | xb_account_ipc:148 | - |
| Sections | `boq_line_section_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_section_ids` | construction.ipc.line | xb_job_costing_management:8 | - |
| Assigned Accountant | `account_responsible_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_job_costing_management:10 | - |
| - | `contract_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `purchase_order_id.contract_type` | - | xb_job_costing_management:12 | - |
| Pickings | `picking_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | stock.picking | xb_job_costing_management:13 | - |
| Returned Pickings | `returned_picking_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | stock.picking | xb_job_costing_management:14 | - |
| Pickings Count | `picking_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_picking_count` | - | xb_job_costing_management:15 | - |
| - | `vendor_price_approval_f3_data` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_vendor_price_approval_f3_data` | - | cc1_ipc_summary_review:9 | - |
| - | `customer_price_approval_f3_data` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_customer_price_approval_f3_data` | - | cc1_ipc_summary_review:10 | - |
| - | `vendor_price_approval_f4_data` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_vendor_price_approval_f4_data` | - | cc1_ipc_summary_review:11 | - |
| - | `customer_price_approval_f4_data` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_customer_price_approval_f4_data` | - | cc1_ipc_summary_review:12 | - |
| - | `vendor_price_approval_f5_data` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_vendor_price_approval_f5_data` | - | cc1_ipc_summary_review:13 | - |
| - | `customer_price_approval_f5_data` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_customer_price_approval_f5_data` | - | cc1_ipc_summary_review:14 | - |
| Construction Package | `contract_construction_package` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_contract_preview_info` | - | cc1_ipc_summary_review:17 | - |
| Contract Value | `contract_amount_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_contract_preview_info` | - | cc1_ipc_summary_review:19 | - |
| Contract Appendix | `contract_appendix_reference` | Char | Tùy chỉnh Xboss | - | - | - | related `purchase_order_id.appendix_reference_number` | - | cc1_ipc_summary_review:21 | - |
| Foreign Trade | `foreign_trade` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_job_costing_management_foreign_trade:13 | - |
| Show Recognize Acceptance Value | `show_recognize_acceptance_button` | Boolean | Tùy chỉnh Xboss | - | - | - | related `custom_status.show_recognize_acceptance_button` | - | xb_job_costing_management_foreign_trade:14 | - |
| CDI Invoices | `cdi_invoice_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.move | xb_job_costing_management_foreign_trade:15 | - |
| CDI Invoices Count | `cdi_invoice_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_cdi_invoice_count` | - | xb_job_costing_management_foreign_trade:16 | - |
| Progress Report Approver | `progress_approval_user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `purchase_order_id.progress_approval_user_id` | res.users | xb_job_deliverable:6 | - |
| Allow Payment Request | `allow_payment_request` | Boolean | Tùy chỉnh Xboss | - | - | - | related `custom_status.allow_payment_request` | - | xb_workflow_request_ipc:8 | - |
| Request Count | `workflow_request_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_workflow_request_count` | - | xb_workflow_request_ipc:12 | - |
| IPC Aggregated Tax Lines | `ipc_aggregated_tax_line_ids` | One2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_ipc_aggregated_tax_line_ids` (lưu) | ipc.aggregated.tax.line | xb_account_aggregated_tax:8 | - |
| Tax calculation rounding method | `tax_calculation_rounding_method` | Selection | Tùy chỉnh Xboss | - | True | - | related `company_id.tax_calculation_rounding_method` | - | xb_account_aggregated_tax:12 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | ipc_interim_payment_certificates_odoo |
| `adjustment_amount` | compute | ['boq_line_ids', 'custom_status', 'boq_line_ids.adjust_total_amount_untaxed', 'boq_line_ids.total_amount', 'boq_line_ids.total_amount_untaxed', 'boq_line_ids.total_amount_tax', 'ipc_adjusment_amount', | xb_account_aggregated_tax |
| `advance_percentage` | field_default | - | xb_account_ipc |
| `advance_recovery_completed` | button_context | advance_recovery_completed | odoo_customer_vendor_ipc %(action_ipc_customer_invoice)d |
| `advance_recovery_completed` | button_context | advance_recovery_completed | odoo_customer_vendor_ipc %(action_ipc_customer_invoice)d |
| `advance_recovery_completed` | compute | ['advance_recovery_amount', 'customer_advance_payment', 'vendor_advance_payment'] | odoo_customer_vendor_ipc |
| `allow_payment_request` | related | custom_status.allow_payment_request | - |
| `analytic_id` | onchange | ['project_id'] | ipc_interim_payment_certificates_odoo _onchange_project_id |
| `boq_line_section_ids` | compute | ['boq_line_ids'] | xb_job_costing_management |
| `cdi_invoice_count` | compute | ['cdi_invoice_ids'] | xb_job_costing_management_foreign_trade |
| `company_id` | field_default | lambda self: self.env.company | ipc_interim_payment_certificates_odoo |
| `contract_amount_total` | compute | ['is_customer_ipc', 'sale_order_id.construction_package', 'sale_order_id.amount_total', 'purchase_order_id.construction_package', 'purchase_order_id.amount_total'] | cc1_ipc_summary_review |
| `contract_appendix_reference` | related | purchase_order_id.appendix_reference_number | - |
| `contract_construction_package` | compute | ['is_customer_ipc', 'sale_order_id.construction_package', 'sale_order_id.amount_total', 'purchase_order_id.construction_package', 'purchase_order_id.amount_total'] | cc1_ipc_summary_review |
| `contract_ref_no` | related | purchase_order_id.contract_ref_no | - |
| `contract_type` | related | purchase_order_id.contract_type | - |
| `cumulative_certified_amount` | compute | ['previous_certified_amount', 'total_amount', 'custom_status', 'previous_certified_amount', 'final_ipc_amount', 'custom_status'] | xb_account_ipc |
| `cumulative_payment_amount` | compute | ['previous_payment_amount', 'current_payment_amount'] | xb_account_ipc |
| `cumulative_recovery_amount` | compute | ['recovery_ids', 'recovery_ids.cumulative_recovery_amount'] | xb_account_ipc |
| `currency_id` | field_default | lambda self: self.env.user.company_id.currency_id.id | ipc_interim_payment_certificates_odoo |
| `current_invoice_amount` | compute | ['is_customer_ipc', 'sale_order_id.amount_total', 'purchase_order_id.amount_total', 'advance_recovery_amount', 'penalty_amount', 'customer_advance_payment', 'vendor_advance_payment'] | odoo_customer_vendor_ipc |
| `current_payment_amount` | compute | ['executed_value_after_vat_ids', 'executed_value_after_vat_ids.current_executed_value', 'recovery_ids', 'recovery_ids.amount', 'deduction_line_ids', 'deduction_line_ids.amount', 'retention_ids', 'rete | hotfix_xb_account_ipc_7 |
| `custom_status` | field_default | _default_stage | ipc_interim_payment_certificates_odoo |
| `customer_advance_payment` | compute | ['sale_order_id.advance_payment_amount', 'sale_order_id.advance_payment_amount'] | odoo_customer_vendor_ipc |
| `customer_credit_note_count` | compute | ['move_ids.move_type', 'move_ids.is_advance', 'move_ids.move_type', 'move_ids.is_advance'] | hotfix_xb_account_ipc_9 |
| `customer_inv_count` | field_default | - | odoo_customer_vendor_ipc |
| `customer_inv_count` | compute | ['move_ids.move_type', 'move_ids.is_advance'] | xb_account_ipc |
| `customer_price_approval_f3_data` | compute | - | cc1_ipc_summary_review |
| `customer_price_approval_f4_data` | compute | - | cc1_ipc_summary_review |
| `customer_price_approval_f5_data` | compute | - | cc1_ipc_summary_review |
| `date` | field_default | fields.Date.today | xb_account_ipc |
| `deduction_amount` | compute | ['deduction_line_ids', 'deduction_line_ids.amount'] | xb_account_ipc |
| `display_create_manual_entries` | related | custom_status.display_create_manual_entries | - |
| `executed_value_after_vat_amount` | compute | ['executed_value_after_vat_ids', 'executed_value_after_vat_ids.current_executed_value'] | xb_account_ipc |
| `executed_value_before_vat_amount` | compute | ['executed_value_before_vat_ids', 'executed_value_before_vat_ids.current_executed_value'] | xb_account_ipc |
| `executed_value_vat_amount` | compute | ['executed_value_vat_ids', 'executed_value_vat_ids.current_tax_amount'] | xb_account_ipc |
| `final_ipc_amount` | compute | ['total_amount_untaxed', 'ipc_adjusment_amount'] | xb_account_ipc |
| `foreign_trade` | field_default | - | xb_job_costing_management_foreign_trade |
| `include_interim_payment` | field_default | - | xb_account_ipc |
| `include_variation_payment` | field_default | - | xb_account_ipc |
| `interim_payment_ipc_count` | compute | ['variation_payment_ipc_ids', 'interim_payment_ipc_ids', 'interim_payment_recovery_ipc_ids'] | xb_account_ipc |
| `interim_payment_recovery_ipc_count` | compute | ['variation_payment_ipc_ids', 'interim_payment_ipc_ids', 'interim_payment_recovery_ipc_ids'] | xb_account_ipc |
| `invoice_status` | field_default | no | xb_account_ipc |
| `invoice_status` | compute | ['interim_payment_ipc_id', 'interim_payment_ipc_id.invoice_status'] | xb_account_ipc |
| `invoice_to_date_amount` | compute | ['is_customer_ipc', 'sale_order_id.amount_total', 'purchase_order_id.amount_total', 'advance_recovery_amount', 'penalty_amount', 'customer_advance_payment', 'vendor_advance_payment'] | odoo_customer_vendor_ipc |
| `ipc_aggregated_tax_line_ids` | compute | ['boq_line_ids', 'boq_line_ids.tax_ids', 'boq_line_ids.unit_price', 'boq_line_ids.quantity', 'boq_line_ids.product_id', 'currency_id', 'boq_line_ids.adjust_total_amount_untaxed'] | xb_account_aggregated_tax |
| `ipc_id` | button_context | active_id | odoo_customer_vendor_ipc %(action_ipc_customer_invoice)d |
| `ipc_id` | button_context | active_id | odoo_customer_vendor_ipc %(action_ipc_customer_invoice)d |
| `ipc_option_type` | default_get | - | odoo_customer_vendor_ipc |
| `ipc_option_type` | action_context | 'customer_inv' | cc1_ipc_summary_review action_customer_price_approval |
| `ipc_type_id` | compute | ['is_customer_ipc'] | xb_account_ipc |
| `is_approved` | related | custom_status.is_approved | - |
| `is_cancel` | related | custom_status.is_cancel | - |
| `is_created_entries` | compute | - | xb_account_ipc |
| `is_customer_ipc` | action_context | True | odoo_customer_vendor_ipc action_construction_ipc_customer |
| `is_customer_ipc` | action_context | False | cc1_ipc_summary_review action_vendor_price_approval |
| `is_customer_ipc` | action_context | True | cc1_ipc_summary_review action_customer_price_approval |
| `is_paid` | related | custom_status.is_paid | - |
| `journal_id` | compute | ['sale_order_id.journal_id', 'purchase_order_id.journal_id'] | xb_account_ipc |
| `less_paid_amount` | compute | ['is_customer_ipc', 'sale_order_id.amount_total', 'purchase_order_id.amount_total', 'advance_recovery_amount', 'penalty_amount', 'customer_advance_payment', 'vendor_advance_payment'] | odoo_customer_vendor_ipc |
| `move_ids_count_move_type_entry` | compute | ['move_ids.move_type'] | xb_account_ipc |
| `name` | field_default | New | ipc_interim_payment_certificates_odoo |
| `name` | create_override | - | ipc_interim_payment_certificates_odoo |
| `name` | create_override | - | odoo_customer_vendor_ipc |
| `net_amount` | compute | ['cumulative_certified_amount', 'retention_amount', 'advance_recovery_amount', 'custom_status', 'total_amount_untaxed', 'retention_amount', 'advance_recovery_amount', 'deduction_amount'] | xb_account_ipc |
| `partner_id` | button_context | customer_id | odoo_customer_vendor_ipc %(action_ipc_customer_invoice)d |
| `partner_id` | button_context | contractor_id | odoo_customer_vendor_ipc %(action_ipc_customer_invoice)d |
| `payment_amount_table_html` | compute | ['previous_payment_amount', 'current_payment_amount', 'cumulative_payment_amount', 'vendor_advance_payment', 'customer_advance_payment'] | xb_account_ipc |
| `payment_type` | field_default | progress | xb_account_ipc |
| `picking_count` | compute | ['picking_ids'] | xb_job_costing_management |
| `previous_certified_amount` | compute | ['project_id', 'contractor_id', 'custom_status', 'project_id', 'contractor_id', 'custom_status'] | xb_account_ipc |
| `previously_invoiced_due` | compute | ['is_customer_ipc', 'sale_order_id.amount_total', 'purchase_order_id.amount_total', 'advance_recovery_amount', 'penalty_amount', 'customer_advance_payment', 'vendor_advance_payment'] | odoo_customer_vendor_ipc |
| `progress_approval_user_id` | related | purchase_order_id.progress_approval_user_id | - |
| `project_manager_id` | onchange | ['project_id'] | ipc_interim_payment_certificates_odoo _onchange_project_id |
| `purchase_order_count` | field_default | - | ipc_interim_payment_certificates_odoo |
| `purchase_order_count` | compute | - | ipc_interim_payment_certificates_odoo |
| `recovery_amount` | compute | ['recovery_ids', 'recovery_ids.amount'] | xb_account_ipc |
| `remaining_progress_billing` | compute | ['is_customer_ipc', 'sale_order_id.amount_total', 'purchase_order_id.amount_total', 'advance_recovery_amount', 'penalty_amount', 'customer_advance_payment', 'vendor_advance_payment'] | odoo_customer_vendor_ipc |
| `retention_amount` | compute | ['cumulative_certified_amount', 'retention_percent', 'custom_status', 'retention_ids', 'retention_ids.planned_amount'] | xb_account_ipc |
| `retention_percent` | onchange | ['project_id'] | ipc_interim_payment_certificates_odoo _onchange_project_id |
| `show_po_vendor_bill` | related | custom_status.show_po_vendor_bill | - |
| `show_recognize_acceptance_button` | related | custom_status.show_recognize_acceptance_button | - |
| `stage_readonly` | related | custom_status.stage_readonly | - |
| `summary_amount_table_html` | compute | ['total_amount_untaxed', 'total_amount_tax', 'total_amount', 'vendor_advance_payment', 'customer_advance_payment'] | xb_account_ipc |
| `tax_calculation_rounding_method` | related | company_id.tax_calculation_rounding_method | - |
| `tax_totals` | compute | ['lang', 'boq_line_ids.tax_ids', 'boq_line_ids.unit_price', 'boq_line_ids.total_amount_untaxed', 'total_amount', 'total_amount_untaxed', 'currency_id', 'boq_line_ids.adjust_total_amount_untaxed', 'boq | xb_account_aggregated_tax |
| `total_adjustment_amount` | compute | ['boq_line_ids', 'custom_status', 'boq_line_ids.adjust_total_amount_untaxed', 'boq_line_ids.total_amount', 'boq_line_ids.total_amount_untaxed', 'boq_line_ids.total_amount_tax', 'ipc_adjusment_amount', | xb_account_aggregated_tax |
| `total_amount` | compute | ['boq_line_ids', 'custom_status', 'boq_line_ids.adjust_total_amount_untaxed', 'boq_line_ids.total_amount', 'boq_line_ids.total_amount_untaxed', 'boq_line_ids.total_amount_tax', 'ipc_adjusment_amount', | xb_account_aggregated_tax |
| `total_amount_tax` | compute | ['boq_line_ids', 'custom_status', 'boq_line_ids.adjust_total_amount_untaxed', 'boq_line_ids.total_amount', 'boq_line_ids.total_amount_untaxed', 'boq_line_ids.total_amount_tax', 'ipc_adjusment_amount', | xb_account_aggregated_tax |
| `total_amount_untaxed` | compute | ['boq_line_ids', 'custom_status', 'boq_line_ids.adjust_total_amount_untaxed', 'boq_line_ids.total_amount', 'boq_line_ids.total_amount_untaxed', 'boq_line_ids.total_amount_tax', 'ipc_adjusment_amount', | xb_account_aggregated_tax |
| `total_contract_amount` | compute | ['is_customer_ipc', 'sale_order_id.amount_total', 'purchase_order_id.amount_total', 'advance_recovery_amount', 'penalty_amount', 'customer_advance_payment', 'vendor_advance_payment'] | odoo_customer_vendor_ipc |
| `total_due_amount` | compute | ['is_customer_ipc', 'sale_order_id.amount_total', 'purchase_order_id.amount_total', 'advance_recovery_amount', 'penalty_amount', 'customer_advance_payment', 'vendor_advance_payment'] | odoo_customer_vendor_ipc |
| `user_id` | field_default | lambda self: self.env.user | ipc_interim_payment_certificates_odoo |
| `variation_payment_ipc_count` | compute | ['variation_payment_ipc_ids', 'interim_payment_ipc_ids', 'interim_payment_recovery_ipc_ids'] | xb_account_ipc |
| `vendor_advance_payment` | compute | ['purchase_order_id.advance_payment_amount', 'purchase_order_id.advance_payment_amount'] | odoo_customer_vendor_ipc |
| `vendor_bill_count` | field_default | - | ipc_interim_payment_certificates_odoo |
| `vendor_bill_count` | compute | ['move_ids.move_type', 'move_ids.is_advance'] | xb_account_ipc |
| `vendor_credit_note_count` | compute | ['move_ids.move_type', 'move_ids.is_advance', 'move_ids.move_type', 'move_ids.is_advance'] | hotfix_xb_account_ipc_9 |
| `vendor_price_approval_f3_data` | compute | - | cc1_ipc_summary_review |
| `vendor_price_approval_f4_data` | compute | - | cc1_ipc_summary_review |
| `vendor_price_approval_f5_data` | compute | - | cc1_ipc_summary_review |
| `workflow_request_count` | compute | - | xb_workflow_request_ipc |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_project_id` | project_id | analytic_id, project_manager_id, retention_percent | ipc_interim_payment_certificates_odoo/models/ipc.py:283 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `vendor_bill_count` | `_compute_vendor_bill_count` | Không | move_ids.move_type, move_ids.is_advance | xb_account_ipc/models/construction_ipc.py:359 |
| `purchase_order_count` | `_compute_parchase_order_count` | Không | - | ipc_interim_payment_certificates_odoo/models/ipc.py:36 |
| `ipc_type_id` | `_compute_ipc_type_id` | Có | is_customer_ipc | xb_account_ipc/models/construction_ipc.py:271 |
| `total_amount` | `_compute_total_show` | Có | boq_line_ids, custom_status, boq_line_ids.adjust_total_amount_untaxed, boq_line_ids.total_amount, boq_line_ids.total_amount_untaxed, boq_line_ids.total_amount_tax, ipc_adjusment_amount, boq_line_ids.t | xb_account_aggregated_tax/models/ipc.py:43 |
| `retention_amount` | `_compute_retention_amount` | Có | cumulative_certified_amount, retention_percent, custom_status, retention_ids, retention_ids.planned_amount | xb_account_ipc/models/construction_ipc.py:354 |
| `net_amount` | `_compute_net_total` | Có | cumulative_certified_amount, retention_amount, advance_recovery_amount, custom_status, total_amount_untaxed, retention_amount, advance_recovery_amount, deduction_amount | xb_account_ipc/models/construction_ipc.py:334 |
| `previous_certified_amount` | `_compute_previous_certified_amount` | Có | project_id, contractor_id, custom_status, project_id, contractor_id, custom_status | xb_account_ipc/models/construction_ipc.py:316 |
| `cumulative_certified_amount` | `_compute_cumulative_certified_amount` | Có | previous_certified_amount, total_amount, custom_status, previous_certified_amount, final_ipc_amount, custom_status | xb_account_ipc/models/construction_ipc.py:328 |
| `customer_advance_payment` | `_compute_customer_advance_payment` | Có | sale_order_id.advance_payment_amount, sale_order_id.advance_payment_amount | odoo_customer_vendor_ipc/models/ipc.py:151 |
| `vendor_advance_payment` | `_compute_subcontractor_advance_payment` | Có | purchase_order_id.advance_payment_amount, purchase_order_id.advance_payment_amount | odoo_customer_vendor_ipc/models/ipc.py:156 |
| `customer_inv_count` | `_compute_customer_inv_count` | Không | move_ids.move_type, move_ids.is_advance | xb_account_ipc/models/construction_ipc.py:365 |
| `advance_recovery_completed` | `_compute_advance_recovery_completed` | Có | advance_recovery_amount, customer_advance_payment, vendor_advance_payment | odoo_customer_vendor_ipc/models/ipc.py:161 |
| `total_contract_amount` | `_compute_financial_fields` | Có | is_customer_ipc, sale_order_id.amount_total, purchase_order_id.amount_total, advance_recovery_amount, penalty_amount, customer_advance_payment, vendor_advance_payment | odoo_customer_vendor_ipc/models/ipc.py:199 |
| `invoice_to_date_amount` | `_compute_financial_fields` | Có | is_customer_ipc, sale_order_id.amount_total, purchase_order_id.amount_total, advance_recovery_amount, penalty_amount, customer_advance_payment, vendor_advance_payment | odoo_customer_vendor_ipc/models/ipc.py:199 |
| `remaining_progress_billing` | `_compute_financial_fields` | Có | is_customer_ipc, sale_order_id.amount_total, purchase_order_id.amount_total, advance_recovery_amount, penalty_amount, customer_advance_payment, vendor_advance_payment | odoo_customer_vendor_ipc/models/ipc.py:199 |
| `previously_invoiced_due` | `_compute_financial_fields` | Có | is_customer_ipc, sale_order_id.amount_total, purchase_order_id.amount_total, advance_recovery_amount, penalty_amount, customer_advance_payment, vendor_advance_payment | odoo_customer_vendor_ipc/models/ipc.py:199 |
| `current_invoice_amount` | `_compute_financial_fields` | Có | is_customer_ipc, sale_order_id.amount_total, purchase_order_id.amount_total, advance_recovery_amount, penalty_amount, customer_advance_payment, vendor_advance_payment | odoo_customer_vendor_ipc/models/ipc.py:199 |
| `less_paid_amount` | `_compute_financial_fields` | Có | is_customer_ipc, sale_order_id.amount_total, purchase_order_id.amount_total, advance_recovery_amount, penalty_amount, customer_advance_payment, vendor_advance_payment | odoo_customer_vendor_ipc/models/ipc.py:199 |
| `total_due_amount` | `_compute_financial_fields` | Có | is_customer_ipc, sale_order_id.amount_total, purchase_order_id.amount_total, advance_recovery_amount, penalty_amount, customer_advance_payment, vendor_advance_payment | odoo_customer_vendor_ipc/models/ipc.py:199 |
| `invoice_status` | `_compute_invoice_status` | Có | interim_payment_ipc_id, interim_payment_ipc_id.invoice_status | xb_account_ipc/models/construction_ipc.py:185 |
| `journal_id` | `_compute_journal_id` | Có | sale_order_id.journal_id, purchase_order_id.journal_id | xb_account_ipc/models/construction_ipc.py:191 |
| `is_created_entries` | `_compute_is_created_entries` | Không | - | xb_account_ipc/models/construction_ipc.py:370 |
| `final_ipc_amount` | `_compute_final_ipc_amount` | Có | total_amount_untaxed, ipc_adjusment_amount | xb_account_ipc/models/construction_ipc.py:308 |
| `recovery_amount` | `_compute_recovery_amount` | Có | recovery_ids, recovery_ids.amount | xb_account_ipc/models/construction_ipc.py:344 |
| `cumulative_recovery_amount` | `_compute_cumulative_recovery_amount` | Không | recovery_ids, recovery_ids.cumulative_recovery_amount | xb_account_ipc/models/construction_ipc.py:339 |
| `deduction_amount` | `_compute_deduction_amount` | Có | deduction_line_ids, deduction_line_ids.amount | xb_account_ipc/models/construction_ipc.py:349 |
| `total_amount_untaxed` | `_compute_total_show` | Có | boq_line_ids, custom_status, boq_line_ids.adjust_total_amount_untaxed, boq_line_ids.total_amount, boq_line_ids.total_amount_untaxed, boq_line_ids.total_amount_tax, ipc_adjusment_amount, boq_line_ids.t | xb_account_aggregated_tax/models/ipc.py:43 |
| `total_amount_tax` | `_compute_total_show` | Có | boq_line_ids, custom_status, boq_line_ids.adjust_total_amount_untaxed, boq_line_ids.total_amount, boq_line_ids.total_amount_untaxed, boq_line_ids.total_amount_tax, ipc_adjusment_amount, boq_line_ids.t | xb_account_aggregated_tax/models/ipc.py:43 |
| `tax_totals` | `_compute_tax_totals` | Không | lang, boq_line_ids.tax_ids, boq_line_ids.unit_price, boq_line_ids.total_amount_untaxed, total_amount, total_amount_untaxed, currency_id, boq_line_ids.adjust_total_amount_untaxed, boq_line_ids.total_am | xb_account_aggregated_tax/models/ipc.py:28 |
| `summary_amount_table_html` | `_compute_summary_amount_table_html` | Không | total_amount_untaxed, total_amount_tax, total_amount, vendor_advance_payment, customer_advance_payment | xb_account_ipc/models/construction_ipc.py:238 |
| `current_payment_amount` | `_compute_current_payment_amount` | Có | executed_value_after_vat_ids, executed_value_after_vat_ids.current_executed_value, recovery_ids, recovery_ids.amount, deduction_line_ids, deduction_line_ids.amount, retention_ids, retention_ids.planne | hotfix_xb_account_ipc_7/models/construction_ipc.py:8 |
| `cumulative_payment_amount` | `_compute_cumulative_payment_amount` | Không | previous_payment_amount, current_payment_amount | xb_account_ipc/models/construction_ipc.py:233 |
| `payment_amount_table_html` | `_compute_payment_amount_table_html` | Không | previous_payment_amount, current_payment_amount, cumulative_payment_amount, vendor_advance_payment, customer_advance_payment | xb_account_ipc/models/construction_ipc.py:223 |
| `executed_value_before_vat_amount` | `_compute_executed_value_before_vat_amount` | Không | executed_value_before_vat_ids, executed_value_before_vat_ids.current_executed_value | xb_account_ipc/models/construction_ipc.py:199 |
| `executed_value_vat_amount` | `_compute_executed_value_vat_amount` | Không | executed_value_vat_ids, executed_value_vat_ids.current_tax_amount | xb_account_ipc/models/construction_ipc.py:204 |
| `executed_value_after_vat_amount` | `_compute_executed_value_after_vat_amount` | Không | executed_value_after_vat_ids, executed_value_after_vat_ids.current_executed_value | xb_account_ipc/models/construction_ipc.py:209 |
| `move_ids_count_move_type_entry` | `_compute_move_ids_count` | Không | move_ids.move_type | xb_account_ipc/models/construction_ipc.py:179 |
| `vendor_credit_note_count` | `_compute_credit_note_count` | Không | move_ids.move_type, move_ids.is_advance, move_ids.move_type, move_ids.is_advance | hotfix_xb_account_ipc_9/models/construction_ipc.py:10 |
| `customer_credit_note_count` | `_compute_credit_note_count` | Không | move_ids.move_type, move_ids.is_advance, move_ids.move_type, move_ids.is_advance | hotfix_xb_account_ipc_9/models/construction_ipc.py:10 |
| `variation_payment_ipc_count` | `_compute_linked_ipc_count` | Không | variation_payment_ipc_ids, interim_payment_ipc_ids, interim_payment_recovery_ipc_ids | xb_account_ipc/models/construction_ipc.py:163 |
| `interim_payment_ipc_count` | `_compute_linked_ipc_count` | Không | variation_payment_ipc_ids, interim_payment_ipc_ids, interim_payment_recovery_ipc_ids | xb_account_ipc/models/construction_ipc.py:163 |
| `interim_payment_recovery_ipc_count` | `_compute_linked_ipc_count` | Không | variation_payment_ipc_ids, interim_payment_ipc_ids, interim_payment_recovery_ipc_ids | xb_account_ipc/models/construction_ipc.py:163 |
| `adjustment_amount` | `_compute_total_show` | Có | boq_line_ids, custom_status, boq_line_ids.adjust_total_amount_untaxed, boq_line_ids.total_amount, boq_line_ids.total_amount_untaxed, boq_line_ids.total_amount_tax, ipc_adjusment_amount, boq_line_ids.t | xb_account_aggregated_tax/models/ipc.py:43 |
| `total_adjustment_amount` | `_compute_total_show` | Có | boq_line_ids, custom_status, boq_line_ids.adjust_total_amount_untaxed, boq_line_ids.total_amount, boq_line_ids.total_amount_untaxed, boq_line_ids.total_amount_tax, ipc_adjusment_amount, boq_line_ids.t | xb_account_aggregated_tax/models/ipc.py:43 |
| `boq_line_section_ids` | `_compute_section_ids` | Không | boq_line_ids | xb_job_costing_management/models/construction_ipc.py:23 |
| `picking_count` | `_compute_picking_count` | Không | picking_ids | xb_job_costing_management/models/construction_ipc.py:18 |
| `vendor_price_approval_f3_data` | `_compute_vendor_price_approval_f3_data` | Không | - | cc1_ipc_summary_review/models/construction_ipc.py:32 |
| `customer_price_approval_f3_data` | `_compute_customer_price_approval_f3_data` | Không | - | cc1_ipc_summary_review/models/construction_ipc.py:36 |
| `vendor_price_approval_f4_data` | `_compute_vendor_price_approval_f4_data` | Không | - | cc1_ipc_summary_review/models/construction_ipc.py:40 |
| `customer_price_approval_f4_data` | `_compute_customer_price_approval_f4_data` | Không | - | cc1_ipc_summary_review/models/construction_ipc.py:44 |
| `vendor_price_approval_f5_data` | `_compute_vendor_price_approval_f5_data` | Không | - | cc1_ipc_summary_review/models/construction_ipc.py:48 |
| `customer_price_approval_f5_data` | `_compute_customer_price_approval_f5_data` | Không | - | cc1_ipc_summary_review/models/construction_ipc.py:52 |
| `contract_construction_package` | `_compute_contract_preview_info` | Không | is_customer_ipc, sale_order_id.construction_package, sale_order_id.amount_total, purchase_order_id.construction_package, purchase_order_id.amount_total | cc1_ipc_summary_review/models/construction_ipc.py:26 |
| `contract_amount_total` | `_compute_contract_preview_info` | Không | is_customer_ipc, sale_order_id.construction_package, sale_order_id.amount_total, purchase_order_id.construction_package, purchase_order_id.amount_total | cc1_ipc_summary_review/models/construction_ipc.py:26 |
| `cdi_invoice_count` | `_compute_cdi_invoice_count` | Không | cdi_invoice_ids | xb_job_costing_management_foreign_trade/models/construction_ipc.py:19 |
| `workflow_request_count` | `_compute_workflow_request_count` | Không | - | xb_workflow_request_ipc/models/construction_ipc.py:32 |
| `ipc_aggregated_tax_line_ids` | `_compute_ipc_aggregated_tax_line_ids` | Có | boq_line_ids, boq_line_ids.tax_ids, boq_line_ids.unit_price, boq_line_ids.quantity, boq_line_ids.product_id, currency_id, boq_line_ids.adjust_total_amount_untaxed | xb_account_aggregated_tax/models/ipc.py:17 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_advance_percentage` | payment_type, advance_percentage | Advance percentage is required.; The advance percentage must be between 0 and 100. | xb_account_ipc/models/construction_ipc.py:155 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Create Purchase Order | `create_purchase_order` | object | not show_po_vendor_bill or ipc_option_type == 'vendor_bill' or purchase_order_count > 0 | - | - | ipc_interim_payment_certificates_odoo |
| Create Vendor Bill | `create_vendor_bill` | object | not show_po_vendor_bill or ipc_option_type == 'purchase_order' or vendor_bill_count > 0 | - | - | ipc_interim_payment_certificates_odoo |
| Send by Email | `action_construction_ipc_send` | object | - | - | - | ipc_interim_payment_certificates_odoo |
| - | `show_purchase_order_ipc_construction` | object | purchase_order_count == 0 or ipc_option_type == 'vendor_bill' | - | - | ipc_interim_payment_certificates_odoo |
| - | `show_vendor_bill_ipc_construction` | object | vendor_bill_count == 0 or ipc_option_type == 'purchase_order' | - | - | ipc_interim_payment_certificates_odoo |
| Create Customer Invoice | `%(action_ipc_customer_invoice)d` | action | ipc_option_type != 'customer_inv' | - | - | odoo_customer_vendor_ipc |
| Send by Email | `action_construction_ipc_send` | object | - | - | - | odoo_customer_vendor_ipc |
| - | `show_customer_invoice_ipc_construction` | object | customer_inv_count == 0 or ipc_option_type != 'customer_inv' | - | - | odoo_customer_vendor_ipc |
| Create Vendor Bill | `%(action_ipc_customer_invoice)d` | action | ipc_option_type != 'vendor_bill' | - | - | odoo_customer_vendor_ipc |
| View | `action_view_construction_ipc` | object | - | - | - | xb_account_ipc |
| Create Vendor Bill | `action_open_wizard_create_vendor_bill` | object | ipc_option_type != 'vendor_bill' | - | - | xb_account_ipc |
| Select Existed Vendor Bill | `action_open_wizard_select_existed_invoice` | object | ipc_option_type != 'vendor_bill' | - | - | xb_account_ipc |
| - | `show_customer_invoice_ipc_construction` | object | customer_inv_count == 0 | - | - | xb_account_ipc |
| - | `show_vendor_credit_note_ipc_construction` | object | vendor_credit_note_count == 0 | - | - | xb_account_ipc |
| - | `action_view_journal_entry` | object | move_ids_count_move_type_entry == 0 | - | - | xb_account_ipc |
| - | `update_analytic_distribution` | object | stage_readonly or is_cancel or is_approved or is_paid | analytic.group_analytic_accounting | - | xb_account_ipc |
| - | `update_tax` | object | stage_readonly or is_cancel or is_approved or is_paid | - | - | xb_account_ipc |
| Compute | `action_compute_summary_executed_value` | object | is_approved or stage_readonly or is_cancel | - | - | xb_account_ipc |
| Create Manual Entries | `create_manual_entries` | object | not display_create_manual_entries or is_created_entries | - | - | xb_account_ipc |
|  Update Prices | `action_update_unit_price_interim_payment` | object | stage_readonly | - | This will update the unit price of all BOQs based on the new percentage. | xb_account_ipc |
| Select Existed Customer Invoice | `action_open_wizard_select_existed_invoice` | object | ipc_option_type != 'customer_inv' | - | - | xb_account_ipc |
| - | `show_vendor_bill_ipc_construction` | object | vendor_bill_count == 0 | - | - | xb_account_ipc |
| - | `show_customer_credit_note_ipc_construction` | object | customer_credit_note_count == 0 | - | - | xb_account_ipc |
| - | `action_view_journal_entry` | object | move_ids_count_move_type_entry == 0 | - | - | xb_account_ipc |
| - | `update_analytic_distribution` | object | stage_readonly or is_cancel or is_approved or is_paid | analytic.group_analytic_accounting | - | xb_account_ipc |
| - | `update_tax` | object | stage_readonly or is_cancel or is_approved or is_paid | - | - | xb_account_ipc |
| Compute | `action_compute_summary_executed_value` | object | is_approved or stage_readonly or is_cancel | - | - | xb_account_ipc |
| Create Manual Entries | `create_manual_entries` | object | not display_create_manual_entries or is_created_entries | - | - | xb_account_ipc |
|  Update Prices | `action_update_unit_price_interim_payment` | object | stage_readonly | - | This will update the unit price of all BOQs based on the new percentage. | xb_account_ipc |
| - | `show_vendor_credit_note_ipc_construction` | object | vendor_credit_note_count == 0 | - | - | hotfix_xb_account_ipc_9 |
| - | `show_customer_credit_note_ipc_construction` | object | customer_credit_note_count == 0 | - | - | hotfix_xb_account_ipc_9 |
| - | `action_view_picking` | object | picking_count == 0 | - | - | xb_job_costing_management |
| - | `action_view_variation_payment_ipcs` | object | variation_payment_ipc_count == 0 | - | - | cc1_ipc_summary_review |
| - | `action_view_interim_payment_ipcs` | object | interim_payment_ipc_count == 0 | - | - | cc1_ipc_summary_review |
| - | `action_view_interim_payment_recovery_ipcs` | object | interim_payment_recovery_ipc_count == 0 | - | - | cc1_ipc_summary_review |
| - | `action_view_variation_payment_ipcs` | object | variation_payment_ipc_count == 0 | - | - | cc1_ipc_summary_review |
| - | `action_view_interim_payment_ipcs` | object | interim_payment_ipc_count == 0 | - | - | cc1_ipc_summary_review |
| - | `action_view_interim_payment_recovery_ipcs` | object | interim_payment_recovery_ipc_count == 0 | - | - | cc1_ipc_summary_review |
| - | `action_view_cdi_invoices` | object | not foreign_trade or cdi_invoice_count == 0 | - | - | xb_job_costing_management_foreign_trade |
| Recognize Acceptance Value | `action_recognize_acceptance_value` | object | not foreign_trade or not show_recognize_acceptance_button | - | - | xb_job_costing_management_foreign_trade |
| Request Payment | `action_create_ipc_advance_payment_request` | object | not foreign_trade or move_ids_count_move_type_entry < 1 | - | - | xb_job_costing_management_foreign_trade |
| Payment Request | `action_create_move_payment_request` | object | not allow_payment_request | - | - | xb_workflow_request_ipc |
| - | `action_view_workflow_request` | object | workflow_request_count == 0 | - | - | xb_workflow_request_ipc |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_tax_totals`
Decorator: `api.depends('boq_line_ids', 'boq_line_ids.total_amount_untaxed', 'boq_line_ids.total_amount', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:256 | Không | - | tax_totals | - | - | - | - | - |
| 2 | hotfix_xb_account_ipc_6 | Tùy chỉnh Xboss | models/construction_ipc.py:8 | Có | 0/0 | - | - | - | - | - | - |
| 3 | hrr4_pms | Tùy chỉnh Xboss | models/construction_ipc.py:22 | Có | 0/1 | tax_totals, adjustment_amount, formatted_adjustment_amount, formatted_original_amount_untaxed, formatted_total_adjustment_amount, original_amount_untaxed, total_adjustment_amount | - | - | - | - | - |
| 4 | xb_account_aggregated_tax | Tùy chỉnh Xboss | models/ipc.py:28 | Có | 1/2 | tax_totals | - | - | - | - | - |

### `_compute_total_show`
Decorator: `api.depends('boq_line_ids.total_amount_untaxed', 'boq_line_ids.total_amount_tax', 'boq_line_ids.total_amount', 'ipc_aggregated_tax_line_ids.amount_rounding')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:231 | Không | - | total_amount | - | - | - | - | - |
| 2 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:283 | Không | - | adjustment_amount, total_adjustment_amount, total_amount, total_amount_tax, total_amount_untaxed | - | - | - | - | gọi _get_boq_tax_base_lines |
| 3 | xb_account_aggregated_tax | Tùy chỉnh Xboss | models/ipc.py:43 | Có | 0/1 | total_amount, total_amount_tax | - | - | - | - | - |

### `_compute_credit_note_count`
Decorator: `api.depends('move_ids.move_type', 'move_ids.is_advance')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:170 | Không | - | customer_credit_note_count, vendor_credit_note_count | - | - | - | - | gọi _count_account_move |
| 2 | hotfix_xb_account_ipc_9 | Tùy chỉnh Xboss | models/construction_ipc.py:10 | Không | - | customer_credit_note_count, vendor_credit_note_count | - | - | - | - | gọi _count_account_move |

### `_compute_cumulative_certified_amount`
Decorator: `api.depends('previous_certified_amount', 'final_ipc_amount', 'custom_status')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:270 | Không | - | cumulative_certified_amount | - | - | - | - | - |
| 2 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:328 | Không | - | cumulative_certified_amount | - | - | - | - | - |

### `_compute_current_payment_amount`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:216 | Không | - | current_payment_amount | - | - | - | - | - |
| 2 | hotfix_xb_account_ipc_7 | Tùy chỉnh Xboss | models/construction_ipc.py:8 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_customer_advance_payment`
Decorator: `api.depends('sale_order_id.advance_payment_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_customer_contract_odoo | Tùy chỉnh Xboss | models/ipc.py:27 | Không | - | customer_advance_payment | - | - | - | - | - |
| 2 | odoo_customer_vendor_ipc | Tùy chỉnh Xboss | models/ipc.py:151 | Không | - | customer_advance_payment | - | - | - | - | - |

### `_compute_customer_inv_count`
Decorator: `api.depends('move_ids.move_type', 'move_ids.is_advance')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_customer_vendor_ipc | Tùy chỉnh Xboss | models/ipc.py:170 | Không | - | customer_inv_count | - | - | - | - | - |
| 2 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:365 | Không | - | customer_inv_count | - | - | - | - | gọi _count_account_move |

### `_compute_net_total`
Decorator: `api.depends('total_amount_untaxed', 'retention_amount', 'advance_recovery_amount', 'deduction_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:237 | Không | - | net_amount | - | - | - | - | - |
| 2 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:334 | Không | - | net_amount | - | - | - | - | - |

### `_compute_previous_certified_amount`
Decorator: `api.depends('project_id', 'contractor_id', 'custom_status')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:255 | Không | - | previous_certified_amount | - | - | - | - | - |
| 2 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:316 | Không | - | previous_certified_amount | - | - | - | - | - |

### `_compute_retention_amount`
Decorator: `api.depends('retention_ids', 'retention_ids.planned_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:276 | Không | - | retention_amount | - | - | - | - | - |
| 2 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:354 | Không | - | retention_amount | - | - | - | - | - |

### `_compute_subcontractor_advance_payment`
Decorator: `api.depends('purchase_order_id.advance_payment_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_subcontractor_contract_odoo | Tùy chỉnh Xboss | models/vendor_ipc.py:16 | Không | - | vendor_advance_payment | - | - | - | - | - |
| 2 | odoo_customer_vendor_ipc | Tùy chỉnh Xboss | models/ipc.py:156 | Không | - | vendor_advance_payment | - | - | - | - | - |

### `_compute_vendor_bill_count`
Decorator: `api.depends('move_ids.move_type', 'move_ids.is_advance')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:30 | Không | - | vendor_bill_count | - | - | - | - | - |
| 2 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:359 | Không | - | vendor_bill_count | - | - | - | - | gọi _count_account_move |

### `_get_ipc_entry_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:530 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:9 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_inverse_tax_totals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:267 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_aggregated_tax | Tùy chỉnh Xboss | models/ipc.py:52 | Có | 0/1 | - | - | - | - | - | - |

### `_prepare_executed_value_vat_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:610 | Không | - | - | - | - | - | - | gọi _get_boq_tax_base_lines,_get_executed_domain |
| 2 | xb_account_aggregated_tax | Tùy chỉnh Xboss | models/ipc.py:68 | Có | 1/0 | - | - | - | - | - | gọi _get_executed_domain |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:221 | Có | 1/1 | name | tạo ? | - | - | - | số CT ip.seq.add |
| 2 | odoo_customer_vendor_ipc | Tùy chỉnh Xboss | models/ipc.py:176 | Có | 0/2 | name | tạo ? | - | - | - | số CT construction.ipc.customer,construction.ipc.vendor |

### `show_customer_credit_note_ipc_construction`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:770 | Không | - | domain | - | - | - | - | - |
| 2 | hotfix_xb_account_ipc_9 | Tùy chỉnh Xboss | models/construction_ipc.py:23 | Không | - | domain | - | - | - | - | **ghi đè không super** |

### `show_customer_invoice_ipc_construction`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_customer_vendor_ipc | Tùy chỉnh Xboss | models/ipc.py:189 | Không | - | domain | - | - | - | - | - |
| 2 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:750 | Có | 1/3 | context, domain | - | - | - | - | - |

### `show_vendor_bill_ipc_construction`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:470 | Không | - | domain | - | - | - | - | - |
| 2 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:757 | Có | 1/3 | context, domain | - | - | - | - | - |

### `show_vendor_credit_note_ipc_construction`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:764 | Không | - | domain | - | - | - | - | - |
| 2 | hotfix_xb_account_ipc_9 | Tùy chỉnh Xboss | models/construction_ipc.py:17 | Không | - | domain | - | - | - | - | **ghi đè không super** |

### `_action_view_linked_ipcs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:721 | Không | - | - | - | - | - | - | - |

### `_check_advance_percentage`
Decorator: `api.constrains('payment_type', 'advance_percentage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:155 | Không | - | - | - | - | - | Advance percentage is required.; The advance percentage must be between 0 and 100. | - |

### `_compute_access_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_portal | Tùy chỉnh Xboss | models/ipc.py:9 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_advance_recovery_completed`
Decorator: `api.depends('advance_recovery_amount', 'customer_advance_payment', 'vendor_advance_payment')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_customer_vendor_ipc | Tùy chỉnh Xboss | models/ipc.py:161 | Không | - | advance_recovery_completed | - | - | - | - | - |

### `_compute_analytic_distribution`
Decorator: `api.depends('project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:384 | Có | 0/1 | analytic_distribution | - | - | - | - | gọi _get_department_analytic_account |

### `_compute_cdi_invoice_count`
Decorator: `api.depends('cdi_invoice_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management_foreign_trade | Tùy chỉnh Xboss | models/construction_ipc.py:19 | Không | - | cdi_invoice_count | - | - | - | - | - |

### `_compute_contract_preview_info`
Decorator: `api.depends('is_customer_ipc', 'sale_order_id.construction_package', 'sale_order_id.amount_total', 'purchase_order_id.construction_package', 'purchase_order_id.amount_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:26 | Không | - | contract_amount_total, contract_construction_package | - | - | - | - | - |

### `_compute_cumulative_payment_amount`
Decorator: `api.depends('previous_payment_amount', 'current_payment_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:233 | Không | - | cumulative_payment_amount | - | - | - | - | - |

### `_compute_cumulative_recovery_amount`
Decorator: `api.depends('recovery_ids', 'recovery_ids.cumulative_recovery_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:339 | Không | - | cumulative_recovery_amount | - | - | - | - | - |

### `_compute_customer_price_approval_f3_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:36 | Không | - | customer_price_approval_f3_data | - | - | - | - | - |

### `_compute_customer_price_approval_f4_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:44 | Không | - | customer_price_approval_f4_data | - | - | - | - | - |

### `_compute_customer_price_approval_f5_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:52 | Không | - | customer_price_approval_f5_data | - | - | - | - | - |

### `_compute_deduction_amount`
Decorator: `api.depends('deduction_line_ids', 'deduction_line_ids.amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:349 | Không | - | deduction_amount | - | - | - | - | - |

### `_compute_executed_value_after_vat_amount`
Decorator: `api.depends('executed_value_after_vat_ids', 'executed_value_after_vat_ids.current_executed_value')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:209 | Không | - | executed_value_after_vat_amount | - | - | - | - | - |

### `_compute_executed_value_before_vat_amount`
Decorator: `api.depends('executed_value_before_vat_ids', 'executed_value_before_vat_ids.current_executed_value')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:199 | Không | - | executed_value_before_vat_amount | - | - | - | - | - |

### `_compute_executed_value_vat_amount`
Decorator: `api.depends('executed_value_vat_ids', 'executed_value_vat_ids.current_tax_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:204 | Không | - | executed_value_vat_amount | - | - | - | - | - |

### `_compute_final_ipc_amount`
Decorator: `api.depends('total_amount_untaxed', 'ipc_adjusment_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:308 | Không | - | final_ipc_amount | - | - | - | - | - |

### `_compute_financial_fields`
Decorator: `api.depends('is_customer_ipc', 'sale_order_id.amount_total', 'purchase_order_id.amount_total', 'advance_recovery_amount', 'penalty_amount', 'customer_advance_payment', 'vendor_advance_payment')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_customer_vendor_ipc | Tùy chỉnh Xboss | models/ipc.py:199 | Không | - | current_invoice_amount, invoice_to_date_amount, less_paid_amount, previously_invoiced_due, remaining_progress_billing, total_contract_amount, total_due_amount | - | - | - | - | - |

### `_compute_invoice_status`
Decorator: `api.depends('interim_payment_ipc_id', 'interim_payment_ipc_id.invoice_status')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:185 | Không | - | invoice_status | - | - | - | - | - |

### `_compute_ipc_aggregated_tax_line_ids`
Decorator: `api.depends('boq_line_ids', 'boq_line_ids.tax_ids', 'boq_line_ids.unit_price', 'boq_line_ids.quantity', 'boq_line_ids.product_id', 'currency_id', 'boq_line_ids.adjust_total_amount_untaxed')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_aggregated_tax | Tùy chỉnh Xboss | models/ipc.py:17 | Không | - | ipc_aggregated_tax_line_ids | - | - | - | - | - |

### `_compute_ipc_type_id`
Decorator: `api.depends('is_customer_ipc')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:271 | Không | - | ipc_type_id | - | - | - | - | - |

### `_compute_is_created_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:370 | Không | - | is_created_entries | - | - | - | - | - |

### `_compute_journal_id`
Decorator: `api.depends('sale_order_id.journal_id', 'purchase_order_id.journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:191 | Không | - | journal_id | - | - | - | - | - |

### `_compute_linked_ipc_count`
Decorator: `api.depends('variation_payment_ipc_ids', 'interim_payment_ipc_ids', 'interim_payment_recovery_ipc_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:163 | Không | - | interim_payment_ipc_count, interim_payment_recovery_ipc_count, variation_payment_ipc_count | - | - | - | - | - |

### `_compute_move_ids_count`
Decorator: `api.depends('move_ids.move_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:179 | Không | - | move_ids_count_move_type_entry | - | - | - | - | gọi _count_account_move |

### `_compute_parchase_order_count`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:36 | Không | - | purchase_order_count | - | - | - | - | - |

### `_compute_payment_amount_table_html`
Decorator: `api.depends('previous_payment_amount', 'current_payment_amount', 'cumulative_payment_amount', 'vendor_advance_payment', 'customer_advance_payment')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:223 | Không | - | payment_amount_table_html | - | - | - | - | gọi _get_payment_amount_table_html |

### `_compute_picking_count`
Decorator: `api.depends('picking_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/construction_ipc.py:18 | Không | - | picking_count | - | - | - | - | - |

### `_compute_recovery_amount`
Decorator: `api.depends('recovery_ids', 'recovery_ids.amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:344 | Không | - | recovery_amount | - | - | - | - | - |

### `_compute_section_ids`
Decorator: `api.depends('boq_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/construction_ipc.py:23 | Không | - | boq_line_section_ids | - | - | - | - | - |

### `_compute_summary_amount_table_html`
Decorator: `api.depends('total_amount_untaxed', 'total_amount_tax', 'total_amount', 'vendor_advance_payment', 'customer_advance_payment')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:238 | Không | - | summary_amount_table_html | - | - | - | - | gọi _get_summary_amount_table_html |

### `_compute_vendor_price_approval_f3_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:32 | Không | - | vendor_price_approval_f3_data | - | - | - | - | - |

### `_compute_vendor_price_approval_f4_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:40 | Không | - | vendor_price_approval_f4_data | - | - | - | - | - |

### `_compute_vendor_price_approval_f5_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:48 | Không | - | vendor_price_approval_f5_data | - | - | - | - | - |

### `_compute_workflow_request_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:32 | Không | - | workflow_request_count | - | - | - | - | gọi _get_all_linked_pr_sheets |

### `_count_account_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:433 | Không | - | - | - | - | - | - | - |

### `_default_stage`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:17 | Không | - | - | - | - | - | - | - |

### `_filter_role_user_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/construction_ipc.py:27 | Có | 0/2 | - | - | - | - | - | - |

### `_generate_qr_code_image_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_report | Tùy chỉnh Xboss | models/ipc.py:15 | Không | - | - | - | - | - | - | - |

### `_get_action_view_subcontractor_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/construction_ipc.py:42 | Không | - | context, domain | - | - | - | - | - |

### `_get_all_linked_pr_sheets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:14 | Không | - | - | - | - | - | - | - |

### `_get_boq_tax_base_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:560 | Không | - | - | - | - | - | - | - |

### `_get_customer_price_approval_f3_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:191 | Không | - | - | - | - | - | - | gọi _get_price_approval_f3_data |

### `_get_customer_price_approval_f4_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:330 | Không | - | - | - | - | - | - | gọi _get_price_approval_f4_data |

### `_get_customer_price_approval_f5_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:68 | Không | - | - | - | - | - | - | gọi _get_price_approval_f5_data |

### `_get_department_analytic_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/construction_ipc.py:59 | Có | 0/0 | - | - | - | - | - | - |

### `_get_executed_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:553 | Không | - | - | - | - | - | - | - |

### `_get_f3_ipcs_by_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:199 | Không | - | - | - | - | - | - | - |

### `_get_payment_amount_table_html`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:227 | Không | - | - | - | - | - | - | - |

### `_get_previous_ipcs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:79 | Không | - | - | - | - | - | - | - |

### `_get_price_approval_f3_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:214 | Không | - | - | - | - | - | - | gọi _get_f3_ipcs_by_type |

### `_get_price_approval_f4_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:360 | Không | - | is_current, name, ref, res_id, sequence | - | - | - | - | gọi _get_previous_ipcs |

### `_get_price_approval_f4_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:343 | Không | - | - | - | - | - | - | gọi _get_retention_amount |

### `_get_price_approval_f5_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:89 | Không | - | - | - | - | - | - | - |

### `_get_retention_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:338 | Không | - | - | - | - | - | - | - |

### `_get_source_contract_line_field_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:379 | Không | - | - | - | - | - | - | - |

### `_get_summary_amount_table_html`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:242 | Không | - | - | - | - | - | - | - |

### `_get_vendor_bill_for_create_move_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:60 | Không | - | - | - | - | - | - | - |

### `_get_vendor_price_approval_f3_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:183 | Không | - | - | - | - | - | - | gọi _get_price_approval_f3_data |

### `_get_vendor_price_approval_f4_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:322 | Không | - | - | - | - | - | - | gọi _get_price_approval_f4_data |

### `_get_vendor_price_approval_f5_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_summary_review | Tùy chỉnh Xboss | models/construction_ipc.py:57 | Không | - | - | - | - | - | - | gọi _get_price_approval_f5_data |

### `_get_view`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:785 | Có | 2/2 | - | - | - | - | - | - |

### `_onchange_project_id`
Decorator: `api.onchange('project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:283 | Không | - | analytic_id, project_manager_id, retention_percent | - | - | - | - | - |

### `_prepare_boq_line_ids_interim_payment_recovery`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:406 | Không | - | quantity, unit_price | - | - | - | - | gọi _get_source_contract_line_field_name |

### `_prepare_boq_line_ids_value_adjustment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:448 | Không | - | delivered_qty, quantity, received_qty, unit_price | - | - | - | - | gọi _get_source_contract_line_field_name |

### `_prepare_entry_line_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:536 | Không | - | - | - | - | - | - | gọi _get_ipc_entry_partner |

### `_prepare_executed_value_after_vat_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:644 | Không | - | - | - | - | - | - | gọi _get_executed_domain |

### `_prepare_executed_value_before_vat_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:581 | Không | - | - | - | - | - | - | gọi _get_executed_domain |

### `_prepare_ipc_interim_payment_recovery`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:424 | Không | - | - | - | - | - | - | - |

### `_prepare_ipc_value_adjustment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:470 | Không | - | - | - | - | - | - | - |

### `_prepare_po_advance_line_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:320 | Không | - | - | - | - | - | - | - |

### `_prepare_po_line_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:300 | Không | - | - | - | - | - | - | - |

### `_prepare_po_retentation_line_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:310 | Không | - | - | - | - | - | - | - |

### `_prepare_purchase_order_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:290 | Không | - | - | - | - | - | - | - |

### `_prepare_vendor_bill_advance_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:393 | Không | - | - | - | - | - | - | - |

### `_prepare_vendor_bill_line_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:372 | Không | - | - | - | - | - | - | - |

### `_prepare_vendor_bill_retentation_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:383 | Không | - | - | - | - | - | - | - |

### `_prepare_vendor_bill_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:363 | Không | - | - | - | - | - | - | - |

### `_read_group_stage_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:26 | Không | - | - | - | - | - | - | - |

### `_valid_field_parameter`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:12 | Có | 0/0 | - | - | - | - | - | - |

### `action_compute_summary_executed_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:667 | Không | - | contract_appendix_amount, contract_appendix_amount_tax, contract_appendix_amount_untaxed, previous_payment_amount | - | - | - | - | gọi _prepare_executed_value_after_vat_vals,_prepare_executed_value_before_vat_vals,_prepare_executed_value_vat_vals,write |

### `action_construction_ipc_send`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:434 | Không | - | default_composition_mode, default_model, default_res_ids, default_template_id, default_use_template | - | - | - | - | mở mail.compose.message |

### `action_create_ipc_advance_payment_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management_foreign_trade | Tùy chỉnh Xboss | models/construction_ipc.py:43 | Không | - | - | - | - | - | - | - |

### `action_create_ipc_interim_payment_recovery`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:437 | Không | - | boq_line_ids | tạo construction.ipc; tạo ? | - | - | - | gọi _prepare_boq_line_ids_interim_payment_recovery,_prepare_ipc_interim_payment_recovery |

### `action_create_ipc_value_adjustment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:479 | Không | - | boq_line_ids | tạo construction.ipc; tạo ? | - | - | Only an Approved or Paid Progress Payment IPC can be adjusted. | gọi _prepare_boq_line_ids_value_adjustment,_prepare_ipc_value_adjustment |

### `action_create_move_payment_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:49 | Không | - | - | - | - | - | No vendor bills found for %(ipc_name)s. | gọi _get_vendor_bill_for_create_move_payment |

### `action_open_wizard_create_vendor_bill`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:699 | Không | - | - | - | - | - | - | - |

### `action_open_wizard_select_existed_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:776 | Không | - | - | - | - | - | - | - |

### `action_recognize_acceptance_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management_foreign_trade | Tùy chỉnh Xboss | models/construction_ipc.py:33 | Không | - | - | - | - | - | - | - |

### `action_update_unit_price_interim_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:395 | Không | - | - | - | - | - | This IPC is not an interim payment. | gọi _get_source_contract_line_field_name |

### `action_view_cdi_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management_foreign_trade | Tùy chỉnh Xboss | models/construction_ipc.py:23 | Không | - | - | - | - | - | - | mở account.move |

### `action_view_construction_ipc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:708 | Không | - | - | - | - | - | - | ref odoo_customer_vendor_ipc.view_construction_ipc_form_customer,ipc_interim_payment_certificates_odoo.view_construction_ipc_form |

### `action_view_interim_payment_ipcs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:737 | Không | - | - | - | - | - | - | gọi _action_view_linked_ipcs |

### `action_view_interim_payment_recovery_ipcs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:740 | Không | - | - | - | - | - | - | gọi _action_view_linked_ipcs |

### `action_view_journal_entry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:743 | Không | - | - | - | - | - | - | - |

### `action_view_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/construction_ipc.py:33 | Không | - | search_default_reception | - | - | - | - | gọi _get_action_view_subcontractor_picking |

### `action_view_variation_payment_ipcs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:734 | Không | - | - | - | - | - | - | gọi _action_view_linked_ipcs |

### `action_view_workflow_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:37 | Không | - | - | - | - | - | - | gọi _get_all_linked_pr_sheets |

### `create_manual_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:516 | Không | - | - | - | - | - | - | - |

### `create_purchase_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:331 | Không | - | - | tạo purchase.order; tạo purchase.order.line; tạo purchase.order.line; tạo purchase.order.line; tạo purchase.order.line | - | - | Please select a Retention product before proceeding.; Please select a Advance Recovery Product before proceeding. | ref uom.product_uom_unit; gọi _prepare_po_advance_line_vals,_prepare_po_line_vals,_prepare_po_retentation_line_vals,_prepare_purchase_order_vals |

### `create_vendor_bill`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:403 | Không | - | - | tạo account.move; tạo account.move.line; tạo account.move.line; tạo account.move.line; tạo account.move.line | - | - | Please select a Retention product before proceeding.; Please select a Advance Recovery Product before proceeding. | gọi _prepare_vendor_bill_advance_vals,_prepare_vendor_bill_line_vals,_prepare_vendor_bill_retentation_vals,_prepare_vendor_bill_vals |

### `custom_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_ipc_report | Tùy chỉnh Xboss | models/ipc.py:7 | Có | 0/2 | index_map | - | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_customer_vendor_ipc | Tùy chỉnh Xboss | models/ipc.py:143 | Có | 0/3 | ipc_option_type | - | - | - | - | - |

### `show_purchase_order_ipc_construction`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:464 | Không | - | domain | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | models/ipc.py:214 | Có | 1/0 | - | - | - | - | You cannot delete an active IPC record. Please archive it instead. | - |

### `update_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:491 | Không | - | - | - | - | - | - | gọi _get_department_analytic_account |

### `update_tax`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:502 | Không | - | - | - | - | - | - | gọi action_compute_summary_executed_value |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc.py:811 | Có | 1/0 | - | - | - | - | - | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_account_ipc | models/construction_ipc.py:25 | `ConstructionIPCOrigin` | `create` | `create` | construction.ipc |
| xb_account_ipc | models/construction_ipc_override.py:21 | `ConstructionIPC` | `create` | `create` | construction.ipc |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_construction_ipc | Interim Payment Certificates | kanban,tree,form,calendar,graph,pivot,activity | - | - | ipc_interim_payment_certificates_odoo |
| action_construction_ipc_customer | Customer Interim Payment Certificates | kanban,tree,form,calendar,graph,pivot,activity | [('is_customer_ipc','=', True)] | {                 'default_is_customer_ipc': True,                  } | odoo_customer_vendor_ipc |
| action_vendor_price_approval | Vendor Price Approval | tree,form | [('is_customer_ipc','=', False)] | {'default_is_customer_ipc': False} | cc1_ipc_summary_review |
| action_customer_price_approval | Customer Price Approval | tree,form | [('is_customer_ipc','=', True)] | {'default_is_customer_ipc': True, 'default_ipc_option_type': 'customer_inv'} | cc1_ipc_summary_review |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_construction_ipc | Interim Payment Certificates | menu_construction_ipc_main | - | ipc_interim_payment_certificates_odoo |
| menu_construction_ipc_account | IPC | account.menu_finance_payables | - | ipc_interim_payment_certificates_odoo |
| menu_construction_ipc_customer | Customer IPC | ipc_interim_payment_certificates_odoo.menu_construction_ipc_main | - | odoo_customer_vendor_ipc |
| menu_construction_ipc_account | IPC | account.menu_finance_receivables | - | xb_job_costing_management |
| menu_vendor_price_approval | Preview Vendor IPC | ipc_interim_payment_certificates_odoo.menu_construction_ipc_main | - | cc1_ipc_summary_review |
| menu_customer_price_approval | Preview Customer IPC | ipc_interim_payment_certificates_odoo.menu_construction_ipc_main | - | cc1_ipc_summary_review |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_construction_ipc | IPC Report | qweb-pdf | ipc_interim_payment_certificates_odoo.report_construction_ipc_document | - | ipc_interim_payment_certificates_odoo |
| action_report_construction_ipc | IPC Report | qweb-pdf | ipc_interim_payment_certificates_odoo.report_construction_ipc_document | - | odoo_customer_vendor_ipc |
| construction_value_sheet_action_report | Construction Value Sheet | controller | construction_value_sheet | - | cc1_ipc_report |
| payment_summary_action_report | Payment Summary | controller | construction_ipc_payment_summary | - | cc1_ipc_report |
| construction_value_sheet_action_report_pdf | Construction Value Sheet PDF | controller | construction_value_sheet_pdf | - | cc1_ipc_report |
| payment_summary_action_report_pdf | Payment Summary PDF | controller | construction_ipc_payment_summary_pdf | - | cc1_ipc_report |

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_portal_submit_construction_ipc | Portal Submit Construction IPC Action | code | - | ipc_interim_payment_certificates_portal |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_template_ipc_construction | IPC - Send by Email | Interim Payment Certificate IPC ({{ object.name }}) | {{object.contractor_id.email}} | - | ipc_interim_payment_certificates_odoo |
| email_template_construction_ipc_draft | Thông báo trả Hồ sơ thanh toán (IPC) về Nháp | [HỒ SƠ THANH TOÁN IPC] Hồ sơ "{{ object.name }}" bị trả về kiểm tra lại. | {{ object.create_uid.email_formatted }} | - | hrr4_pms |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| ipc_record_rule | IPC multi-company | ['\|',('company_id','=',False),('company_id', 'in', company_ids)] | - | - | ipc_interim_payment_certificates_odoo |
| rule_ipc_portal_custom | IPC Portal Rule | [('contractor_id','child_of',[user.commercial_partner_id.id])] | ['base.group_portal'] | - | ipc_interim_payment_certificates_portal |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| construction.ipc.customer | Customer IPC | CUST/IPC/ | 5 | - | odoo_customer_vendor_ipc |
| construction.ipc.vendor | Vendor IPC | VENDOR/IPC/ | 5 | - | odoo_customer_vendor_ipc |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_invoice` | RWCD | ipc_interim_payment_certificates_odoo |
| `project.group_project_user` | RWCD | ipc_interim_payment_certificates_odoo |
| `base.group_portal` | R--- | ipc_interim_payment_certificates_portal |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_portal` | Portal | - |
| `base.base.group_portal` | - | - |
| `account.group_account_invoice` | Billing | base.group_user |
| `project.base.group_portal` | - | group_project_milestone |
| `project.group_project_user` | User | base.group_user |
| `stock.base.group_portal` | - | stock.group_production_lot |
| `website.base.group_portal` | - | website.website_page_controller_expose |
| `xb_account_accountant.account.group_account_invoice` | - | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hotfix_xb_account_ipc/models/construction_ipc.py:9 _get_ipc_entry_partner | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_account_ipc_9/models/construction_ipc.py:17 show_vendor_credit_note_ipc_construction | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_account_ipc_9/models/construction_ipc.py:23 show_customer_credit_note_ipc_construction | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | xb_account_ipc/models/construction_ipc.py:25 | Gán thay hàm ConstructionIPCOrigin.create = create: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_account_ipc/models/construction_ipc_override.py:21 | Gán thay hàm ConstructionIPC.create = create: thay toàn bộ hàm, không theo thứ tự kế thừa |
| env_ref | Trung bình | ipc_interim_payment_certificates_odoo/models/ipc.py:331 create_purchase_order | Tham chiếu cứng: uom.product_uom_unit |
| env_ref | Trung bình | xb_account_ipc/models/construction_ipc.py:708 action_view_construction_ipc | Tham chiếu cứng: odoo_customer_vendor_ipc.view_construction_ipc_form_customer, ipc_interim_payment_certificates_odoo.view_construction_ipc_form |
| stacked_overrides | Trung bình | _compute_tax_totals | 4 module Xboss lần lượt ghi đè hàm này (xb_account_ipc, hotfix_xb_account_ipc_6, hrr4_pms, xb_account_aggregated_tax); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| todo_debug | Thấp | xb_account_ipc/models/construction_ipc.py:170 _compute_credit_note_count | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_account_ipc/models/construction_ipc.py:406 _prepare_boq_line_ids_interim_payment_recovery | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc.py:72 | Trường cumulative_recovery_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc.py:88 | Trường contract_appendix_amount_untaxed không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc.py:89 | Trường contract_appendix_amount_tax không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc.py:90 | Trường contract_appendix_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc.py:105 | Trường move_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/construction_ipc.py:13 | Trường picking_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/construction_ipc.py:14 | Trường returned_picking_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_deliverable/models/construction_ipc.py:6 | Trường progress_approval_user_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_aggregated_tax/models/ipc.py:12 | Trường tax_calculation_rounding_method không có trên view nào đã quét |
