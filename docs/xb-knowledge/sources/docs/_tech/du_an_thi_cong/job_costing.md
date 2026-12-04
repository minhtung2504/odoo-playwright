# Hồ sơ kỹ thuật: `job.costing`

Mô tả: Job Costing  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `portal.mixin`, `workflow.mixin`, `attachment.download.mixin`  
Thuộc tính: _description=Job Costing, _rec_name=number

## Số liệu

- Trường: 83 (Xboss 83, chuẩn bị sửa 0)
- Hàm: 73 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 40 (Xboss 40); báo cáo 5; cron 0; record rule 1
- Phát hiện: {'Cao': 1, 'Trung bình': 13, 'Thấp': 13, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| odoo_job_costing_management | Tùy chỉnh Xboss | define | models/job_costing.py:9 |
| job_costing_budget_contracting | Tùy chỉnh Xboss | extend | models/cost_sheet.py:6 |
| job_costing_contracting_document | Tùy chỉnh Xboss | extend | models/job_costsheet.py:6 |
| job_inspection | Tùy chỉnh Xboss | extend | models/job_cost.py:6 |
| material_requisition_cost_sheet | Tùy chỉnh Xboss | extend | models/job_costing.py:6 |
| odoo_job_costing_management_ext | Tùy chỉnh Xboss | extend | models/job_cost_line.py:6 |
| odoo_job_costing_progress_billing | Tùy chỉnh Xboss | extend | models/job_costing.py:6 |
| odoo_job_costing_revision | Tùy chỉnh Xboss | extend | models/job_costing.py:5 |
| project_meeting_minutes | Tùy chỉnh Xboss | extend | models/job_cost.py:6 |
| xb_account_budget_job_costing | Tùy chỉnh Xboss | extend | models/job_costing.py:7 |
| job_cost_and_estimate_relation | Tùy chỉnh Xboss | extend | models/job_costing.py:6 |
| construction_contracting_issue_tracking | Tùy chỉnh Xboss | extend | models/jobcost.py:5 |
| odoo_project_team | Tùy chỉnh Xboss | extend | models/job_costsheet.py:5 |
| project_request_for_information | Tùy chỉnh Xboss | extend | models/job_costing.py:7 |
| subcontractor_job_cost_sheet_validation | Tùy chỉnh Xboss | extend | models/job_cost_line.py:6 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/job_costing.py:9 |
| cc1_pms_report | Tùy chỉnh Xboss | extend | models/job_costing.py:5 |
| hotfix_xb_job_costing_management_6 | Tùy chỉnh Xboss | extend | models/job_costing.py:5 |
| xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | extend | models/job_cost.py:4 |
| xb_mpr_employee_advance | Tùy chỉnh Xboss | extend | models/job_costing.py:5 |
| hotfix_cc1_pms_report | Tùy chỉnh Xboss | extend | models/job_costing.py:6 |
| hotfix_xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | extend | models/job_cost.py:4 |
| hrr4_pms | Tùy chỉnh Xboss | extend | models/job_costing.py:4 |
| hotfix_cc1_pms_report_2 | Tùy chỉnh Xboss | extend | models/job_costing.py:3 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `number` | Char | Tùy chỉnh Xboss | - | True | New | - | - | odoo_job_costing_management:96 | - |
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | New | - | - | odoo_job_costing_management:101 | - |
| Job Cost Details | `notes_job` | Text | Tùy chỉnh Xboss | False | - | - | - | - | odoo_job_costing_management:107 | - |
| Created By | `user_id` | Many2one | Tùy chỉnh Xboss | - | True | lambda self: self.env.user | - | res.users | odoo_job_costing_management:112 | - |
| Description | `description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | odoo_job_costing_management:118 | xb_job_costing_management |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | True | lambda self: self.env.user.company_id.currency_id | - | res.currency | odoo_job_costing_management:121 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | lambda self: self.env.company | - | res.company | odoo_job_costing_management:127 | - |
| Project | `project_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.project | odoo_job_costing_management:133 | xb_job_costing_management |
| Analytic Account | `analytic_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.account | odoo_job_costing_management:137 | - |
| Contract Date | `contract_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | odoo_job_costing_management:141 | - |
| Create Date | `start_date` | Date | Tùy chỉnh Xboss | - | True | fields.Date.today | - | - | odoo_job_costing_management:144 | - |
| Closed Date | `complete_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | odoo_job_costing_management:149 | - |
| Total Material Cost | `material_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_material_total` (lưu) | - | odoo_job_costing_management:153 | - |
| Total Labour Cost | `labor_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_labor_total` (lưu) | - | odoo_job_costing_management:158 | - |
| Total Overhead Cost | `overhead_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_overhead_total` (lưu) | - | odoo_job_costing_management:163 | - |
| Total Cost | `jobcost_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_jobcost_total` (lưu) | - | odoo_job_costing_management:168 | - |
| Direct Materials | `job_cost_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | job.cost.line | odoo_job_costing_management:173 | odoo_job_costing_revision, xb_job_costing_management, hotfix_xb_job_costing_management_6 |
| Direct Labours | `job_labour_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | job.cost.line | odoo_job_costing_management:180 | odoo_job_costing_revision, xb_job_costing_management, hotfix_xb_job_costing_management_6 |
| Direct Overheads | `job_overhead_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | job.cost.line | odoo_job_costing_management:187 | odoo_job_costing_revision, xb_job_costing_management, hotfix_xb_job_costing_management_6 |
| Customer | `partner_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | res.partner | odoo_job_costing_management:194 | - |
| State | `state` | Selection | Tùy chỉnh Xboss | - | - | draft | - | `draft` = Draft; `confirm` = Confirmed; `approve` = Approved; `done` = Done; `cancel` = Canceled | odoo_job_costing_management:200 | - |
| Job Order | `task_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | odoo_job_costing_management:212 | - |
| Sale Reference | `so_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | odoo_job_costing_management:216 | - |
| - | `purchase_order_line_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_purchase_order_line_count` | - | odoo_job_costing_management:224 | - |
| - | `job_costsheet_line_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_job_costsheet_line_count` | - | odoo_job_costing_management:228 | - |
| - | `purchase_order_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | purchase.order.line | odoo_job_costing_management:232 | - |
| - | `timesheet_line_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_timesheet_line_count` | - | odoo_job_costing_management:237 | - |
| - | `timesheet_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.analytic.line | odoo_job_costing_management:241 | - |
| - | `account_invoice_line_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_account_invoice_line_count` | - | odoo_job_costing_management:246 | - |
| - | `account_invoice_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.move.line | odoo_job_costing_management:250 | - |
| Number of documents attached | `doc_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_attached_docs_count` | - | job_costing_contracting_document:9 | - |
| count | `requisition_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_requisition_count` (lưu) | - | material_requisition_cost_sheet:15 | - |
| Material Purchase Requisition | `custom_mpr_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | material.purchase.requisition.line | material_requisition_cost_sheet:21 | - |
| Labour Qty Option | `custom_cost_type` | Selection | Tùy chỉnh Xboss | - | - | generic | - | `hourly` = Hourly Based; `generic` = Generic | odoo_job_costing_management_ext:9 | - |
| - | `invoice_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.move | odoo_job_costing_progress_billing:16 | - |
| - | `invoice_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_invocie_count` | - | odoo_job_costing_progress_billing:22 | - |
| Customer Invoice Billable Method | `billable_method` | Selection | Tùy chỉnh Xboss | True | - | based_on_avbq | - | `based_on_apq` = Based On Actual Purchase Qty; `based_on_avbq` = Based On Actual Vendor Bill Qty; `based_on_mi` = Based On Manual Invoice | odoo_job_costing_progress_billing:25 | - |
| Original Job Cost Sheet | `source_job_cost_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | job.costing | odoo_job_costing_revision:8 | - |
| Revision Number | `revision_number` | Integer | Tùy chỉnh Xboss | - | - | 0 | - | - | odoo_job_costing_revision:13 | - |
| Next Revision | `next_jobcost_revision_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | job.costing | odoo_job_costing_revision:17 | - |
| Previous Revision | `previous_jobcost_revision_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | job.costing | odoo_job_costing_revision:24 | - |
| - | `event_count` | Integer | Tùy chỉnh Xboss | - | - | 0 | compute `_compute_meeting` | - | project_meeting_minutes:22 | - |
| Project for Budget | `custom_allow_budget_project` | Selection | Tùy chỉnh Xboss | - | True | project_costsheet | - | `project_costsheet` = Based on Cost Sheet; `project_costsheet_line` = Based on Cost Lines | xb_account_budget_job_costing:10 | - |
| Budgets | `custom_budget_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | crossovered.budget | xb_account_budget_job_costing:23 | - |
| Analytic Plan | `custom_analytic_plan_id` | Many2one | Tùy chỉnh Xboss | - | True | lambda self: self.env.company.custom_job_cost_analytic_plan_id.id | - | account.analytic.plan | xb_account_budget_job_costing:30 | - |
| Estimations | `cost_estimate_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | sale.estimate.job | job_cost_and_estimate_relation:9 | - |
| Project Team | `project_team_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.team.custom | odoo_project_team:8 | - |
| Tags | `tag_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | costsheet.tag | odoo_project_team:13 | - |
| Allow Validation Percentage | `allow_validation_percentage` | Float | Tùy chỉnh Xboss | - | - | 0.0 | - | - | subcontractor_job_cost_sheet_validation:9 | - |
| Sale Order | `sale_order_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sale.order | xb_job_costing_management:12 | - |
| Has Sale Order | `has_sale_order` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_sale_order` | - | xb_job_costing_management:13 | - |
| Job Order | `task_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | project.task | xb_job_costing_management:15 | - |
| All Job Cost Lines | `all_job_cost_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | job.cost.line | xb_job_costing_management:20 | - |
| Total Planned Revenue | `planned_revenue_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_plan_and_act_amount` (lưu) | - | xb_job_costing_management:22 | - |
| Total Actual Revenue | `actual_revenue_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_actual_revenue_total` (lưu) | - | xb_job_costing_management:23 | - |
| Planned P&L (%) | `planned_pl_percent` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_plan_and_act_amount` (lưu) | - | xb_job_costing_management:24 | - |
| Planned P&L Amount | `planned_pl_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_plan_and_act_amount` (lưu) | - | xb_job_costing_management:25 | - |
| Actual P&L (%) | `actual_pl_percent` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_plan_and_act_amount` (lưu) | - | xb_job_costing_management:26 | - |
| Actual P&L Amount | `actual_pl_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_plan_and_act_amount` (lưu) | - | xb_job_costing_management:27 | - |
| Total Actual Cost | `actual_cost_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_plan_and_act_amount` (lưu) | - | xb_job_costing_management:28 | - |
| Sections | `cost_section_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_section_ids` | job.cost.line | xb_job_costing_management:29 | - |
| Sections | `labour_section_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_section_ids` | job.cost.line | xb_job_costing_management:30 | - |
| Sections | `overhead_section_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_section_ids` | job.cost.line | xb_job_costing_management:31 | - |
| Job Cost Summaries | `job_cost_summary_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | job.cost.summary | xb_job_costing_management:33 | - |
| Job Cost Summary Sections | `job_cost_summary_section_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_job_cost_summary_section_ids` | job.cost.summary | xb_job_costing_management:34 | - |
| Business Type | `business_type` | Selection | Tùy chỉnh Xboss | - | - | construction | - | `trading` = Trading; `construction` = Construction; `office` = Office | xb_job_costing_management:38 | - |
| Notes on Total Receivable Debt | `note_total_receivable_debt` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pms_report:9 | - |
| Notes on Overdue Debt | `note_overdue_debt` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pms_report:10 | - |
| Notes on Current Debt | `note_current_debt` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pms_report:11 | - |
| Notes on Credit Limit | `note_credit_limit` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pms_report:12 | - |
| Total Receivable Debt | `total_receivable_debt` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pms_report:13 | - |
| Overdue Debt | `overdue_debt` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pms_report:16 | - |
| Current Debt | `current_debt` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pms_report:19 | - |
| Credit Limit | `credit_limit` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pms_report:22 | - |
| Template Report for Job Costing | `template_report` | Selection | Tùy chỉnh Xboss | - | - | other_materials | - | `other_materials` = Other Materials JCS; `steel_materials` = Steel Materials JCS | cc1_pms_report:25 | hotfix_cc1_pms_report |
| Main Attachment | `main_attachment_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.attachment | cc1_pms_report:28 | hotfix_cc1_pms_report |
| - | `log_workflow_trans_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_log_workflow_trans_ids` | log.workflow.trans | cc1_pms_report:29 | hotfix_cc1_pms_report |
| - | `display_manufacturer` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_product_manufacturer` | - | xb_job_costing_management_manufacturer:7 | - |
| - | `display_secondary_uom` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_secondary_uom` | - | xb_job_costing_management_manufacturer:8 | - |
| - | `department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.department | xb_mpr_employee_advance:8 | - |
| - | `account_invoice_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_account_invoice_count` | - | hrr4_pms:7 | - |
| - | `purchase_order_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_order_subcontractor_count` | - | hrr4_pms:8 | - |
| - | `subcontractor_contract_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_order_subcontractor_count` | - | hrr4_pms:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_invoice_count` | compute | - | hrr4_pms |
| `account_invoice_line_count` | compute | - | odoo_job_costing_management |
| `actual_cost_total` | compute | ['all_job_cost_line_ids', 'jobcost_total', 'all_job_cost_line_ids.display_type', 'all_job_cost_line_ids.product_qty', 'all_job_cost_line_ids.sale_price', 'all_job_cost_line_ids.actual_purchase_cost',  | hotfix_cc1_pms_report |
| `actual_pl_amount` | compute | ['all_job_cost_line_ids', 'jobcost_total', 'all_job_cost_line_ids.display_type', 'all_job_cost_line_ids.product_qty', 'all_job_cost_line_ids.sale_price', 'all_job_cost_line_ids.actual_purchase_cost',  | hotfix_cc1_pms_report |
| `actual_pl_percent` | compute | ['all_job_cost_line_ids', 'jobcost_total', 'all_job_cost_line_ids.display_type', 'all_job_cost_line_ids.product_qty', 'all_job_cost_line_ids.sale_price', 'all_job_cost_line_ids.actual_purchase_cost',  | hotfix_cc1_pms_report |
| `actual_revenue_total` | compute | ['all_job_cost_line_ids', 'all_job_cost_line_ids.display_type', 'all_job_cost_line_ids.sale_line_id', 'all_job_cost_line_ids.sale_line_id.state', 'all_job_cost_line_ids.sale_line_id.price_subtotal'] | xb_job_costing_management |
| `allow_validation_percentage` | field_default | - | subcontractor_job_cost_sheet_validation |
| `billable_method` | field_default | based_on_avbq | odoo_job_costing_progress_billing |
| `business_type` | field_default | construction | xb_job_costing_management |
| `company_id` | field_default | lambda self: self.env.company | odoo_job_costing_management |
| `cost_section_ids` | compute | - | xb_job_costing_management |
| `currency_id` | field_default | lambda self: self.env.user.company_id.currency_id | odoo_job_costing_management |
| `custom_allow_budget_project` | field_default | project_costsheet | xb_account_budget_job_costing |
| `custom_analytic_plan_id` | field_default | lambda self: self.env.company.custom_job_cost_analytic_plan_id.id | xb_account_budget_job_costing |
| `custom_cost_type` | field_default | generic | odoo_job_costing_management_ext |
| `display_manufacturer` | compute | ['job_cost_line_ids', 'job_cost_line_ids.product_id'] | xb_job_costing_management_manufacturer |
| `display_secondary_uom` | compute | ['job_cost_line_ids', 'job_cost_line_ids.product_id'] | xb_job_costing_management_manufacturer |
| `doc_count` | compute | - | job_costing_contracting_document |
| `event_count` | field_default | - | project_meeting_minutes |
| `event_count` | compute | - | project_meeting_minutes |
| `has_sale_order` | compute | ['name'] | xb_job_costing_management |
| `invoice_count` | compute | - | odoo_job_costing_progress_billing |
| `job_cost_summary_section_ids` | compute | ['job_cost_summary_ids', 'business_type'] | xb_job_costing_management |
| `job_costsheet_line_count` | compute | - | odoo_job_costing_management |
| `jobcost_total` | compute | ['material_total', 'labor_total', 'overhead_total'] | odoo_job_costing_management |
| `labor_total` | compute | ['job_labour_line_ids', 'job_labour_line_ids.hours', 'job_labour_line_ids.cost_price', 'job_labour_line_ids', 'job_labour_line_ids.hours', 'job_labour_line_ids.product_qty', 'job_labour_line_ids.cost_ | xb_job_costing_management_manufacturer |
| `labour_section_ids` | compute | - | xb_job_costing_management |
| `log_workflow_trans_ids` | compute | - | hotfix_cc1_pms_report |
| `material_total` | compute | ['job_cost_line_ids', 'job_cost_line_ids.product_qty', 'job_cost_line_ids.cost_price', 'job_cost_line_ids.total_cost', 'job_cost_line_ids.barem_diff_qty'] | hotfix_xb_job_costing_management_manufacturer |
| `name` | field_default | New | odoo_job_costing_management |
| `number` | field_default | New | odoo_job_costing_management |
| `number` | create_override | - | odoo_job_costing_management |
| `overhead_section_ids` | compute | - | xb_job_costing_management |
| `overhead_total` | compute | ['job_overhead_line_ids', 'job_overhead_line_ids.product_qty', 'job_overhead_line_ids.cost_price', 'job_overhead_line_ids.total_cost'] | xb_job_costing_management_manufacturer |
| `partner_id` | onchange | ['project_id'] | xb_job_costing_management _onchange_project_id |
| `planned_pl_amount` | compute | ['all_job_cost_line_ids', 'jobcost_total', 'all_job_cost_line_ids.display_type', 'all_job_cost_line_ids.product_qty', 'all_job_cost_line_ids.sale_price', 'all_job_cost_line_ids.actual_purchase_cost',  | hotfix_cc1_pms_report |
| `planned_pl_percent` | compute | ['all_job_cost_line_ids', 'jobcost_total', 'all_job_cost_line_ids.display_type', 'all_job_cost_line_ids.product_qty', 'all_job_cost_line_ids.sale_price', 'all_job_cost_line_ids.actual_purchase_cost',  | hotfix_cc1_pms_report |
| `planned_revenue_total` | compute | ['all_job_cost_line_ids', 'jobcost_total', 'all_job_cost_line_ids.display_type', 'all_job_cost_line_ids.product_qty', 'all_job_cost_line_ids.sale_price', 'all_job_cost_line_ids.actual_purchase_cost',  | hotfix_cc1_pms_report |
| `project_id` | button_context | project_id | xb_account_budget_job_costing %(action_jobcostsheet_budget_custom)d |
| `project_id` | button_context | project_id | xb_account_budget_job_costing %(action_jobcostsheet_budget_custom)d |
| `purchase_order_count` | compute | - | hrr4_pms |
| `purchase_order_line_count` | compute | - | odoo_job_costing_management |
| `requisition_count` | compute | ['custom_mpr_ids'] | material_requisition_cost_sheet |
| `revision_number` | field_default | - | odoo_job_costing_revision |
| `start_date` | field_default | fields.Date.today | odoo_job_costing_management |
| `state` | field_default | draft | odoo_job_costing_management |
| `subcontractor_contract_count` | compute | - | hrr4_pms |
| `task_id` | onchange | ['project_id'] | xb_job_costing_management _onchange_project_id |
| `template_report` | field_default | other_materials | hotfix_cc1_pms_report |
| `timesheet_line_count` | compute | - | odoo_job_costing_management |
| `user_id` | field_default | lambda self: self.env.user | odoo_job_costing_management |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_project_id` | project_id | partner_id, task_id | xb_job_costing_management/models/job_costing.py:158 |
| `_onchange_custom_cost_type_labour` | custom_cost_type | - | odoo_job_costing_management_ext/models/job_cost_line.py:19 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `material_total` | `_compute_material_total` | Có | job_cost_line_ids, job_cost_line_ids.product_qty, job_cost_line_ids.cost_price, job_cost_line_ids.total_cost, job_cost_line_ids.barem_diff_qty | hotfix_xb_job_costing_management_manufacturer/models/job_cost.py:11 |
| `labor_total` | `_compute_labor_total` | Có | job_labour_line_ids, job_labour_line_ids.hours, job_labour_line_ids.cost_price, job_labour_line_ids, job_labour_line_ids.hours, job_labour_line_ids.product_qty, job_labour_line_ids.cost_price, custom_ | xb_job_costing_management_manufacturer/models/job_cost.py:32 |
| `overhead_total` | `_compute_overhead_total` | Có | job_overhead_line_ids, job_overhead_line_ids.product_qty, job_overhead_line_ids.cost_price, job_overhead_line_ids.total_cost | xb_job_costing_management_manufacturer/models/job_cost.py:40 |
| `jobcost_total` | `_compute_jobcost_total` | Có | material_total, labor_total, overhead_total | odoo_job_costing_management/models/job_costing.py:63 |
| `purchase_order_line_count` | `_purchase_order_line_count` | Không | - | odoo_job_costing_management/models/job_costing.py:68 |
| `job_costsheet_line_count` | `_job_costsheet_line_count` | Không | - | odoo_job_costing_management/models/job_costing.py:73 |
| `timesheet_line_count` | `_timesheet_line_count` | Không | - | odoo_job_costing_management/models/job_costing.py:79 |
| `account_invoice_line_count` | `_account_invoice_line_count` | Không | - | odoo_job_costing_management/models/job_costing.py:85 |
| `doc_count` | `_compute_attached_docs_count` | Không | - | job_costing_contracting_document/models/job_costsheet.py:15 |
| `requisition_count` | `_requisition_count` | Có | custom_mpr_ids | material_requisition_cost_sheet/models/job_costing.py:11 |
| `invoice_count` | `_invocie_count` | Không | - | odoo_job_costing_progress_billing/models/job_costing.py:10 |
| `event_count` | `_compute_meeting` | Không | - | project_meeting_minutes/models/job_cost.py:11 |
| `has_sale_order` | `_compute_has_sale_order` | Không | name | xb_job_costing_management/models/job_costing.py:49 |
| `planned_revenue_total` | `_compute_plan_and_act_amount` | Có | all_job_cost_line_ids, jobcost_total, all_job_cost_line_ids.display_type, all_job_cost_line_ids.product_qty, all_job_cost_line_ids.sale_price, all_job_cost_line_ids.actual_purchase_cost, actual_revenu | hotfix_cc1_pms_report/models/job_costing.py:58 |
| `actual_revenue_total` | `_compute_actual_revenue_total` | Có | all_job_cost_line_ids, all_job_cost_line_ids.display_type, all_job_cost_line_ids.sale_line_id, all_job_cost_line_ids.sale_line_id.state, all_job_cost_line_ids.sale_line_id.price_subtotal | xb_job_costing_management/models/job_costing.py:91 |
| `planned_pl_percent` | `_compute_plan_and_act_amount` | Có | all_job_cost_line_ids, jobcost_total, all_job_cost_line_ids.display_type, all_job_cost_line_ids.product_qty, all_job_cost_line_ids.sale_price, all_job_cost_line_ids.actual_purchase_cost, actual_revenu | hotfix_cc1_pms_report/models/job_costing.py:58 |
| `planned_pl_amount` | `_compute_plan_and_act_amount` | Có | all_job_cost_line_ids, jobcost_total, all_job_cost_line_ids.display_type, all_job_cost_line_ids.product_qty, all_job_cost_line_ids.sale_price, all_job_cost_line_ids.actual_purchase_cost, actual_revenu | hotfix_cc1_pms_report/models/job_costing.py:58 |
| `actual_pl_percent` | `_compute_plan_and_act_amount` | Có | all_job_cost_line_ids, jobcost_total, all_job_cost_line_ids.display_type, all_job_cost_line_ids.product_qty, all_job_cost_line_ids.sale_price, all_job_cost_line_ids.actual_purchase_cost, actual_revenu | hotfix_cc1_pms_report/models/job_costing.py:58 |
| `actual_pl_amount` | `_compute_plan_and_act_amount` | Có | all_job_cost_line_ids, jobcost_total, all_job_cost_line_ids.display_type, all_job_cost_line_ids.product_qty, all_job_cost_line_ids.sale_price, all_job_cost_line_ids.actual_purchase_cost, actual_revenu | hotfix_cc1_pms_report/models/job_costing.py:58 |
| `actual_cost_total` | `_compute_plan_and_act_amount` | Có | all_job_cost_line_ids, jobcost_total, all_job_cost_line_ids.display_type, all_job_cost_line_ids.product_qty, all_job_cost_line_ids.sale_price, all_job_cost_line_ids.actual_purchase_cost, actual_revenu | hotfix_cc1_pms_report/models/job_costing.py:58 |
| `cost_section_ids` | `_compute_section_ids` | Không | - | xb_job_costing_management/models/job_costing.py:53 |
| `labour_section_ids` | `_compute_section_ids` | Không | - | xb_job_costing_management/models/job_costing.py:53 |
| `overhead_section_ids` | `_compute_section_ids` | Không | - | xb_job_costing_management/models/job_costing.py:53 |
| `job_cost_summary_section_ids` | `_compute_job_cost_summary_section_ids` | Không | job_cost_summary_ids, business_type | xb_job_costing_management/models/job_costing.py:60 |
| `log_workflow_trans_ids` | `_compute_log_workflow_trans_ids` | Không | - | hotfix_cc1_pms_report/models/job_costing.py:15 |
| `display_manufacturer` | `_compute_display_product_manufacturer` | Không | job_cost_line_ids, job_cost_line_ids.product_id | xb_job_costing_management_manufacturer/models/job_cost.py:11 |
| `display_secondary_uom` | `_compute_display_secondary_uom` | Không | job_cost_line_ids, job_cost_line_ids.product_id | xb_job_costing_management_manufacturer/models/job_cost.py:16 |
| `account_invoice_count` | `_compute_account_invoice_count` | Không | - | hrr4_pms/models/job_costing.py:11 |
| `purchase_order_count` | `_compute_order_subcontractor_count` | Không | - | hrr4_pms/models/job_costing.py:15 |
| `subcontractor_contract_count` | `_compute_order_subcontractor_count` | Không | - | hrr4_pms/models/job_costing.py:15 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_unlink_except_related_objects` | - | You cannot delete a Job Costing that has related Employee Advances.; You cannot delete a Job Costing that has related Expenses. | xb_mpr_employee_advance/models/job_costing.py:11 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Reset to Draft | `action_draft` | object | state not in ('cancel') | - | - | odoo_job_costing_management |
| Confirm | `action_confirm` | object | state not in ('draft') | - | - | odoo_job_costing_management |
| Approve | `action_approve` | object | state not in ('confirm') | - | - | odoo_job_costing_management |
| Done | `action_done` | object | state not in ('approve') | - | - | odoo_job_costing_management |
| Cancel | `action_cancel` | object | state not in ('draft,confirm,approve') | - | - | odoo_job_costing_management |
| - | `action_view_purchase_order_line` | object | - | - | - | odoo_job_costing_management |
| - | `action_view_hr_timesheet_line` | object | - | - | - | odoo_job_costing_management |
| - | `action_view_vendor_bill_line` | object | - | - | - | odoo_job_costing_management |
| - | `action_view_jobcost_sheet_lines` | object | - | - | - | odoo_job_costing_management |
| Budget Lines | `show_budget_line` | object | - | - | - | job_costing_budget_contracting |
| - | `attachment_tree_view` | object | - | - | - | job_costing_contracting_document |
| Inspection | `show_inspection` | object | - | - | - | job_inspection |
| - | `show_requisition` | object | - | - | - | material_requisition_cost_sheet |
| Create Invoice | `%(action_job_costing_invoice)d` | action | state not in ('confirm','approve','done') | project.group_project_manager | - | odoo_job_costing_progress_billing |
| - | `action_view_invoice` | object | - | - | - | odoo_job_costing_progress_billing |
| Create Revision | `create_jobcost_revision` | object | next_jobcost_revision_id | - | Are you sure you want to create a revision for this job cost sheet? | odoo_job_costing_revision |
| Previous Revision | `action_open_previous_revision` | object | previous_jobcost_revision_id == False | - | - | odoo_job_costing_revision |
| Next Revision | `action_open_next_revision` | object | next_jobcost_revision_id == False | - | - | odoo_job_costing_revision |
| - | `show_jobcost_event` | object | - | - | - | project_meeting_minutes |
| Budget Lines | `action_show_budget_line_custom` | object | - | - | - | xb_account_budget_job_costing |
| Create Budget | `%(action_jobcostsheet_budget_custom)d` | action | custom_budget_ids | project.group_project_manager | - | xb_account_budget_job_costing |
| Create Budget | `%(action_jobcostsheet_budget_custom)d` | action | not custom_budget_ids | project.group_project_manager | - | xb_account_budget_job_costing |
| Budgets | `action_view_budget_custom` | object | - | - | - | xb_account_budget_job_costing |
| Create Estimation | `%(action_create_estimation)d` | action | - | - | - | job_cost_and_estimate_relation |
| Job Estimations | `action_view_job_estimate` | object | - | - | - | job_cost_and_estimate_relation |
| Issues | `action_open_construction_task_ticket` | object | - | - | - | construction_contracting_issue_tracking |
| Request Informations | `action_view_rfi_request` | object | - | - | - | project_request_for_information |
| Job Order | `action_open_job_order` | object | - | - | - | xb_job_costing_management |
| Create PR | `action_create_material_requisition` | object | state != 'draft' | material_purchase_requisitions.group_purchase_requisition_user | - | xb_job_costing_management |
| Update Quotation | `action_update_sale_price` | object | state != 'approve' | - | Update Sale Price? | xb_job_costing_management |
| Update Cost/Unit | `action_open_update_cost_unit_wizard` | object | - | - | - | xb_job_costing_management |
| Sale Order | `action_view_sale_order` | object | not has_sale_order | - | - | xb_job_costing_management |
| - | `unlink_job_cost_line` | object | not can_delete | xb_job_costing_management.group_job_costing_deletion | Are you sure you want to delete this line? | xb_job_costing_management |
| - | `unlink_job_cost_line` | object | not can_delete | xb_job_costing_management.group_job_costing_deletion | Are you sure you want to delete this line? | xb_job_costing_management |
| - | `unlink_job_cost_line` | object | not can_delete | xb_job_costing_management.group_job_costing_deletion | Are you sure you want to delete this line? | xb_job_costing_management |
| Generate Job Cost Summary | `action_generate_job_cost_summary` | object | - | - | - | xb_job_costing_management |
| Purchase Requisition | `action_open_material_requisition` | object | - | - | - | xb_job_costing_management |
| - | `action_view_purchase_orders` | object | purchase_order_count == 0 | - | - | hrr4_pms |
| - | `action_view_subcontractor_contracts` | object | subcontractor_contract_count == 0 | - | - | hrr4_pms |
| - | `action_open_invoices` | object | account_invoice_count == 0 | - | - | hrr4_pms |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_labor_total`
Decorator: `api.depends('job_labour_line_ids.total_cost')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:45 | Không | - | labor_total | - | - | - | - | - |
| 2 | odoo_job_costing_management_ext | Tùy chỉnh Xboss | models/job_cost_line.py:35 | Không | - | labor_total | - | - | - | - | - |
| 3 | xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | models/job_cost.py:32 | Không | - | labor_total | - | - | - | - | - |

### `_compute_material_total`
Decorator: `api.depends('job_cost_line_ids.barem_diff_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:36 | Không | - | material_total | - | - | - | - | - |
| 2 | xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | models/job_cost.py:24 | Không | - | material_total | - | - | - | - | - |
| 3 | hotfix_xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | models/job_cost.py:11 | Không | - | material_total | - | - | - | - | - |

### `custom_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pms_report | Tùy chỉnh Xboss | models/job_costing.py:38 | Có | 0/2 | partner_names, payment_term_names, signature_1, signature_2, signature_3, signature_4 | - | - | - | - | gọi get_workflow_signing_data |
| 2 | hotfix_cc1_pms_report | Tùy chỉnh Xboss | models/job_costing.py:38 | Có | 0/2 | signature_1, signature_2, signature_3, signature_4 | - | - | - | - | gọi get_workflow_signing_data |
| 3 | hotfix_cc1_pms_report_2 | Tùy chỉnh Xboss | models/job_costing.py:6 | Có | 0/2 | partner_names, payment_term_names | - | - | - | - | - |

### `_compute_log_workflow_trans_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pms_report | Tùy chỉnh Xboss | models/job_costing.py:31 | Không | - | log_workflow_trans_ids | - | - | 1 | - | - |
| 2 | hotfix_cc1_pms_report | Tùy chỉnh Xboss | models/job_costing.py:15 | Không | - | log_workflow_trans_ids | - | - | 1 | - | - |

### `_compute_overhead_total`
Decorator: `api.depends('job_overhead_line_ids.total_cost')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:54 | Không | - | overhead_total | - | - | - | - | - |
| 2 | xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | models/job_cost.py:40 | Không | - | overhead_total | - | - | - | - | - |

### `_compute_plan_and_act_amount`
Decorator: `api.depends('all_job_cost_line_ids', 'jobcost_total', 'all_job_cost_line_ids.sale_line_id', 'all_job_cost_line_ids.sale_line_id.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:110 | Không | - | actual_cost_total, actual_pl_amount, actual_pl_percent, planned_pl_amount, planned_pl_percent, planned_revenue_total | - | - | - | - | - |
| 2 | hotfix_cc1_pms_report | Tùy chỉnh Xboss | models/job_costing.py:58 | Không | - | actual_cost_total, actual_pl_amount, actual_pl_percent, actual_revenue_total, planned_pl_amount, planned_pl_percent, planned_revenue_total | - | - | - | - | - |

### `_onchange_project_id`
Decorator: `api.onchange('project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:92 | Không | - | analytic_id | - | - | - | - | - |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:158 | Không | - | partner_id, task_id | - | - | - | - | - |

### `_unlink_except_related_objects`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:164 | Không | - | - | - | - | - | You cannot delete a Job Costing that has related Purchase Orders.; You cannot delete a Job Costing that has related Material Purchase Requisitions.; You cannot delete a Job Costing that has related In | - |
| 2 | xb_mpr_employee_advance | Tùy chỉnh Xboss | models/job_costing.py:11 | Có | 0/1 | - | - | - | - | You cannot delete a Job Costing that has related Employee Advances.; You cannot delete a Job Costing that has related Expenses. | - |

### `get_workflow_signing_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pms_report | Tùy chỉnh Xboss | models/job_costing.py:85 | Không | - | - | - | - | 2 | - | gọi _get_default_signature_b64 |
| 2 | hotfix_cc1_pms_report | Tùy chỉnh Xboss | models/job_costing.py:78 | Không | - | - | - | - | 3 | - | **ghi đè không super** |

### `_account_invoice_line_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:85 | Không | - | account_invoice_line_count | - | - | - | - | - |

### `_compute_account_invoice_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_pms | Tùy chỉnh Xboss | models/job_costing.py:11 | Không | - | account_invoice_count | - | - | - | - | - |

### `_compute_actual_revenue_total`
Decorator: `api.depends('all_job_cost_line_ids', 'all_job_cost_line_ids.display_type', 'all_job_cost_line_ids.sale_line_id', 'all_job_cost_line_ids.sale_line_id.state', 'all_job_cost_line_ids.sale_line_id.price_subtotal')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:91 | Không | - | actual_revenue_total | - | - | - | - | - |

### `_compute_attached_docs_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_contracting_document | Tùy chỉnh Xboss | models/job_costsheet.py:15 | Không | - | doc_count | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('number', 'name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:77 | Không | - | - | - | - | - | - | - |

### `_compute_display_product_manufacturer`
Decorator: `api.depends('job_cost_line_ids', 'job_cost_line_ids.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | models/job_cost.py:11 | Không | - | display_manufacturer | - | - | - | - | - |

### `_compute_display_secondary_uom`
Decorator: `api.depends('job_cost_line_ids', 'job_cost_line_ids.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | models/job_cost.py:16 | Không | - | display_secondary_uom | - | - | - | - | - |

### `_compute_has_sale_order`
Decorator: `api.depends('name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:49 | Không | - | has_sale_order | - | - | - | - | gọi _get_sale_contract |

### `_compute_job_cost_summary_section_ids`
Decorator: `api.depends('job_cost_summary_ids', 'business_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:60 | Không | - | job_cost_summary_section_ids | - | - | - | - | - |

### `_compute_jobcost_total`
Decorator: `api.depends('material_total', 'labor_total', 'overhead_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:63 | Không | - | jobcost_total | - | - | - | - | - |

### `_compute_meeting`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_meeting_minutes | Tùy chỉnh Xboss | models/job_cost.py:11 | Không | - | event_count | - | - | - | - | - |

### `_compute_order_subcontractor_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_pms | Tùy chỉnh Xboss | models/job_costing.py:15 | Không | - | purchase_order_count, subcontractor_contract_count | - | - | - | - | - |

### `_compute_section_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:53 | Không | - | - | - | - | - | - | - |

### `_get_attachment_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_cc1_pms_report | Tùy chỉnh Xboss | models/job_costing.py:22 | Có | 0/3 | - | - | - | - | - | - |

### `_get_default_signature_b64`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pms_report | Tùy chỉnh Xboss | models/job_costing.py:80 | Không | - | - | - | - | - | - | - |

### `_get_next_revision_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:189 | Không | - | - | - | - | - | - | - |

### `_get_revision_archive_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:175 | Không | - | - | - | - | - | - | - |

### `_get_sale_contract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:294 | Không | - | - | - | - | - | - | - |

### `_get_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget_job_costing | Tùy chỉnh Xboss | models/job_costing.py:50 | Có | 0/2 | - | - | - | - | - | - |

### `_inverse_project_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:140 | Không | - | department_column, field | - | - | 1 | - | - |

### `_invocie_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_progress_billing | Tùy chỉnh Xboss | models/job_costing.py:10 | Không | - | invoice_count | - | - | - | - | - |

### `_job_costsheet_line_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:73 | Không | - | job_costsheet_line_count | - | - | - | - | - |

### `_make_new_revision`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:226 | Không | - | next_jobcost_revision_id | - | - | - | - | - |

### `_onchange_custom_cost_type_labour`
Decorator: `api.onchange('custom_cost_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management_ext | Tùy chỉnh Xboss | models/job_cost_line.py:19 | Không | - | - | - | - | - | - | - |

### `_purchase_order_line_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:68 | Không | - | purchase_order_line_count | - | - | - | - | - |

### `_requisition_count`
Decorator: `api.depends('custom_mpr_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_requisition_cost_sheet | Tùy chỉnh Xboss | models/job_costing.py:11 | Không | - | requisition_count | - | - | - | - | - |

### `_timesheet_line_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:79 | Không | - | timesheet_line_count | - | - | - | - | - |

### `_update_archive_revision_with_current_revision`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:184 | Không | - | number | - | - | - | - | - |

### `action_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:273 | Không | - | state | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:291 | Không | - | state | - | - | - | - | - |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:265 | Không | - | state | - | - | - | - | - |

### `action_create_jobcost_revision`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:233 | Không | - | - | - | - | - | - | gọi _get_revision_archive_data,_make_new_revision |

### `action_create_material_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:257 | Không | - | default_job_cost_sheet_id | - | - | - | Can't create a new Purchase Requisition with the material which has not marked as Can be Purchased: - %s  Please select an alternative Material. | - |

### `action_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:281 | Không | - | complete_date, state | - | - | - | - | - |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:257 | Không | - | state | - | - | - | - | - |

### `action_generate_job_cost_summary`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:200 | Không | - | job_cost_summary_ids | - | - | - | - | - |

### `action_open_construction_task_ticket`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | construction_contracting_issue_tracking | Tùy chỉnh Xboss | models/jobcost.py:9 | Không | - | - | - | - | - | - | - |

### `action_open_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_pms | Tùy chỉnh Xboss | models/job_costing.py:21 | Không | - | - | - | - | - | - | - |

### `action_open_job_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:282 | Không | - | context | - | - | - | - | - |

### `action_open_material_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:270 | Không | - | context | - | - | - | - | - |

### `action_open_next_revision`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_revision | Tùy chỉnh Xboss | models/job_costing.py:83 | Không | - | - | - | - | - | - | mở job.costing |

### `action_open_previous_revision`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_revision | Tùy chỉnh Xboss | models/job_costing.py:72 | Không | - | - | - | - | - | - | mở job.costing |

### `action_open_update_cost_unit_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:242 | Không | - | - | - | - | - | - | - |

### `action_show_budget_line_custom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget_job_costing | Tùy chỉnh Xboss | models/job_costing.py:44 | Không | - | domain | - | - | - | - | - |

### `action_update_sale_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:250 | Không | - | - | - | - | - | - | - |

### `action_view_budget_custom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget_job_costing | Tùy chỉnh Xboss | models/job_costing.py:38 | Không | - | - | - | - | - | - | - |

### `action_view_hr_timesheet_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:316 | Không | - | - | - | - | - | - | - |

### `action_view_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_progress_billing | Tùy chỉnh Xboss | models/job_costing.py:35 | Không | - | - | - | - | - | - | - |

### `action_view_job_estimate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_cost_and_estimate_relation | Tùy chỉnh Xboss | models/job_costing.py:17 | Không | - | - | - | - | 1 | - | ref job_cost_estimate_customer.action_estimate_job |

### `action_view_jobcost_sheet_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:325 | Không | - | - | - | - | - | - | - |

### `action_view_purchase_order_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:299 | Không | - | - | - | - | - | - | - |

### `action_view_purchase_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_pms | Tùy chỉnh Xboss | models/job_costing.py:29 | Không | - | - | - | - | - | - | - |

### `action_view_rfi_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_request_for_information | Tùy chỉnh Xboss | models/job_costing.py:11 | Không | - | - | - | - | - | - | - |

### `action_view_sale_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:298 | Không | - | res_id, views | - | - | - | - | ref sale.view_order_form; gọi _get_sale_contract |

### `action_view_subcontractor_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_pms | Tùy chỉnh Xboss | models/job_costing.py:43 | Không | - | - | - | - | - | - | - |

### `action_view_vendor_bill_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:340 | Không | - | - | - | - | - | - | - |

### `attachment_tree_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_contracting_document | Tùy chỉnh Xboss | models/job_costsheet.py:23 | Không | - | - | - | - | - | - | mở ir.attachment |

### `create`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:17 | Có | 2/0 | number | tạo ? | - | - | - | số CT job.costing |

### `create_jobcost_revision`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_revision | Tùy chỉnh Xboss | models/job_costing.py:40 | Không | - | next_jobcost_revision_id, number | - | - | - | - | - |

### `show_budget_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_costing_budget_contracting | Tùy chỉnh Xboss | models/cost_sheet.py:10 | Không | - | domain | - | - | - | - | - |

### `show_inspection`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | job_inspection | Tùy chỉnh Xboss | models/job_cost.py:10 | Không | - | domain | - | - | - | - | - |

### `show_jobcost_event`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | project_meeting_minutes | Tùy chỉnh Xboss | models/job_cost.py:28 | Không | - | domain | - | - | - | - | - |

### `show_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_requisition_cost_sheet | Tùy chỉnh Xboss | models/job_costing.py:28 | Không | - | domain | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/job_costing.py:25 | Có | 1/0 | - | - | - | - | You can not delete Job Cost Sheet which is not draft or cancelled. | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_job_costing | Job Cost Sheets | tree,form | - | - | odoo_job_costing_management |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_sub_job_costing | Job Cost Sheets | menu_job_cost_managmt | - | odoo_job_costing_management |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| job_costing_report | Job Costing | qweb-pdf | odoo_job_costing_management.report_job_costing | odoo_job_costing_management.paperformat_my_jobcost_landscape_report | odoo_job_costing_management |
| act_report_steel_materials_jcs_xlsx | Steel Materials JCS (TRADING - XLSX) | controller | cc1_pms_report.steel_materials_jcs_xlsx | - | cc1_pms_report |
| act_report_steel_materials_jcs_pdf | Steel Materials JCS (TRADING - PDF) | controller | cc1_pms_report.steel_materials_jcs_pdf | - | cc1_pms_report |
| act_report_other_materials_jcs_xlsx | Other Materials JCS (TRADING - XLSX) | controller | cc1_pms_report.other_materials_jcs_xlsx | - | cc1_pms_report |
| act_report_other_materials_jcs_pdf | Other Materials JCS (TRADING - PDF) | controller | cc1_pms_report.other_materials_jcs_pdf | - | cc1_pms_report |

## Cron

không có

## Hành động tự động

không có

## Server action

không có

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| custom_job_costing_comp_rule | Job Costing multi-company | ['\|', ('company_id', '=', False), ('company_id', 'in', company_ids)] | - | - | odoo_job_costing_management |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| job.costing | Job Costing Sequence | COST-SHEET/ | 5 | - | odoo_job_costing_management |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `project.group_project_manager` | RWCD | odoo_job_costing_management |
| `base.group_user` | R--- | odoo_job_costing_management |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `project.base.group_user` | - | group_project_milestone |
| `project.group_project_manager` | Administrator | group_project_user, mail.group_mail_template_editor |
| `stock.base.group_user` | - | stock.group_production_lot |
| `hr_timesheet.project.group_project_manager` | - | hr_timesheet.group_hr_timesheet_approver |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hotfix_cc1_pms_report/models/job_costing.py:78 get_workflow_signing_data | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sudo | Trung bình | job_cost_and_estimate_relation/models/job_costing.py:17 action_view_job_estimate | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | job_cost_and_estimate_relation/models/job_costing.py:17 action_view_job_estimate | Tham chiếu cứng: job_cost_estimate_customer.action_estimate_job |
| sudo | Trung bình | xb_job_costing_management/models/job_costing.py:140 _inverse_project_id | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_job_costing_management/models/job_costing.py:298 action_view_sale_order | Tham chiếu cứng: sale.view_order_form |
| sudo | Trung bình | cc1_pms_report/models/job_costing.py:31 _compute_log_workflow_trans_ids | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_cc1_pms_report/models/job_costing.py:15 _compute_log_workflow_trans_ids | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_pms_report/models/job_costing.py:85 get_workflow_signing_data | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | hotfix_cc1_pms_report/models/job_costing.py:78 get_workflow_signing_data | Chạy quyền hệ thống (3 chỗ) |
| sensitive_button_no_group | Trung bình | odoo_job_costing_management/views/job_costing_view.xml job_costing_form_view | Nút Reset to Draft (action_draft) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | odoo_job_costing_management/views/job_costing_view.xml job_costing_form_view | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | odoo_job_costing_management/views/job_costing_view.xml job_costing_form_view | Nút Approve (action_approve) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | odoo_job_costing_management/views/job_costing_view.xml job_costing_form_view | Nút Done (action_done) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | odoo_job_costing_management/views/job_costing_view.xml job_costing_form_view | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | odoo_job_costing_management/models/job_costing.py:141 | Trường contract_date không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_management/models/job_costing.py:232 | Trường purchase_order_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_management/models/job_costing.py:241 | Trường timesheet_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_management/models/job_costing.py:250 | Trường account_invoice_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | material_requisition_cost_sheet/models/job_costing.py:21 | Trường custom_mpr_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_revision/models/job_costing.py:8 | Trường source_job_cost_id không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_revision/models/job_costing.py:13 | Trường revision_number không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_budget_job_costing/models/job_costing.py:10 | Trường custom_allow_budget_project không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_budget_job_costing/models/job_costing.py:30 | Trường custom_analytic_plan_id không có trên view nào đã quét |
| field_not_on_view | Thấp | job_cost_and_estimate_relation/models/job_costing.py:9 | Trường cost_estimate_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/job_costing.py:20 | Trường all_job_cost_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_pms_report/models/job_costing.py:28 | Trường main_attachment_id không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_pms_report/models/job_costing.py:29 | Trường log_workflow_trans_ids không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Create Revision

- Điểm vào: Create Revision (hàm create_jobcost_revision)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. odoo_job_costing_revision (models/job_costing.py:40), Tùy chỉnh Xboss, không gọi super
- Trường được gán: next_jobcost_revision_id; number
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Reset to Draft

- Điểm vào: Reset to Draft (hàm action_draft)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. odoo_job_costing_management (models/job_costing.py:257), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Done

- Điểm vào: Done (hàm action_done)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. odoo_job_costing_management (models/job_costing.py:281), Tùy chỉnh Xboss, không gọi super
- Trường được gán: complete_date; state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Create PR

- Điểm vào: Create PR (hàm action_create_material_requisition)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_job_costing_management (models/job_costing.py:257), Tùy chỉnh Xboss, không gọi super
- Báo lỗi: Can't create a new Purchase Requisition with the material which has not marked as Can be Purchased:
- %s

Please select an alternative Material.
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Confirm

- Điểm vào: Confirm (hàm action_confirm)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. odoo_job_costing_management (models/job_costing.py:265), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Cancel

- Điểm vào: Cancel (hàm action_cancel)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. odoo_job_costing_management (models/job_costing.py:291), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Approve

- Điểm vào: Approve (hàm action_approve)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. odoo_job_costing_management (models/job_costing.py:273), Tùy chỉnh Xboss, không gọi super
- Trường được gán: state
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### show_requisition

- Điểm vào: show_requisition (hàm show_requisition)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. material_requisition_cost_sheet (models/job_costing.py:28), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
