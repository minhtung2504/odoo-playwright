# Hồ sơ kỹ thuật: `purchase.order`

Mô tả: Purchase Order  
Loại: model  
Kế thừa: `portal.mixin`, `product.catalog.mixin`, `mail.thread`, `mail.activity.mixin`, `analytic.mixin`, `global.analytic.distribution.mixin`, `workflow.mixin`  
Thuộc tính: _description=Purchase Order, _rec_names_search=['name', 'partner_ref', 'contract_ref_no'], _order=priority desc, id desc

## Số liệu

- Trường: 144 (Xboss 93, chuẩn bị sửa 3)
- Hàm: 190 (ghi đè hàm chuẩn 16, ghi đè không gọi super 6)
- Nút: 83 (Xboss 55); báo cáo 6; cron 1; record rule 4
- Phát hiện: {'Cao': 7, 'Trung bình': 33, 'Thấp': 19, 'Thông tin': 31}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hotfix_cc1_tender | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |
| purchase | Chuẩn Odoo | define | models/purchase_order.py:18 |
| purchase | Chuẩn Odoo | extend | populate/purchase.py:23 |
| hotfix_account_13 | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |
| material_purchase_requisitions | Tùy chỉnh Xboss | extend | models/purchase_order.py:5 |
| purchase_requisition | Chuẩn Odoo | extend | models/purchase.py:23 |
| purchase_stock | Chuẩn Odoo | extend | models/purchase_order.py:10 |
| purchase_stock | Chuẩn Odoo | extend | populate/purchase_stock.py:12 |
| xb_account_budget | Tùy chỉnh Xboss | extend | models/purchase_order.py:5 |
| xb_purchase | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |
| xb_purchase_backdate | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |
| xb_purchase_notes | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |
| xb_purchase_order_advance | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |
| xb_purchase_receipt | Tùy chỉnh Xboss | extend | models/purchase_order.py:5 |
| xb_vendor_price_lock | Tùy chỉnh Xboss | extend | models/purchase_order.py:5 |
| cc1_purchase_report | Tùy chỉnh Xboss | extend | models/purchase_order.py:6 |
| ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | extend | models/purchase_order.py:7 |
| odoo_job_costing_management | Tùy chỉnh Xboss | extend | models/purchase.py:6 |
| odoo_job_costing_management | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:19 |
| purchase_down_payment | Tùy chỉnh Xboss | extend | models/purchase_order.py:26 |
| sale_purchase | Chuẩn Odoo | extend | models/purchase_order.py:7 |
| xb_product_manufacturer | Tùy chỉnh Xboss | extend | models/purchase_order.py:9 |
| xb_purchase_analytic | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |
| xb_purchase_order_type | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |
| xb_purchase_requisition | Tùy chỉnh Xboss | extend | models/purchase_order.py:3 |
| aspl_section_sub_total | Tùy chỉnh Xboss | extend | models/purchase_order.py:14 |
| el_global_analytic_distribution | Tùy chỉnh Xboss | extend | models/purchase_order.py:8 |
| gt_secondary_uom | Tùy chỉnh Xboss | extend | models/purchase_order.py:6 |
| import_bridge_adv_axis | Tùy chỉnh Xboss | extend | models/product.py:15 |
| job_order_subcontracting | Tùy chỉnh Xboss | extend | models/purchase_order.py:5 |
| odoo_contact_approval | Tùy chỉnh Xboss | extend | models/purchase_order.py:25 |
| sh_register_payment_so_po | Tùy chỉnh Xboss | extend | models/purchase.py:6 |
| xb_inter_company_sale_purchase | Tùy chỉnh Xboss | extend | models/purchase_order.py:7 |
| xb_purchase_landed_cost | Tùy chỉnh Xboss | extend | models/purchase_order.py:5 |
| xb_stock_picking_invoice | Tùy chỉnh Xboss | extend | models/purchase_order.py:8 |
| cc1_frm | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |
| xb_foreign_trade_import | Tùy chỉnh Xboss | extend | models/purchase_order.py:6 |
| xb_inter_company_sale_purchase_stock | Tùy chỉnh Xboss | extend | models/purchase_order.py:5 |
| purchase_subcontractor_contract_odoo | Tùy chỉnh Xboss | extend | models/subcontractor_contract.py:5 |
| xb_account_ipc | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |
| xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |
| xb_workflow_request | Tùy chỉnh Xboss | extend | models/purchase_order.py:5 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/purchase_order.py:24 |
| cc1_pms_report | Tùy chỉnh Xboss | extend | models/purchase_order.py:5 |
| hotfix_jcs_uat1 | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |
| hotfix_xb_job_costing_management_3 | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |
| hotfix_xb_job_costing_management_5 | Tùy chỉnh Xboss | extend | models/purchase_order.py:8 |
| xb_inter_company_sale_purchase_contract | Tùy chỉnh Xboss | extend | models/purchase_order.py:7 |
| xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |
| xb_job_deliverable | Tùy chỉnh Xboss | extend | models/purchase_order.py:6 |
| xb_subcontractor_contract_advance_payment_request | Tùy chỉnh Xboss | extend | models/subcontractor_contract.py:5 |
| deliverable_payment_plan | Tùy chỉnh Xboss | extend | models/payment_plan.py:65 |
| hotfix_cc1_pms_report | Tùy chỉnh Xboss | extend | models/purchase_order.py:6 |
| hrr4_pms | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |
| xb_account_asset_tool | Tùy chỉnh Xboss | extend | models/purchase_order.py:5 |
| xb_purchase_amendment | Tùy chỉnh Xboss | extend | models/purchase_order.py:6 |
| xb_account_adjust | Tùy chỉnh Xboss | extend | models/purchase_order.py:5 |
| xb_account_aggregated_tax | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |
| xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | extend | models/purchase_order.py:6 |
| hotfix_xb_account_aggregated_tax_3 | Tùy chỉnh Xboss | extend | models/purchase_order.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `rating_capacity_experience` | Float | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_cc1_tender:7 | - |
| - | `rating_technical` | Float | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_cc1_tender:8 | - |
| - | `rating_contract_responsiveness` | Float | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_cc1_tender:9 | - |
| - | `contractor_rating_answer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_rating_contractor_evaluation_score` | survey.question.answer | hotfix_cc1_tender:10 | - |
| Order Reference | `name` | Char | Chuẩn Odoo | True | - | New | - | - | purchase:78 | - |
| Priority | `priority` | Selection | Chuẩn Odoo | - | - | 0 | - | `0` = Normal; `1` = Urgent | purchase:79 | - |
| Source Document | `origin` | Char | Chuẩn Odoo | - | - | - | - | - | purchase:81 | - |
| Vendor Reference | `partner_ref` | Char | Chuẩn Odoo | - | - | - | - | - | purchase:84 | - |
| Order Deadline | `date_order` | Datetime | Chuẩn Odoo | True | - | fields.Datetime.now | - | - | purchase:89 | - |
| Confirmation Date | `date_approve` | Datetime | Chuẩn Odoo | - | True | - | - | - | purchase:91 | - |
| Vendor | `partner_id` | Many2one | Chuẩn bị ghi đè | True | - | - | - | res.partner | purchase:92 | odoo_contact_approval |
| Dropship Address | `dest_address_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_dest_address_id` (lưu) | res.partner | purchase:93 | purchase_stock |
| Currency | `currency_id` | Many2one | Chuẩn Odoo | True | - | lambda self: self.env.company.currency_id.id | - | res.currency | purchase:96 | - |
| Status | `state` | Selection | Chuẩn Odoo | - | True | draft | - | `draft` = RFQ; `sent` = RFQ Sent; `to approve` = To Approve; `purchase` = Purchase Order; `done` = Locked; `cancel` = Cancelled | purchase:98 | - |
| Order Lines | `order_line` | One2many | Chuẩn Odoo | - | - | - | - | purchase.order.line | purchase:106 | - |
| Terms and Conditions | `notes` | Html | Chuẩn Odoo | - | - | - | - | - | purchase:107 | - |
| Bill Count | `invoice_count` | Integer | Chuẩn Odoo | - | - | 0 | compute `_compute_invoice` (lưu) | - | purchase:109 | - |
| Bills | `invoice_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_invoice` (lưu) | account.move | purchase:110 | - |
| Billing Status | `invoice_status` | Selection | Chuẩn Odoo | - | True | no | compute `_get_invoiced` (lưu) | `no` = Nothing to Bill; `to invoice` = Waiting Bills; `invoiced` = Fully Billed | purchase:111 | - |
| Expected Arrival | `date_planned` | Datetime | Chuẩn Odoo | - | False | - | compute `_compute_date_planned` (lưu) | - | purchase:116 | - |
| - | `date_calendar_start` | Datetime | Chuẩn Odoo | - | True | - | compute `_compute_date_calendar_start` (lưu) | - | purchase:119 | - |
| Untaxed Amount | `amount_untaxed` | Monetary | Chuẩn Odoo | - | True | - | compute `_amount_all` (lưu) | - | purchase:121 | - |
| - | `tax_totals` | Binary | Chuẩn bị ghi đè | - | - | - | compute `_compute_tax_totals` | - | purchase:122 | xb_account_aggregated_tax |
| Taxes | `amount_tax` | Monetary | Chuẩn Odoo | - | True | - | compute `_amount_all` (lưu) | - | purchase:123 | - |
| Total | `amount_total` | Monetary | Chuẩn Odoo | - | True | - | compute `_amount_all` (lưu) | - | purchase:124 | - |
| Fiscal Position | `fiscal_position_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.fiscal.position | purchase:126 | - |
| - | `tax_country_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_tax_country_id` | res.country | purchase:127 | - |
| Tax calculation rounding method | `tax_calculation_rounding_method` | Selection | Chuẩn Odoo | - | True | - | related `company_id.tax_calculation_rounding_method` | - | purchase:133 | - |
| Payment Terms | `payment_term_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.payment.term | purchase:136 | - |
| Incoterm | `incoterm_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.incoterms | purchase:137 | - |
| Product | `product_id` | Many2one | Chuẩn Odoo | - | - | - | related `order_line.product_id` | product.product | purchase:139 | - |
| Buyer | `user_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.user | - | res.users | purchase:140 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | True | - | lambda self: self.env.company.id | - | res.company | purchase:143 | - |
| Country code | `country_code` | Char | Chuẩn Odoo | - | - | - | related `company_id.account_fiscal_country_id.code` | - | purchase:144 | - |
| Currency Rate | `currency_rate` | Float | Chuẩn Odoo | - | True | - | compute `_compute_currency_rate` (lưu) | - | purchase:145 | - |
| Reminder Confirmed | `mail_reminder_confirmed` | Boolean | Chuẩn Odoo | - | True | False | - | - | purchase:147 | - |
| Reception Confirmed | `mail_reception_confirmed` | Boolean | Chuẩn Odoo | - | True | False | - | - | purchase:148 | - |
| Receipt Reminder Email | `receipt_reminder_email` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_receipt_reminder_email` | - | purchase:150 | - |
| Days Before Receipt | `reminder_date_before_receipt` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_receipt_reminder_email` | - | purchase:151 | - |
| Requisitions | `custom_requisition_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | material.purchase.requisition | material_purchase_requisitions:8 | - |
| Blanket Order | `requisition_id` | Many2one | Chuẩn Odoo | - | - | - | - | purchase.requisition | purchase_requisition:26 | - |
| - | `is_quantity_copy` | Selection | Chuẩn Odoo | - | False | - | related `requisition_id.is_quantity_copy` | - | purchase_requisition:27 | - |
| - | `purchase_group_id` | Many2one | Chuẩn Odoo | - | - | - | - | purchase.order.group | purchase_requisition:29 | - |
| Alternative POs | `alternative_po_ids` | One2many | Chuẩn Odoo | - | False | - | related `purchase_group_id.order_ids` | purchase.order | purchase_requisition:30 | - |
| Has Alternatives | `has_alternatives` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_has_alternatives` | - | purchase_requisition:35 | - |
| Incoterm Location | `incoterm_location` | Char | Chuẩn Odoo | - | - | - | - | - | purchase_stock:17 | - |
| Incoming Shipment count | `incoming_picking_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_incoming_picking_count` | - | purchase_stock:18 | - |
| Receptions | `picking_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_picking_ids` (lưu) | stock.picking | purchase_stock:19 | - |
| Deliver To | `picking_type_id` | Many2one | Chuẩn bị ghi đè | True | False | _default_picking_type | compute `_compute_picking_type_id` (lưu) | stock.picking.type | purchase_stock:21 | xb_job_costing_management |
| Destination Location Type | `default_location_dest_id_usage` | Selection | Chuẩn Odoo | - | True | - | related `picking_type_id.default_location_dest_id.usage` | - | purchase_stock:23 | - |
| Procurement Group | `group_id` | Many2one | Chuẩn Odoo | - | - | - | - | procurement.group | purchase_stock:25 | - |
| - | `is_shipped` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_shipped` | - | purchase_stock:26 | - |
| Arrival | `effective_date` | Datetime | Chuẩn Odoo | - | - | - | compute `_compute_effective_date` (lưu) | - | purchase_stock:27 | - |
| - | `on_time_rate` | Float | Chuẩn Odoo | - | - | - | related `partner_id.on_time_rate` | - | purchase_stock:29 | - |
| Receipt Status | `receipt_status` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_receipt_status` (lưu) | `pending` = Not Received; `partial` = Partially Received; `full` = Fully Received | purchase_stock:30 | - |
| Is Above Budget | `is_above_budget` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_above_budget` | - | xb_account_budget:8 | - |
| Is Above Threshold | `is_above_threshold` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_above_threshold` | - | xb_account_budget:9 | - |
| Is Analytic | `is_analytic` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_analytic` | - | xb_account_budget:10 | - |
| Display Product Packaging | `display_product_packaging` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_product_packaging` | - | xb_purchase:7 | - |
| - | `is_required_journal` | Boolean | Tùy chỉnh Xboss | - | - | - | related `company_id.is_required_journal` | - | xb_purchase:8 | - |
| Billing Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_purchase:9 | xb_account_ipc |
| Purchase Order Note Template | `note_template_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self._default_note_template_id() | - | purchase.order.note.template | xb_purchase_notes:10 | - |
| Quotation Notes | `purchase_order_note_ids` | One2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_quotation_note_ids` (lưu) | purchase.order.note | xb_purchase_notes:15 | - |
| Advance Payment Amount | `advance_payment_amount` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_advance_payment_amount` | - | xb_purchase_order_advance:7 | purchase_subcontractor_contract_odoo |
| Advance Payments | `advance_payment_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.payment | xb_purchase_order_advance:8 | - |
| Payments Count | `advance_payment_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_advance_payment_count` | - | xb_purchase_order_advance:9 | - |
| Only Receipt Count | `count_receipt` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_count_receipt_invoice` | - | xb_purchase_receipt:8 | - |
| Only Invoice Count | `count_invoice` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_count_receipt_invoice` | - | xb_purchase_receipt:9 | - |
| IPC | `custom_construction_ipc_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | construction.ipc | ipc_interim_payment_certificates_odoo:10 | - |
| Stock Picking | `picking_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.picking | odoo_job_costing_management:9 | - |
| Number of Source Sale | `sale_order_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_sale_order_count` | - | sale_purchase:10 | - |
| - | `display_manufacturer` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_manufacturer` | - | xb_product_manufacturer:12 | - |
| Type | `contract_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.order.type | xb_purchase_order_type:7 | - |
| Sections | `section_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_section_ids` | purchase.order.line | aspl_section_sub_total:17 | - |
| Analytic Distribution | `analytic_distribution` | Json | Tùy chỉnh Xboss | - | - | - | - | - | el_global_analytic_distribution:13 | - |
| - | `display_secondary_uom` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_secondary_uom` | - | gt_secondary_uom:9 | - |
| Additional Detail ID | `purchase_add_details_id` | One2many | Tùy chỉnh Xboss | - | - | - | - | purchase.additional.detail | import_bridge_adv_axis:18 | - |
| Sub Contractor Job | `subcontractor_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | job_order_subcontracting:8 | - |
| - | `sh_account_payment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.payment | sh_register_payment_so_po:18 | - |
| Residual amount | `sh_amount_resisual` | Float | Tùy chỉnh Xboss | - | True | - | compute `_get_amount_residual` (lưu) | - | sh_register_payment_so_po:19 | - |
| Auto Generated Purchase Order | `auto_generated` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_inter_company_sale_purchase:10 | - |
| Inter-Company Sale Order | `inter_comp_sale_order_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | sale.order | xb_inter_company_sale_purchase:11 | - |
| Purchase Landed Costs | `purchase_landed_cost_ids` | One2many | Tùy chỉnh Xboss | - | False | - | - | purchase.landed.cost | xb_purchase_landed_cost:16 | - |
| Landed Costs for | `landed_costs_for_po_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_landed_costs_for_po_ids` (lưu) | purchase.order | xb_purchase_landed_cost:24 | - |
| Landed Costs Orders | `landed_cost_po_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | purchase.order | xb_purchase_landed_cost:28 | - |
| Landed Cost Purchases | `landed_cost_po_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_landed_cost_po_count` | - | xb_purchase_landed_cost:33 | - |
| Landed Cost Adjustments | `stock_valuation_adjustment_lines_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | stock.valuation.adjustment.lines | xb_purchase_landed_cost:35 | - |
| Landed Costs | `stock_landed_cost_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_stock_landed_cost_ids` (lưu) | stock.landed.cost | xb_purchase_landed_cost:39 | - |
| Landed Costs Count | `landed_costs_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_landed_costs_count` | - | xb_purchase_landed_cost:40 | - |
| Foreign Import | `foreign_trade` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_foreign_trade` (lưu) | - | xb_foreign_trade_import:9 | - |
| Customs Clearance Requests | `custom_declaration_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | custom.declaration.import | xb_foreign_trade_import:14 | - |
| # of Customs Declaration Documents | `custom_dec_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_custom_dec_count` | - | xb_foreign_trade_import:20 | - |
| Available Transfer Types | `available_pk_type_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_available_pk_type_ids` | stock.picking.type | xb_foreign_trade_import:24 | - |
| Customs Clearance Required | `custom_clearance_required` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_custom_clearance_required` | - | xb_foreign_trade_import:29 | - |
| Foreign Import Warning | `imex_warning` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_imex_warning` | - | xb_foreign_trade_import:33 | - |
| Project Description | `narration` | Text | Tùy chỉnh Xboss | - | - | - | - | - | purchase_subcontractor_contract_odoo:8 | - |
| Start Date | `contract_start_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | purchase_subcontractor_contract_odoo:11 | - |
| End Date | `contract_end_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | purchase_subcontractor_contract_odoo:14 | - |
| Contract Reference Number | `contract_ref_no` | Char | Tùy chỉnh Xboss | - | - | - | - | - | purchase_subcontractor_contract_odoo:17 | - |
| Is Subcontractor Contract | `is_sub_contract` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | purchase_subcontractor_contract_odoo:20 | - |
| Advance Payment Percentage | `advance_pay_percentage` | Float | Tùy chỉnh Xboss | - | - | - | - | - | purchase_subcontractor_contract_odoo:27 | - |
| Advance Payment Link | `advance_payment_link` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.payment | purchase_subcontractor_contract_odoo:30 | - |
| Advance Payment Deduction Terms | `deduct_terms` | Selection | Tùy chỉnh Xboss | - | - | - | - | `first` = Deduct from First Payment; `perc_wise` = Deduct Gradually % wise from Each Payment; `last` = Deduct from Last Payment; `any` = Deduct with any Payment | purchase_subcontractor_contract_odoo:34 | - |
| Penalty Amount | `penalty_amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | purchase_subcontractor_contract_odoo:41 | - |
| Subcontractor Contract Project | `contract_project_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_contract_project_id` (lưu) | project.project | purchase_subcontractor_contract_odoo:44 | xb_job_costing_management |
| Advance Payment deduction Percentage | `advance_deduct_percentage` | Float | Tùy chỉnh Xboss | - | - | - | - | - | purchase_subcontractor_contract_odoo:48 | - |
| Original Purchase Order | `original_po_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.order | purchase_subcontractor_contract_odoo:51 | - |
| Retentions | `retention_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | purchase.order.retention | xb_account_ipc:9 | - |
| IPC | `ipc_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | construction.ipc | xb_account_ipc:10 | - |
| Advance Tracking | `advance_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | purchase.order.advance.line | xb_account_ipc:11 | - |
| HR Expenses | `hr_expense_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.expense | xb_hr_expense_employee_advance_request:7 | - |
| Request Count | `workflow_request_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_workflow_request_count` | - | xb_workflow_request:8 | - |
| Is Ready Payment Request | `is_ready_apr` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_ready_apr` (lưu) | - | xb_workflow_request:9 | - |
| Is Linked to Request Payment | `is_linked_apr` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_linked_apr` (lưu) | - | xb_workflow_request:10 | - |
| - | `contract_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `contract_type_id.type` | - | xb_job_costing_management:27 | - |
| Contract Status | `contract_state` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_contract_state` (lưu) | `draft` = Draft; `in_progress` = In Progress; `done` = Completed; `cancel` = Cancelled | xb_job_costing_management:40 | - |
| Contract Date | `contract_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:51 | - |
| Appendix Reference Number | `appendix_reference_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:53 | - |
| Appendix Date | `appendix_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:54 | - |
| Appendix Start Date | `appendix_start_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:55 | - |
| Appendix End Date | `appendix_end_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:56 | - |
| Appendix Status | `appendix_status` | Selection | Tùy chỉnh Xboss | - | - | active | - | `active` = Active; `inactive` = Inactive | xb_job_costing_management:57 | - |
| Job Cost Line Count | `job_cost_line_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_job_cost_line_count` | - | xb_job_costing_management:65 | - |
| - | `display_company_name` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_company_name` | - | xb_job_costing_management:82 | - |
| Contract Details | `contract_detail_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | contract.detail | xb_job_costing_management:84 | - |
| Business Type | `business_type` | Selection | Tùy chỉnh Xboss | - | - | construction | - | `trading` = Trading; `construction` = Construction; `office` = Office | xb_job_costing_management:85 | - |
| Construction Package | `construction_package` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:94 | - |
| - | `is_readonly_contract_project` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_readonly_contract_project` | - | xb_job_costing_management:95 | - |
| - | `log_workflow_trans_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_log_workflow_trans_ids` | log.workflow.trans | cc1_pms_report:9 | hotfix_cc1_pms_report |
| - | `has_service_product` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_service_product` (lưu) | - | xb_job_deliverable:9 | - |
| Progress Report Approver | `progress_approval_user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_job_deliverable:10 | - |
| S-Curve Plans | `deliverable_plan_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | deliverable.payment.plan | deliverable_payment_plan:68 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | hrr4_pms:7 | - |
| Procurement Type | `procurement_type` | Selection | Tùy chỉnh Xboss | - | False | - | compute `_compute_procurement_type` (lưu) | `goods_materials` = Goods/Materials; `assets_tools` = Assets/Tools; `services` = Services | xb_account_asset_tool:8 | - |
| Amendment | `amendment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | purchase.amendment | xb_purchase_amendment:9 | - |
| Amendment Count | `amendment_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_amendment_count` | - | xb_purchase_amendment:14 | - |
| Has Amendment | `has_amendment` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_amendment_count` | - | xb_purchase_amendment:18 | - |
| Current Version | `current_version` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_current_version` | - | xb_purchase_amendment:22 | - |
| Purchase Aggregated Tax Lines | `purchase_aggregated_tax_line_ids` | One2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_purchase_aggregated_tax_line_ids` (lưu) | purchase.aggregated.tax.line | xb_account_aggregated_tax:7 | - |
| OCR Requests Count | `ocr_request_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_ocr_counts` | - | xb_purchase_vendor_bill_ocr:9 | - |
| Inbound Bills Count | `inbound_bill_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_ocr_counts` | - | xb_purchase_vendor_bill_ocr:13 | - |
| Inbound Bills | `inbound_bill_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | vendor.inbound.bill | xb_purchase_vendor_bill_ocr:17 | - |
| OCR Requests | `ocr_request_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | vendor.bill.ocr.request | xb_purchase_vendor_bill_ocr:21 | - |
| Has Running OCR Jobs | `has_running_ocr_jobs` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_ocr_counts` | - | xb_purchase_vendor_bill_ocr:25 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | hrr4_pms |
| `advance_payment_amount` | onchange | ['advance_pay_percentage'] | purchase_subcontractor_contract_odoo _onchange_advance_pay_percentage |
| `advance_payment_amount` | compute | ['invoice_ids.line_ids', 'advance_payment_ids.amount', 'advance_payment_ids.currency_id', 'advance_payment_ids.state'] | xb_purchase_order_advance |
| `advance_payment_count` | compute | - | xb_purchase_order_advance |
| `alternative_po_ids` | related | purchase_group_id.order_ids | - |
| `amendment_count` | compute | ['amendment_ids'] | xb_purchase_amendment |
| `amount_tax` | compute | ['order_line.price_total', 'order_line.price_total'] | xb_account_adjust |
| `amount_total` | compute | ['order_line.price_total', 'order_line.price_total'] | xb_account_adjust |
| `amount_untaxed` | compute | ['order_line.price_total', 'order_line.price_total'] | xb_account_adjust |
| `appendix_status` | field_default | active | xb_job_costing_management |
| `available_pk_type_ids` | compute | ['foreign_trade', 'company_id'] | xb_foreign_trade_import |
| `business_type` | field_default | construction | xb_job_costing_management |
| `company_id` | field_default | lambda self: self.env.company.id | purchase |
| `contract_project_id` | compute | ['custom_requisition_id.project_id'] | xb_job_costing_management |
| `contract_state` | compute | ['state'] | xb_job_costing_management |
| `contract_type` | related | contract_type_id.type | - |
| `contractor_rating_answer_id` | compute | ['survey_contractor_evaluation_ids'] | hotfix_cc1_tender |
| `count_invoice` | compute | ['invoice_ids'] | xb_purchase_receipt |
| `count_receipt` | compute | ['invoice_ids'] | xb_purchase_receipt |
| `country_code` | related | company_id.account_fiscal_country_id.code | - |
| `currency_id` | field_default | lambda self: self.env.company.currency_id.id | purchase |
| `currency_id` | onchange | ['partner_id', 'company_id'] | purchase onchange_partner_id |
| `currency_rate` | compute | ['date_order', 'currency_id', 'company_id', 'company_id.currency_id'] | purchase |
| `current_version` | compute | ['amendment_ids.version_number', 'amendment_ids.state'] | xb_purchase_amendment |
| `custom_clearance_required` | compute | ['foreign_trade', 'order_line.product_id.type'] | xb_foreign_trade_import |
| `custom_dec_count` | compute | ['custom_declaration_ids'] | xb_foreign_trade_import |
| `date_calendar_start` | compute | ['state', 'date_order', 'date_approve'] | purchase |
| `date_order` | field_default | fields.Datetime.now | purchase |
| `date_planned` | compute | ['order_line.date_planned'] | purchase |
| `default_location_dest_id_usage` | related | picking_type_id.default_location_dest_id.usage | - |
| `dest_address_id` | compute | ['picking_type_id'] | purchase_stock |
| `display_company_name` | compute | ['company_id'] | xb_job_costing_management |
| `display_manufacturer` | compute | ['order_line', 'order_line.product_id'] | xb_product_manufacturer |
| `display_product_packaging` | compute | ['order_line', 'order_line.product_id'] | xb_purchase |
| `display_secondary_uom` | compute | ['order_line', 'order_line.product_id'] | gt_secondary_uom |
| `effective_date` | compute | ['picking_ids.date_done'] | purchase_stock |
| `fiscal_position_id` | onchange | ['partner_id', 'company_id'] | purchase onchange_partner_id |
| `foreign_trade` | compute | ['partner_id.commercial_partner_id', 'company_id'] | xb_foreign_trade_import |
| `has_alternatives` | compute | ['purchase_group_id'] | purchase_requisition |
| `has_amendment` | compute | ['amendment_ids'] | xb_purchase_amendment |
| `has_running_ocr_jobs` | compute | - | xb_purchase_vendor_bill_ocr |
| `has_service_product` | compute | ['order_line.product_id'] | xb_job_deliverable |
| `imex_warning` | compute | ['foreign_trade', 'picking_type_id', 'company_id', 'order_line.product_id.type'] | xb_foreign_trade_import |
| `inbound_bill_count` | compute | - | xb_purchase_vendor_bill_ocr |
| `incoming_picking_count` | compute | ['picking_ids'] | purchase_stock |
| `invoice_count` | field_default | - | purchase |
| `invoice_count` | compute | ['order_line.invoice_lines.move_id'] | purchase |
| `invoice_ids` | compute | ['order_line.invoice_lines.move_id'] | purchase |
| `invoice_status` | field_default | no | purchase |
| `invoice_status` | compute | ['state', 'order_line.qty_to_invoice'] | purchase |
| `is_above_budget` | compute | ['order_line.is_above_budget'] | xb_account_budget |
| `is_above_threshold` | compute | ['order_line.is_above_threshold'] | xb_account_budget |
| `is_analytic` | compute | ['order_line.analytic_distribution'] | xb_account_budget |
| `is_linked_apr` | compute | ['hr_expense_ids'] | xb_workflow_request |
| `is_quantity_copy` | related | requisition_id.is_quantity_copy | - |
| `is_readonly_contract_project` | compute | ['custom_requisition_id.project_id', 'contract_project_id'] | xb_job_costing_management |
| `is_ready_apr` | compute | ['hr_expense_ids', 'hr_expense_ids.state', 'sh_amount_resisual', 'state', 'invoice_status'] | xb_workflow_request |
| `is_required_journal` | related | company_id.is_required_journal | - |
| `is_shipped` | compute | ['picking_ids', 'picking_ids.state'] | purchase_stock |
| `is_sub_contract` | field_default | - | purchase_subcontractor_contract_odoo |
| `is_sub_contract` | action_context | True | purchase_subcontractor_contract_odoo action_subcontractor_contract_purchase |
| `job_cost_line_count` | compute | ['order_line.job_cost_line_id'] | xb_job_costing_management |
| `journal_id` | onchange | ['requisition_id'] | xb_purchase_requisition _onchange_requisition_id |
| `landed_cost_po_count` | compute | - | xb_purchase_landed_cost |
| `landed_costs_count` | compute | - | xb_purchase_landed_cost |
| `landed_costs_for_po_ids` | compute | ['order_line', 'order_line.landed_cost_for_po_ids'] | xb_purchase_landed_cost |
| `log_workflow_trans_ids` | compute | - | hotfix_cc1_pms_report |
| `mail_reception_confirmed` | field_default | - | purchase |
| `mail_reminder_confirmed` | field_default | - | purchase |
| `name` | field_default | New | purchase |
| `name` | create_override | - | purchase |
| `name` | create_override | - | purchase_subcontractor_contract_odoo |
| `note_template_id` | field_default | lambda self: self._default_note_template_id() | xb_purchase_notes |
| `ocr_request_count` | compute | - | xb_purchase_vendor_bill_ocr |
| `on_time_rate` | related | partner_id.on_time_rate | - |
| `partner_id` | action_context | active_id | purchase act_res_partner_2_purchase_order |
| `payment_term_id` | onchange | ['partner_id', 'company_id'] | purchase onchange_partner_id |
| `picking_ids` | compute | ['order_line.move_ids.picking_id'] | purchase_stock |
| `picking_type_id` | field_default | _default_picking_type | xb_job_costing_management |
| `picking_type_id` | onchange | ['company_id'] | purchase_stock _onchange_company_id |
| `picking_type_id` | onchange | ['foreign_trade', 'company_id'] | xb_foreign_trade_import _onchange_foreign_trade |
| `picking_type_id` | compute | ['contract_project_id', 'company_id', 'is_sub_contract'] | xb_job_costing_management |
| `priority` | field_default | 0 | purchase |
| `procurement_type` | compute | ['custom_requisition_id', 'custom_requisition_id.procurement_type', 'origin'] | xb_account_asset_tool |
| `product_id` | related | order_line.product_id | - |
| `project_id` | button_context | contract_project_id | purchase_subcontractor_contract_odoo %(action_purchase_vendor_ipc_wizard)d |
| `project_id` | button_context | contract_project_id | xb_job_costing_management %(purchase_subcontractor_contract_odoo.action_purchase_vendor_ipc_wizard)d |
| `purchase_aggregated_tax_line_ids` | compute | ['order_line', 'order_line.taxes_id', 'order_line.price_unit', 'order_line.product_uom_qty', 'order_line.product_id', 'currency_id'] | hotfix_xb_account_aggregated_tax_3 |
| `purchase_landed_cost_ids` | onchange | ['order_line'] | xb_purchase_landed_cost _onchange_order_line |
| `purchase_order_id` | button_context | active_id | purchase_subcontractor_contract_odoo %(action_purchase_vendor_ipc_wizard)d |
| `purchase_order_id` | button_context | active_id | xb_job_costing_management %(purchase_subcontractor_contract_odoo.action_purchase_vendor_ipc_wizard)d |
| `purchase_order_note_ids` | compute | ['note_template_id'] | xb_purchase_notes |
| `receipt_reminder_email` | compute | ['company_id', 'partner_id'] | purchase |
| `receipt_status` | compute | ['picking_ids', 'picking_ids.state'] | purchase_stock |
| `reminder_date_before_receipt` | compute | ['company_id', 'partner_id'] | purchase |
| `requisition_id` | action_context | active_id | purchase_requisition action_purchase_requisition_to_so |
| `requisition_id` | action_context | active_id | purchase_requisition action_purchase_requisition_list |
| `sale_order_count` | compute | ['order_line.sale_order_id'] | sale_purchase |
| `section_ids` | compute | ['order_line'] | hotfix_xb_job_costing_management_3 |
| `sh_amount_resisual` | compute | ['sh_account_payment_ids.amount', 'amount_total'] | sh_register_payment_so_po |
| `state` | field_default | draft | purchase |
| `stock_landed_cost_ids` | compute | ['stock_valuation_adjustment_lines_ids', 'stock_valuation_adjustment_lines_ids.cost_id', 'stock_valuation_adjustment_lines_ids.state'] | xb_purchase_landed_cost |
| `tax_calculation_rounding_method` | related | company_id.tax_calculation_rounding_method | - |
| `tax_country_id` | compute | ['company_id.account_fiscal_country_id', 'fiscal_position_id.country_id', 'fiscal_position_id.foreign_vat'] | purchase |
| `tax_totals` | compute | ['lang', 'order_line.taxes_id', 'order_line.price_subtotal', 'amount_total', 'amount_untaxed', 'lang', 'order_line.taxes_id', 'order_line.price_subtotal', 'amount_total', 'amount_untaxed'] | xb_account_aggregated_tax |
| `user_id` | field_default | lambda self: self.env.user | purchase |
| `user_id` | onchange | ['partner_id', 'company_id'] | purchase onchange_partner_id |
| `vendor_id` | button_context | partner_id | purchase_subcontractor_contract_odoo %(action_purchase_vendor_ipc_wizard)d |
| `vendor_id` | button_context | partner_id | xb_job_costing_management %(purchase_subcontractor_contract_odoo.action_purchase_vendor_ipc_wizard)d |
| `workflow_request_count` | compute | ['hr_expense_ids.sheet_id'] | xb_workflow_request |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_date_planned` | date_planned | - | purchase/models/purchase_order.py:231 |
| `onchange_partner_id` | partner_id, company_id | currency_id, fiscal_position_id, payment_term_id, user_id | purchase/models/purchase_order.py:303 |
| `_compute_tax_id` | fiscal_position_id, company_id | - | purchase/models/purchase_order.py:321 |
| `onchange_partner_id_warning` | partner_id | - | purchase/models/purchase_order.py:328 |
| `_onchange_requisition_id` | requisition_id | journal_id | xb_purchase_requisition/models/purchase_order.py:7 |
| `_onchange_company_id` | company_id | picking_type_id | purchase_stock/models/purchase_order.py:77 |
| `_onchange_order_line` | order_line | purchase_landed_cost_ids | xb_purchase_landed_cost/models/purchase_order.py:82 |
| `_onchange_foreign_trade` | foreign_trade, company_id | picking_type_id | xb_foreign_trade_import/models/purchase_order.py:70 |
| `_onchange_advance_pay_percentage` | advance_pay_percentage | advance_payment_amount | purchase_subcontractor_contract_odoo/models/subcontractor_contract.py:72 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `contractor_rating_answer_id` | `_compute_rating_contractor_evaluation_score` | Không | survey_contractor_evaluation_ids | hotfix_cc1_tender/models/purchase_order.py:14 |
| `dest_address_id` | `_compute_dest_address_id` | Có | picking_type_id | purchase_stock/models/purchase_order.py:73 |
| `invoice_count` | `_compute_invoice` | Có | order_line.invoice_lines.move_id | purchase/models/purchase_order.py:72 |
| `invoice_ids` | `_compute_invoice` | Có | order_line.invoice_lines.move_id | purchase/models/purchase_order.py:72 |
| `invoice_status` | `_get_invoiced` | Có | state, order_line.qty_to_invoice | purchase/models/purchase_order.py:48 |
| `date_planned` | `_compute_date_planned` | Có | order_line.date_planned | purchase/models/purchase_order.py:186 |
| `date_calendar_start` | `_compute_date_calendar_start` | Có | state, date_order, date_approve | purchase/models/purchase_order.py:176 |
| `amount_untaxed` | `_amount_all` | Có | order_line.price_total, order_line.price_total | xb_account_adjust/models/purchase_order.py:17 |
| `tax_totals` | `_compute_tax_totals` | Không | lang, order_line.taxes_id, order_line.price_subtotal, amount_total, amount_untaxed, lang, order_line.taxes_id, order_line.price_subtotal, amount_total, amount_untaxed | xb_account_aggregated_tax/models/purchase_order.py:23 |
| `amount_tax` | `_amount_all` | Có | order_line.price_total, order_line.price_total | xb_account_adjust/models/purchase_order.py:17 |
| `amount_total` | `_amount_all` | Có | order_line.price_total, order_line.price_total | xb_account_adjust/models/purchase_order.py:17 |
| `tax_country_id` | `_compute_tax_country_id` | Không | company_id.account_fiscal_country_id, fiscal_position_id.country_id, fiscal_position_id.foreign_vat | purchase/models/purchase_order.py:223 |
| `currency_rate` | `_compute_currency_rate` | Có | date_order, currency_id, company_id, company_id.currency_id | purchase/models/purchase_order.py:181 |
| `receipt_reminder_email` | `_compute_receipt_reminder_email` | Không | company_id, partner_id | purchase/models/purchase_order.py:207 |
| `reminder_date_before_receipt` | `_compute_receipt_reminder_email` | Không | company_id, partner_id | purchase/models/purchase_order.py:207 |
| `has_alternatives` | `_compute_has_alternatives` | Không | purchase_group_id | purchase_requisition/models/purchase.py:40 |
| `incoming_picking_count` | `_compute_incoming_picking_count` | Không | picking_ids | purchase_stock/models/purchase_order.py:42 |
| `picking_ids` | `_compute_picking_ids` | Có | order_line.move_ids.picking_id | purchase_stock/models/purchase_order.py:37 |
| `picking_type_id` | `_compute_picking_type_id` | Có | contract_project_id, company_id, is_sub_contract | xb_job_costing_management/models/purchase_order.py:115 |
| `is_shipped` | `_compute_is_shipped` | Không | picking_ids, picking_ids.state | purchase_stock/models/purchase_order.py:53 |
| `effective_date` | `_compute_effective_date` | Có | picking_ids.date_done | purchase_stock/models/purchase_order.py:47 |
| `receipt_status` | `_compute_receipt_status` | Có | picking_ids, picking_ids.state | purchase_stock/models/purchase_order.py:61 |
| `is_above_budget` | `_compute_above_budget` | Không | order_line.is_above_budget | xb_account_budget/models/purchase_order.py:18 |
| `is_above_threshold` | `_compute_above_threshold` | Không | order_line.is_above_threshold | xb_account_budget/models/purchase_order.py:23 |
| `is_analytic` | `_compute_is_analytic` | Không | order_line.analytic_distribution | xb_account_budget/models/purchase_order.py:13 |
| `display_product_packaging` | `_compute_display_product_packaging` | Không | order_line, order_line.product_id | xb_purchase/models/purchase_order.py:16 |
| `purchase_order_note_ids` | `_compute_quotation_note_ids` | Có | note_template_id | xb_purchase_notes/models/purchase_order.py:26 |
| `advance_payment_amount` | `_compute_advance_payment_amount` | Không | invoice_ids.line_ids, advance_payment_ids.amount, advance_payment_ids.currency_id, advance_payment_ids.state | xb_purchase_order_advance/models/purchase_order.py:16 |
| `advance_payment_count` | `_compute_advance_payment_count` | Không | - | xb_purchase_order_advance/models/purchase_order.py:11 |
| `count_receipt` | `_compute_count_receipt_invoice` | Không | invoice_ids | xb_purchase_receipt/models/purchase_order.py:12 |
| `count_invoice` | `_compute_count_receipt_invoice` | Không | invoice_ids | xb_purchase_receipt/models/purchase_order.py:12 |
| `sale_order_count` | `_compute_sale_order_count` | Không | order_line.sale_order_id | sale_purchase/models/purchase_order.py:16 |
| `display_manufacturer` | `_compute_display_manufacturer` | Không | order_line, order_line.product_id | xb_product_manufacturer/models/purchase_order.py:15 |
| `section_ids` | `_compute_section_ids` | Không | order_line | hotfix_xb_job_costing_management_3/models/purchase_order.py:8 |
| `display_secondary_uom` | `_compute_display_secondary_uom` | Không | order_line, order_line.product_id | gt_secondary_uom/models/purchase_order.py:12 |
| `sh_amount_resisual` | `_get_amount_residual` | Có | sh_account_payment_ids.amount, amount_total | sh_register_payment_so_po/models/purchase.py:10 |
| `landed_costs_for_po_ids` | `_compute_landed_costs_for_po_ids` | Có | order_line, order_line.landed_cost_for_po_ids | xb_purchase_landed_cost/models/purchase_order.py:59 |
| `landed_cost_po_count` | `_compute_landed_cost_po_count` | Không | - | xb_purchase_landed_cost/models/purchase_order.py:54 |
| `stock_landed_cost_ids` | `_compute_stock_landed_cost_ids` | Có | stock_valuation_adjustment_lines_ids, stock_valuation_adjustment_lines_ids.cost_id, stock_valuation_adjustment_lines_ids.state | xb_purchase_landed_cost/models/purchase_order.py:43 |
| `landed_costs_count` | `_compute_landed_costs_count` | Không | - | xb_purchase_landed_cost/models/purchase_order.py:50 |
| `foreign_trade` | `_compute_foreign_trade` | Có | partner_id.commercial_partner_id, company_id | xb_foreign_trade_import/models/purchase_order.py:40 |
| `custom_dec_count` | `_compute_custom_dec_count` | Không | custom_declaration_ids | xb_foreign_trade_import/models/purchase_order.py:130 |
| `available_pk_type_ids` | `_compute_available_pk_type_ids` | Không | foreign_trade, company_id | xb_foreign_trade_import/models/purchase_order.py:60 |
| `custom_clearance_required` | `_compute_custom_clearance_required` | Không | foreign_trade, order_line.product_id.type | xb_foreign_trade_import/models/purchase_order.py:80 |
| `imex_warning` | `_compute_imex_warning` | Không | foreign_trade, picking_type_id, company_id, order_line.product_id.type | xb_foreign_trade_import/models/purchase_order.py:85 |
| `contract_project_id` | `_compute_contract_project_id` | Có | custom_requisition_id.project_id | xb_job_costing_management/models/purchase_order.py:150 |
| `workflow_request_count` | `_compute_workflow_request_count` | Không | hr_expense_ids.sheet_id | xb_workflow_request/models/purchase_order.py:32 |
| `is_ready_apr` | `_compute_is_ready_apr` | Có | hr_expense_ids, hr_expense_ids.state, sh_amount_resisual, state, invoice_status | xb_workflow_request/models/purchase_order.py:18 |
| `is_linked_apr` | `_compute_is_linked_apr` | Có | hr_expense_ids | xb_workflow_request/models/purchase_order.py:13 |
| `contract_state` | `_compute_contract_state` | Có | state | xb_job_costing_management/models/purchase_order.py:131 |
| `job_cost_line_count` | `_compute_job_cost_line_count` | Không | order_line.job_cost_line_id | xb_job_costing_management/models/purchase_order.py:71 |
| `display_company_name` | `_compute_display_company_name` | Không | company_id | xb_job_costing_management/models/purchase_order.py:141 |
| `is_readonly_contract_project` | `_compute_is_readonly_contract_project` | Không | custom_requisition_id.project_id, contract_project_id | xb_job_costing_management/models/purchase_order.py:201 |
| `log_workflow_trans_ids` | `_compute_log_workflow_trans_ids` | Không | - | hotfix_cc1_pms_report/models/purchase_order.py:12 |
| `has_service_product` | `_compute_has_service_product` | Có | order_line.product_id | xb_job_deliverable/models/purchase_order.py:13 |
| `procurement_type` | `_compute_procurement_type` | Có | custom_requisition_id, custom_requisition_id.procurement_type, origin | xb_account_asset_tool/models/purchase_order.py:19 |
| `amendment_count` | `_compute_amendment_count` | Không | amendment_ids | xb_purchase_amendment/models/purchase_order.py:29 |
| `has_amendment` | `_compute_amendment_count` | Không | amendment_ids | xb_purchase_amendment/models/purchase_order.py:29 |
| `current_version` | `_compute_current_version` | Không | amendment_ids.version_number, amendment_ids.state | xb_purchase_amendment/models/purchase_order.py:36 |
| `purchase_aggregated_tax_line_ids` | `_compute_purchase_aggregated_tax_line_ids` | Có | order_line, order_line.taxes_id, order_line.price_unit, order_line.product_uom_qty, order_line.product_id, currency_id | hotfix_xb_account_aggregated_tax_3/models/purchase_order.py:8 |
| `ocr_request_count` | `_compute_ocr_counts` | Không | - | xb_purchase_vendor_bill_ocr/models/purchase_order.py:30 |
| `inbound_bill_count` | `_compute_ocr_counts` | Không | - | xb_purchase_vendor_bill_ocr/models/purchase_order.py:30 |
| `has_running_ocr_jobs` | `_compute_ocr_counts` | Không | - | xb_purchase_vendor_bill_ocr/models/purchase_order.py:30 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_order_line_company_id` | company_id, order_line | Your quotation contains products from company %(product_company)s whereas your quotation belongs to company %(quote_company)s.   Please change the company of your quotation or remove the products from | purchase/models/purchase_order.py:154 |
| `_unlink_if_cancelled` | - | In order to delete a purchase order, you must cancel it first. | purchase/models/purchase_order.py:264 |
| `_check_invoice_ids` | invoice_ids | You may not have both invoices and receipts for the same purchase order `%s`. Either should be fine. | xb_purchase_receipt/models/purchase_order.py:19 |
| `_check_is_sub_contract` | is_sub_contract | Subcontract products cannot be used on commercial purchase orders. | xb_job_costing_management/models/purchase_order.py:98 |
| `_constrains_product_id` | contract_type_id | - | xb_job_costing_management/models/purchase_order.py:108 |
| `_unlink_except_draft` | - | You cannot delete Subcontractor Contracts that are not in Draft state. | xb_job_costing_management/models/purchase_order.py:316 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Send by Email | `action_rfq_send` | object | state != 'draft' | - | - | purchase |
| Print RFQ | `print_quotation` | object | state != 'draft' | base.group_user | - | purchase |
| Confirm Order | `button_confirm` | object | state != 'sent' | - | - | purchase |
| Approve Order | `button_approve` | object | state != 'to approve' | purchase.group_purchase_manager | - | purchase |
| Create Bill | `action_create_invoice` | object | state not in ('purchase', 'done') or invoice_status in ('no', 'invoiced') | - | - | purchase |
| Re-Send by Email | `action_rfq_send` | object | state != 'sent' | - | - | purchase |
| Print RFQ | `print_quotation` | object | state != 'sent' | base.group_user | - | purchase |
| Confirm Order | `button_confirm` | object | state != 'draft' | - | - | purchase |
| Send PO by Email | `action_rfq_send` | object | state != 'purchase' | - | - | purchase |
| Confirm Receipt Date | `confirm_reminder_mail` | object | state not in ('purchase', 'done') or mail_reminder_confirmed or not date_planned | base.group_no_one | - | purchase |
| Create Bill | `action_create_invoice` | object | state not in ('purchase', 'done') or invoice_status not in ('no', 'invoiced') or not order_line | - | - | purchase |
| Set to Draft | `button_draft` | object | state != 'cancel' | - | - | purchase |
| Cancel | `button_cancel` | object | state not in ('draft', 'to approve', 'sent', 'purchase') | - | - | purchase |
| Lock | `button_done` | object | state != 'purchase' | - | - | purchase |
| Unlock | `button_unlock` | object | state != 'done' | purchase.group_purchase_manager | - | purchase |
| - | `action_view_invoice` | object | invoice_count == 0 or state in ('draft', 'sent', 'to approve') | - | - | purchase |
| Catalog | `action_add_from_catalog` | object | - | - | - | purchase |
| - | `action_purchase_history` | object | not id | - | - | purchase |
| Create Bills | `action_create_invoice` | object | - | - | - | purchase |
| Create Bills | `action_create_invoice` | object | - | - | - | purchase |
| Create Alternative | `action_create_alternative` | object | - | - | - | purchase_requisition |
| Compare Product Lines | `action_compare_alternative_lines` | object | not alternative_po_ids | - | - | purchase_requisition |
| Receive Products | `action_view_picking` | object | is_shipped or state not in ('purchase', 'done') or incoming_picking_count == 0 | stock.group_stock_user | - | purchase_stock |
| - | `action_view_picking` | object | incoming_picking_count == 0 | stock.group_stock_user | - | purchase_stock |
| - | `action_product_forecast_report` | object | not id or not forecasted_issue or product_type != 'product' | - | - | purchase_stock |
| - | `action_product_forecast_report` | object | not id or forecasted_issue or product_type != 'product' | - | - | purchase_stock |
| - | `%(action_purchase_vendor_delay_report)d` | action | state in ['purchase', 'done'] or not partner_id | - | - | purchase_stock |
| Budget | `action_budget` | object | not is_analytic or is_above_budget | - | - | xb_account_budget |
| Budget | `action_budget` | object | not is_analytic or not is_above_budget | - | - | xb_account_budget |
| - | `action_open_reconcile_view` | object | advance_payment_amount == 0 | account.group_account_invoice | - | xb_purchase_order_advance |
| - | `action_view_advance_payment` | object | advance_payment_count == 0 | account.group_account_invoice | - | xb_purchase_order_advance |
| Create Receipt | `action_create_invoice` | object | (count_receipt > 0) or (state not in ('purchase', 'done')) or (invoice_status in ('no', 'invoiced')) | account.group_purchase_receipts | - | xb_purchase_receipt |
| Create Receipt | `action_create_invoice` | object | (count_receipt > 0) or (state not in ('purchase', 'done')) or (invoice_status not in ('no', 'invoiced')) or (not order_line) | account.group_purchase_receipts | - | xb_purchase_receipt |
| Create Receipts | `action_create_invoice` | object | - | account.group_purchase_receipts | - | xb_purchase_receipt |
| Create Receipts | `action_create_invoice` | object | - | account.group_purchase_receipts | - | xb_purchase_receipt |
| Create Bill | `%(purchase_down_payment.purchase_order_advance_payment_action)d` | action | state not in ('purchase', 'done') or invoice_status in ('no', 'invoiced') | - | - | purchase_down_payment |
| - | `action_view_sale_orders` | object | sale_order_count == 0 | sales_team.group_sale_salesman | - | sale_purchase |
| - | `update_analytic_distribution` | object | state != 'draft' | analytic.group_analytic_accounting | - | xb_purchase_analytic |
| - | `update_analytic_distribution` | object | state != 'draft' | analytic.group_analytic_accounting | - | el_global_analytic_distribution |
| Import Purchase Order Line | `%(action_import_purchase_order_line_wizard)d` | action | state not in ["draft","sent","purchase"] | import_bridge_adv_axis.security_group_purchase_order | - | import_bridge_adv_axis |
| Advance Payment | `%(sh_register_payment_so_po.action_view_register_payment_wizard_view)d` | action | state not in ['purchase','to_approve'] | sh_register_payment_so_po.group_advance_payment_purchase | - | sh_register_payment_so_po |
| - | `action_view_landed_cost_po` | object | not landed_cost_po_ids | - | - | xb_purchase_landed_cost |
| - | `action_view_landed_costs` | object | landed_costs_count == 0 | - | - | xb_purchase_landed_cost |
| Create Bill from Receipts | `action_open_picking_invoice_wizard` | object | state not in ('purchase', 'done') | - | - | xb_stock_picking_invoice |
| Create Bills from Receipts | `action_open_picking_invoice_wizard` | object | - | - | - | xb_stock_picking_invoice |
| Create Bills from Receipts | `action_open_picking_invoice_wizard` | object | - | - | - | xb_stock_picking_invoice |
| - | `action_rfq_send` | - | - | - | - | xb_foreign_trade_import |
| Create Customs Clearance Request | `%(action_custom_declaration_import_po_create)d` | action | custom_dec_count or not custom_clearance_required or not foreign_trade or state not in ['purchase', 'done'] | xb_foreign_trade.group_foreign_trade_user | - | xb_foreign_trade_import |
| - | `action_view_custom_declarations` | object | custom_dec_count == 0 | xb_foreign_trade.group_foreign_trade_user | - | xb_foreign_trade_import |
| Create Subcontractor Contract | `action_create_subcontractor_contract` | object | is_sub_contract == True or state != 'purchase' | - | - | purchase_subcontractor_contract_odoo |
| - | `action_view_subcontractor_contracts` | object | is_sub_contract == True | - | - | purchase_subcontractor_contract_odoo |
| Create Vendor IPC | `%(action_purchase_vendor_ipc_wizard)d` | action | is_sub_contract != True | - | - | purchase_subcontractor_contract_odoo |
| - | `action_view_vendor_ipc` | object | is_sub_contract != True | - | - | purchase_subcontractor_contract_odoo |
| Request Advance Payments | `action_create_purchase_advance_payment_request` | object | state not in ['purchase', 'done'] or invoice_status == 'invoiced' | - | - | xb_workflow_request |
| - | `action_view_workflow_request` | object | workflow_request_count == 0 | - | - | xb_workflow_request |
| - | `action_view_job_cost_lines` | object | is_sub_contract == True | - | - | xb_job_costing_management |
| Confirm | `button_confirm` | object | contract_state != 'draft' | - | - | xb_job_costing_management |
| Create Receipt | `button_receipt` | object | not contract_type_id.manual_receipt or contract_type != 'product' or state not in ['purchase', 'done'] | - | - | xb_job_costing_management |
| Close Contract | `button_done` | object | contract_state != 'in_progress' | - | - | xb_job_costing_management |
| Reopen | `button_unlock` | object | contract_state != 'done' | purchase.group_purchase_manager | - | xb_job_costing_management |
| Request Advance Payments | `action_create_purchase_advance_payment_request` | object | contract_state != 'in_progress' or invoice_status == 'invoiced' | - | - | xb_job_costing_management |
| Create Vendor IPC | `%(purchase_subcontractor_contract_odoo.action_purchase_vendor_ipc_wizard)d` | action | contract_state != 'in_progress' | - | - | xb_job_costing_management |
| Set To Draft | `button_draft` | object | contract_state != 'cancel' | - | - | xb_job_costing_management |
| Cancel | `button_cancel` | object | contract_state != 'in_progress' | - | - | xb_job_costing_management |
| - | `action_view_invoice` | object | invoice_count == 0 or contract_state == 'draft' | - | - | xb_job_costing_management |
| - | `action_view_subcontractor_picking` | object | incoming_picking_count == 0 | stock.group_stock_user | - | xb_job_costing_management |
| Budget | `action_budget` | object | not is_analytic or is_above_budget | - | - | xb_job_costing_management |
| Budget | `action_budget` | object | not is_analytic or not is_above_budget | - | - | xb_job_costing_management |
| - | `action_view_vendor_ipc` | object | not id | - | - | xb_job_costing_management |
| - | `update_analytic_distribution` | object | state != 'draft' | analytic.group_analytic_accounting | - | xb_job_costing_management |
| Catalog | `action_add_from_catalog` | object | - | - | - | xb_job_costing_management |
| Create Alternative | `action_create_alternative` | object | - | - | - | xb_job_costing_management |
| Compare Product Lines | `action_compare_alternative_lines` | object | not alternative_po_ids | - | - | xb_job_costing_management |
| Task Deliverable | `action_create_task_deliverable` | object | not has_service_product | - | - | xb_job_deliverable |
| Task Deliverable | `action_open_task_deliverable` | object | not has_service_product | - | - | xb_job_deliverable |
| - | `action_view_advance_payment_request` | object | workflow_request_count == 0 | - | - | xb_subcontractor_contract_advance_payment_request |
| - | `action_view_amendments` | object | amendment_count == 0 | - | - | xb_purchase_amendment |
| Create Amendment | `action_create_amendment` | object | state not in ('purchase', 'done') | - | - | xb_purchase_amendment |
| - | `action_view_amendments` | object | amendment_count == 0 | - | - | xb_purchase_amendment |
| Create Amendment | `action_create_amendment` | object | state not in ('purchase', 'done') | - | - | xb_purchase_amendment |
| Inbound Bill (OCR) | `action_open_ocr_wizard` | object | state not in ('purchase', 'done') | - | - | xb_purchase_vendor_bill_ocr |
| - | `action_view_ocr_requests` | object | - | - | - | xb_purchase_vendor_bill_ocr |
| - | `action_view_inbound_bills` | object | - | - | - | xb_purchase_vendor_bill_ocr |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `button_approve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:491 | Không | - | date_approve, state | - | - | - | - | gọi _approval_allowed,write |
| 2 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:112 | Có | 0/2 | - | - | - | - | - | gọi _create_picking |
| 3 | xb_purchase_backdate | Tùy chỉnh Xboss | models/purchase_order.py:14 | Có | 1/0 | date_approve | - | - | - | - | ghi đè chuẩn; gọi action_confirmation_wizard |
| 4 | xb_vendor_price_lock | Tùy chỉnh Xboss | models/purchase_order.py:8 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _add_supplier_to_product |
| 5 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/purchase_order.py:50 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi create_if_not_exist_inter_company_sale_order |
| 6 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/purchase_order.py:128 | Có | 1/1 | - | - | - | - | In the request for quotation %s, landed cost product '%s' has no scheduled order date. So, it is not possible to create a purchase order for the landed cost products. Please update this scheduled orde | ghi đè chuẩn; gọi _create_landed_cost_po |
| 7 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:289 | Có | 0/2 | - | - | - | 1 | - | ghi đè chuẩn; gọi schedule_activity_for_material_requisition |
| 8 | hotfix_xb_job_costing_management_5 | Tùy chỉnh Xboss | models/purchase_order.py:67 | Có | 0/2 | - | - | - | 1 | - | ghi đè chuẩn; gọi schedule_activity_for_material_requisition |

### `button_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:516 | Không | - | mail_reminder_confirmed, state | - | - | - | Unable to cancel this purchase order. You must first cancel the related vendor bills. | gọi write |
| 2 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:117 | Có | 1/0 | move_dest_ids, procure_method | - | - | - | Unable to cancel purchase order %s as some receptions have already been done. | - |
| 3 | sale_purchase | Chuẩn Odoo | models/purchase_order.py:40 | Có | 0/2 | - | - | - | 1 | - | - |
| 4 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/purchase_order.py:13 | Có | 1/0 | - | - | - | 1 | - | ghi đè chuẩn; message_post |
| 5 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/purchase_order.py:139 | Có | 0/5 | - | - | - | - | - | ghi đè chuẩn |
| 6 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:295 | Có | 0/2 | - | - | - | 1 | - | ghi đè chuẩn; gọi schedule_activity_for_material_requisition |
| 7 | hotfix_xb_job_costing_management_5 | Tùy chỉnh Xboss | models/purchase_order.py:73 | Có | 0/2 | - | - | - | 1 | - | ghi đè chuẩn; gọi schedule_activity_for_material_requisition |

### `_prepare_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:649 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_account_13 | Tùy chỉnh Xboss | models/purchase_order.py:7 | Có | 0/2 | ref | - | - | - | - | ghi đè chuẩn |
| 3 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:166 | Có | 0/2 | - | - | - | - | - | - |
| 4 | xb_purchase_analytic | Tùy chỉnh Xboss | models/purchase_order.py:29 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 5 | el_global_analytic_distribution | Tùy chỉnh Xboss | models/purchase_order.py:21 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 6 | cc1_frm | Tùy chỉnh Xboss | models/purchase_order.py:7 | Có | 0/2 | ref | - | - | - | - | ghi đè chuẩn |

### `button_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:501 | Không | - | state | - | - | - | - | gọi _add_supplier_to_product,_approval_allowed,button_approve,write |
| 2 | purchase_requisition | Chuẩn Odoo | models/purchase.py:110 | Có | 1/2 | - | - | - | - | - | ref purchase_requisition.purchase_requisition_alternative_warning_form; mở purchase.requisition.alternative.warning |
| 3 | xb_purchase_backdate | Tùy chỉnh Xboss | models/purchase_order.py:7 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn; gọi action_confirmation_wizard |
| 4 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/purchase_order.py:31 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi create_if_not_exist_inter_company_sale_order |
| 5 | xb_account_asset_tool | Tùy chỉnh Xboss | models/purchase_order.py:30 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn; gọi _validate_asset_lines |

### `_compute_tax_totals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:214 | Không | - | tax_totals | - | - | - | - | - |
| 2 | xb_account_adjust | Tùy chỉnh Xboss | models/purchase_order.py:10 | Có | 1/1 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_account_aggregated_tax | Tùy chỉnh Xboss | models/purchase_order.py:23 | Có | 0/1 | tax_totals | - | - | - | - | ghi đè chuẩn |

### `_prepare_inter_comp_sale_order_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/purchase_order.py:119 | Không | - | - | - | - | 4 | - | gọi _generate_inter_comp_sequence |
| 2 | xb_inter_company_sale_purchase_stock | Tùy chỉnh Xboss | models/purchase_order.py:8 | Có | 0/2 | warehouse_id | - | - | - | Configure correct warehouse for company %s from Menu: Settings/ General Setting/ Multi Company | - |
| 3 | xb_inter_company_sale_purchase_contract | Tùy chỉnh Xboss | models/purchase_order.py:20 | Có | 0/2 | is_customer_contract | - | - | - | - | - |

### `action_create_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:576 | Không | - | invoice_origin, payment_reference, ref, sequence | tạo ? | - | - | There is no invoiceable line. If a product has a control policy based on received quantity, please make sure that a quantity has been received. | gọi _prepare_invoice,action_view_invoice |
| 2 | xb_purchase_receipt | Tùy chỉnh Xboss | models/purchase_order.py:24 | Có | 4/0 | - | - | - | - | Receipts was created from this purchase order, You can't create Invoice; Invoice was created from this purchase order, You can't create Receipt | ghi đè chuẩn |
| 3 | xb_stock_picking_invoice | Tùy chỉnh Xboss | models/purchase_order.py:25 | Không | - | invoice_origin, payment_reference, ref, sequence | tạo ? | - | - | There is no invoiceable line. If a product has a control policy based on received quantity, please make sure that a quantity has been received.; Storable and consumable products are billed from their  | **ghi đè không super**; ghi đè chuẩn; gọi _prepare_invoice,action_view_invoice |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:243 | Có | 2/2 | name | tạo ? | - | 1 | - | số CT purchase.order; gọi _write_partner_values |
| 2 | purchase_requisition | Chuẩn Odoo | models/purchase.py:136 | Có | 0/3 | - | tạo ?; tạo purchase.order.group | - | - | - | message_post_with_source |
| 3 | purchase_subcontractor_contract_odoo | Tùy chỉnh Xboss | models/subcontractor_contract.py:59 | Có | 1/0 | name | tạo ? | - | - | - | ghi đè chuẩn; số CT subcontractor.contract |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:235 | Có | 1/2 | - | - | - | 1 | - | gọi _write_partner_values |
| 2 | purchase_requisition | Chuẩn Odoo | models/purchase.py:154 | Có | 1/4 | - | tạo purchase.order.group | - | - | - | message_post_with_source |
| 3 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:86 | Có | 1/2 | - | - | - | - | - | gọi _log_decrease_ordered_quantity |

### `_add_supplier_to_product`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:542 | Không | - | - | - | - | 1 | - | gọi _prepare_supplier_info |
| 2 | xb_vendor_price_lock | Tùy chỉnh Xboss | models/purchase_order.py:14 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `_amount_all`
Decorator: `api.depends('order_line.price_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:26 | Không | - | amount_tax, amount_total, amount_untaxed | - | - | - | - | - |
| 2 | xb_account_adjust | Tùy chỉnh Xboss | models/purchase_order.py:17 | Có | 0/1 | amount_total | - | - | - | - | ghi đè chuẩn |

### `_compute_analytic_distribution`
Decorator: `api.depends('contract_project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_analytic | Tùy chỉnh Xboss | models/purchase_order.py:17 | Có | 0/1 | analytic_distribution | - | - | - | - | - |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:146 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends_context('display_short_code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:197 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_ipc | Tùy chỉnh Xboss | models/purchase_order.py:17 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_log_workflow_trans_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pms_report | Tùy chỉnh Xboss | models/purchase_order.py:11 | Không | - | log_workflow_trans_ids | - | - | 1 | - | - |
| 2 | hotfix_cc1_pms_report | Tùy chỉnh Xboss | models/purchase_order.py:12 | Không | - | log_workflow_trans_ids | - | - | 1 | - | - |

### `_compute_purchase_aggregated_tax_line_ids`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_aggregated_tax | Tùy chỉnh Xboss | models/purchase_order.py:14 | Không | - | purchase_aggregated_tax_line_ids | - | - | - | - | - |
| 2 | hotfix_xb_account_aggregated_tax_3 | Tùy chỉnh Xboss | models/purchase_order.py:8 | Có | 1/0 | - | - | - | - | - | - |

### `_compute_section_ids`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | aspl_section_sub_total | Tùy chỉnh Xboss | models/purchase_order.py:20 | Không | - | section_ids | - | - | - | - | - |
| 2 | hotfix_xb_job_costing_management_3 | Tùy chỉnh Xboss | models/purchase_order.py:8 | Không | - | section_ids | - | - | - | - | - |

### `_create_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:237 | Không | - | - | tạo ? | - | - | - | message_post_with_source; gọi _prepare_picking |
| 2 | xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | models/purchase_order.py:7 | Có | 1/0 | - | tạo ?; tạo ? | - | - | - | ghi đè chuẩn; message_post_with_source; gọi _prepare_picking |

### `_create_update_date_activity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:1056 | Không | - | - | - | - | - | - | activity_schedule |
| 2 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:279 | Có | 0/1 | - | - | - | - | - | gọi _add_picking_info |

### `_generate_inter_comp_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/purchase_order.py:116 | Không | - | - | - | - | 1 | - | số CT sale.order |
| 2 | xb_inter_company_sale_purchase_contract | Tùy chỉnh Xboss | models/purchase_order.py:26 | Có | 1/0 | - | - | - | 1 | - | số CT customer.contract |

### `_get_action_view_subcontractor_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:183 | Không | - | context, domain | - | - | - | - | - |
| 2 | hotfix_jcs_uat1 | Tùy chỉnh Xboss | models/purchase_order.py:7 | Không | - | context, domain | - | - | - | - | **ghi đè không super** |

### `_get_orders_to_remind`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:837 | Không | - | - | - | - | - | - | - |
| 2 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:292 | Có | 0/0 | - | - | - | - | - | - |

### `_onchange_requisition_id`
Decorator: `api.onchange('requisition_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase.py:45 | Không | - | company_id, currency_id, date_order, fiscal_position_id, notes, order_line, origin, partner_id, payment_term_id | - | - | - | - | - |
| 2 | xb_purchase_requisition | Tùy chỉnh Xboss | models/purchase_order.py:7 | Có | 3/1 | journal_id | - | - | - | - | ghi đè chuẩn |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | populate/purchase.py:29 | Không | - | - | - | - | - | - | - |
| 2 | purchase_stock | Chuẩn Odoo | populate/purchase_stock.py:17 | Có | 0/6 | - | - | - | - | - | - |

### `_prepare_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:217 | Không | - | group_id | tạo ? | - | - | You must set a Vendor Location for this partner %s | gọi _get_destination_location |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:208 | Có | 0/2 | project_id | - | - | - | - | ghi đè chuẩn |

### `_update_update_date_activity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:1076 | Không | - | - | - | - | - | - | - |
| 2 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:283 | Có | 3/1 | - | - | - | - | - | gọi _add_picking_info |

### `action_view_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:674 | Không | - | domain, res_id, views | - | - | - | - | ref account.view_move_form |
| 2 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/purchase_order.py:143 | Có | 3/0 | - | - | - | - | These purchase order(s): '%s' were auto generated by inter company transactions, so you can't create bills for them.These bills will be auto generated when the supplier invoices were validated. | ghi đè chuẩn |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:269 | Có | 3/2 | date_planned | - | - | - | - | - |
| 2 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/purchase_order.py:75 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `create_if_not_exist_inter_company_sale_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/purchase_order.py:65 | Không | - | - | - | - | - | - | gọi _generate_inter_comp_sale_order |
| 2 | xb_inter_company_sale_purchase_contract | Tùy chỉnh Xboss | models/purchase_order.py:10 | Có | 2/0 | - | - | - | - | - | gọi _generate_inter_comp_sale_order |

### `get_workflow_signing_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pms_report | Tùy chỉnh Xboss | models/purchase_order.py:23 | Không | - | - | - | - | 1 | - | gọi _get_default_signature_b64 |
| 2 | hotfix_cc1_pms_report | Tùy chỉnh Xboss | models/purchase_order.py:19 | Không | - | - | - | - | 1 | - | **ghi đè không super** |

### `message_post`
Decorator: `api.returns('mail.message', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:358 | Có | 3/0 | state | - | - | - | - | message_post |
| 2 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/purchase_order.py:21 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn; message_post; gọi create_if_not_exist_inter_company_sale_order |

### `schedule_activity_for_material_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:213 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_job_costing_management_5 | Tùy chỉnh Xboss | models/purchase_order.py:11 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `update_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_analytic | Tùy chỉnh Xboss | models/purchase_order.py:8 | Không | - | analytic_distribution | - | - | - | - | - |
| 2 | el_global_analytic_distribution | Tùy chỉnh Xboss | models/purchase_order.py:18 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_activity_cancel_on_sale`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/purchase_order.py:48 | Không | - | - | - | - | - | - | - |

### `_add_picking_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:266 | Không | - | - | - | - | - | - | - |

### `_approval_allowed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:960 | Không | - | - | - | - | - | - | - |

### `_check_invoice_ids`
Decorator: `api.constrains('invoice_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_receipt | Tùy chỉnh Xboss | models/purchase_order.py:19 | Không | - | - | - | - | - | You may not have both invoices and receipts for the same purchase order `%s`. Either should be fine. | - |

### `_check_is_sub_contract`
Decorator: `api.constrains('is_sub_contract')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:98 | Không | - | - | - | - | - | Subcontract products cannot be used on commercial purchase orders. | - |

### `_check_order_line_company_id`
Decorator: `api.constrains('company_id', 'order_line')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:154 | Không | - | - | - | - | 1 | Your quotation contains products from company %(product_company)s whereas your quotation belongs to company %(quote_company)s.   Please change the company of your quotation or remove the products from | - |

### `_compute_above_budget`
Decorator: `api.depends('order_line.is_above_budget')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/purchase_order.py:18 | Không | - | is_above_budget | - | - | - | - | - |

### `_compute_above_threshold`
Decorator: `api.depends('order_line.is_above_threshold')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/purchase_order.py:23 | Không | - | is_above_threshold | - | - | - | - | - |

### `_compute_access_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:170 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_advance_payment_amount`
Decorator: `api.depends('invoice_ids.line_ids', 'advance_payment_ids.amount', 'advance_payment_ids.currency_id', 'advance_payment_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_order_advance | Tùy chỉnh Xboss | models/purchase_order.py:16 | Không | - | advance_payment_amount | - | - | - | - | - |

### `_compute_advance_payment_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_order_advance | Tùy chỉnh Xboss | models/purchase_order.py:11 | Không | - | advance_payment_count | - | - | - | - | - |

### `_compute_amendment_count`
Decorator: `api.depends('amendment_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_amendment | Tùy chỉnh Xboss | models/purchase_order.py:29 | Không | - | amendment_count, has_amendment | - | - | - | - | - |

### `_compute_available_pk_type_ids`
Decorator: `api.depends('foreign_trade', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade_import | Tùy chỉnh Xboss | models/purchase_order.py:60 | Không | - | available_pk_type_ids | - | - | - | - | gọi _prepare_avalable_picking_types_domain |

### `_compute_contract_project_id`
Decorator: `api.depends('custom_requisition_id.project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:150 | Không | - | contract_project_id | - | - | - | - | - |

### `_compute_contract_state`
Decorator: `api.depends('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:131 | Không | - | contract_state | - | - | - | - | - |

### `_compute_count_receipt_invoice`
Decorator: `api.depends('invoice_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_receipt | Tùy chỉnh Xboss | models/purchase_order.py:12 | Không | - | count_invoice, count_receipt | - | - | - | - | - |

### `_compute_currency_rate`
Decorator: `api.depends('date_order', 'currency_id', 'company_id', 'company_id.currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:181 | Không | - | currency_rate | - | - | - | - | - |

### `_compute_current_version`
Decorator: `api.depends('amendment_ids.version_number', 'amendment_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_amendment | Tùy chỉnh Xboss | models/purchase_order.py:36 | Không | - | current_version | - | - | - | - | - |

### `_compute_custom_clearance_required`
Decorator: `api.depends('foreign_trade', 'order_line.product_id.type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade_import | Tùy chỉnh Xboss | models/purchase_order.py:80 | Không | - | custom_clearance_required | - | - | - | - | - |

### `_compute_custom_dec_count`
Decorator: `api.depends('custom_declaration_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade_import | Tùy chỉnh Xboss | models/purchase_order.py:130 | Không | - | custom_dec_count | - | - | - | - | - |

### `_compute_date_calendar_start`
Decorator: `api.depends('state', 'date_order', 'date_approve')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:176 | Không | - | date_calendar_start | - | - | - | - | - |

### `_compute_date_planned`
Decorator: `api.depends('order_line.date_planned')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:186 | Không | - | date_planned | - | - | - | - | - |

### `_compute_dest_address_id`
Decorator: `api.depends('picking_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:73 | Không | - | - | - | - | - | - | - |

### `_compute_display_company_name`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:141 | Không | - | display_company_name | - | - | - | - | - |

### `_compute_display_manufacturer`
Decorator: `api.depends('order_line', 'order_line.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_manufacturer | Tùy chỉnh Xboss | models/purchase_order.py:15 | Không | - | display_manufacturer | - | - | - | - | - |

### `_compute_display_product_packaging`
Decorator: `api.depends('order_line', 'order_line.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase | Tùy chỉnh Xboss | models/purchase_order.py:16 | Không | - | display_product_packaging | - | - | - | - | - |

### `_compute_display_secondary_uom`
Decorator: `api.depends('order_line', 'order_line.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gt_secondary_uom | Tùy chỉnh Xboss | models/purchase_order.py:12 | Không | - | display_secondary_uom | - | - | - | - | - |

### `_compute_effective_date`
Decorator: `api.depends('picking_ids.date_done')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:47 | Không | - | effective_date | - | - | - | - | - |

### `_compute_foreign_trade`
Decorator: `api.depends('partner_id.commercial_partner_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade_import | Tùy chỉnh Xboss | models/purchase_order.py:40 | Không | - | foreign_trade | - | - | - | - | - |

### `_compute_has_alternatives`
Decorator: `api.depends('purchase_group_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase.py:40 | Không | - | has_alternatives | - | - | - | - | - |

### `_compute_has_service_product`
Decorator: `api.depends('order_line.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/purchase_order.py:13 | Không | - | has_service_product | - | - | - | - | - |

### `_compute_imex_warning`
Decorator: `api.depends('foreign_trade', 'picking_type_id', 'company_id', 'order_line.product_id.type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade_import | Tùy chỉnh Xboss | models/purchase_order.py:85 | Không | - | imex_warning | - | - | 1 | - | - |

### `_compute_incoming_picking_count`
Decorator: `api.depends('picking_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:42 | Không | - | incoming_picking_count | - | - | - | - | - |

### `_compute_invoice`
Decorator: `api.depends('order_line.invoice_lines.move_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:72 | Không | - | invoice_count, invoice_ids | - | - | - | - | - |

### `_compute_is_analytic`
Decorator: `api.depends('order_line.analytic_distribution')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/purchase_order.py:13 | Không | - | is_analytic | - | - | - | - | - |

### `_compute_is_linked_apr`
Decorator: `api.depends('hr_expense_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request | Tùy chỉnh Xboss | models/purchase_order.py:13 | Không | - | is_linked_apr | - | - | - | - | - |

### `_compute_is_readonly_contract_project`
Decorator: `api.depends('custom_requisition_id.project_id', 'contract_project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:201 | Không | - | is_readonly_contract_project | - | - | - | - | - |

### `_compute_is_ready_apr`
Decorator: `api.depends('hr_expense_ids', 'hr_expense_ids.state', 'sh_amount_resisual', 'state', 'invoice_status')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request | Tùy chỉnh Xboss | models/purchase_order.py:18 | Không | - | is_ready_apr | - | - | - | - | - |

### `_compute_is_shipped`
Decorator: `api.depends('picking_ids', 'picking_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:53 | Không | - | is_shipped | - | - | - | - | - |

### `_compute_job_cost_line_count`
Decorator: `api.depends('order_line.job_cost_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:71 | Không | - | job_cost_line_count | - | - | - | - | - |

### `_compute_landed_cost_po_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/purchase_order.py:54 | Không | - | landed_cost_po_count | - | - | - | - | - |

### `_compute_landed_costs_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/purchase_order.py:50 | Không | - | landed_costs_count | - | - | - | - | - |

### `_compute_landed_costs_for_po_ids`
Decorator: `api.depends('order_line', 'order_line.landed_cost_for_po_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/purchase_order.py:59 | Không | - | landed_costs_for_po_ids | - | - | - | - | - |

### `_compute_ocr_counts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/purchase_order.py:30 | Không | - | has_running_ocr_jobs, inbound_bill_count, ocr_request_count | - | - | - | - | - |

### `_compute_picking_ids`
Decorator: `api.depends('order_line.move_ids.picking_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:37 | Không | - | picking_ids | - | - | - | - | - |

### `_compute_picking_type_id`
Decorator: `api.depends('contract_project_id', 'company_id', 'is_sub_contract')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:115 | Không | - | picking_type_id | - | - | - | - | - |

### `_compute_procurement_type`
Decorator: `api.depends('custom_requisition_id', 'custom_requisition_id.procurement_type', 'origin')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset_tool | Tùy chỉnh Xboss | models/purchase_order.py:19 | Không | - | procurement_type | - | - | - | - | - |

### `_compute_quotation_note_ids`
Decorator: `api.depends('note_template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_notes | Tùy chỉnh Xboss | models/purchase_order.py:26 | Không | - | purchase_order_note_ids | tạo ? | - | - | - | - |

### `_compute_rating_contractor_evaluation_score`
Decorator: `api.depends('survey_contractor_evaluation_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_cc1_tender | Tùy chỉnh Xboss | models/purchase_order.py:14 | Không | - | contractor_rating_answer_id, rating_capacity_experience, rating_contract_responsiveness, rating_technical | - | - | - | - | - |

### `_compute_receipt_reminder_email`
Decorator: `api.depends('company_id', 'partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:207 | Không | - | receipt_reminder_email, reminder_date_before_receipt | - | - | - | - | - |

### `_compute_receipt_status`
Decorator: `api.depends('picking_ids', 'picking_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:61 | Không | - | receipt_status | - | - | - | - | - |

### `_compute_sale_order_count`
Decorator: `api.depends('order_line.sale_order_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/purchase_order.py:16 | Không | - | sale_order_count | - | - | - | - | - |

### `_compute_stock_landed_cost_ids`
Decorator: `api.depends('stock_valuation_adjustment_lines_ids', 'stock_valuation_adjustment_lines_ids.cost_id', 'stock_valuation_adjustment_lines_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/purchase_order.py:43 | Không | - | stock_landed_cost_ids | - | - | - | - | - |

### `_compute_tax_country_id`
Decorator: `api.depends('company_id.account_fiscal_country_id', 'fiscal_position_id.country_id', 'fiscal_position_id.foreign_vat')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:223 | Không | - | tax_country_id | - | - | - | - | - |

### `_compute_tax_id`
Decorator: `api.onchange('fiscal_position_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:321 | Không | - | - | - | - | - | - | - |

### `_compute_workflow_request_count`
Decorator: `api.depends('hr_expense_ids.sheet_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request | Tùy chỉnh Xboss | models/purchase_order.py:32 | Không | - | workflow_request_count | - | - | - | - | - |

### `_confirm_reception_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:971 | Không | - | mail_reception_confirmed | - | - | - | - | message_post; gọi message_post |

### `_constrains_product_id`
Decorator: `api.constrains('contract_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:108 | Không | - | - | - | - | - | - | - |

### `_create_landed_cost_po`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/purchase_order.py:89 | Không | - | order_line, seller | tạo ? | - | - | Could not find vendor for the product '%s'. Please consider to specify one. Otherwise, you should remove it from the Purchase Landed Cost lines | - |

### `_deduct_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_down_payment | Tùy chỉnh Xboss | models/purchase_order.py:61 | Không | - | invoice_origin, payment_reference, ref | tạo account.move | - | 1 | - | gọi _get_invoice_grouping_keys,_get_invoiceable_lines,_nothing_to_invoice_error,_prepare_down_payment_section_line,_prepare_invoice |

### `_default_note_template_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_notes | Tùy chỉnh Xboss | models/purchase_order.py:7 | Không | - | - | - | - | - | - | ref xb_purchase_notes.note_template_default |

### `_default_order_line_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:847 | Có | 0/2 | - | - | - | - | - | - |

### `_default_picking_type`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:14 | Không | - | - | - | - | - | - | gọi _get_picking_type |

### `_format_currency`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset_tool | Tùy chỉnh Xboss | models/purchase_order.py:62 | Không | - | - | - | - | - | - | - |

### `_generate_inter_comp_sale_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/purchase_order.py:72 | Không | - | inter_comp_sale_order_line_id, partner_ref | tạo ?; tạo ? | - | 6 | Inter company user of company %s doesn't have enough access rights; Could not generate sales order for the company of the vendor while the currency of vendor's sales pricelist differs from the purchas | gọi write |

### `_get_action_add_from_catalog_extra_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:852 | Có | 0/0 | - | - | - | - | - | - |

### `_get_action_view_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:149 | Không | - | context, domain, res_id, views | - | - | - | - | ref stock.view_picking_form |

### `_get_amount_residual`
Decorator: `api.depends('sh_account_payment_ids.amount', 'amount_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_register_payment_so_po | Tùy chỉnh Xboss | models/purchase.py:10 | Không | - | sh_amount_resisual | - | - | - | - | - |

### `_get_default_landed_cost_products`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/purchase_order.py:8 | Không | - | - | - | - | - | - | - |

### `_get_default_signature_b64`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pms_report | Tùy chỉnh Xboss | models/purchase_order.py:18 | Không | - | - | - | - | - | - | - |

### `_get_destination_location`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:204 | Không | - | - | - | - | - | - | - |

### `_get_invoice_grouping_keys`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_down_payment | Tùy chỉnh Xboss | models/purchase_order.py:169 | Không | - | - | - | - | - | - | - |

### `_get_invoiceable_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_down_payment | Tùy chỉnh Xboss | models/purchase_order.py:173 | Không | - | - | - | - | - | - | - |

### `_get_invoiced`
Decorator: `api.depends('state', 'order_line.qty_to_invoice')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:48 | Không | - | invoice_status | - | - | - | - | - |

### `_get_picking_type`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:211 | Không | - | - | - | - | - | - | - |

### `_get_product_catalog_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:862 | Có | 0/0 | - | - | - | - | - | - |

### `_get_product_catalog_order_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:865 | Có | 0/2 | product.id | - | - | - | - | gọi _get_product_price_and_data |

### `_get_product_catalog_record_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:871 | Không | - | - | - | - | - | - | - |

### `_get_product_price_and_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:879 | Không | - | - | - | - | - | - | - |

### `_get_report_base_filename`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:298 | Không | - | - | - | - | - | - | - |

### `_get_sale_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/purchase_order.py:45 | Không | - | - | - | - | - | - | - |

### `_inverse_tax_totals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_aggregated_tax | Tùy chỉnh Xboss | models/purchase_order.py:34 | Không | - | - | - | - | - | - | - |

### `_is_readonly`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:1093 | Không | - | - | - | - | - | - | - |

### `_log_decrease_ordered_quantity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:175 | Không | - | - | - | - | - | - | - |

### `_must_delete_date_planned`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:282 | Không | - | - | - | - | - | - | - |

### `_nothing_to_invoice_error`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_down_payment | Tùy chỉnh Xboss | models/purchase_order.py:47 | Không | - | - | - | - | - | - | - |

### `_notify_by_email_prepare_rendering_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:396 | Có | 0/4 | - | - | - | - | - | - |

### `_notify_get_recipients_groups`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:366 | Có | 0/4 | - | - | - | - | - | nuốt lỗi; gọi get_confirm_url,get_update_url |

### `_ocr_activity_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/purchase_order.py:87 | Không | - | - | - | - | - | - | ref review_type,failed_type; activity_feedback,activity_schedule,activity_unlink |

### `_onchange_advance_pay_percentage`
Decorator: `api.onchange('advance_pay_percentage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_subcontractor_contract_odoo | Tùy chỉnh Xboss | models/subcontractor_contract.py:72 | Không | - | advance_payment_amount | - | - | - | - | - |

### `_onchange_company_id`
Decorator: `api.onchange('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:77 | Không | - | picking_type_id | - | - | - | - | gọi _get_picking_type |

### `_onchange_foreign_trade`
Decorator: `api.onchange('foreign_trade', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade_import | Tùy chỉnh Xboss | models/purchase_order.py:70 | Không | - | picking_type_id | - | - | - | - | gọi _default_picking_type,_prepare_avalable_picking_types_domain |

### `_onchange_order_line`
Decorator: `api.onchange('order_line')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/purchase_order.py:82 | Không | - | purchase_landed_cost_ids | - | - | - | - | gọi _get_default_landed_cost_products,_prepare_purchase_landed_cost_data |

### `_prepare_appendix_default_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:156 | Không | - | - | - | - | - | - | - |

### `_prepare_avalable_picking_types_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade_import | Tùy chỉnh Xboss | models/purchase_order.py:53 | Không | - | - | - | - | - | - | - |

### `_prepare_down_payment_section_line`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_down_payment | Tùy chỉnh Xboss | models/purchase_order.py:147 | Không | - | - | - | - | - | - | - |

### `_prepare_ipc_previous_journal_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/purchase_order.py:28 | Không | - | - | - | - | - | - | - |

### `_prepare_purchase_landed_cost_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/purchase_order.py:64 | Không | - | - | - | - | - | - | - |

### `_prepare_supplier_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:530 | Không | - | - | - | - | - | - | - |

### `_send_reminder_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:767 | Không | - | - | - | - | - | - | ref purchase.email_template_edi_purchase_reminder; message_post_with_source; gọi _get_orders_to_remind,_send_reminder_open_composer |

### `_send_reminder_open_composer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:802 | Không | - | default_composition_mode, default_email_layout_xmlid, default_model, default_res_ids, default_template_id, force_email, mark_rfq_as_sent | - | - | - | - | mở mail.compose.message |

### `_test_path`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/purchase_order.py:28 | Không | - | - | - | - | - | - | - |

### `_track_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:415 | Có | 2/0 | - | - | - | - | - | ref purchase.mt_rfq_confirmed,purchase.mt_rfq_approved,purchase.mt_rfq_confirmed,purchase.mt_rfq_done,purchase.mt_rfq_sent |

### `_unlink_except_draft`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:316 | Không | - | - | - | - | - | You cannot delete Subcontractor Contracts that are not in Draft state. | - |

### `_unlink_if_cancelled`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:264 | Không | - | - | - | - | - | In order to delete a purchase order, you must cancel it first. | - |

### `_update_date_planned_for_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:995 | Không | - | - | - | - | - | - | gọi _create_update_date_activity,_update_update_date_activity |

### `_update_order_line_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:1011 | Không | - | - | tạo purchase.order.line | - | - | - | gọi _get_product_price_and_data |

### `_validate_asset_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset_tool | Tùy chỉnh Xboss | models/purchase_order.py:36 | Không | - | - | - | - | 1 | - | gọi _format_currency |

### `_write_partner_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:1085 | Không | - | - | - | - | - | - | - |

### `action_add_from_catalog`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:105 | Có | 0/3 | - | - | - | - | - | ref purchase_stock.product_view_kanban_catalog_purchase_only |

### `action_budget`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/purchase_order.py:27 | Không | - | - | - | - | - | - | - |

### `action_compare_alternative_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase.py:197 | Không | - | - | - | - | - | - | ref purchase_requisition.purchase_order_line_compare_tree; mở purchase.order.line |

### `action_confirmation_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_backdate | Tùy chỉnh Xboss | models/purchase_order.py:26 | Không | - | - | - | - | - | - | ref xb_purchase_backdate.wizard_confirm_purchase_form_view |

### `action_create_alternative`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase.py:185 | Không | - | - | - | - | - | - | ref purchase_requisition.purchase_requisition_create_alternative_form; mở purchase.requisition.create.alternative |

### `action_create_amendment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_amendment | Tùy chỉnh Xboss | models/purchase_order.py:52 | Không | - | - | tạo purchase.amendment | - | - | You can only create an amendment for a confirmed Purchase Order. | mở purchase.amendment |

### `action_create_appendix`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:165 | Không | - | - | - | - | - | - | gọi copy |

### `action_create_purchase_advance_payment_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request | Tùy chỉnh Xboss | models/purchase_order.py:37 | Không | - | - | - | - | - | - | - |

### `action_create_subcontractor_contract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_subcontractor_contract_odoo | Tùy chỉnh Xboss | models/subcontractor_contract.py:80 | Không | - | order_line | tạo purchase.order | - | - | - | ref purchase_subcontractor_contract_odoo.action_subcontractor_contract_purchase,purchase_subcontractor_contract_odoo.purchase_order_form_inherit_sub_contract |

### `action_create_task_deliverable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/purchase_order.py:18 | Không | - | - | - | - | - | - | ref xb_job_deliverable.subcontractor_job_project_progress_report_action,xb_job_deliverable.project_progress_report_form |

### `action_open_ocr_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/purchase_order.py:59 | Không | - | - | - | - | - | Purchase order must be confirmed before uploading vendor bills. | - |

### `action_open_picking_invoice_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_picking_invoice | Tùy chỉnh Xboss | models/purchase_order.py:11 | Không | - | - | - | - | - | Bills can only be created from confirmed purchase orders. | - |

### `action_open_reconcile_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_order_advance | Tùy chỉnh Xboss | models/purchase_order.py:24 | Không | - | - | - | - | - | - | - |

### `action_open_task_deliverable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/purchase_order.py:34 | Không | - | - | - | - | - | - | ref xb_job_deliverable.subcontractor_job_project_progress_report_action |

### `action_rfq_send`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:433 | Không | - | default_composition_mode, default_email_layout_xmlid, default_model, default_res_ids, default_template_id, force_email, mark_rfq_as_sent | - | - | - | - | mở mail.compose.message |

### `action_view_advance_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_order_advance | Tùy chỉnh Xboss | models/purchase_order.py:27 | Không | - | - | - | - | - | - | - |

### `action_view_advance_payment_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_subcontractor_contract_advance_payment_request | Tùy chỉnh Xboss | models/subcontractor_contract.py:8 | Không | - | - | - | - | - | - | - |

### `action_view_amendments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_amendment | Tùy chỉnh Xboss | models/purchase_order.py:41 | Không | - | - | - | - | - | - | mở purchase.amendment |

### `action_view_appendix`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:173 | Không | - | - | - | - | - | - | - |

### `action_view_custom_declarations`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade_import | Tùy chỉnh Xboss | models/purchase_order.py:134 | Không | - | context, domain, res_id, views | - | - | - | - | ref xb_foreign_trade_import.view_custom_declaration_import_form |

### `action_view_inbound_bills`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/purchase_order.py:79 | Không | - | - | - | - | - | - | - |

### `action_view_job_cost_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:75 | Không | - | - | - | - | - | - | - |

### `action_view_landed_cost_po`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/purchase_order.py:151 | Không | - | - | - | - | - | - | ref purchase.purchase_order_form |

### `action_view_landed_costs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/purchase_order.py:166 | Không | - | - | - | - | - | - | ref stock_landed_cost.view_stock_landed_cost_form |

### `action_view_ocr_requests`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | models/purchase_order.py:71 | Không | - | - | - | - | - | - | - |

### `action_view_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order.py:146 | Không | - | - | - | - | - | - | gọi _get_action_view_picking |

### `action_view_sale_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/purchase_order.py:20 | Không | - | domain, name, res_id, view_mode | - | - | - | - | gọi _get_sale_orders |

### `action_view_subcontractor_contracts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_subcontractor_contract_odoo | Tùy chỉnh Xboss | models/subcontractor_contract.py:118 | Không | - | - | - | - | - | - | ref purchase_subcontractor_contract_odoo.action_subcontractor_contract_purchase |

### `action_view_subcontractor_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:180 | Không | - | - | - | - | - | - | gọi _get_action_view_subcontractor_picking |

### `action_view_vendor_ipc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_subcontractor_contract_odoo | Tùy chỉnh Xboss | models/subcontractor_contract.py:65 | Không | - | domain | - | - | - | - | - |

### `action_view_workflow_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_workflow_request | Tùy chỉnh Xboss | models/purchase_order.py:52 | Không | - | - | - | - | - | - | - |

### `button_confirm_unused`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/purchase_order_line.py:23 | Có | 0/3 | - | tạo ? | - | - | - | - |

### `button_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:527 | Không | - | priority, state | - | - | - | - | gọi write |

### `button_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:497 | Không | - | state | - | - | - | - | gọi write |

### `button_receipt`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:301 | Không | - | - | - | - | - | You can only create a manual receipt for a purchase order in the purchase or done state. | - |

### `button_unlock`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:524 | Không | - | state | - | - | - | - | gọi write |

### `confirm_reminder_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:953 | Không | - | mail_reminder_confirmed | - | - | - | - | message_post; gọi get_localized_date_planned,message_post |

### `get_confirm_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:936 | Không | - | - | - | - | - | - | - |

### `get_localized_date_planned`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:977 | Không | - | - | - | - | - | - | gọi get_order_timezone |

### `get_order_timezone`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:989 | Không | - | - | - | - | - | - | - |

### `get_tender_best_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase.py:214 | Không | - | - | - | - | - | - | - |

### `get_update_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:947 | Không | - | - | - | - | - | - | - |

### `onchange`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:286 | Có | 0/2 | - | - | - | - | - | gọi _must_delete_date_planned |

### `onchange_date_planned`
Decorator: `api.onchange('date_planned')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:231 | Không | - | - | - | - | - | - | - |

### `onchange_partner_id`
Decorator: `api.onchange('partner_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:303 | Không | - | currency_id, fiscal_position_id, payment_term_id, user_id | - | - | - | - | - |

### `onchange_partner_id_warning`
Decorator: `api.onchange('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:328 | Không | - | partner_id | - | - | - | - | - |

### `print_quotation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:487 | Không | - | state | - | - | - | - | ref purchase.report_purchase_quotation; gọi write |

### `retrieve_dashboard`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:701 | Không | - | all_avg_days_to_purchase, all_avg_order_value, all_late, all_sent_rfqs, all_to_send, all_total_last_7_days, all_waiting, my_late, my_to_send, my_waiting | - | 2 | - | - | ref purchase.mt_rfq_sent |

### `send_reminder_preview`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order.py:786 | Không | - | - | - | - | - | - | ref purchase.email_template_edi_purchase_reminder; send_mail |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_job_costing_management | models/purchase_order.py:21 | `PurchaseOrderBase` | `button_approve` | `button_approve` | purchase.order |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| purchase_rfq | Requests for Quotation | tree,kanban,form,pivot,graph,calendar,activity | [] | {'quotation_only': True} | purchase |
| purchase_form_action | Purchase Orders | tree,kanban,form,pivot,graph,calendar,activity | [('state','in',('purchase', 'done'))] | {} | purchase |
| action_rfq_form | Requests for Quotation | form | - | - | purchase |
| act_res_partner_2_purchase_order | RFQs and Purchases | tree,kanban,form,graph | - | {'search_default_partner_id': active_id, 'default_partner_id': active_id} | purchase |
| action_purchase_requisition_to_so | Request for Quotation | form,tree | [('requisition_id','=',active_id)] | {             "default_requisition_id":active_id,             } | purchase_requisition |
| action_purchase_requisition_list | Request for Quotations | tree,form | [('requisition_id','=',active_id)] | {             "default_requisition_id":active_id,             } | purchase_requisition |
| purchase_rfq_construction | Purchase Order | tree,kanban,form,pivot,graph,calendar | - | - | odoo_job_costing_management |
| landed_cost_purchase_order_action | Landed Costs Purchase Orders | - | [] | - | xb_purchase_landed_cost |
| action_subcontractor_contract_purchase | Subcontractor Contracts | tree,kanban,form,calendar,pivot,graph,activity | [('is_sub_contract','=', True)] | {                 'default_is_sub_contract': True,                  } | purchase_subcontractor_contract_odoo |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_purchase_rfq | - | menu_procurement_management | - | purchase |
| menu_purchase_form_action | - | menu_procurement_management | - | purchase |
| menu_sub_contract | Subcontractor Contract | purchase.menu_procurement_management | - | purchase_subcontractor_contract_odoo |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_purchase_order | Purchase Order | qweb-pdf | purchase.report_purchaseorder | - | purchase |
| report_purchase_quotation | Request for Quotation | qweb-pdf | purchase.report_purchasequotation | - | purchase |
| purchase.report_purchase_quotation | Request for Quotation (.xlsx) | controller | - | - | cc1_purchase_report |
| act_report_request_for_quotation_pdf | Request for Quotation (.pdf) | controller | cc1_purchase_report.mau_de_nghi_bao_gia_pdf | - | cc1_purchase_report |
| act_report_purchase_order_pdf | Purchase Order (.pdf) | controller | cc1_purchase_report.bang_in_xac_nhan_don_hang_pdf | - | cc1_purchase_report |
| act_report_purchase_order_xlsx | Purchase Order (.xlsx) | controller | cc1_purchase_report.bang_in_xac_nhan_don_hang_xlsx | - | cc1_purchase_report |

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| purchase_send_reminder_mail | Purchase reminder | 1 days | - | model._send_reminder_mail() | purchase |

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| model_purchase_order_action_share | Share | code | purchase.model_purchase_order | purchase |
| action_purchase_batch_bills | Create Vendor Bills | code | purchase.model_purchase_order | purchase |
| action_purchase_send_reminder | Send Reminder | code | purchase.model_purchase_order | purchase |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_template_edi_purchase | Purchase: Request For Quotation | {{ object.company_id.name }} Order (Ref {{ object.name or 'n/a' }}) | - | {{ object.partner_id.id }} | purchase |
| email_template_edi_purchase_done | Purchase: Purchase Order | {{ object.company_id.name }} Order (Ref {{ object.name or 'n/a' }}) | - | {{ object.partner_id.id }} | purchase |
| email_template_edi_purchase_reminder | Purchase: Vendor Reminder | {{ object.company_id.name }} Order (Ref {{ object.name or 'n/a' }}) | - | {{ object.partner_id.id }} | purchase |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| purchase_order_comp_rule | Purchase Order multi-company | [('company_id', 'in', company_ids)] | - | - | purchase |
| portal_purchase_order_user_rule | Portal Purchase Orders | ['\|', ('message_partner_ids','child_of',[user.commercial_partner_id.id]),('partner_id', 'child_of', [user.commercial_partner_id.id])] | ['base.group_portal'] | {'read': '1', 'write': '1', 'create': '0', 'unlink': '1'} | purchase |
| rule_purchase_order_foreign_trade_user | Foreign Trade User - Access Foreign Sales Orders | [('foreign_trade','=',True)] | ['xb_foreign_trade.group_foreign_trade_user'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | xb_foreign_trade_import |
| rule_purchase_order_purchase_user | Purchase User - Access Foreign Purchase Orders | [(1,'=',1)] | ['purchase.group_purchase_user'] | {'read': '1', 'write': '1', 'create': '1', 'unlink': '1'} | xb_foreign_trade_import |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| customer.contract | Customer Contract | CUST/CONTRACT/ | 5 | - | sale_customer_contract_odoo |
| subcontractor.contract | Subcontractor Contract | SUB/CONTRACT/ | 5 | - | purchase_subcontractor_contract_odoo |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_purchase_user` | RWCD | purchase |
| `group_purchase_manager` | RWCD | purchase |
| `account.group_account_readonly` | R--- | purchase |
| `account.group_account_invoice` | RW-- | purchase |
| `base.group_portal` | R--- | purchase |
| `stock.group_stock_user` | R--- | purchase_stock |
| `xb_foreign_trade.group_foreign_trade_user` | R--- | xb_foreign_trade_import |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_portal` | Portal | - |
| `base.base.group_portal` | - | - |
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_invoice` | Billing | base.group_user |
| `project.base.group_portal` | - | group_project_milestone |
| `stock.base.group_portal` | - | stock.group_production_lot |
| `stock.group_stock_user` | User | base.group_user |
| `website.base.group_portal` | - | website.website_page_controller_expose |
| `purchase.group_purchase_user` | User | base.group_user |
| `purchase.group_purchase_manager` | Administrator | group_purchase_user |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_invoice` | - | - |
| `xb_foreign_trade.group_foreign_trade_user` | User | stock.group_stock_user, account.group_account_invoice |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_vendor_price_lock/models/purchase_order.py:14 _add_supplier_to_product | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | xb_stock_picking_invoice/models/purchase_order.py:25 action_create_invoice | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | el_global_analytic_distribution/models/purchase_order.py:18 update_analytic_distribution | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_jcs_uat1/models/purchase_order.py:7 _get_action_view_subcontractor_picking | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_job_costing_management_5/models/purchase_order.py:11 schedule_activity_for_material_requisition | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_cc1_pms_report/models/purchase_order.py:19 get_workflow_signing_data | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | xb_job_costing_management/models/purchase_order.py:21 | Gán thay hàm PurchaseOrderBase.button_approve = button_approve: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | xb_job_costing_management/models/purchase_order.py:289 button_approve | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_job_costing_management_5/models/purchase_order.py:67 button_approve | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_inter_company_sale_purchase/models/purchase_order.py:13 button_cancel | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_job_costing_management/models/purchase_order.py:295 button_cancel | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_job_costing_management_5/models/purchase_order.py:73 button_cancel | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_purchase_backdate/models/purchase_order.py:26 action_confirmation_wizard | Tham chiếu cứng: xb_purchase_backdate.wizard_confirm_purchase_form_view |
| env_ref | Trung bình | xb_purchase_notes/models/purchase_order.py:7 _default_note_template_id | Tham chiếu cứng: xb_purchase_notes.note_template_default |
| sudo | Trung bình | purchase_down_payment/models/purchase_order.py:61 _deduct_payment | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_inter_company_sale_purchase/models/purchase_order.py:72 _generate_inter_comp_sale_order | Chạy quyền hệ thống (6 chỗ) |
| sudo | Trung bình | xb_inter_company_sale_purchase/models/purchase_order.py:116 _generate_inter_comp_sequence | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_inter_company_sale_purchase_contract/models/purchase_order.py:26 _generate_inter_comp_sequence | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_inter_company_sale_purchase/models/purchase_order.py:119 _prepare_inter_comp_sale_order_data | Chạy quyền hệ thống (4 chỗ) |
| env_ref | Trung bình | xb_purchase_landed_cost/models/purchase_order.py:151 action_view_landed_cost_po | Tham chiếu cứng: purchase.purchase_order_form |
| env_ref | Trung bình | xb_purchase_landed_cost/models/purchase_order.py:166 action_view_landed_costs | Tham chiếu cứng: stock_landed_cost.view_stock_landed_cost_form |
| sudo | Trung bình | xb_foreign_trade_import/models/purchase_order.py:85 _compute_imex_warning | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_foreign_trade_import/models/purchase_order.py:134 action_view_custom_declarations | Tham chiếu cứng: xb_foreign_trade_import.view_custom_declaration_import_form |
| env_ref | Trung bình | purchase_subcontractor_contract_odoo/models/subcontractor_contract.py:80 action_create_subcontractor_contract | Tham chiếu cứng: purchase_subcontractor_contract_odoo.action_subcontractor_contract_purchase, purchase_subcontractor_contract_odoo.purchase_order_form_inherit_sub_contract |
| env_ref | Trung bình | purchase_subcontractor_contract_odoo/models/subcontractor_contract.py:118 action_view_subcontractor_contracts | Tham chiếu cứng: purchase_subcontractor_contract_odoo.action_subcontractor_contract_purchase |
| sudo | Trung bình | cc1_pms_report/models/purchase_order.py:11 _compute_log_workflow_trans_ids | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_cc1_pms_report/models/purchase_order.py:12 _compute_log_workflow_trans_ids | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | cc1_pms_report/models/purchase_order.py:23 get_workflow_signing_data | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_cc1_pms_report/models/purchase_order.py:19 get_workflow_signing_data | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_job_deliverable/models/purchase_order.py:18 action_create_task_deliverable | Tham chiếu cứng: xb_job_deliverable.subcontractor_job_project_progress_report_action, xb_job_deliverable.project_progress_report_form |
| env_ref | Trung bình | xb_job_deliverable/models/purchase_order.py:34 action_open_task_deliverable | Tham chiếu cứng: xb_job_deliverable.subcontractor_job_project_progress_report_action |
| sudo | Trung bình | xb_account_asset_tool/models/purchase_order.py:36 _validate_asset_lines | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_purchase_vendor_bill_ocr/models/purchase_order.py:87 _ocr_activity_update | Tham chiếu cứng: review_type, failed_type |
| stacked_overrides | Trung bình | button_approve | 6 module Xboss lần lượt ghi đè hàm này (xb_purchase_backdate, xb_vendor_price_lock, xb_inter_company_sale_purchase, xb_purchase_landed_cost, xb_job_costing_management, hotfix_xb_job_costing_management |
| stacked_overrides | Trung bình | button_cancel | 4 module Xboss lần lượt ghi đè hàm này (xb_inter_company_sale_purchase, xb_purchase_landed_cost, xb_job_costing_management, hotfix_xb_job_costing_management_5); chỉ bản cuối và các tầng nó gọi super m |
| stacked_overrides | Trung bình | _prepare_invoice | 4 module Xboss lần lượt ghi đè hàm này (hotfix_account_13, xb_purchase_analytic, el_global_analytic_distribution, cc1_frm); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| sensitive_button_no_group | Trung bình | xb_job_costing_management/views/purchase_order_views.xml view_subcontractor_contract_form | Nút Confirm (button_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_job_costing_management/views/purchase_order_views.xml view_subcontractor_contract_form | Nút Close Contract (button_done) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_job_costing_management/views/purchase_order_views.xml view_subcontractor_contract_form | Nút Set To Draft (button_draft) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_job_costing_management/views/purchase_order_views.xml view_subcontractor_contract_form | Nút Cancel (button_cancel) không giới hạn nhóm trên view |
| todo_debug | Thấp | xb_stock_picking_invoice/models/purchase_order.py:25 action_create_invoice | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_account_ipc/models/purchase_order.py:28 _prepare_ipc_previous_journal_lines | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | hotfix_cc1_tender/models/purchase_order.py:7 | Trường rating_capacity_experience không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_cc1_tender/models/purchase_order.py:8 | Trường rating_technical không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_cc1_tender/models/purchase_order.py:9 | Trường rating_contract_responsiveness không có trên view nào đã quét |
| field_not_on_view | Thấp | hotfix_cc1_tender/models/purchase_order.py:10 | Trường contractor_rating_answer_id không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_register_payment_so_po/models/purchase.py:19 | Trường sh_amount_resisual không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_inter_company_sale_purchase/models/purchase_order.py:10 | Trường auto_generated không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_inter_company_sale_purchase/models/purchase_order.py:11 | Trường inter_comp_sale_order_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_landed_cost/models/purchase_order.py:39 | Trường stock_landed_cost_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_foreign_trade_import/models/purchase_order.py:14 | Trường custom_declaration_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_expense_employee_advance_request/models/purchase_order.py:7 | Trường hr_expense_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_workflow_request/models/purchase_order.py:9 | Trường is_ready_apr không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_workflow_request/models/purchase_order.py:10 | Trường is_linked_apr không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_pms_report/models/purchase_order.py:9 | Trường log_workflow_trans_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:68 | Trường deliverable_plan_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_amendment/models/purchase_order.py:18 | Trường has_amendment không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_vendor_bill_ocr/models/purchase_order.py:17 | Trường inbound_bill_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_vendor_bill_ocr/models/purchase_order.py:21 | Trường ocr_request_ids không có trên view nào đã quét |
| overrides_core | Thông tin | xb_account_adjust/models/purchase_order.py:17 _amount_all | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_ipc/models/purchase_order.py:17 _compute_display_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_adjust/models/purchase_order.py:10 _compute_tax_totals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_aggregated_tax/models/purchase_order.py:23 _compute_tax_totals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | purchase_subcontractor_contract_odoo/models/subcontractor_contract.py:59 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_landed_cost/models/purchase_order.py:75 copy | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_inter_company_sale_purchase/models/purchase_order.py:21 message_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_backdate/models/purchase_order.py:14 button_approve | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_vendor_price_lock/models/purchase_order.py:8 button_approve | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_inter_company_sale_purchase/models/purchase_order.py:50 button_approve | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_landed_cost/models/purchase_order.py:128 button_approve | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_job_costing_management/models/purchase_order.py:289 button_approve | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_job_costing_management_5/models/purchase_order.py:67 button_approve | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_backdate/models/purchase_order.py:7 button_confirm | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_inter_company_sale_purchase/models/purchase_order.py:31 button_confirm | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_asset_tool/models/purchase_order.py:30 button_confirm | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_inter_company_sale_purchase/models/purchase_order.py:13 button_cancel | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_landed_cost/models/purchase_order.py:139 button_cancel | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_job_costing_management/models/purchase_order.py:295 button_cancel | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_job_costing_management_5/models/purchase_order.py:73 button_cancel | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_vendor_price_lock/models/purchase_order.py:14 _add_supplier_to_product | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_receipt/models/purchase_order.py:24 action_create_invoice | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_picking_invoice/models/purchase_order.py:25 action_create_invoice | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_account_13/models/purchase_order.py:7 _prepare_invoice | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_analytic/models/purchase_order.py:29 _prepare_invoice | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | el_global_analytic_distribution/models/purchase_order.py:21 _prepare_invoice | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_frm/models/purchase_order.py:7 _prepare_invoice | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_inter_company_sale_purchase/models/purchase_order.py:143 action_view_invoice | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_requisition/models/purchase_order.py:7 _onchange_requisition_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_job_costing_management/models/purchase_order.py:208 _prepare_picking | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_job_costing_management_manufacturer/models/purchase_order.py:7 _create_picking | Ghi đè hàm chuẩn Odoo |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: cc1_tender

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Approve Order

Điểm vào: Nút Approve Order trên Đơn mua hàng (purchase.order)
Chuỗi gọi theo thứ tự thực thi:
- button_approve (xb_job_costing_management, models/purchase_order.py:289)
- button_approve (hotfix_xb_job_costing_management_5, models/purchase_order.py:67)
- button_approve (xb_inter_company_sale_purchase, models/purchase_order.py:50)
- button_approve (xb_vendor_price_lock, models/purchase_order.py:8)
- button_approve (xb_purchase_backdate, models/purchase_order.py:14)
- button_approve (xb_purchase_landed_cost, models/purchase_order.py:128)
- button_approve (purchase_stock, models/purchase_order.py:112)
- button_approve (purchase, models/purchase_order.py:491)
- _approval_allowed (purchase, models/purchase_order.py:960)
- write (purchase, models/purchase.py:154)
- write (purchase_stock, models/purchase_order.py:86)
- _create_picking (xb_job_costing_management_manufacturer, models/purchase_order.py:7)
- _create_picking (purchase_stock, models/purchase_order.py:237)
- _add_supplier_to_product (xb_vendor_price_lock, models/purchase_order.py:8)
- create_if_not_exist_inter_company_sale_order (xb_inter_company_sale_purchase, models/purchase_order.py:50)
- _create_landed_cost_po (xb_purchase_landed_cost, models/purchase_order.py:128)
- schedule_activity_for_material_requisition (xb_job_costing_management, models/purchase_order.py:291)
- schedule_activity_for_material_requisition (hotfix_xb_job_costing_management_5, models/purchase_order.py:69)
Kích hoạt ngầm:
- depends: [?]
- constrains: [?]
- onchange: [?]
- inverse: [?]
- ondelete: [?]
Dữ liệu tạo/sửa/xóa:
- Trạng thái (state): Cập nhật thành 'purchase' hoặc 'done' tùy cấu hình khóa đơn hàng.
- Ngày phê duyệt (date_approve): Cập nhật từ `fields.Datetime.now()` hoặc từ `context`.
- Phiếu nhập kho (stock.picking): Tạo mới nếu chưa tồn tại.
- Đơn bán hàng liên công ty (sale.order): Tạo và xác nhận nếu thỏa mãn điều kiện cấu hình.
- Hoạt động (activity): Lập lịch cho yêu cầu vật tư với loại 'confirm'.
Tác động phụ:
- Chatter: Ghi nhận thông báo qua `message_post_with_source` khi cập nhật `requisition_id` hoặc `alternative_po_ids`.
- Email/Thông báo: Gửi thông báo hoạt động xác nhận cho yêu cầu vật tư.
- Hệ thống: Tạo phiếu nhập kho, tạo đơn bán hàng liên công ty, cập nhật nhà cung cấp vào sản phẩm.
Kiểm quyền trên đường đi:
- sudo bắt đầu ở bước: schedule_activity_for_material_requisition (dòng 291 và 69).
- Nhóm: [?]
- Lọc công ty: [?]
Điểm ra:
- Trả về: {} (dict rỗng)
Rủi ro giao dịch:
- Lỗi bị bắt không savepoint: [?]
- Commit: [?]
- Lỗi bị nuốt: [?]
- Tìm kiếm hay tạo trong vòng lặp: Có (vòng lặp `for order in self` và `for rec in self.sudo()` trong các hàm xử lý đơn hàng).

### Cancel

Điểm vào: Nút Cancel trên Đơn mua hàng
Chuỗi gọi theo thứ tự thực thi:
- button_cancel (Tùy chỉnh Xboss, models/purchase_order.py:295, xb_job_costing_management)
- button_cancel (Tùy chỉnh Xboss, models/purchase_order.py:73, hotfix_xb_job_costing_management_5)
- button_cancel (Tùy chỉnh Xboss, models/purchase_order.py:139, xb_purchase_landed_cost)
- button_cancel (Tùy chỉnh Xboss, models/purchase_order.py:13, xb_inter_company_sale_purchase)
- button_cancel (Chuẩn Odoo, models/purchase_order.py:40, sale_purchase)
- button_cancel (Chuẩn Odoo, models/purchase_order.py:117, purchase_stock)
- button_cancel (Chuẩn Odoo, models/purchase_order.py:516, purchase)
Kích hoạt ngầm:
- button_cancel: Không có ràng buộc (constraints), không có onchange, không có inverse, không có ondelete.
Dữ liệu tạo/sửa/xóa:
- Cập nhật trạng thái đơn hàng thành 'cancel'.
- Cập nhật trường mail_reminder_confirmed thành False.
- Xóa bỏ các liên kết đến các lệnh di chuyển (move_dest_ids) bằng cách gán giá trị (5, 0, 0).
- Xóa bỏ các dòng chi phí hạ tầng (Landed Costs) liên quan đến đơn hàng.
- Xóa bỏ các đơn hàng chi phí hạ tầng nếu không còn dòng sản phẩm.
- Hủy hoặc chuyển phương thức cung ứng (procure_method) của các lệnh di chuyển tùy thuộc vào cấu hình propagate_cancel.
- Hủy các lệnh nhận hàng (picking) có trạng thái khác 'cancel'.
Tác động phụ:
- Ghi chatter: message_post_with_source (khi có requisition_id), message_post (khi có inter_comp_sale_order_id).
- Gửi thông báo liên công ty: message_post cho đơn bán hàng liên quan.
- Lập lịch hoạt động: schedule_activity_for_material_requisition (gọi từ cả hai module xb_job_costing_management và hotfix_xb_job_costing_management_5).
- Ghi log: _log_decrease_ordered_quantity (nếu trạng thái là 'purchase' và có thay đổi số lượng dòng sản phẩm).
Kiểm quyền trên đường đi:
- sudo bắt đầu tại bước: button_cancel (sale_purchase) tại dòng 40.
- Nhóm quyền: Chưa xác định [?].
- Lọc công ty: Không có thông tin [?].
Điểm ra: Giá trị trả về của hàm button_cancel (thường là True hoặc không có giá trị trả về cụ thể).
Rủi ro giao dịch:
- Lỗi bị bắt không savepoint: Không có thông tin [?].
- Commit: Không có thông tin [?].
- Lỗi bị nuốt: Không có thông tin [?].
- Tìm kiếm hay tạo trong vòng lặp: Có thực hiện search và unlink trong hàm xử lý Landed Costs (xb_purchase_landed_cost).

### Confirm Order

Điểm vào: Nút Confirm Order trên Đơn mua hàng (purchase.order)
Chuỗi gọi theo thứ tự thực thi:
- button_confirm (xb_purchase_backdate, models/purchase_order.py:3)
- button_confirm (xb_inter_company_sale_purchase, models/purchase_order.py:31)
- button_confirm (xb_account_asset_tool, models/purchase_order.py:30)
- button_confirm (purchase_requisition, models/purchase.py:110)
- button_confirm (purchase, models/purchase_order.py:501)
- _validate_analytic_distribution (purchase, models/purchase_order.py: [?])
- _add_supplier_to_product (xb_vendor_price_lock, models/purchase_order.py:14)
- _approval_allowed (purchase, models/purchase_order.py:960)
- button_approve (hotfix_xb_job_costing_management_5, models/purchase_order.py:67)
- button_approve (xb_job_costing_management, models/purchase_order.py:289)
- write (purchase_stock, models/purchase_order.py:86)
- write (purchase_requisition, models/purchase.py:154)
- _add_supplier_to_product (purchase, models/purchase_order.py:542)
- button_confirm (xb_inter_company_sale_purchase, models/purchase_order.py:31) -> gọi tiếp:
  - create_if_not_exist_inter_company_sale_order (xb_inter_company_sale_purchase, models/purchase_order.py: [?])
  - action_confirm (xb_inter_company_sale_purchase, models/purchase_order.py: [?])
Kích hoạt ngầm:
- button_confirm (purchase_requisition): Có `env_ref` liên kết với `purchase_requisition.purchase_requisition_alternative_warning_form`
- write (purchase_requisition): Có `creates` tạo `purchase.order.group` và `side_effects` gọi `message_post_with_source`
- write (purchase_stock): Có `calls_methods` gọi `_log_decrease_ordered_quantity`
Dữ liệu tạo/sửa/xóa:
- Cập nhật `state` thành 'purchase' hoặc 'to approve'
- Cập nhật `seller_ids` trên `product_id` (nếu thỏa mãn điều kiện số lượng <= 10)
- Tạo/Cập nhật `purchase.order.group`
- Tạo/Xác nhận đơn bán hàng nội bộ (inter-company sale)
- Gửi thông báo/lập lịch hoạt động (schedule_activity_for_material_requisition)
- Hủy các đơn hàng khác trong cùng yêu cầu (button_cancel) nếu thuộc loại exclusive
Tác động phụ:
- Ghi chatter (message_post_with_source)
- Gửi thông báo cho đối tác (nếu chưa đăng ký nhận thông báo)
- Lập lịch hoạt động xác nhận cho yêu cầu vật tư (schedule_activity_for_material_requisition)
- Tạo đơn bán hàng nội bộ (inter-company sale)
Kiểm quyền trên đường đi:
- sudo bắt đầu tại: button_approve (hotfix_xb_job_costing_management_5, dòng 69) và button_approve (xb_job_costing_management, dòng 291)
- Nhóm quyền: xb_purchase_backdate.group_purchase_backdate (kiểm tra tại bước 1)
- Lọc công ty: Không có thông tin [?]
Điểm ra:
- Trả về True hoặc ir.actions.act_window (nếu có cảnh báo alternative PO)
Rủi ro giao dịch:
- Lỗi bị nuốt: `AccessError` trong `_add_supplier_to_product` (xb_vendor_price_lock) khi ghi `seller_ids`
- Lỗi không rõ: `create_if_not_exist_inter_company_sale_order` (không có xử lý lỗi trong code)
- Tìm kiếm/Tạo trong vòng lặp: `purchase.order.group` được tạo/xóa trong hàm `write` của `purchase_requisition` khi xử lý `alternative_po_ids`

### Create Bill

Điểm vào: Nút Tạo hóa đơn trên Đơn mua hàng
Chuỗi gọi theo thứ tự thực thi:
- action_create_invoice (xb_stock_picking_invoice, models/purchase_order.py:25)
- action_create_invoice (xb_purchase_receipt, models/purchase_order.py:24)
- action_create_invoice (purchase, models/purchase_order.py:576)
- _prepare_invoice (el_global_analytic_distribution, models/purchase_order.py:21)
- _prepare_invoice (cc1_frm, models/purchase_order.py:7)
- action_view_invoice (xb_inter_company_sale_purchase, models/purchase_order.py:143)
- action_view_invoice (purchase, models/purchase_order.py:674)
Kích hoạt ngầm:
- action_create_invoice (xb_purchase_receipt): Kiểm tra `create_receipt` và `create_invoice` từ context.
- action_create_invoice (xb_stock_picking_invoice): Ghi đè hoàn toàn (không gọi super), loại bỏ dòng sản phẩm thuộc `GOODS_TYPES`.
- _prepare_invoice (el_global_analytic_distribution): Gán `analytic_distribution` từ đơn hàng vào hóa đơn.
- _prepare_invoice (cc1_frm): Gán `ref` trống.
- action_view_invoice (xb_inter_company_sale_purchase): Chặn tạo hóa đơn cho đơn hàng tự động tạo bởi giao dịch liên công ty.
Dữ liệu tạo/sửa/xóa:
- Tạo mới: Bản ghi hóa đơn (account.move) dựa trên dữ liệu từ `_prepare_invoice` và các dòng sản phẩm có `qty_to_invoice > 0`.
- Lọc dữ liệu: Hệ thống lọc theo Công ty, Đối tác và Loại tiền tệ để nhóm tạo hàng loạt.
Tác động phụ:
- Không có
Kiểm quyền trên đường đi:
- Bắt đầu từ bước gọi `action_create_invoice`: [?]
- Nhóm quyền: [?]
- Lọc công ty: `order.with_company(order.company_id)` tại bước chuẩn bị dữ liệu.
Điểm ra:
- Trả về action hiển thị danh sách hóa đơn (action_view_invoice).
Rủi ro giao dịch:
- Lỗi bị nuốt: `action_create_invoice` (xb_stock_picking_invoice) ghi đè hoàn toàn không gọi `super`, nếu có logic bổ sung ở các lớp khác sẽ bị bỏ qua.
- Lỗi bị nuốt: `action_view_invoice` (xb_inter_company_sale_purchase) kiểm tra `auto_generated` nhưng không có cơ chế rollback nếu lỗi xảy ra sau khi dữ liệu đã được xử lý một phần.
- Tìm kiếm/Tạo trong vòng lặp: `action_create_invoice` thực hiện vòng lặp qua `self` và `order.order_line` để chuẩn bị dữ liệu trước khi tạo hàng loạt.

### update_analytic_distribution

Điểm vào: Nút Cập nhật phân bổ theo chiều phân tích trên Đơn mua hàng
Chuỗi gọi theo thứ tự thực thi:
- update_analytic_distribution (xb_purchase_analytic, models/purchase_order.py:8)
- apply_analytic_distribution_to_lines (el_global_analytic_distribution, models/purchase_order.py:18)
Kích hoạt ngầm: Không có
Dữ liệu tạo/sửa/xóa:
- Sửa trường analytic_distribution của các dòng sản phẩm (order_line) dựa trên giá trị analytic_distribution của đơn hàng (purchase.order)
Tác động phụ: Không có
Kiểm quyền trên đường đi:
- Không có sudo
- Không có lọc công ty
- Nhóm quyền: analytic accounting
Điểm ra: Không có giá trị trả về (hàm không trả về giá trị)
Rủi ro giao dịch:
- Lỗi bị nuốt: Không có
- Tìm kiếm hay tạo trong vòng lặp: Có (vòng lặp qua record trong self và vòng lặp qua order_line)
- Lỗi bị bắt không savepoint: Chưa xác định [models/purchase_order.py]
- Commit: Chưa xác định [models/purchase_order.py]

### Create Receipt

Điểm vào: Nút Create Receipt trên chứng từ Đơn mua hàng (purchase.order)
Chuỗi gọi theo thứ tự thực thi:
- button_receipt (xb_job_costing_management, models/purchase_order.py:301)
Kích hoạt ngầm:
- Không có
Dữ liệu tạo/sửa/xóa:
- Không có
Tác động phụ:
- Không có
Kiểm quyền trên đường đi:
- Không có (không có sudo, không có lọc công ty)
Điểm ra:
- action (ir.actions.act_window) với context chứa:
  - default_purchase_order_id: ID của đơn hàng hiện tại
  - default_picking_type_id: ID của loại phiếu nhập hiện tại
  - default_mode: all
  - default_schedule_date: thời gian hiện tại
Rủi ro giao dịch:
- Không có

### action_view_invoice

Điểm vào: Nút Xem hóa đơn trên Đơn mua hàng
Chuỗi gọi theo thứ tự thực thi:
- action_view_invoice (xb_inter_company_sale_purchase, models/purchase_order.py:143)
- action_view_invoice (purchase, models/purchase_order.py:674)
Kích hoạt ngầm: Không có
Dữ liệu tạo/sửa/xóa: Không có
Tác động phụ: Không có
Kiểm quyền trên đường đi: Không có
Điểm ra: action (ir.actions.act_window hoặc ir.actions.act_window_close)
Rủi ro giao dịch: Không có

### Create Bill from Receipts

Điểm vào: Nút Create Bill from Receipts trên Đơn mua hàng
Chuỗi gọi theo thứ tự thực thi:
- action_open_picking_invoice_wizard (xb_stock_picking_invoice, models/purchase_order.py:11)
- _check_orders (xb_stock_picking_invoice, models/purchase_order.py:14)
- _for_xml_id (odoo, models/ir_actions_act_window.py:...)
Kích hoạt ngầm:
- Không có
Dữ liệu tạo/sửa/xóa:
- default_invoice_side: purchase
- default_company_id: self.company_id.id
- default_partner_id: self.partner_id.commercial_partner_id.id
- default_purchase_ids: self.ids
Tác động phụ:
- Không có
Kiểm quyền trên đường đi:
- Không có (không có sudo, không có lọc công ty trong code)
Điểm ra:
- action (ir.actions.act_window)
Rủi ro giao dịch:
- Không có

### Inbound Bill (OCR)

Điểm vào: Nút Inbound Bill (OCR) trên Đơn mua hàng (purchase.order)
Chuỗi gọi theo thứ tự thực thi:
- action_open_ocr_wizard (xb_purchase_vendor_bill_ocr.models.purchase_order.py:59)
- _check_ai_configured (xb_purchase_vendor_bill_ocr.models.vendor.bill.ocr.request.py: [?])
- _for_xml_id (odoo.models.mixin.action.py: [?])
Kích hoạt ngầm:
- Không có (không có depends, constrains, onchange, inverse, ondelete)
Dữ liệu tạo/sửa/xóa:
- Không có
Tác động phụ:
- Không có
Kiểm quyền trên đường đi:
- Không có sudo
- Nhóm quyền: Không có dữ kiện [?]
- Lọc công ty: Không có dữ kiện [?]
Điểm ra:
- action (dict) chứa thông tin cửa sổ wizard với context {'default_purchase_order_id': self.id}
Rủi ro giao dịch:
- Không có dữ kiện [?]

### Create Subcontractor Contract

Điểm vào: Nút Create Subcontractor Contract trên Đơn mua hàng (purchase.order)
Chuỗi gọi theo thứ tự thực thi:
- action_create_subcontractor_contract (purchase_subcontractor_contract_odoo, models/subcontractor_contract.py:80)
- purchase.order.create (Odoo chuẩn)
Kích hoạt ngầm:
- Không có (không có depends, constrains, onchange, inverse, ondelete)
Dữ liệu tạo/sửa/xóa:
- Tạo mới bản ghi purchase.order với các giá trị:
  - partner_id: lấy từ partner_id của bản ghi hiện tại
  - is_sub_contract: True
  - origin: lấy từ name của bản ghi hiện tại
  - original_po_id: lấy từ id của bản ghi hiện tại
  - subcontractor_id: lấy từ subcontractor_id của bản ghi hiện tại
  - contract_project_id: lấy từ project_id của subcontractor_id
  - order_line: danh sách các dòng sản phẩm được copy từ bản ghi hiện tại (product_id, name, product_qty, product_uom, price_unit, job_cost_id, job_cost_line_id, taxes_id)
Tác động phụ:
- Không có
Kiểm quyền trên đường đi:
- Không có sudo (chạy với quyền người dùng hiện tại)
- Không có lọc công ty (không có domain filter trong code)
Điểm ra:
- Trả về action dictionary để mở view form của Đơn mua hàng mới tạo
Rủi ro giao dịch:
- Không có lỗi bị bắt không savepoint
- Không có commit/rollback thủ công
- Không có lỗi bị nuốt
- Không có tìm kiếm hay tạo trong vòng lặp (vòng lặp chỉ dùng để chuẩn bị dữ liệu cho hàm create)

### Create Amendment

Điểm vào: Nút Create Amendment trên model purchase.order
Chuỗi gọi theo thứ tự thực thi: action_create_amendment (xb_purchase_amendment, models/purchase_order.py:52)
Kích hoạt ngầm: [?]
Dữ liệu tạo/sửa/xóa: Tạo mới bản ghi purchase.amendment với các giá trị: order_id (id của purchase.order hiện tại), version_number (giá trị lớn nhất của các bản sửa đổi hiện có + 1), date_amendment (ngày hiện tại).
Tác động phụ: Không có
Kiểm quyền trên đường đi: Không có sudo, không có lọc công ty
Điểm ra: ir.actions.act_window (mở form của purchase.amendment mới tạo)
Rủi ro giao dịch: [?]

### action_view_workflow_request

Điểm vào: Nút Xem yêu cầu quy trình trên Đơn mua hàng
Chuỗi gọi theo thứ tự thực thi:
- action_view_workflow_request (xb_workflow_request, models/purchase_order.py:52)
Kích hoạt ngầm: Không có
Dữ liệu tạo/sửa/xóa: Không có
Tác động phụ: Không có
Kiểm quyền trên đường đi: Không có
Điểm ra: action (ir.actions.act_window)
Rủi ro giao dịch: Không có

### action_view_vendor_ipc

Điểm vào: Nút Xem thông tin thanh toán trung gian trên Đơn mua hàng
Chuỗi gọi theo thứ tự thực thi:
- action_view_vendor_ipc (purchase_subcontractor_contract_odoo, models/subcontractor_contract.py:65)
- _for_xml_id (odoo, models/ir.actions.py:...)
Kích hoạt ngầm: Không có
Dữ liệu tạo/sửa/xóa: Không có
Tác động phụ: Không có
Kiểm quyền trên đường đi: Không có
Điểm ra: Dictionary chứa thông tin action của cửa sổ hiển thị danh sách chứng từ thanh toán trung gian
Rủi ro giao dịch: Không có

### action_view_subcontractor_picking

Điểm vào: Nút Xem danh sách lô hàng gia công trên Đơn mua hàng
Chuỗi gọi theo thứ tự thực thi:
- action_view_subcontractor_picking (xb_job_costing_management, models/purchase_order.py:180)
- _get_action_view_subcontractor_picking (hotfix_jcs_uat1, models/purchase_order.py:7)
- _get_action_view_subcontractor_picking (xb_job_costing_management, models/purchase_order.py:183)
Kích hoạt ngầm: Không có
Dữ liệu tạo/sửa/xóa: Không có
Tác động phụ: Không có
Kiểm quyền trên đường đi: Không có
Điểm ra: Dictionary chứa action (xml_id: stock.action_picking_tree_all) với context và domain tùy chỉnh
Rủi ro giao dịch: Không có
