# Hồ sơ kỹ thuật: `sale.order`

Mô tả: Sales Order  
Loại: model  
Kế thừa: `portal.mixin`, `product.catalog.mixin`, `mail.thread`, `mail.activity.mixin`, `utm.mixin`, `analytic.mixin`, `global.analytic.distribution.mixin`, `subscription.mixin`  
Thuộc tính: _description=Sales Order, _order=date_order desc, id desc, _check_company_auto=True

## Số liệu

- Trường: 170 (Xboss 80, chuẩn bị sửa 2)
- Hàm: 283 (ghi đè hàm chuẩn 19, ghi đè không gọi super 1)
- Nút: 89 (Xboss 57); báo cáo 9; cron 2; record rule 4
- Phát hiện: {'Cao': 1, 'Trung bình': 23, 'Thấp': 22, 'Thông tin': 31}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hotfix_xb_mrp_betong | Tùy chỉnh Xboss | extend | models/sale_order.py:3 |
| sale | Chuẩn Odoo | define | models/sale_order.py:30 |
| sale | Chuẩn Odoo | extend | populate/sale_order.py:11 |
| machine_repair_management | Tùy chỉnh Xboss | extend | models/sale.py:5 |
| sale_customer_contract_odoo | Tùy chỉnh Xboss | extend | models/customer_contract.py:5 |
| sale_management | Chuẩn Odoo | extend | models/sale_order.py:12 |
| sale_purchase | Chuẩn Odoo | extend | models/sale_order.py:7 |
| sale_stock | Chuẩn Odoo | extend | models/sale_order.py:13 |
| xb_product_manufacturer | Tùy chỉnh Xboss | extend | models/sale_order.py:5 |
| xb_sale | Tùy chỉnh Xboss | extend | models/sale_order.py:13 |
| xb_sale_notes | Tùy chỉnh Xboss | extend | models/sale_order.py:11 |
| aspl_section_sub_total | Tùy chỉnh Xboss | extend | models/sale_order.py:14 |
| el_global_analytic_distribution | Tùy chỉnh Xboss | extend | models/sale_order.py:8 |
| gt_secondary_uom | Tùy chỉnh Xboss | extend | models/sale_order.py:6 |
| import_bridge_adv_axis | Tùy chỉnh Xboss | extend | models/sale_order.py:6 |
| odoo_contact_approval | Tùy chỉnh Xboss | extend | models/sale_order.py:25 |
| sale_blanket_order | Tùy chỉnh Xboss | extend | models/sale_orders.py:10 |
| sale_expense | Chuẩn Odoo | extend | models/sale_order.py:8 |
| sh_register_payment_so_po | Tùy chỉnh Xboss | extend | models/sale.py:5 |
| xb_inter_company_sale_purchase | Tùy chỉnh Xboss | extend | models/sale_order.py:5 |
| xb_sale_analytic | Tùy chỉnh Xboss | extend | models/sale_order.py:4 |
| xb_sale_backdate | Tùy chỉnh Xboss | extend | models/sale_order.py:4 |
| xb_sale_crm | Tùy chỉnh Xboss | extend | models/sale_order.py:6 |
| xb_sale_desc_short_link | Tùy chỉnh Xboss | extend | models/sale_order.py:4 |
| xb_sale_subscription | Tùy chỉnh Xboss | extend | models/sale_order.py:20 |
| xb_stock_picking_invoice | Tùy chỉnh Xboss | extend | models/sale_order.py:7 |
| account_invoice_pricelist_sale | Tùy chỉnh Xboss | extend | models/sale_order.py:6 |
| sale_project | Chuẩn Odoo | extend | models/sale_order.py:12 |
| xb_inter_company_sale_purchase_stock | Tùy chỉnh Xboss | extend | models/sale_order.py:5 |
| sale_timesheet | Chuẩn Odoo | extend | models/sale_order.py:11 |
| job_order_contract_lines | Tùy chỉnh Xboss | extend | models/sale_order.py:3 |
| sale_customer_contract_extend | Tùy chỉnh Xboss | extend | models/customer_contract.py:5 |
| xb_account_ipc | Tùy chỉnh Xboss | extend | models/sale_order.py:4 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/sale_order.py:10 |
| cc1_sale_report | Tùy chỉnh Xboss | extend | models/sale_order.py:3 |
| xb_inter_company_sale_purchase_contract | Tùy chỉnh Xboss | extend | models/sale_order.py:5 |
| xb_job_deliverable | Tùy chỉnh Xboss | extend | models/sale_order.py:6 |
| cc1_sale_order_type_trading | Tùy chỉnh Xboss | extend | models/sale_order.py:5 |
| deliverable_payment_plan | Tùy chỉnh Xboss | extend | models/payment_plan.py:56 |
| xb_sale_amendment | Tùy chỉnh Xboss | extend | models/sale_order.py:6 |
| xb_account_adjust | Tùy chỉnh Xboss | extend | models/sale_order.py:4 |
| cc1_joint_venture_agreement | Tùy chỉnh Xboss | extend | models/sale_order.py:4 |
| xb_account_aggregated_tax | Tùy chỉnh Xboss | extend | models/sale_order.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Category Note | `category_note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | hotfix_xb_mrp_betong:6 | - |
| Order Reference | `name` | Char | Chuẩn Odoo | True | False | lambda self: _('New') | - | - | sale:51 | - |
| - | `company_id` | Many2one | Chuẩn Odoo | True | - | lambda self: self.env.company | - | res.company | sale:57 | - |
| Customer | `partner_id` | Many2one | Chuẩn bị ghi đè | True | True | - | - | res.partner | sale:61 | odoo_contact_approval |
| Status | `state` | Selection | Chuẩn Odoo | - | True | draft | - | `SALE_ORDER_STATE` | sale:67 | - |
| - | `locked` | Boolean | Chuẩn Odoo | - | - | False | - | - | sale:74 | - |
| Customer Reference | `client_order_ref` | Char | Chuẩn Odoo | - | - | - | - | - | sale:76 | - |
| Delivery Date | `commitment_date` | Datetime | Chuẩn Odoo | - | - | - | - | - | sale:79 | - |
| Order Date | `date_order` | Datetime | Chuẩn Odoo | True | - | fields.Datetime.now | - | - | sale:84 | - |
| Source Document | `origin` | Char | Chuẩn Odoo | - | - | - | - | - | sale:89 | - |
| Payment Ref. | `reference` | Char | Chuẩn Odoo | - | - | - | - | - | sale:92 | - |
| Online signature | `require_signature` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_require_signature` (lưu) | - | sale:97 | - |
| Online payment | `require_payment` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_require_payment` (lưu) | - | sale:102 | - |
| Prepayment percentage | `prepayment_percent` | Float | Chuẩn Odoo | - | False | - | compute `_compute_prepayment_percent` (lưu) | - | sale:107 | - |
| Signature | `signature` | Image | Chuẩn Odoo | - | - | - | - | - | sale:113 | - |
| Signed By | `signed_by` | Char | Chuẩn Odoo | - | - | - | - | - | sale:116 | - |
| Signed On | `signed_on` | Datetime | Chuẩn Odoo | - | - | - | - | - | sale:118 | - |
| Expiration | `validity_date` | Date | Chuẩn Odoo | - | False | - | compute `_compute_validity_date` (lưu) | - | sale:121 | - |
| Invoicing Journal | `journal_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_journal_id` (lưu) | account.journal | sale:125 | - |
| Terms and conditions | `note` | Html | Chuẩn Odoo | - | False | - | compute `_compute_note` (lưu) | - | sale:133 | - |
| Invoice Address | `partner_invoice_id` | Many2one | Chuẩn Odoo | True | False | - | compute `_compute_partner_invoice_id` (lưu) | res.partner | sale:138 | - |
| Delivery Address | `partner_shipping_id` | Many2one | Chuẩn Odoo | True | False | - | compute `_compute_partner_shipping_id` (lưu) | res.partner | sale:145 | - |
| Fiscal Position | `fiscal_position_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_fiscal_position_id` (lưu) | account.fiscal.position | sale:153 | - |
| Payment Terms | `payment_term_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_payment_term_id` (lưu) | account.payment.term | sale:161 | - |
| Pricelist | `pricelist_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_pricelist_id` (lưu) | product.pricelist | sale:167 | - |
| - | `currency_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_currency_id` (lưu) | res.currency | sale:175 | - |
| Currency Rate | `currency_rate` | Float | Chuẩn Odoo | - | - | - | compute `_compute_currency_rate` (lưu) | - | sale:182 | - |
| Salesperson | `user_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_user_id` (lưu) | res.users | sale:187 | - |
| Sales Team | `team_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_team_id` (lưu) | crm.team | sale:196 | - |
| Order Lines | `order_line` | One2many | Chuẩn Odoo | - | - | - | - | sale.order.line | sale:206 | - |
| Untaxed Amount | `amount_untaxed` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_amounts` (lưu) | - | sale:212 | - |
| Taxes | `amount_tax` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_amounts` (lưu) | - | sale:213 | - |
| Total | `amount_total` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_amounts` (lưu) | - | sale:214 | - |
| Amount to invoice | `amount_to_invoice` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_amount_to_invoice` (lưu) | - | sale:215 | - |
| Already invoiced | `amount_invoiced` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_amount_invoiced` | - | sale:216 | - |
| Invoice Count | `invoice_count` | Integer | Chuẩn Odoo | - | - | - | compute `_get_invoiced` | - | sale:222 | - |
| Invoices | `invoice_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_get_invoiced` | account.move | sale:223 | - |
| Invoice Status | `invoice_status` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_invoice_status` (lưu) | `INVOICE_STATUS` | sale:229 | - |
| Transactions | `transaction_ids` | Many2many | Chuẩn Odoo | - | True | - | - | payment.transaction | sale:236 | - |
| Authorized Transactions | `authorized_transaction_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_authorized_transaction_ids` | payment.transaction | sale:241 | - |
| - | `amount_paid` | Float | Chuẩn Odoo | - | - | - | compute `_compute_amount_paid` | - | sale:247 | - |
| - | `campaign_id` | Many2one | Chuẩn Odoo | - | - | - | - | - | sale:250 | - |
| - | `medium_id` | Many2one | Chuẩn Odoo | - | - | - | - | - | sale:251 | - |
| - | `source_id` | Many2one | Chuẩn Odoo | - | - | - | - | - | sale:252 | - |
| Analytic Account | `analytic_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.analytic.account | sale:255 | - |
| Tags | `tag_ids` | Many2many | Chuẩn Odoo | - | - | - | - | crm.tag | sale:260 | - |
| Amount Before Discount | `amount_undiscounted` | Float | Chuẩn Odoo | - | - | - | compute `_compute_amount_undiscounted` | - | sale:266 | - |
| Country code | `country_code` | Char | Chuẩn Odoo | - | - | - | related `company_id.account_fiscal_country_id.code` | - | sale:269 | - |
| Expected Date | `expected_date` | Datetime | Chuẩn Odoo | - | - | - | compute `_compute_expected_date` | - | sale:270 | sale_stock |
| Is Expired | `is_expired` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_expired` | - | sale:274 | - |
| - | `partner_credit_warning` | Text | Chuẩn Odoo | - | - | - | compute `_compute_partner_credit_warning` | - | sale:275 | - |
| - | `tax_calculation_rounding_method` | Selection | Chuẩn Odoo | - | - | - | related `company_id.tax_calculation_rounding_method` | - | sale:277 | - |
| - | `tax_country_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_tax_country_id` | res.country | sale:280 | - |
| - | `tax_totals` | Binary | Chuẩn bị ghi đè | - | - | - | compute `_compute_tax_totals` | - | sale:285 | xb_account_aggregated_tax |
| - | `terms_type` | Selection | Chuẩn Odoo | - | - | - | related `company_id.terms_type` | - | sale:286 | - |
| Type Name | `type_name` | Char | Chuẩn Odoo | - | - | - | compute `_compute_type_name` | - | sale:287 | - |
| Has Fiscal Position Changed | `show_update_fpos` | Boolean | Chuẩn Odoo | - | - | - | - | - | sale:291 | - |
| - | `has_active_pricelist` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_has_active_pricelist` | - | sale:293 | - |
| Has Pricelist Changed | `show_update_pricelist` | Boolean | Chuẩn Odoo | - | - | - | - | - | sale:295 | - |
| Task | `task_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | machine_repair_management:8 | job_order_contract_lines |
| Project Description | `narration` | Text | Tùy chỉnh Xboss | - | - | - | - | - | sale_customer_contract_odoo:8 | - |
| Start Date | `contract_start_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | sale_customer_contract_odoo:11 | - |
| End Date | `contract_end_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | sale_customer_contract_odoo:14 | - |
| Contract Reference Number | `contract_ref_no` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sale_customer_contract_odoo:17 | - |
| Is Customer Contract | `is_customer_contract` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | sale_customer_contract_odoo:20 | - |
| Advance Payment Amount | `advance_payment_amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | sale_customer_contract_odoo:24 | - |
| Advance Payment Percentage | `advance_pay_percentage` | Float | Tùy chỉnh Xboss | - | - | - | - | - | sale_customer_contract_odoo:27 | - |
| Advance Payment Link | `advance_payment_link` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.payment | sale_customer_contract_odoo:30 | - |
| Advance Payment Deduction Terms | `deduct_terms` | Selection | Tùy chỉnh Xboss | - | - | - | - | `first` = Deduct from First Payment; `perc_wise` = Deduct Gradually % wise from Each Payment; `last` = Deduct from Last Payment; `any` = Deduct with any Payment | sale_customer_contract_odoo:34 | - |
| Penalty Amount | `penalty_amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | sale_customer_contract_odoo:41 | - |
| Customer Contract Project | `contract_project_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.project | sale_customer_contract_odoo:44 | - |
| Custom Product Type Check | `custom_product_type_check` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_custom_product_type_check` (lưu) | - | sale_customer_contract_odoo:48 | - |
| Warning Message | `warn_msg` | Text | Tùy chỉnh Xboss | - | True | - | - | - | sale_customer_contract_odoo:53 | - |
| Advance Payment deduction Percentage | `advance_deduct_percentage` | Float | Tùy chỉnh Xboss | - | - | - | - | - | sale_customer_contract_odoo:57 | - |
| Quotation Template | `sale_order_template_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_sale_order_template_id` (lưu) | sale.order.template | sale_management:15 | - |
| Optional Products Lines | `sale_order_option_ids` | One2many | Chuẩn Odoo | - | - | - | - | sale.order.option | sale_management:21 | - |
| Number of Purchase Order Generated | `purchase_order_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_purchase_order_count` | - | sale_purchase:10 | - |
| Incoterm | `incoterm` | Many2one | Chuẩn Odoo | - | - | - | - | account.incoterms | sale_stock:16 | - |
| Incoterm Location | `incoterm_location` | Char | Chuẩn Odoo | - | - | - | - | - | sale_stock:19 | - |
| Shipping Policy | `picking_policy` | Selection | Chuẩn Odoo | True | - | direct | - | `direct` = As soon as possible; `one` = When all products are ready | sale_stock:20 | - |
| Warehouse | `warehouse_id` | Many2one | Chuẩn Odoo | True | False | - | compute `_compute_warehouse_id` (lưu) | stock.warehouse | sale_stock:26 | - |
| Transfers | `picking_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.picking | sale_stock:30 | - |
| Delivery Orders | `delivery_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_picking_ids` | - | sale_stock:31 | - |
| Delivery Status | `delivery_status` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_delivery_status` (lưu) | `pending` = Not Delivered; `started` = Started; `partial` = Partially Delivered; `full` = Fully Delivered | sale_stock:32 | - |
| Procurement Group | `procurement_group_id` | Many2one | Chuẩn Odoo | - | - | - | - | procurement.group | sale_stock:38 | - |
| Effective Date | `effective_date` | Datetime | Chuẩn Odoo | - | - | - | compute `_compute_effective_date` (lưu) | - | sale_stock:39 | - |
| JSON data for the popover widget | `json_popover` | Char | Chuẩn Odoo | - | - | - | compute `_compute_json_popover` | - | sale_stock:44 | - |
| Has late picking | `show_json_popover` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_json_popover` | - | sale_stock:45 | - |
| - | `display_manufacturer` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_manufacturer` | - | xb_product_manufacturer:8 | - |
| Days To Confirm | `days_to_confirm` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_days_to_confirm` (lưu) | - | xb_sale:16 | - |
| Has Discount | `has_discount` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_has_discount` | - | xb_sale:18 | - |
| Amount Invoice Paid | `amount_invoice_paid` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount_invoice_paid` (lưu) | - | xb_sale:19 | - |
| Amount Residual | `amount_residual` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount_residual` (lưu) | - | xb_sale:20 | - |
| Display Product Packaging | `display_product_packaging` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_product_packaging` | - | xb_sale:21 | - |
| - | `is_required_journal` | Boolean | Tùy chỉnh Xboss | - | - | - | related `company_id.is_required_journal` | - | xb_sale:22 | - |
| Quotation Notes | `quotation_note_ids` | One2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_quotation_note_ids` (lưu) | sale.order.note | xb_sale_notes:14 | - |
| Sections | `section_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_section_ids` | sale.order.line | aspl_section_sub_total:17 | - |
| Analytic Distribution | `analytic_distribution` | Json | Tùy chỉnh Xboss | - | - | - | - | - | el_global_analytic_distribution:12 | - |
| - | `display_secondary_uom` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_secondary_uom` | - | gt_secondary_uom:9 | - |
| Additional Detail ID | `sale_add_details_id` | One2many | Tùy chỉnh Xboss | - | - | - | - | sale.additional.detail | import_bridge_adv_axis:9 | - |
| Origin blanket order | `blanket_order_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_line.blanket_order_line.order_id` | sale.blanket.order | sale_blanket_order:13 | - |
| Expenses | `expense_ids` | One2many | Chuẩn Odoo | - | True | - | - | hr.expense | sale_expense:11 | - |
| # of Expenses | `expense_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_expense_count` | - | sale_expense:12 | - |
| - | `sh_account_payment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.payment | sh_register_payment_so_po:15 | - |
| Residual amount | `sh_amount_resisual` | Float | Tùy chỉnh Xboss | - | True | - | compute `_get_amount_residual` | - | sh_register_payment_so_po:16 | - |
| Auto Generated Sales Order | `auto_generated` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_inter_company_sale_purchase:8 | - |
| Inter-Company Purchase Order | `inter_comp_purchase_order_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | purchase.order | xb_inter_company_sale_purchase:9 | - |
| Monthly Recurring Revenue | `mrr` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_mrr` (lưu) | - | xb_sale_subscription:24 | - |
| MRR Order Log | `mrr_order_log` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_actual_sale_order_log_ids` | - | xb_sale_subscription:25 | - |
| Is Upselling | `is_upselling` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_sale_subscription:26 | - |
| Original Subscription | `origin_subscription_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | sale.order | xb_sale_subscription:27 | - |
| Original Subscription Child | `origin_subscription_child_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | sale.order | xb_sale_subscription:28 | - |
| Parent Subscription | `subscription_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | sale.order | xb_sale_subscription:29 | - |
| Child Subscriptions | `subscription_child_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | sale.order | xb_sale_subscription:30 | - |
| Subscription History Count | `subscription_history_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_subscription_history_count` | - | xb_sale_subscription:31 | - |
| Last Invoice Date | `last_invoice_date` | Datetime | Tùy chỉnh Xboss | - | - | False | compute `_compute_last_invoice_date` (lưu) | - | xb_sale_subscription:32 | - |
| Payment Due Date | `payment_due_date` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_payment_due_date` (lưu) | - | xb_sale_subscription:33 | - |
| Date To Close | `date_to_close` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_date_to_close` (lưu) | - | xb_sale_subscription:36 | - |
| Auto Renewal | `auto_renew` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_sale_subscription:41 | - |
| Mrr Logs | `mrr_log_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | sale.order.log | xb_sale_subscription:42 | - |
| - | `actual_sale_order_log_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_actual_sale_order_log_ids` | sale.order.log | xb_sale_subscription:43 | - |
| Closing Reasons | `close_reason_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | subscription.closing.reason | xb_sale_subscription:44 | - |
| Closing Note | `close_note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_sale_subscription:46 | - |
| Closing Date | `close_date` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | xb_sale_subscription:47 | - |
| - | `subscr_date_start` | Datetime | Tùy chỉnh Xboss | - | True | - | - | - | xb_sale_subscription:48 | - |
| Subscription Invoices | `subscr_invoice_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_subscr_invoice_ids` | account.move | xb_sale_subscription:49 | - |
| Subscription Invoice Count | `subscr_invoice_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_subscr_invoice_ids` | - | xb_sale_subscription:51 | - |
| Amount To Pay | `amount_to_pay` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount_to_pay` | - | xb_sale_subscription:53 | - |
| - | `is_subscription` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_sale_subscription:57 | - |
| - | `recurrence_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | - | xb_sale_subscription:58 | - |
| - | `number_of_period` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_sale_subscription:59 | - |
| - | `next_invoice_date` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_next_invoice_date` (lưu) | - | xb_sale_subscription:60 | - |
| Subscription Type | `subscription_type` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_subscription_type` | `original` = Original; `renewal` = Renewal; `upsell` = Upsell | xb_sale_subscription:61 | - |
| Tasks associated to this sale | `tasks_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_tasks_ids` | project.task | sale_project:15 | - |
| Tasks | `tasks_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_tasks_ids` | - | sale_project:16 | - |
| Display project | `visible_project` | Boolean | Chuẩn Odoo | - | True | - | compute `_compute_visible_project` | - | sale_project:18 | - |
| Project | `project_id` | Many2one | Chuẩn Odoo | - | - | - | - | project.project | sale_project:19 | sale_timesheet |
| Projects | `project_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_project_ids` | project.project | sale_project:21 | - |
| Number of Projects | `project_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_project_ids` | - | sale_project:22 | - |
| - | `milestone_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_milestone_count` | - | sale_project:23 | - |
| - | `is_product_milestone` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_product_milestone` | - | sale_project:24 | - |
| - | `show_create_project_button` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_project_and_task_button` | - | sale_project:25 | - |
| - | `show_project_button` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_project_and_task_button` | - | sale_project:26 | - |
| - | `show_task_button` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_project_and_task_button` | - | sale_project:27 | - |
| Timesheet activities | `timesheet_count` | Float | Chuẩn Odoo | - | - | - | compute `_compute_timesheet_count` | - | sale_timesheet:14 | - |
| - | `timesheet_encode_uom_id` | Many2one | Chuẩn Odoo | - | - | - | related `company_id.timesheet_encode_uom_id` | uom.uom | sale_timesheet:18 | - |
| Timesheet Total Duration | `timesheet_total_duration` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_timesheet_total_duration` | - | sale_timesheet:19 | - |
| - | `show_hours_recorded_button` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_hours_recorded_button` | - | sale_timesheet:22 | - |
| Retentions | `retention_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | sale.order.retention | xb_account_ipc:7 | - |
| IPC | `ipc_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | construction.ipc | xb_account_ipc:8 | - |
| Advance Tracking | `advance_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | sale.order.advance.line | xb_account_ipc:9 | - |
| Type | `contract_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sale.order.type | xb_job_costing_management:13 | - |
| Construction Item | `construction_item` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:15 | - |
| Construction Package | `construction_package` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:16 | - |
| Job Costing Count | `job_costing_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_job_costing_count` | - | xb_job_costing_management:18 | - |
| Contract Details | `contract_detail_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | contract.detail | xb_job_costing_management:19 | - |
| Job Costing PO Count | `job_costing_po_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_job_costing_po_count` | - | xb_job_costing_management:21 | - |
| IPC Count | `ipc_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_ipc_count` | - | xb_job_costing_management:22 | - |
| Appendices Count | `appendices_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_appendices_count` | - | xb_job_costing_management:23 | - |
| - | `contract_order_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `contract_type_id.order_type` | - | cc1_sale_order_type_trading:9 | - |
| S-Curve Plans | `deliverable_plan_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | deliverable.payment.plan | deliverable_payment_plan:59 | - |
| Amendment | `amendment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | sale.amendment | xb_sale_amendment:12 | - |
| Amendment Count | `amendment_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_amendment_count` | - | xb_sale_amendment:17 | - |
| Has Amendment | `has_amendment` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_amendment_count` | - | xb_sale_amendment:21 | - |
| Current Version | `current_version` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_current_version` | - | xb_sale_amendment:25 | - |
| Is Joint Venture Agreement ? | `is_joint_venture_agreement` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_joint_venture_agreement` (lưu) | - | cc1_joint_venture_agreement:7 | - |
| Joint Venture Advance Payments | `joint_venture_move_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.move | cc1_joint_venture_agreement:9 | - |
| Joint Venture Advance Payment Count | `joint_venture_move_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_joint_venture_move_count` | - | cc1_joint_venture_agreement:10 | - |
| Sale Aggregated Tax Lines | `sale_aggregated_tax_line_ids` | One2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_sale_aggregated_tax_line_ids` (lưu) | sale.aggregated.tax.line | xb_account_aggregated_tax:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `actual_sale_order_log_ids` | compute | ['subscription_id', 'subscription_id.mrr_log_ids', 'origin_subscription_id.mrr_log_ids', 'mrr_log_ids', 'mrr_log_ids.mrr'] | xb_sale_subscription |
| `advance_payment_amount` | onchange | ['advance_pay_percentage'] | sale_customer_contract_odoo _onchange_advance_pay_percentage |
| `advance_payment_method` | button_context | 'percentage' | sale %(sale.action_view_sale_advance_payment_inv)d |
| `advance_payment_method` | button_context | 'percentage' | xb_job_costing_management %(sale.action_view_sale_advance_payment_inv)d |
| `amendment_count` | compute | ['amendment_ids'] | xb_sale_amendment |
| `amount_invoice_paid` | compute | ['transaction_ids', 'transaction_ids.state', 'order_line', 'order_line.amount_paid'] | xb_sale |
| `amount_invoiced` | compute | ['amount_total', 'amount_to_invoice'] | sale |
| `amount_paid` | compute | ['transaction_ids'] | sale |
| `amount_residual` | compute | ['amount_invoice_paid', 'amount_total'] | xb_sale |
| `amount_tax` | compute | ['order_line.price_subtotal', 'order_line.price_tax', 'order_line.price_total', 'order_line.price_subtotal', 'order_line.price_tax', 'order_line.price_total'] | xb_account_adjust |
| `amount_to_invoice` | compute | ['invoice_ids.state', 'currency_id', 'amount_total'] | sale |
| `amount_to_pay` | compute | ['state', 'amount_total', 'order_line', 'order_line.qty_to_invoice', 'order_line.price_subtotal', 'order_line.price_tax'] | xb_sale_subscription |
| `amount_total` | compute | ['order_line.price_subtotal', 'order_line.price_tax', 'order_line.price_total', 'order_line.price_subtotal', 'order_line.price_tax', 'order_line.price_total'] | xb_account_adjust |
| `amount_undiscounted` | compute | - | sale |
| `amount_untaxed` | compute | ['order_line.price_subtotal', 'order_line.price_tax', 'order_line.price_total', 'order_line.price_subtotal', 'order_line.price_tax', 'order_line.price_total'] | xb_account_adjust |
| `analytic_account_id` | onchange | ['contract_project_id'] | sale_customer_contract_odoo _onchange_contract_project_id |
| `analytic_account_id` | onchange | ['project_id'] | sale_project _onchange_project_id |
| `appendices_count` | compute | - | xb_job_costing_management |
| `authorized_transaction_ids` | compute | ['transaction_ids'] | sale |
| `auto_renew` | field_default | True | xb_sale_subscription |
| `blanket_order_id` | related | order_line.blanket_order_line.order_id | - |
| `company_id` | field_default | lambda self: self.env.company | sale |
| `contract_order_type` | related | contract_type_id.order_type | - |
| `country_code` | related | company_id.account_fiscal_country_id.code | - |
| `currency_id` | compute | ['pricelist_id', 'company_id'] | sale |
| `currency_rate` | compute | ['currency_id', 'date_order', 'company_id'] | sale |
| `current_version` | compute | ['amendment_ids.version_number', 'amendment_ids.state'] | xb_sale_amendment |
| `custom_product_type_check` | compute | ['order_line.product_template_id.detailed_type'] | sale_customer_contract_odoo |
| `customer_id` | button_context | partner_id | sale_customer_contract_odoo %(action_sale_customer_ipc_wizard)d |
| `customer_id` | button_context | partner_id | xb_job_costing_management %(sale_customer_contract_odoo.action_sale_customer_ipc_wizard)d |
| `date_order` | field_default | fields.Datetime.now | sale |
| `date_to_close` | compute | ['is_subscription', 'state', 'subscr_date_end', 'payment_due_date', 'subscription_child_ids.payment_due_date'] | xb_sale_subscription |
| `days_to_confirm` | compute | ['date_order', 'create_date'] | xb_sale |
| `delivery_count` | compute | ['picking_ids'] | sale_stock |
| `delivery_status` | compute | ['picking_ids', 'picking_ids.state'] | sale_stock |
| `display_manufacturer` | compute | ['order_line', 'order_line.product_id'] | xb_product_manufacturer |
| `display_product_packaging` | compute | ['order_line', 'order_line.product_id'] | xb_sale |
| `display_secondary_uom` | compute | ['order_line', 'order_line.product_id'] | gt_secondary_uom |
| `effective_date` | compute | ['picking_ids.date_done'] | sale_stock |
| `expected_date` | compute | ['order_line.customer_lead', 'date_order', 'state', 'picking_policy'] | sale_stock |
| `expense_count` | compute | ['expense_ids'] | sale_expense |
| `fiscal_position_id` | compute | ['partner_shipping_id', 'partner_id', 'company_id'] | sale |
| `has_active_pricelist` | compute | ['company_id'] | sale |
| `has_amendment` | compute | ['amendment_ids'] | xb_sale_amendment |
| `has_discount` | compute | ['order_line.discount'] | xb_sale |
| `invoice_count` | compute | ['order_line.invoice_lines'] | sale |
| `invoice_ids` | compute | ['order_line.invoice_lines'] | sale |
| `invoice_status` | compute | ['state', 'order_line.invoice_status'] | sale |
| `ipc_count` | compute | ['ipc_ids'] | xb_job_costing_management |
| `is_customer_contract` | field_default | - | sale_customer_contract_odoo |
| `is_customer_contract` | action_context | True | sale_customer_contract_odoo action_customer_contract_sale |
| `is_expired` | compute | - | sale |
| `is_joint_venture_agreement` | compute | ['contract_type_id', 'contract_type_id.order_type'] | cc1_joint_venture_agreement |
| `is_product_milestone` | compute | - | sale_project |
| `is_required_journal` | related | company_id.is_required_journal | - |
| `is_subscription` | action_context | 1 | xb_sale_subscription sale_subscription_action |
| `job_costing_count` | compute | ['name'] | xb_job_costing_management |
| `job_costing_po_count` | compute | - | xb_job_costing_management |
| `joint_venture_move_count` | compute | - | cc1_joint_venture_agreement |
| `journal_id` | compute | ['sale_order_template_id'] | sale_management |
| `json_popover` | compute | - | sale_stock |
| `last_invoice_date` | field_default | - | xb_sale_subscription |
| `last_invoice_date` | compute | ['order_line.invoice_lines'] | xb_sale_subscription |
| `locked` | field_default | - | sale |
| `milestone_count` | compute | - | sale_project |
| `mrr` | compute | ['order_line', 'order_line.mrr'] | xb_sale_subscription |
| `mrr_order_log` | compute | ['subscription_id', 'subscription_id.mrr_log_ids', 'origin_subscription_id.mrr_log_ids', 'mrr_log_ids', 'mrr_log_ids.mrr'] | xb_sale_subscription |
| `name` | field_default | lambda self: _('New') | sale |
| `name` | create_override | - | sale |
| `name` | create_override | - | sale_customer_contract_odoo |
| `next_invoice_date` | compute | ['subscr_date_end', 'state'] | xb_sale_subscription |
| `note` | compute | ['partner_id', 'partner_id', 'sale_order_template_id'] | sale_management |
| `order_line` | onchange | ['sale_order_template_id'] | sale_management _onchange_sale_order_template_id |
| `partner_credit_warning` | compute | ['company_id', 'partner_id', 'amount_total'] | sale |
| `partner_id` | action_context | active_id | sale act_res_partner_2_sale_order |
| `partner_id` | onchange | ['partner_id'] | sale _onchange_partner_id_warning |
| `partner_invoice_id` | compute | ['partner_id'] | sale |
| `partner_shipping_id` | compute | ['partner_id'] | sale |
| `payment_due_date` | compute | ['is_subscription', 'state', 'payment_term_id', 'next_invoice_date', 'invoice_status', 'order_line.invoice_lines.move_id.state', 'order_line.invoice_lines.move_id.payment_state'] | xb_sale_subscription |
| `payment_term_id` | compute | ['partner_id', 'is_subscription'] | xb_sale_subscription |
| `picking_policy` | field_default | direct | sale_stock |
| `prepayment_percent` | compute | ['require_payment', 'sale_order_template_id'] | sale_management |
| `pricelist_id` | compute | ['partner_id', 'company_id'] | sale |
| `project_count` | compute | ['order_line.product_id', 'order_line.project_id'] | sale_project |
| `project_id` | button_context | contract_project_id | sale_customer_contract_odoo %(action_sale_customer_ipc_wizard)d |
| `project_id` | button_context | contract_project_id | xb_job_costing_management %(sale_customer_contract_odoo.action_sale_customer_ipc_wizard)d |
| `project_ids` | compute | ['order_line.product_id', 'order_line.project_id'] | sale_project |
| `purchase_order_count` | compute | ['order_line.purchase_line_ids.order_id'] | sale_purchase |
| `quotation_note_ids` | compute | ['state'] | xb_sale_notes |
| `require_payment` | onchange | ['prepayment_percent'] | sale _onchange_prepayment_percent |
| `require_payment` | compute | ['company_id', 'sale_order_template_id'] | sale_management |
| `require_signature` | compute | ['company_id', 'sale_order_template_id'] | sale_management |
| `sale_aggregated_tax_line_ids` | compute | ['order_line', 'order_line.tax_id', 'order_line.price_unit', 'order_line.product_uom_qty', 'order_line.product_id', 'currency_id'] | xb_account_aggregated_tax |
| `sale_order_id` | button_context | active_id | sale_customer_contract_odoo %(action_sale_customer_ipc_wizard)d |
| `sale_order_id` | button_context | active_id | xb_job_costing_management %(sale_customer_contract_odoo.action_sale_customer_ipc_wizard)d |
| `sale_order_option_ids` | onchange | ['sale_order_template_id'] | sale_management _onchange_sale_order_template_id |
| `sale_order_template_id` | compute | - | sale_management |
| `section_ids` | compute | ['order_line'] | aspl_section_sub_total |
| `sh_amount_resisual` | compute | - | sh_register_payment_so_po |
| `show_create_project_button` | compute | - | sale_project |
| `show_hours_recorded_button` | compute | - | sale_timesheet |
| `show_json_popover` | compute | - | sale_stock |
| `show_project_button` | compute | - | sale_project |
| `show_task_button` | compute | - | sale_project |
| `show_update_fpos` | onchange | ['fiscal_position_id'] | sale _onchange_fpos_id_show_update_fpos |
| `show_update_pricelist` | onchange | ['company_id'] | sale _onchange_company_id_warning |
| `show_update_pricelist` | onchange | ['pricelist_id'] | sale _onchange_pricelist_id_show_update_prices |
| `state` | field_default | draft | sale |
| `subscr_invoice_count` | compute | ['origin_subscription_id.origin_subscription_child_ids.order_line.invoice_lines', 'origin_subscription_child_ids.order_line.invoice_lines', 'order_line.invoice_lines'] | xb_sale_subscription |
| `subscr_invoice_ids` | compute | ['origin_subscription_id.origin_subscription_child_ids.order_line.invoice_lines', 'origin_subscription_child_ids.order_line.invoice_lines', 'order_line.invoice_lines'] | xb_sale_subscription |
| `subscription_history_count` | compute | ['subscription_child_ids', 'origin_subscription_child_ids', 'origin_subscription_id.origin_subscription_child_ids'] | xb_sale_subscription |
| `subscription_type` | compute | ['is_subscription', 'is_renew', 'is_upselling'] | xb_sale_subscription |
| `tasks_count` | compute | ['order_line.product_id.project_id'] | sale_project |
| `tasks_ids` | compute | ['order_line.product_id.project_id'] | sale_project |
| `tax_calculation_rounding_method` | related | company_id.tax_calculation_rounding_method | - |
| `tax_country_id` | compute | ['company_id', 'fiscal_position_id'] | sale |
| `tax_totals` | compute | ['lang', 'order_line.tax_id', 'order_line.price_unit', 'amount_total', 'amount_untaxed', 'currency_id', 'lang', 'order_line.tax_id', 'order_line.price_unit', 'amount_total', 'amount_untaxed', 'currenc | xb_account_aggregated_tax |
| `team_id` | action_context | active_id | sale action_quotations_salesteams |
| `team_id` | action_context | active_id | sale action_quotation_form |
| `team_id` | action_context | active_id | sale action_orders_salesteams |
| `team_id` | action_context | active_id | sale action_orders_to_invoice_salesteams |
| `team_id` | compute | ['partner_id', 'user_id'] | sale |
| `terms_type` | related | company_id.terms_type | - |
| `timesheet_count` | compute | - | sale_timesheet |
| `timesheet_encode_uom_id` | related | company_id.timesheet_encode_uom_id | - |
| `timesheet_total_duration` | compute | ['company_id.project_time_mode_id', 'company_id.timesheet_encode_uom_id', 'order_line.timesheet_ids'] | sale_timesheet |
| `type_name` | compute | ['state', 'is_subscription'] | xb_sale_subscription |
| `user_id` | action_context | uid | sale action_quotation_form |
| `user_id` | compute | ['partner_id'] | sale |
| `validity_date` | compute | ['company_id', 'sale_order_template_id'] | sale_management |
| `visible_project` | compute | ['order_line.product_id.service_tracking'] | sale_project |
| `warehouse_id` | compute | ['user_id', 'company_id'] | sale_stock |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_commitment_date` | commitment_date, expected_date | - | sale/models/sale_order.py:742 |
| `_onchange_company_id_warning` | company_id | show_update_pricelist | sale/models/sale_order.py:754 |
| `_onchange_fpos_id_show_update_fpos` | fiscal_position_id | show_update_fpos | sale/models/sale_order.py:769 |
| `_onchange_partner_id_warning` | partner_id | partner_id | sale/models/sale_order.py:777 |
| `_onchange_pricelist_id_show_update_prices` | pricelist_id | show_update_pricelist | sale/models/sale_order.py:803 |
| `_onchange_prepayment_percent` | prepayment_percent | require_payment | sale/models/sale_order.py:807 |
| `_onchange_advance_pay_percentage` | advance_pay_percentage | advance_payment_amount | sale_customer_contract_odoo/models/customer_contract.py:76 |
| `_onchange_contract_project_id` | contract_project_id | analytic_account_id | sale_customer_contract_odoo/models/customer_contract.py:97 |
| `_onchange_company_id` | company_id | - | sale_management/models/sale_order.py:97 |
| `_onchange_sale_order_template_id` | sale_order_template_id | order_line, sale_order_option_ids | sale_management/models/sale_order.py:104 |
| `_onchange_partner_id` | partner_id | - | sale_management/models/sale_order.py:132 |
| `_onchange_partner_shipping_id` | partner_shipping_id | - | sale_stock/models/sale_order.py:176 |
| `_onchange_subscr_date_start` | is_subscription, subscr_date_start, recurrence_id | - | xb_sale_subscription/models/sale_order.py:269 |
| `_onchange_project_id` | project_id | analytic_account_id | sale_project/models/sale_order.py:121 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `require_signature` | `_compute_require_signature` | Có | company_id, sale_order_template_id | sale_management/models/sale_order.py:47 |
| `require_payment` | `_compute_require_payment` | Có | company_id, sale_order_template_id | sale_management/models/sale_order.py:53 |
| `prepayment_percent` | `_compute_prepayment_percent` | Có | require_payment, sale_order_template_id | sale_management/models/sale_order.py:59 |
| `validity_date` | `_compute_validity_date` | Có | company_id, sale_order_template_id | sale_management/models/sale_order.py:66 |
| `journal_id` | `_compute_journal_id` | Có | sale_order_template_id | sale_management/models/sale_order.py:74 |
| `note` | `_compute_note` | Có | partner_id, partner_id, sale_order_template_id | sale_management/models/sale_order.py:40 |
| `partner_invoice_id` | `_compute_partner_invoice_id` | Có | partner_id | sale/models/sale_order.py:364 |
| `partner_shipping_id` | `_compute_partner_shipping_id` | Có | partner_id | sale/models/sale_order.py:369 |
| `fiscal_position_id` | `_compute_fiscal_position_id` | Có | partner_shipping_id, partner_id, company_id | sale/models/sale_order.py:374 |
| `payment_term_id` | `_compute_payment_term_id` | Có | partner_id, is_subscription | xb_sale_subscription/models/sale_order.py:89 |
| `pricelist_id` | `_compute_pricelist_id` | Có | partner_id, company_id | sale/models/sale_order.py:400 |
| `currency_id` | `_compute_currency_id` | Có | pricelist_id, company_id | sale/models/sale_order.py:411 |
| `currency_rate` | `_compute_currency_rate` | Có | currency_id, date_order, company_id | sale/models/sale_order.py:416 |
| `user_id` | `_compute_user_id` | Có | partner_id | sale/models/sale_order.py:434 |
| `team_id` | `_compute_team_id` | Có | partner_id, user_id | sale/models/sale_order.py:447 |
| `amount_untaxed` | `_compute_amounts` | Có | order_line.price_subtotal, order_line.price_tax, order_line.price_total, order_line.price_subtotal, order_line.price_tax, order_line.price_total | xb_account_adjust/models/sale_order.py:16 |
| `amount_tax` | `_compute_amounts` | Có | order_line.price_subtotal, order_line.price_tax, order_line.price_total, order_line.price_subtotal, order_line.price_tax, order_line.price_total | xb_account_adjust/models/sale_order.py:16 |
| `amount_total` | `_compute_amounts` | Có | order_line.price_subtotal, order_line.price_tax, order_line.price_total, order_line.price_subtotal, order_line.price_tax, order_line.price_total | xb_account_adjust/models/sale_order.py:16 |
| `amount_to_invoice` | `_compute_amount_to_invoice` | Có | invoice_ids.state, currency_id, amount_total | sale/models/sale_order.py:647 |
| `amount_invoiced` | `_compute_amount_invoiced` | Không | amount_total, amount_to_invoice | sale/models/sale_order.py:661 |
| `invoice_count` | `_get_invoiced` | Không | order_line.invoice_lines | sale/models/sale_order.py:493 |
| `invoice_ids` | `_get_invoiced` | Không | order_line.invoice_lines | sale/models/sale_order.py:493 |
| `invoice_status` | `_compute_invoice_status` | Có | state, order_line.invoice_status | sale/models/sale_order.py:540 |
| `authorized_transaction_ids` | `_compute_authorized_transaction_ids` | Không | transaction_ids | sale/models/sale_order.py:588 |
| `amount_paid` | `_compute_amount_paid` | Không | transaction_ids | sale/models/sale_order.py:593 |
| `amount_undiscounted` | `_compute_amount_undiscounted` | Không | - | sale/models/sale_order.py:600 |
| `expected_date` | `_compute_expected_date` | Không | order_line.customer_lead, date_order, state, picking_policy | sale_stock/models/sale_order.py:94 |
| `is_expired` | `_compute_is_expired` | Không | - | sale/models/sale_order.py:629 |
| `partner_credit_warning` | `_compute_partner_credit_warning` | Không | company_id, partner_id, amount_total | sale/models/sale_order.py:666 |
| `tax_country_id` | `_compute_tax_country_id` | Không | company_id, fiscal_position_id | sale/models/sale_order.py:639 |
| `tax_totals` | `_compute_tax_totals` | Không | lang, order_line.tax_id, order_line.price_unit, amount_total, amount_untaxed, currency_id, lang, order_line.tax_id, order_line.price_unit, amount_total, amount_untaxed, currency_id | xb_account_aggregated_tax/models/sale_order.py:22 |
| `type_name` | `_compute_type_name` | Không | state, is_subscription | xb_sale_subscription/models/sale_order.py:82 |
| `has_active_pricelist` | `_compute_has_active_pricelist` | Không | company_id | sale/models/sale_order.py:426 |
| `custom_product_type_check` | `_compute_custom_product_type_check` | Có | order_line.product_template_id.detailed_type | sale_customer_contract_odoo/models/customer_contract.py:62 |
| `sale_order_template_id` | `_compute_sale_order_template_id` | Có | - | sale_management/models/sale_order.py:30 |
| `purchase_order_count` | `_compute_purchase_order_count` | Không | order_line.purchase_line_ids.order_id | sale_purchase/models/sale_order.py:16 |
| `warehouse_id` | `_compute_warehouse_id` | Có | user_id, company_id | sale_stock/models/sale_order.py:164 |
| `delivery_count` | `_compute_picking_ids` | Không | picking_ids | sale_stock/models/sale_order.py:159 |
| `delivery_status` | `_compute_delivery_status` | Có | picking_ids, picking_ids.state | sale_stock/models/sale_order.py:79 |
| `effective_date` | `_compute_effective_date` | Có | picking_ids.date_done | sale_stock/models/sale_order.py:72 |
| `json_popover` | `_compute_json_popover` | Không | - | sale_stock/models/sale_order.py:140 |
| `show_json_popover` | `_compute_json_popover` | Không | - | sale_stock/models/sale_order.py:140 |
| `display_manufacturer` | `_compute_display_manufacturer` | Không | order_line, order_line.product_id | xb_product_manufacturer/models/sale_order.py:11 |
| `days_to_confirm` | `_compute_days_to_confirm` | Có | date_order, create_date | xb_sale/models/sale_order.py:36 |
| `has_discount` | `_compute_has_discount` | Không | order_line.discount | xb_sale/models/sale_order.py:42 |
| `amount_invoice_paid` | `_compute_amount_invoice_paid` | Có | transaction_ids, transaction_ids.state, order_line, order_line.amount_paid | xb_sale/models/sale_order.py:47 |
| `amount_residual` | `_compute_amount_residual` | Có | amount_invoice_paid, amount_total | xb_sale/models/sale_order.py:52 |
| `display_product_packaging` | `_compute_display_product_packaging` | Không | order_line, order_line.product_id | xb_sale/models/sale_order.py:57 |
| `quotation_note_ids` | `_compute_quotation_note_ids` | Có | state | xb_sale_notes/models/sale_order.py:43 |
| `section_ids` | `_compute_section_ids` | Không | order_line | aspl_section_sub_total/models/sale_order.py:20 |
| `display_secondary_uom` | `_compute_display_secondary_uom` | Không | order_line, order_line.product_id | gt_secondary_uom/models/sale_order.py:12 |
| `expense_count` | `_compute_expense_count` | Không | expense_ids | sale_expense/models/sale_order.py:27 |
| `sh_amount_resisual` | `_get_amount_residual` | Không | - | sh_register_payment_so_po/models/sale.py:8 |
| `mrr` | `_compute_mrr` | Có | order_line, order_line.mrr | xb_sale_subscription/models/sale_order.py:176 |
| `mrr_order_log` | `_compute_actual_sale_order_log_ids` | Không | subscription_id, subscription_id.mrr_log_ids, origin_subscription_id.mrr_log_ids, mrr_log_ids, mrr_log_ids.mrr | xb_sale_subscription/models/sale_order.py:183 |
| `subscription_history_count` | `_compute_subscription_history_count` | Không | subscription_child_ids, origin_subscription_child_ids, origin_subscription_id.origin_subscription_child_ids | xb_sale_subscription/models/sale_order.py:194 |
| `last_invoice_date` | `_compute_last_invoice_date` | Có | order_line.invoice_lines | xb_sale_subscription/models/sale_order.py:210 |
| `payment_due_date` | `_compute_payment_due_date` | Có | is_subscription, state, payment_term_id, next_invoice_date, invoice_status, order_line.invoice_lines.move_id.state, order_line.invoice_lines.move_id.payment_state | xb_sale_subscription/models/sale_order.py:132 |
| `date_to_close` | `_compute_date_to_close` | Có | is_subscription, state, subscr_date_end, payment_due_date, subscription_child_ids.payment_due_date | xb_sale_subscription/models/sale_order.py:166 |
| `actual_sale_order_log_ids` | `_compute_actual_sale_order_log_ids` | Không | subscription_id, subscription_id.mrr_log_ids, origin_subscription_id.mrr_log_ids, mrr_log_ids, mrr_log_ids.mrr | xb_sale_subscription/models/sale_order.py:183 |
| `subscr_invoice_ids` | `_compute_subscr_invoice_ids` | Không | origin_subscription_id.origin_subscription_child_ids.order_line.invoice_lines, origin_subscription_child_ids.order_line.invoice_lines, order_line.invoice_lines | xb_sale_subscription/models/sale_order.py:97 |
| `subscr_invoice_count` | `_compute_subscr_invoice_ids` | Không | origin_subscription_id.origin_subscription_child_ids.order_line.invoice_lines, origin_subscription_child_ids.order_line.invoice_lines, order_line.invoice_lines | xb_sale_subscription/models/sale_order.py:97 |
| `amount_to_pay` | `_compute_amount_to_pay` | Không | state, amount_total, order_line, order_line.qty_to_invoice, order_line.price_subtotal, order_line.price_tax | xb_sale_subscription/models/sale_order.py:284 |
| `next_invoice_date` | `_compute_next_invoice_date` | Có | subscr_date_end, state | xb_sale_subscription/models/sale_order.py:273 |
| `subscription_type` | `_compute_subscription_type` | Không | is_subscription, is_renew, is_upselling | xb_sale_subscription/models/sale_order.py:68 |
| `tasks_ids` | `_compute_tasks_ids` | Không | order_line.product_id.project_id | sale_project/models/sale_order.py:70 |
| `tasks_count` | `_compute_tasks_ids` | Không | order_line.product_id.project_id | sale_project/models/sale_order.py:70 |
| `visible_project` | `_compute_visible_project` | Không | order_line.product_id.service_tracking | sale_project/models/sale_order.py:95 |
| `project_ids` | `_compute_project_ids` | Không | order_line.product_id, order_line.project_id | sale_project/models/sale_order.py:104 |
| `project_count` | `_compute_project_ids` | Không | order_line.product_id, order_line.project_id | sale_project/models/sale_order.py:104 |
| `milestone_count` | `_compute_milestone_count` | Không | - | sale_project/models/sale_order.py:29 |
| `is_product_milestone` | `_compute_is_product_milestone` | Không | - | sale_project/models/sale_order.py:39 |
| `show_create_project_button` | `_compute_show_project_and_task_button` | Không | - | sale_project/models/sale_order.py:43 |
| `show_project_button` | `_compute_show_project_and_task_button` | Không | - | sale_project/models/sale_order.py:43 |
| `show_task_button` | `_compute_show_project_and_task_button` | Không | - | sale_project/models/sale_order.py:43 |
| `timesheet_count` | `_compute_timesheet_count` | Không | - | sale_timesheet/models/sale_order.py:25 |
| `timesheet_total_duration` | `_compute_timesheet_total_duration` | Không | company_id.project_time_mode_id, company_id.timesheet_encode_uom_id, order_line.timesheet_ids | sale_timesheet/models/sale_order.py:39 |
| `show_hours_recorded_button` | `_compute_show_hours_recorded_button` | Không | - | sale_timesheet/models/sale_order.py:72 |
| `job_costing_count` | `_compute_job_costing_count` | Không | name | xb_job_costing_management/models/sale_order.py:51 |
| `job_costing_po_count` | `_compute_job_costing_po_count` | Không | - | xb_job_costing_management/models/sale_order.py:40 |
| `ipc_count` | `_compute_ipc_count` | Không | ipc_ids | xb_job_costing_management/models/sale_order.py:36 |
| `appendices_count` | `_compute_appendices_count` | Không | - | xb_job_costing_management/models/sale_order.py:45 |
| `amendment_count` | `_compute_amendment_count` | Không | amendment_ids | xb_sale_amendment/models/sale_order.py:35 |
| `has_amendment` | `_compute_amendment_count` | Không | amendment_ids | xb_sale_amendment/models/sale_order.py:35 |
| `current_version` | `_compute_current_version` | Không | amendment_ids.version_number, amendment_ids.state | xb_sale_amendment/models/sale_order.py:42 |
| `is_joint_venture_agreement` | `_compute_is_joint_venture_agreement` | Có | contract_type_id, contract_type_id.order_type | cc1_joint_venture_agreement/models/sale_order.py:38 |
| `joint_venture_move_count` | `_compute_joint_venture_move_count` | Không | - | cc1_joint_venture_agreement/models/sale_order.py:12 |
| `sale_aggregated_tax_line_ids` | `_compute_sale_aggregated_tax_line_ids` | Có | order_line, order_line.tax_id, order_line.price_unit, order_line.product_uom_qty, order_line.product_id, currency_id | xb_account_aggregated_tax/models/sale_order.py:13 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_order_line_company_id` | company_id, order_line | Your quotation contains products from company %(product_company)s whereas your quotation belongs to company %(quote_company)s.   Please change the company of your quotation or remove the products from | sale/models/sale_order.py:706 |
| `_check_prepayment_percent` | prepayment_percent | Prepayment percentage must be a valid percentage. | sale/models/sale_order.py:723 |
| `_unlink_except_draft_or_cancel` | - | You can not delete a sent quotation or a confirmed sales order. You must first cancel it. | sale/models/sale_order.py:843 |
| `_check_optional_product_company_id` | company_id, sale_order_option_ids | Your quotation contains products from company %(product_company)s whereas your quotation belongs to company %(quote_company)s.   Please change the company of your quotation or remove the products from | sale_management/models/sale_order.py:82 |
| `check_partner_id` | partner_id | The customer must be equal to the blanket order lines customer | sale_blanket_order/models/sale_orders.py:39 |
| `_check_is_customer_contract` | is_customer_contract | Subcontract products cannot be used on commercial sales orders. | xb_job_costing_management/models/sale_order.py:26 |
| `_unlink_except_draft` | - | You cannot delete Sale Contracts that are not in Draft state. | xb_job_costing_management/models/sale_order.py:112 |
| SQL `date_order_conditional_required` | CHECK((state = 'sale' AND date_order IS NOT NULL) OR state != 'sale') | A confirmed sales order requires a confirmation date. | sale/models/sale_order.py:30 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Create Invoices | `%(sale.action_view_sale_advance_payment_inv)d` | action | - | - | - | sale |
| Capture Transaction | `payment_action_capture` | object | not authorized_transaction_ids | - | - | sale |
| Void Transaction | `payment_action_void` | object | not authorized_transaction_ids | - | Are you sure you want to void the authorized transaction? This action can't be undone. | sale |
| Create Invoice | `%(sale.action_view_sale_advance_payment_inv)d` | action | invoice_status != 'to invoice' | - | - | sale |
| Create Invoice | `%(sale.action_view_sale_advance_payment_inv)d` | action | invoice_status != 'no' or state != 'sale' | - | - | sale |
| Send by Email | `action_quotation_send` | object | state != 'draft' | - | - | sale |
| Send PRO-FORMA Invoice | `action_quotation_send` | object | state != 'draft' or invoice_count >= 1 | sale.group_proforma_sales | - | sale |
| Confirm | `action_confirm` | object | state != 'sent' | - | - | sale |
| Confirm | `action_confirm` | object | state != 'draft' | - | - | sale |
| Send PRO-FORMA Invoice | `action_quotation_send` | object | state == 'draft' or invoice_count >= 1 | sale.group_proforma_sales | - | sale |
| Send by Email | `action_quotation_send` | object | state not in ('sent', 'sale') | - | - | sale |
| Unlock | `action_unlock` | object | not locked | sales_team.group_sale_manager | - | sale |
| Preview | `action_preview_sale_order` | object | - | - | - | sale |
| Cancel | `action_cancel` | object | state not in ['draft', 'sent', 'sale'] or not id or locked | - | - | sale |
| Set to Quotation | `action_draft` | object | state != 'cancel' | - | - | sale |
| Lock | `action_lock` | object | locked or state != 'sale' | sales_team.group_sale_manager | - | sale |
| - | `action_view_invoice` | object | invoice_count == 0 | - | - | sale |
|  Update Prices | `action_update_prices` | object | not show_update_pricelist or state in ['sale', 'cancel'] | - | This will update the unit price of all products based on the new pricelist. | sale |
| Catalog | `action_add_from_catalog` | object | - | - | - | sale |
| Catalog | `action_add_from_catalog` | object | - | - | - | sale |
| Discount | `action_open_discount_wizard` | object | - | product.group_discount_per_so_line | - | sale |
|  Update Taxes | `action_update_taxes` | object | not show_update_fpos or state in ['sale', 'cancel'] | - | This will update all taxes based on the currently selected fiscal position. | sale |
| Order Line | `related_field` | object | - | - | - | machine_repair_management |
| Manager Approval | `manager_approved` | object | state in ['sent','sale','cancel'] | - | - | machine_repair_management |
| Create Customer IPC | `%(action_sale_customer_ipc_wizard)d` | action | is_customer_contract != True | - | - | sale_customer_contract_odoo |
| - | `action_view_customer_ipc` | object | is_customer_contract != True | - | - | sale_customer_contract_odoo |
| - | `button_add_to_order` | object | is_present | - | - | sale_management |
| - | `button_add_to_order` | object | is_present | - | - | sale_management |
| - | `action_view_purchase_orders` | object | purchase_order_count == 0 | purchase.group_purchase_user | - | sale_purchase |
| - | `action_view_delivery` | object | delivery_count == 0 | stock.group_stock_user | - | sale_stock |
| - | `update_analytic_distribution` | object | state != 'draft' | analytic.group_analytic_accounting | - | el_global_analytic_distribution |
| Import Sale Order Line | `%(action_import_sale_order_line_wizard)d` | action | state != "draft" | import_bridge_adv_axis.security_group_sale_order | - | import_bridge_adv_axis |
| - | `%(sale_expense.hr_expense_action_from_sale_order)d` | action | expense_count == 0 | - | - | sale_expense |
| Register Payment | `%(sh_register_payment_so_po.action_view_register_payment_wizard_view)d` | action | state in ['done','cancel'] or invoice_status == 'invoiced' | sh_register_payment_so_po.group_advance_payment_sale | - | sh_register_payment_so_po |
| - | `update_analytic_distribution` | object | state != 'draft' | analytic.group_analytic_accounting | - | xb_sale_analytic |
| Renew | `action_renew` | object | not is_subscription or is_upselling or state != 'sale' | - | - | xb_sale_subscription |
| Upsell | `action_upsell` | object | not is_subscription or is_upselling or state != 'sale' | - | - | xb_sale_subscription |
| Close | `%(action_subscription_close_reason)d` | action | not is_subscription or is_upselling or state != 'sale' | - | - | xb_sale_subscription |
| - | `action_open_subscription_history` | object | not is_subscription and not is_upselling or subscription_history_count <= 1 | - | - | xb_sale_subscription |
| - | `action_open_subscription_logs` | object | not is_subscription | - | - | xb_sale_subscription |
| Create Invoice from Deliveries | `action_open_picking_invoice_wizard` | object | state != 'sale' | - | - | xb_stock_picking_invoice |
| Create Invoices from Deliveries | `action_open_picking_invoice_wizard` | object | - | - | - | xb_stock_picking_invoice |
| Create Project | `action_create_project` | object | not show_create_project_button | project.group_project_manager | - | sale_project |
| - | `action_view_project_ids` | object | not show_project_button | project.group_project_user | - | sale_project |
| - | `action_view_milestone` | object | not is_product_milestone or not project_ids or state == 'draft' | project.group_project_milestone | - | sale_project |
| - | `action_view_task` | object | not show_task_button | project.group_project_user | - | sale_project |
| - | `action_view_timesheet` | object | not show_hours_recorded_button | hr_timesheet.group_hr_timesheet_user | - | sale_timesheet |
| - | `action_view_appendices` | object | not is_customer_contract | - | - | sale_customer_contract_extend |
| Create Job Cost Sheet | `action_create_job_cost_sheet` | object | job_costing_count > 0 | xb_job_costing_management.group_job_costing_user,project.group_project_manager | - | xb_job_costing_management |
| - | `action_view_job_cost_sheet` | object | - | xb_job_costing_management.group_job_costing_user,project.group_project_manager | - | xb_job_costing_management |
| - | `action_view_job_cost_sheet_purchase_order` | object | - | xb_job_costing_management.group_job_costing_user,project.group_project_manager | - | xb_job_costing_management |
| Create Invoice | `%(sale.action_view_sale_advance_payment_inv)d` | action | is_customer_contract == True or invoice_status != 'to invoice' | - | - | xb_job_costing_management |
| Create Invoice | `%(sale.action_view_sale_advance_payment_inv)d` | action | is_customer_contract == True or invoice_status != 'no' or state != 'sale' | - | - | xb_job_costing_management |
| Create Project | `action_create_project` | object | not show_create_project_button | project.group_project_manager | - | xb_job_costing_management |
| Create Job Cost Sheet | `action_create_job_cost_sheet` | object | job_costing_count > 0 | xb_job_costing_management.group_job_costing_user,project.group_project_manager | - | xb_job_costing_management |
| Send by Email | `action_quotation_send` | object | state != 'draft' | - | - | xb_job_costing_management |
| Send PRO-FORMA Invoice | `action_quotation_send` | object | state != 'draft' or invoice_count >= 1 | sale.group_proforma_sales | - | xb_job_costing_management |
| Confirm | `action_confirm` | object | state != 'sent' | - | - | xb_job_costing_management |
| Create Customer IPC | `%(sale_customer_contract_odoo.action_sale_customer_ipc_wizard)d` | action | is_customer_contract != True | - | - | xb_job_costing_management |
| Confirm | `action_confirm` | object | state != 'draft' | - | - | xb_job_costing_management |
| Send PRO-FORMA Invoice | `action_quotation_send` | object | state == 'draft' or invoice_count >= 1 | sale.group_proforma_sales | - | xb_job_costing_management |
| Send by Email | `action_quotation_send` | object | state not in ('sent', 'sale') | - | - | xb_job_costing_management |
| Unlock | `action_unlock` | object | not locked | sales_team.group_sale_manager | - | xb_job_costing_management |
| Preview | `action_preview_sale_order` | object | - | - | - | xb_job_costing_management |
| Cancel | `action_cancel` | object | state not in ['draft', 'sent', 'sale'] or not id or locked | - | - | xb_job_costing_management |
| Set to Quotation | `action_draft` | object | state != 'cancel' | - | - | xb_job_costing_management |
| Lock | `action_lock` | object | locked or state != 'sale' | sales_team.group_sale_manager | - | xb_job_costing_management |
| Register Payment | `%(sh_register_payment_so_po.action_view_register_payment_wizard_view)d` | action | state in ['done','cancel'] or invoice_status == 'invoiced' | sh_register_payment_so_po.group_advance_payment_sale | - | xb_job_costing_management |
| - | `action_view_delivery` | object | delivery_count == 0 | stock.group_stock_user | - | xb_job_costing_management |
| - | `action_view_invoice` | object | invoice_count == 0 | - | - | xb_job_costing_management |
| - | `action_view_job_cost_sheet` | object | - | xb_job_costing_management.group_job_costing_user,project.group_project_manager | - | xb_job_costing_management |
| - | `action_view_job_cost_sheet_purchase_order` | object | - | xb_job_costing_management.group_job_costing_user,project.group_project_manager | - | xb_job_costing_management |
| - | `action_view_customer_ipc` | object | is_customer_contract != True | - | - | xb_job_costing_management |
| - | `action_view_appendices` | object | not is_customer_contract | - | - | xb_job_costing_management |
|  Update Prices | `action_update_prices` | object | not show_update_pricelist or state in ['sale', 'cancel'] | - | This will update the unit price of all products based on the new pricelist. | xb_job_costing_management |
| - | `update_analytic_distribution` | object | state != 'draft' | analytic.group_analytic_accounting | - | xb_job_costing_management |
|  Update Prices | `action_update_prices` | object | not show_update_pricelist or state in ['sale', 'cancel'] | - | This will update the unit price of all products based on the new pricelist. | xb_job_costing_management |
| Catalog | `action_add_from_catalog` | object | - | - | - | xb_job_costing_management |
| Discount | `action_open_discount_wizard` | object | - | product.group_discount_per_so_line | - | xb_job_costing_management |
| - | `button_add_to_order` | object | is_present | - | - | xb_job_costing_management |
|  Update Taxes | `action_update_taxes` | object | not show_update_fpos or state in ['sale', 'cancel'] | - | This will update all taxes based on the currently selected fiscal position. | xb_job_costing_management |
| Task Deliverable | `action_create_task_deliverable` | object | is_customer_contract != True | - | - | xb_job_deliverable |
| Task Deliverable | `action_open_task_deliverable` | object | is_customer_contract != True | - | - | xb_job_deliverable |
| - | `action_view_amendments` | object | amendment_count == 0 | - | - | xb_sale_amendment |
| Create Amendment | `action_create_amendment` | object | state not in ('sale', 'done') | - | - | xb_sale_amendment |
| - | `action_view_amendments` | object | amendment_count == 0 | - | - | xb_sale_amendment |
| Create Amendment | `action_create_amendment` | object | state not in ('sale', 'done') | - | - | xb_sale_amendment |
| - | `action_view_joint_venture_advance_payments` | object | state != 'sale' or not is_joint_venture_agreement or joint_venture_move_count == 0 | - | - | cc1_joint_venture_agreement |
| Advance Payment | `action_joint_venture_advance_payment_wizard` | object | not is_joint_venture_agreement or state != 'sale' or invoice_status == 'invoiced' | - | - | cc1_joint_venture_agreement |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1182 | Không | - | journal_id | - | - | - | - | - |
| 2 | sale_stock | Chuẩn Odoo | models/sale_order.py:238 | Có | 0/2 | - | - | - | - | - | - |
| 3 | el_global_analytic_distribution | Tùy chỉnh Xboss | models/sale_order.py:20 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 4 | xb_sale_analytic | Tùy chỉnh Xboss | models/sale_order.py:17 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 5 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:778 | Có | 0/2 | subscr_invoice_date | - | - | - | - | ghi đè chuẩn |
| 6 | account_invoice_pricelist_sale | Tùy chỉnh Xboss | models/sale_order.py:9 | Có | 1/2 | pricelist_id | - | - | - | - | ghi đè chuẩn |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:944 | Không | - | - | - | - | - | The following orders are not in a state requiring confirmation: %s | gọi _can_be_confirmed,_prepare_confirmation_values,_send_order_confirmation_mail,validate_taxes_on_sales_order,write |
| 2 | sale_management | Chuẩn Odoo | models/sale_order.py:168 | Có | 0/3 | - | - | - | - | - | gọi _send_order_notification_mail |
| 3 | sale_blanket_order | Tùy chỉnh Xboss | models/sale_orders.py:25 | Có | 0/2 | - | - | - | - | Cannot confirm order %s as one of the lines refers to a blanket order that has no remaining quantity. | ghi đè chuẩn; gọi _check_exchausted_blanket_order_line |
| 4 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/sale_order.py:26 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi create_if_not_exist_inter_company_purchase_order |
| 5 | xb_sale_backdate | Tùy chỉnh Xboss | models/sale_order.py:14 | Có | 2/0 | - | - | - | - | - | ghi đè chuẩn; gọi action_confirmation_wizard |
| 6 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:374 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn; gọi _validate_order_lines_in_subscription |

### `_action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1104 | Không | - | state | - | - | - | - | gọi write |
| 2 | sale_purchase | Chuẩn Odoo | models/sale_order.py:26 | Có | 0/2 | - | - | - | 1 | - | - |
| 3 | sale_stock | Chuẩn Odoo | models/sale_order.py:193 | Có | 4/0 | - | - | - | - | - | gọi _log_decrease_ordered_quantity |
| 4 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/sale_order.py:19 | Có | 1/0 | - | - | - | 1 | - | ghi đè chuẩn; message_post |
| 5 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:977 | Có | 1/4 | - | - | - | - | - | ghi đè chuẩn; gọi _create_sale_order_logs |

### `_action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1006 | Không | - | - | - | - | - | - | gọi _create_analytic_account |
| 2 | sale_purchase | Chuẩn Odoo | models/sale_order.py:20 | Có | 0/2 | - | - | - | 1 | - | - |
| 3 | sale_stock | Chuẩn Odoo | models/sale_order.py:154 | Có | 1/0 | - | - | - | - | - | - |
| 4 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:378 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn |
| 5 | sale_project | Chuẩn Odoo | models/sale_order.py:126 | Có | 0/2 | - | - | - | 2 | - | - |

### `_compute_display_name`
Decorator: `api.depends_context('display_short_code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:305 | Có | 0/1 | - | - | - | - | - | - |
| 2 | xb_sale_crm | Tùy chỉnh Xboss | models/sale_order.py:14 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_account_ipc | Tùy chỉnh Xboss | models/sale_order.py:12 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_tax_totals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:680 | Không | - | tax_totals | - | - | - | - | - |
| 2 | xb_account_adjust | Tùy chỉnh Xboss | models/sale_order.py:9 | Có | 1/1 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_account_aggregated_tax | Tùy chỉnh Xboss | models/sale_order.py:22 | Có | 0/1 | tax_totals | - | - | - | - | ghi đè chuẩn |

### `_create_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1294 | Không | - | invoice_origin, payment_reference, ref | tạo ?; tạo ? | - | 1 | - | message_post_with_source; gọi _create_account_invoices,_get_invoice_grouping_keys,_get_invoiceable_lines,_nothing_to_invoice_error_message,_prepare_down_payment_section_line,_prepare_invoice |
| 2 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:680 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn |
| 3 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:150 | Có | 0/3 | - | - | - | - | - | gọi _reset_has_displayed_warning_upsell_order_lines |

### `_get_invoiceable_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1261 | Không | - | - | - | - | - | - | - |
| 2 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:666 | Có | 0/6 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_stock_picking_invoice | Tùy chỉnh Xboss | models/sale_order.py:24 | Có | 0/5 | - | - | - | - | - | ghi đè chuẩn |

### `_prepare_inter_comp_purchase_order_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/sale_order.py:94 | Không | - | - | - | - | 2 | - | gọi _generate_inter_comp_sequence |
| 2 | xb_inter_company_sale_purchase_stock | Tùy chỉnh Xboss | models/sale_order.py:8 | Có | 0/2 | picking_type_id | - | - | - | Configure correct warehouse for company %s from Menu: Settings/ General Setting/ Multi Company | - |
| 3 | xb_inter_company_sale_purchase_contract | Tùy chỉnh Xboss | models/sale_order.py:19 | Có | 0/2 | is_sub_contract | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:814 | Có | 1/0 | name | tạo ? | - | - | - | số CT sale.order |
| 2 | sale_customer_contract_odoo | Tùy chỉnh Xboss | models/customer_contract.py:83 | Có | 1/0 | name | tạo ? | - | - | - | ghi đè chuẩn; số CT customer.contract |
| 3 | sale_project | Chuẩn Odoo | models/sale_order.py:249 | Có | 0/3 | - | tạo ? | - | - | This Sales Order must contain at least one product of type "Service". | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:837 | Có | 1/0 | - | - | - | - | You cannot change the pricelist of a confirmed order ! | - |
| 2 | sale_stock | Chuẩn Odoo | models/sale_order.py:102 | Có | 3/2 | - | - | - | 1 | - | activity_schedule; gọi _log_decrease_ordered_quantity |
| 3 | sale_project | Chuẩn Odoo | models/sale_order.py:260 | Có | 1/0 | - | - | - | 1 | - | - |

### `_compute_access_url`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:698 | Có | 0/1 | - | - | - | - | - | - |
| 2 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:224 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_amounts`
Decorator: `api.depends('order_line.price_subtotal', 'order_line.price_tax', 'order_line.price_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:470 | Không | - | amount_tax, amount_total, amount_untaxed | - | - | - | - | - |
| 2 | xb_account_adjust | Tùy chỉnh Xboss | models/sale_order.py:16 | Có | 0/1 | amount_total | - | - | - | - | ghi đè chuẩn |

### `_compute_expected_date`
Decorator: `api.depends('picking_policy')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:608 | Không | - | expected_date | - | - | - | - | gọi _select_expected_date |
| 2 | sale_stock | Chuẩn Odoo | models/sale_order.py:94 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_field_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1729 | Có | 0/4 | - | - | - | - | - | - |
| 2 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:53 | Có | 0/4 | has_displayed_warning_upsell | - | - | - | - | gọi _create_upsell_activity,_get_prepaid_service_lines_to_upsell |

### `_compute_journal_id`
Decorator: `api.depends('sale_order_template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:339 | Không | - | journal_id | - | - | - | - | - |
| 2 | sale_management | Chuẩn Odoo | models/sale_order.py:74 | Có | 0/1 | journal_id | - | - | - | - | - |

### `_compute_note`
Decorator: `api.depends('partner_id', 'sale_order_template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:343 | Không | - | note | - | - | 1 | - | gọi _get_note_url |
| 2 | sale_management | Chuẩn Odoo | models/sale_order.py:40 | Có | 0/1 | note | - | - | - | - | - |

### `_compute_payment_term_id`
Decorator: `api.depends('is_subscription')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:394 | Không | - | payment_term_id | - | - | - | - | - |
| 2 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:89 | Có | 0/1 | payment_term_id | - | - | - | - | ghi đè chuẩn |

### `_compute_prepayment_percent`
Decorator: `api.depends('sale_order_template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:325 | Không | - | prepayment_percent | - | - | - | - | - |
| 2 | sale_management | Chuẩn Odoo | models/sale_order.py:59 | Có | 0/1 | prepayment_percent | - | - | - | - | - |

### `_compute_require_payment`
Decorator: `api.depends('sale_order_template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:320 | Không | - | require_payment | - | - | - | - | - |
| 2 | sale_management | Chuẩn Odoo | models/sale_order.py:53 | Có | 0/1 | require_payment | - | - | - | - | - |

### `_compute_require_signature`
Decorator: `api.depends('sale_order_template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:315 | Không | - | require_signature | - | - | - | - | - |
| 2 | sale_management | Chuẩn Odoo | models/sale_order.py:47 | Có | 0/1 | require_signature | - | - | - | - | - |

### `_compute_type_name`
Decorator: `api.depends('is_subscription')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:690 | Không | - | type_name | - | - | - | - | - |
| 2 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:82 | Có | 0/1 | type_name | - | - | - | - | ghi đè chuẩn |

### `_compute_validity_date`
Decorator: `api.depends('sale_order_template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:330 | Không | - | validity_date | - | - | - | - | - |
| 2 | sale_management | Chuẩn Odoo | models/sale_order.py:66 | Có | 0/1 | validity_date | - | - | - | - | - |

### `_force_lines_to_invoice_policy_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1581 | Không | - | - | - | - | - | - | - |
| 2 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:661 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |

### `_generate_inter_comp_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/sale_order.py:91 | Không | - | - | - | - | 1 | - | số CT purchase.order |
| 2 | xb_inter_company_sale_purchase_contract | Tùy chỉnh Xboss | models/sale_order.py:25 | Có | 1/0 | - | - | - | 1 | - | số CT subcontractor.contract |

### `_get_confirmation_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:915 | Không | - | - | - | - | 1 | - | ref sale.mail_template_sale_confirmation |
| 2 | sale_management | Chuẩn Odoo | models/sale_order.py:164 | Có | 1/0 | - | - | - | - | - | - |

### `_get_default_payment_link_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1631 | Không | - | - | - | - | - | - | gọi _get_prepayment_required_amount |
| 2 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:886 | Có | 0/2 | amount | - | - | - | - | ghi đè chuẩn |

### `_has_to_be_paid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1679 | Không | - | - | - | - | - | - | gọi _is_confirmation_amount_reached |
| 2 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:655 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_prepare_analytic_account_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1757 | Không | - | - | tạo account.analytic.plan | - | 2 | - | - |
| 2 | sale_project | Chuẩn Odoo | models/sale_order.py:265 | Có | 0/3 | plan_id | - | - | - | - | - |

### `_prepare_confirmation_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:993 | Không | - | - | - | - | - | - | - |
| 2 | xb_sale_backdate | Tùy chỉnh Xboss | models/sale_order.py:7 | Có | 0/3 | date_order | - | - | - | - | ghi đè chuẩn |

### `_prepare_job_costing`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:58 | Không | - | - | - | - | - | - | - |
| 2 | cc1_sale_order_type_trading | Tùy chỉnh Xboss | models/sale_order.py:34 | Có | 0/3 | template_report | - | - | - | - | - |

### `_rec_names_search`
Decorator: `property`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:44 | Không | - | - | - | - | - | - | - |
| 2 | xb_sale_crm | Tùy chỉnh Xboss | models/sale_order.py:10 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_recompute_prices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1154 | Không | - | show_update_pricelist | - | - | - | - | gọi _get_update_prices_lines |
| 2 | sale_management | Chuẩn Odoo | models/sale_order.py:182 | Có | 0/3 | - | - | - | - | - | - |

### `_select_expected_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:625 | Không | - | - | - | - | - | - | - |
| 2 | sale_stock | Chuẩn Odoo | models/sale_order.py:97 | Có | 0/1 | - | - | - | - | - | - |

### `action_create_job_cost_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:68 | Không | - | job_cost_line_ids | tạo ? | - | - | Job Cost Sheet already created for this Sale Order. | gọi _prepare_job_costing,action_view_job_cost_sheet |
| 2 | cc1_sale_order_type_trading | Tùy chỉnh Xboss | models/sale_order.py:41 | Có | 1/0 | - | - | - | - | - | gọi _check_steel_order_lines |

### `create_if_not_exist_inter_company_purchase_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/sale_order.py:44 | Không | - | - | - | - | - | - | gọi inter_company_create_purchase_order |
| 2 | xb_inter_company_sale_purchase_contract | Tùy chỉnh Xboss | models/sale_order.py:8 | Có | 3/0 | - | - | - | - | - | gọi inter_company_create_purchase_order |

### `message_post`
Decorator: `api.returns('mail.message', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1497 | Có | 3/0 | state | - | - | - | - | message_post |
| 2 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/sale_order.py:12 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn; message_post; gọi create_if_not_exist_inter_company_purchase_order |

### `update_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | el_global_analytic_distribution | Tùy chỉnh Xboss | models/sale_order.py:17 | Không | - | - | - | - | - | - | - |
| 2 | xb_sale_analytic | Tùy chỉnh Xboss | models/sale_order.py:8 | Không | - | analytic_distribution | - | - | - | - | **ghi đè không super** |

### `_action_portal_renew`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:357 | Không | - | - | - | - | - | - | gọi _create_renew |

### `_activity_cancel_on_purchase`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order.py:57 | Không | - | - | - | - | - | - | - |

### `_calculate_next_invoice_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:708 | Không | - | - | - | - | 1 | - | - |

### `_can_be_confirmed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:989 | Không | - | - | - | - | - | - | - |

### `_can_be_edited_on_portal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_management | Chuẩn Odoo | models/sale_order.py:191 | Không | - | - | - | - | - | - | - |

### `_check_exchausted_blanket_order_line`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/sale_orders.py:20 | Không | - | - | - | - | - | - | - |

### `_check_is_customer_contract`
Decorator: `api.constrains('is_customer_contract')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:26 | Không | - | - | - | - | - | Subcontract products cannot be used on commercial sales orders. | - |

### `_check_optional_product_company_id`
Decorator: `api.constrains('company_id', 'sale_order_option_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_management | Chuẩn Odoo | models/sale_order.py:82 | Không | - | - | - | - | - | Your quotation contains products from company %(product_company)s whereas your quotation belongs to company %(quote_company)s.   Please change the company of your quotation or remove the products from | - |

### `_check_order_line_company_id`
Decorator: `api.constrains('company_id', 'order_line')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:706 | Không | - | - | - | - | 1 | Your quotation contains products from company %(product_company)s whereas your quotation belongs to company %(quote_company)s.   Please change the company of your quotation or remove the products from | - |

### `_check_prepayment_percent`
Decorator: `api.constrains('prepayment_percent')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:723 | Không | - | - | - | - | - | Prepayment percentage must be a valid percentage. | - |

### `_check_services_to_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_picking_invoice | Tùy chỉnh Xboss | models/sale_order.py:44 | Không | - | - | - | - | - | Storable and consumable products are invoiced from their deliveries: use "Create Invoice from Deliveries". | gọi _get_invoiceable_lines |

### `_check_steel_order_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_sale_order_type_trading | Tùy chỉnh Xboss | models/sale_order.py:11 | Không | - | - | - | - | - | Steel orders require Barem and Manufacturer on every order line before creating the Job Cost Sheet. Please fill in the following lines: %s | - |

### `_close_subscription`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:945 | Không | - | - | - | - | - | - | gọi _create_sale_order_logs,write |

### `_compute_actual_sale_order_log_ids`
Decorator: `api.depends('subscription_id', 'subscription_id.mrr_log_ids', 'origin_subscription_id.mrr_log_ids', 'mrr_log_ids', 'mrr_log_ids.mrr')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:183 | Không | - | actual_sale_order_log_ids, mrr_order_log | - | - | - | - | gọi _get_origin_subscription |

### `_compute_amendment_count`
Decorator: `api.depends('amendment_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_amendment | Tùy chỉnh Xboss | models/sale_order.py:35 | Không | - | amendment_count, has_amendment | - | - | - | - | - |

### `_compute_amount_invoice_paid`
Decorator: `api.depends('transaction_ids', 'transaction_ids.state', 'order_line', 'order_line.amount_paid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale | Tùy chỉnh Xboss | models/sale_order.py:47 | Không | - | amount_invoice_paid | - | - | - | - | - |

### `_compute_amount_invoiced`
Decorator: `api.depends('amount_total', 'amount_to_invoice')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:661 | Không | - | amount_invoiced | - | - | - | - | - |

### `_compute_amount_paid`
Decorator: `api.depends('transaction_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:593 | Không | - | amount_paid | - | - | - | - | - |

### `_compute_amount_residual`
Decorator: `api.depends('amount_invoice_paid', 'amount_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale | Tùy chỉnh Xboss | models/sale_order.py:52 | Không | - | amount_residual | - | - | - | - | - |

### `_compute_amount_to_invoice`
Decorator: `api.depends('invoice_ids.state', 'currency_id', 'amount_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:647 | Không | - | amount_to_invoice | - | - | - | - | - |

### `_compute_amount_to_pay`
Decorator: `api.depends('state', 'amount_total', 'order_line', 'order_line.qty_to_invoice', 'order_line.price_subtotal', 'order_line.price_tax')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:284 | Không | - | amount_to_pay | - | - | - | - | gọi _get_to_pay_amounts |

### `_compute_amount_undiscounted`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:600 | Không | - | amount_undiscounted | - | - | - | - | - |

### `_compute_appendices_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:45 | Không | - | appendices_count | - | - | - | - | - |

### `_compute_authorized_transaction_ids`
Decorator: `api.depends('transaction_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:588 | Không | - | authorized_transaction_ids | - | - | - | - | - |

### `_compute_currency_id`
Decorator: `api.depends('pricelist_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:411 | Không | - | currency_id | - | - | - | - | - |

### `_compute_currency_rate`
Decorator: `api.depends('currency_id', 'date_order', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:416 | Không | - | currency_rate | - | - | - | - | - |

### `_compute_current_version`
Decorator: `api.depends('amendment_ids.version_number', 'amendment_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_amendment | Tùy chỉnh Xboss | models/sale_order.py:42 | Không | - | current_version | - | - | - | - | - |

### `_compute_custom_product_type_check`
Decorator: `api.depends('order_line.product_template_id.detailed_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_customer_contract_odoo | Tùy chỉnh Xboss | models/customer_contract.py:62 | Không | - | custom_product_type_check, warn_msg | - | - | - | - | - |

### `_compute_date_to_close`
Decorator: `api.depends('is_subscription', 'state', 'subscr_date_end', 'payment_due_date', 'subscription_child_ids.payment_due_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:166 | Không | - | date_to_close | - | - | - | - | - |

### `_compute_days_to_confirm`
Decorator: `api.depends('date_order', 'create_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale | Tùy chỉnh Xboss | models/sale_order.py:36 | Không | - | days_to_confirm | - | - | - | - | - |

### `_compute_delivery_status`
Decorator: `api.depends('picking_ids', 'picking_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order.py:79 | Không | - | delivery_status | - | - | - | - | - |

### `_compute_display_manufacturer`
Decorator: `api.depends('order_line', 'order_line.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_manufacturer | Tùy chỉnh Xboss | models/sale_order.py:11 | Không | - | display_manufacturer | - | - | - | - | - |

### `_compute_display_product_packaging`
Decorator: `api.depends('order_line', 'order_line.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale | Tùy chỉnh Xboss | models/sale_order.py:57 | Không | - | display_product_packaging | - | - | - | - | - |

### `_compute_display_secondary_uom`
Decorator: `api.depends('order_line', 'order_line.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gt_secondary_uom | Tùy chỉnh Xboss | models/sale_order.py:12 | Không | - | display_secondary_uom | - | - | - | - | - |

### `_compute_effective_date`
Decorator: `api.depends('picking_ids.date_done')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order.py:72 | Không | - | effective_date | - | - | - | - | - |

### `_compute_expense_count`
Decorator: `api.depends('expense_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_expense | Chuẩn Odoo | models/sale_order.py:27 | Không | - | expense_count | - | - | - | - | - |

### `_compute_fiscal_position_id`
Decorator: `api.depends('partner_shipping_id', 'partner_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:374 | Không | - | fiscal_position_id, show_update_fpos | - | - | - | - | - |

### `_compute_has_active_pricelist`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:426 | Không | - | has_active_pricelist | - | - | - | - | - |

### `_compute_has_discount`
Decorator: `api.depends('order_line.discount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale | Tùy chỉnh Xboss | models/sale_order.py:42 | Không | - | has_discount | - | - | - | - | - |

### `_compute_invoice_status`
Decorator: `api.depends('state', 'order_line.invoice_status')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:540 | Không | - | invoice_status | - | - | - | - | - |

### `_compute_ipc_count`
Decorator: `api.depends('ipc_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:36 | Không | - | ipc_count | - | - | - | - | - |

### `_compute_is_expired`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:629 | Không | - | is_expired | - | - | - | - | - |

### `_compute_is_joint_venture_agreement`
Decorator: `api.depends('contract_type_id', 'contract_type_id.order_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/sale_order.py:38 | Không | - | is_joint_venture_agreement | - | - | - | - | - |

### `_compute_is_product_milestone`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order.py:39 | Không | - | is_product_milestone | - | - | - | - | - |

### `_compute_job_costing_count`
Decorator: `api.depends('name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:51 | Không | - | job_costing_count | - | - | - | - | gọi _get_job_cost_sheet |

### `_compute_job_costing_po_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:40 | Không | - | job_costing_po_count | - | - | - | - | - |

### `_compute_joint_venture_move_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/sale_order.py:12 | Không | - | joint_venture_move_count | - | - | - | - | - |

### `_compute_json_popover`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order.py:140 | Không | - | json_popover, show_json_popover | - | - | - | - | - |

### `_compute_last_invoice_date`
Decorator: `api.depends('order_line.invoice_lines')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:210 | Không | - | last_invoice_date | - | - | - | - | - |

### `_compute_milestone_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order.py:29 | Không | - | milestone_count | - | - | - | - | - |

### `_compute_mrr`
Decorator: `api.depends('order_line', 'order_line.mrr')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:176 | Không | - | mrr | - | - | - | - | - |

### `_compute_next_invoice_date`
Decorator: `api.depends('subscr_date_end', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:273 | Không | - | next_invoice_date | - | - | - | - | - |

### `_compute_partner_credit_warning`
Decorator: `api.depends('company_id', 'partner_id', 'amount_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:666 | Không | - | partner_credit_warning | - | - | 1 | - | - |

### `_compute_partner_invoice_id`
Decorator: `api.depends('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:364 | Không | - | partner_invoice_id | - | - | - | - | - |

### `_compute_partner_shipping_id`
Decorator: `api.depends('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:369 | Không | - | partner_shipping_id | - | - | - | - | - |

### `_compute_payment_due_date`
Decorator: `api.depends('is_subscription', 'state', 'payment_term_id', 'next_invoice_date', 'invoice_status', 'order_line.invoice_lines.move_id.state', 'order_line.invoice_lines.move_id.payment_state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:132 | Không | - | payment_due_date | - | - | - | - | gọi _get_to_pay_amounts |

### `_compute_picking_ids`
Decorator: `api.depends('picking_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order.py:159 | Không | - | delivery_count | - | - | - | - | - |

### `_compute_pricelist_id`
Decorator: `api.depends('partner_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:400 | Không | - | pricelist_id | - | - | - | - | - |

### `_compute_project_ids`
Decorator: `api.depends('order_line.product_id', 'order_line.project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order.py:104 | Không | - | project_count, project_ids | - | - | - | - | - |

### `_compute_purchase_order_count`
Decorator: `api.depends('order_line.purchase_line_ids.order_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order.py:16 | Không | - | purchase_order_count | - | - | - | - | gọi _get_purchase_orders |

### `_compute_quotation_note_ids`
Decorator: `api.depends('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_notes | Tùy chỉnh Xboss | models/sale_order.py:43 | Không | - | quotation_note_ids | tạo ? | - | - | - | - |

### `_compute_sale_aggregated_tax_line_ids`
Decorator: `api.depends('order_line', 'order_line.tax_id', 'order_line.price_unit', 'order_line.product_uom_qty', 'order_line.product_id', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_aggregated_tax | Tùy chỉnh Xboss | models/sale_order.py:13 | Không | - | sale_aggregated_tax_line_ids | - | - | - | - | - |

### `_compute_sale_order_template_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_management | Chuẩn Odoo | models/sale_order.py:30 | Không | - | sale_order_template_id | - | - | - | - | - |

### `_compute_section_ids`
Decorator: `api.depends('order_line')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | aspl_section_sub_total | Tùy chỉnh Xboss | models/sale_order.py:20 | Không | - | section_ids | - | - | - | - | - |

### `_compute_show_hours_recorded_button`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:72 | Không | - | show_hours_recorded_button | - | - | - | - | gọi _get_order_with_valid_service_product |

### `_compute_show_project_and_task_button`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order.py:43 | Không | - | show_create_project_button, show_project_button, show_task_button | - | - | - | - | - |

### `_compute_subscr_date_end`
Decorator: `api.depends('number_of_period', 'subscr_date_start', 'recurrence_id', 'is_upselling', 'subscription_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:232 | Không | - | - | - | - | 1 | - | - |

### `_compute_subscr_invoice_ids`
Decorator: `api.depends('origin_subscription_id.origin_subscription_child_ids.order_line.invoice_lines', 'origin_subscription_child_ids.order_line.invoice_lines', 'order_line.invoice_lines')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:97 | Không | - | subscr_invoice_count, subscr_invoice_ids | - | - | - | - | gọi _get_all_related_subscription |

### `_compute_subscription_history_count`
Decorator: `api.depends('subscription_child_ids', 'origin_subscription_child_ids', 'origin_subscription_id.origin_subscription_child_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:194 | Không | - | subscription_history_count | - | - | - | - | - |

### `_compute_subscription_type`
Decorator: `api.depends('is_subscription', 'is_renew', 'is_upselling')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:68 | Không | - | subscription_type | - | - | - | - | - |

### `_compute_tasks_ids`
Decorator: `api.depends('order_line.product_id.project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order.py:70 | Không | - | tasks_count, tasks_ids | - | - | - | - | gọi _tasks_ids_domain |

### `_compute_tax_country_id`
Decorator: `api.depends('company_id', 'fiscal_position_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:639 | Không | - | tax_country_id | - | - | - | - | - |

### `_compute_team_id`
Decorator: `api.depends('partner_id', 'user_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:447 | Không | - | team_id | - | - | - | - | - |

### `_compute_timesheet_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:25 | Không | - | timesheet_count | - | - | - | - | - |

### `_compute_timesheet_total_duration`
Decorator: `api.depends('company_id.project_time_mode_id', 'company_id.timesheet_encode_uom_id', 'order_line.timesheet_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:39 | Không | - | timesheet_total_duration | - | - | - | - | - |

### `_compute_user_id`
Decorator: `api.depends('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:434 | Không | - | user_id | - | - | - | - | - |

### `_compute_visible_project`
Decorator: `api.depends('order_line.product_id.service_tracking')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order.py:95 | Không | - | visible_project | - | - | - | - | - |

### `_compute_warehouse_id`
Decorator: `api.depends('user_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order.py:164 | Không | - | warehouse_id | - | - | - | - | - |

### `_confirm_renew`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:484 | Không | - | mrr, type | - | - | - | - | gọi _create_sale_order_logs |

### `_confirm_subscription`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:452 | Không | - | - | - | - | - | - | gọi _create_sale_order_logs,_set_next_invoice_date_when_confirm,_set_subscr_start_date_when_confirm |

### `_confirm_upselling`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:555 | Không | - | - | - | - | - | - | gọi _update_upselled_subscription_mrr,_update_upselled_subscription_order_lines,_validate_order_before_confirm_upselling |

### `_create_account_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1288 | Không | - | - | tạo account.move | - | 1 | - | - |

### `_create_analytic_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1781 | Không | - | analytic_account_id | tạo account.analytic.account | - | - | - | gọi _prepare_analytic_account_data |

### `_create_renew`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:340 | Không | - | - | tạo sale.order | - | - | These orders are not subscriptions or are upsell subscriptions, and cannot be renewed:   %s | gọi _prepare_renew_order_value |

### `_create_sale_order_logs`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:893 | Không | - | - | tạo sale.order.log | - | 1 | - | gọi _prepare_sale_order_log_values |

### `_create_upsell_activity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1744 | Không | - | - | - | - | - | - | activity_schedule,activity_unlink |

### `_cron_alert_user_before_close_subscription`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:857 | Không | - | - | - | - | - | - | gọi _prepare_domain_subscr_need_alert_before_close |

### `_cron_update_subscription_status`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:848 | Không | - | - | - | - | - | - | gọi _update_subscription_invoice_state,_update_subscription_need_close,_update_subscription_need_renew,_update_subscription_to_renew |

### `_default_order_line_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1165 | Có | 0/2 | - | - | - | - | - | - |

### `_extend_next_invoice_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:737 | Không | - | next_invoice_date | - | - | - | - | - |

### `_filter_last_subscriptions`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:1159 | Không | - | - | - | - | - | - | - |

### `_filter_product_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1895 | Không | - | - | - | - | - | - | - |

### `_filter_subscr_need_alert_before_close`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:871 | Không | - | - | - | - | - | - | gọi _get_list_alert_days |

### `_filter_subscr_need_renew`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:789 | Không | - | - | - | - | - | - | gọi _get_direct_invoices |

### `_filter_subscription_to_create_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:1146 | Không | - | - | - | - | - | - | - |

### `_find_mail_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:900 | Không | - | - | - | - | - | - | ref sale.email_template_edi_sale; gọi _get_confirmation_template |

### `_generate_downpayment_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1843 | Không | - | - | tạo sale.advance.payment.inv | - | - | - | - |

### `_get_action_add_from_catalog_extra_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1170 | Có | 0/0 | - | - | - | - | - | - |

### `_get_action_view_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order.py:210 | Không | - | - | - | - | - | - | ref stock.view_picking_form |

### `_get_all_related_subscription`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:1152 | Không | - | - | - | - | - | - | - |

### `_get_amount_residual`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sh_register_payment_so_po | Tùy chỉnh Xboss | models/sale.py:8 | Không | - | sh_amount_resisual | - | - | - | - | - |

### `_get_direct_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:937 | Không | - | - | - | - | - | - | - |

### `_get_invoice_grouping_keys`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1243 | Không | - | - | - | - | - | - | - |

### `_get_invoiced`
Decorator: `api.depends('order_line.invoice_lines')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:493 | Không | - | invoice_count, invoice_ids | - | - | - | - | - |

### `_get_job_cost_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:85 | Không | - | - | - | - | - | - | - |

### `_get_lang`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1971 | Không | - | - | - | - | - | - | - |

### `_get_list_alert_days`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:995 | Không | - | - | - | - | - | - | - |

### `_get_mail_template_subscription`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:1053 | Không | - | - | - | - | - | - | ref xb_sale_subscription.mail_template_request_subscription_payment,xb_sale_subscription.mail_template_notice_before_close_subscription,xb_sale_subscription.mail_template_notice_when_renew_subscriptio |

### `_get_name_portal_content_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1707 | Không | - | - | - | - | - | - | - |

### `_get_name_tax_totals_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1712 | Không | - | - | - | - | - | - | - |

### `_get_note_url`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:360 | Không | - | - | - | - | - | - | - |

### `_get_order_lines_to_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1612 | Không | - | - | - | - | - | - | - |

### `_get_order_with_valid_service_product`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:77 | Không | - | - | - | - | - | - | - |

### `_get_origin_subscription`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:925 | Không | - | - | - | - | - | - | - |

### `_get_portal_return_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1702 | Không | - | - | - | - | - | - | ref sale.action_quotations_with_onboarding |

### `_get_prepaid_service_lines_to_upsell`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:87 | Không | - | - | - | - | - | - | - |

### `_get_prepayment_required_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1815 | Không | - | - | - | - | - | - | - |

### `_get_product_catalog_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1177 | Có | 0/0 | - | - | - | - | - | - |

### `_get_product_catalog_order_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1861 | Có | 1/2 | - | - | - | - | - | - |

### `_get_product_catalog_record_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1878 | Không | - | - | - | - | - | - | - |

### `_get_product_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1886 | Không | - | - | - | - | - | - | gọi _filter_product_documents |

### `_get_purchase_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order.py:54 | Không | - | - | - | - | - | - | - |

### `_get_report_base_filename`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1716 | Không | - | - | - | - | - | - | - |

### `_get_to_pay_amounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:288 | Không | - | - | - | - | - | - | - |

### `_get_update_prices_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1257 | Không | - | - | - | - | - | - | - |

### `_handle_subscription_child_after_renewed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:697 | Không | - | - | - | - | - | - | gọi _prepare_domain_get_subscr_child_after_renewed |

### `_has_to_be_signed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1659 | Không | - | - | - | - | - | - | - |

### `_init_column`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order.py:47 | Có | 0/5 | - | - | 1 | - | - | - |

### `_inverse_tax_totals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_aggregated_tax | Tùy chỉnh Xboss | models/sale_order.py:33 | Không | - | - | - | - | - | - | - |

### `_is_confirmation_amount_reached`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1829 | Không | - | - | - | - | - | - | gọi _get_prepayment_required_amount |

### `_is_paid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1959 | Không | - | - | - | - | - | - | - |

### `_is_readonly`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1947 | Không | - | - | - | - | - | - | - |

### `_log_decrease_ordered_quantity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order.py:243 | Không | - | - | - | - | - | - | - |

### `_name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_expense | Chuẩn Odoo | models/sale_order.py:15 | Có | 0/1 | - | - | - | 1 | - | - |

### `_nothing_to_invoice_error_message`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1246 | Không | - | - | - | - | - | - | - |

### `_notify_by_email_prepare_rendering_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1542 | Có | 0/6 | - | - | - | - | - | - |

### `_notify_get_recipients_groups`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1505 | Có | 0/6 | - | - | - | - | - | nuốt lỗi; gọi _has_to_be_paid,_has_to_be_signed,get_portal_last_transaction |

### `_onchange_advance_pay_percentage`
Decorator: `api.onchange('advance_pay_percentage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_customer_contract_odoo | Tùy chỉnh Xboss | models/customer_contract.py:76 | Không | - | advance_payment_amount | - | - | - | - | - |

### `_onchange_commitment_date`
Decorator: `api.onchange('commitment_date', 'expected_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:742 | Không | - | - | - | - | - | - | - |

### `_onchange_company_id`
Decorator: `api.onchange('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_management | Chuẩn Odoo | models/sale_order.py:97 | Không | - | - | - | - | - | - | gọi _compute_sale_order_template_id |

### `_onchange_company_id_warning`
Decorator: `api.onchange('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:754 | Không | - | show_update_pricelist | - | - | - | - | - |

### `_onchange_contract_project_id`
Decorator: `api.onchange('contract_project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_customer_contract_odoo | Tùy chỉnh Xboss | models/customer_contract.py:97 | Không | - | analytic_account_id | - | - | - | - | - |

### `_onchange_fpos_id_show_update_fpos`
Decorator: `api.onchange('fiscal_position_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:769 | Không | - | show_update_fpos | - | - | - | - | - |

### `_onchange_partner_id`
Decorator: `api.onchange('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_management | Chuẩn Odoo | models/sale_order.py:132 | Không | - | - | - | - | - | - | gọi _onchange_sale_order_template_id |

### `_onchange_partner_id_warning`
Decorator: `api.onchange('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:777 | Không | - | partner_id | - | - | - | - | - |

### `_onchange_partner_shipping_id`
Decorator: `api.onchange('partner_shipping_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order.py:176 | Không | - | warning | - | - | - | - | - |

### `_onchange_prepayment_percent`
Decorator: `api.onchange('prepayment_percent')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:807 | Không | - | require_payment | - | - | - | - | - |

### `_onchange_pricelist_id_show_update_prices`
Decorator: `api.onchange('pricelist_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:803 | Không | - | show_update_pricelist | - | - | - | - | - |

### `_onchange_project_id`
Decorator: `api.onchange('project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order.py:121 | Không | - | analytic_account_id | - | - | - | - | - |

### `_onchange_sale_order_template_id`
Decorator: `api.onchange('sale_order_template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_management | Chuẩn Odoo | models/sale_order.py:104 | Không | - | order_line, sale_order_option_ids | tạo ?; tạo ? | - | - | - | - |

### `_onchange_subscr_date_start`
Decorator: `api.onchange('is_subscription', 'subscr_date_start', 'recurrence_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:269 | Không | - | - | - | - | - | - | - |

### `_phone_get_number_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1566 | Không | - | - | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | populate/sale_order.py:16 | Không | - | partner_id, pricelist_id, user_id | - | - | - | - | - |

### `_prepare_context_to_send_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:1003 | Không | - | days_until_close | - | - | - | - | - |

### `_prepare_domain_get_subscr_child_after_renewed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:687 | Không | - | - | - | - | - | - | - |

### `_prepare_domain_subscr_need_alert_before_close`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:1090 | Không | - | - | - | - | - | - | gọi _get_list_alert_days |

### `_prepare_down_payment_section_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1792 | Không | - | - | - | - | - | - | - |

### `_prepare_order_lines_value_to_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:623 | Không | - | - | - | - | - | - | - |

### `_prepare_renew_order_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:406 | Không | - | - | - | - | - | - | gọi _calculate_next_invoice_date,_get_origin_subscription,copy_data |

### `_prepare_sale_order_log_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:911 | Không | - | event_date | - | - | - | - | gọi _get_origin_subscription |

### `_prepare_subscr_to_close_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:1108 | Không | - | - | - | - | - | - | - |

### `_prepare_subscr_to_generate_invoice_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:1127 | Không | - | - | - | - | - | - | - |

### `_prepare_subscr_to_renew_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:1117 | Không | - | - | - | - | - | - | - |

### `_prepare_subscr_to_update_invoice_status_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:1080 | Không | - | - | - | - | - | - | - |

### `_prepare_subscr_to_update_state_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:1067 | Không | - | - | - | - | - | - | - |

### `_prepare_upsell_order_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:429 | Không | - | - | - | - | - | - | gọi _get_origin_subscription,copy_data |

### `_prepare_upsell_to_close_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:1138 | Không | - | - | - | - | - | - | - |

### `_recompute_taxes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1137 | Không | - | show_update_fpos | - | - | - | - | - |

### `_reset_has_displayed_warning_upsell_order_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:144 | Không | - | - | - | - | - | - | - |

### `_search_has_discount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale | Tùy chỉnh Xboss | models/sale_order.py:24 | Không | - | - | - | - | - | Invalid domain operator %s; Invalid domain right operand %s | - |

### `_search_invoice_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:503 | Không | - | - | - | 1 | - | - | - |

### `_search_subscr_invoice_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:110 | Không | - | - | - | - | - | - | - |

### `_search_tasks_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order.py:55 | Không | - | - | - | - | - | - | - |

### `_send_mail_subscription`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:1021 | Không | - | - | - | - | - | - | gọi _get_mail_template_subscription,_prepare_context_to_send_mail |

### `_send_order_confirmation_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1017 | Không | - | - | - | - | - | - | gọi _get_confirmation_template,_send_order_notification_mail |

### `_send_order_notification_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1037 | Không | - | - | - | - | - | - | message_post_with_source |

### `_send_payment_succeeded_for_order_mail`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1026 | Không | - | - | - | - | - | - | ref sale.mail_template_sale_payment_executed; gọi _send_order_notification_mail |

### `_set_next_invoice_date_when_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:472 | Không | - | next_invoice_date | - | - | - | - | gọi _calculate_next_invoice_date |

### `_set_subscr_start_date_when_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:467 | Không | - | subscr_date_start | - | - | - | - | - |

### `_shorten_urls_text`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_desc_short_link | Tùy chỉnh Xboss | models/sale_order.py:15 | Không | - | - | - | - | 1 | - | - |

### `_should_be_locked`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:984 | Không | - | - | - | - | - | - | - |

### `_show_cancel_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1109 | Không | - | - | - | - | - | - | - |

### `_tasks_ids_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order.py:173 | Không | - | - | - | - | - | - | - |

### `_track_finalize`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1484 | Có | 1/0 | - | - | - | 1 | - | - |

### `_track_subtype`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1571 | Có | 2/0 | - | - | - | - | - | ref sale.mt_order_confirmed,sale.mt_order_sent |

### `_unlink_except_draft`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:112 | Không | - | - | - | - | - | You cannot delete Sale Contracts that are not in Draft state. | - |

### `_unlink_except_draft_or_cancel`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:843 | Không | - | - | - | - | - | You can not delete a sent quotation or a confirmed sales order. You must first cancel it. | - |

### `_update_order_line_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1902 | Không | - | - | tạo sale.order.line | - | - | - | - |

### `_update_subscription_invoice_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:831 | Không | - | - | - | - | - | - | gọi _prepare_subscr_to_update_invoice_status_domain |

### `_update_subscription_need_close`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:812 | Không | - | - | - | - | - | - | gọi _prepare_subscr_to_close_domain,_prepare_upsell_to_close_domain |

### `_update_subscription_need_renew`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:823 | Không | - | - | - | - | - | - | gọi _prepare_subscr_to_renew_domain |

### `_update_subscription_to_renew`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:798 | Không | - | to_renew | - | - | - | - | gọi _prepare_subscr_to_update_state_domain |

### `_update_upselled_subscription_mrr`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:608 | Không | - | - | - | - | - | - | gọi _create_sale_order_logs |

### `_update_upselled_subscription_order_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:588 | Không | - | order_line | - | - | - | - | - |

### `_validate_order_before_confirm_upselling`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:542 | Không | - | - | - | - | - | You can not confirm a upsell subscription when the original subscription in state 'Locked'.; You can not confirm a upsell subscription when the original subscription has been expired. | - |

### `_validate_order_before_upselling`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:393 | Không | - | - | - | - | - | These orders are not subscriptions or already are upsell orders, and cannot be upsold:  %s; The subscription %s is outdated! | - |

### `_validate_order_lines_in_subscription`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:388 | Không | - | - | - | - | - | The subscription %s must contain subscription product. | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1066 | Không | - | - | - | - | - | You cannot cancel a locked order. Please unlock it first. | ref sale.sale_order_cancel_view_form; mở sale.order.cancel; gọi _action_cancel,_show_cancel_wizard |

### `action_confirmation_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_backdate | Tùy chỉnh Xboss | models/sale_order.py:20 | Không | - | - | - | - | - | - | ref xb_sale_backdate.wizard_confirm_sale_form_view |

### `action_create_amendment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_amendment | Tùy chỉnh Xboss | models/sale_order.py:61 | Không | - | - | tạo sale.amendment | - | - | You can only create an amendment for a confirmed Sale Order. | mở sale.amendment |

### `action_create_project`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order.py:176 | Không | - | - | - | - | - | - | mở ir.actions.act_window_close |

### `action_create_task_deliverable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/sale_order.py:9 | Không | - | - | - | - | - | - | ref xb_job_deliverable.subcontractor_job_project_progress_report_action,xb_job_deliverable.project_progress_report_form |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:862 | Không | - | signature, signed_by, signed_on, state | - | - | - | - | - |

### `action_invoice_create`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/sale_order.py:111 | Có | 2/0 | - | - | - | - | These sale order(s): '%s' were auto generated by inter company transactions, so you can't create invoices for them.These invoices will be auto generated when the source invoices were validated. | - |

### `action_joint_venture_advance_payment_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/sale_order.py:22 | Không | - | - | - | - | - | - | - |

### `action_lock`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1060 | Không | - | locked | - | - | - | - | - |

### `action_open_discount_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:852 | Không | - | - | - | - | - | - | mở sale.order.discount |

### `action_open_picking_invoice_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_picking_invoice | Tùy chỉnh Xboss | models/sale_order.py:10 | Không | - | - | - | - | - | Invoices can only be created from confirmed sales orders. | - |

### `action_open_subscription_history`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:363 | Không | - | - | - | - | - | - | - |

### `action_open_subscription_logs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:369 | Không | - | - | - | - | - | - | gọi _get_origin_subscription |

### `action_open_task_deliverable`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/sale_order.py:24 | Không | - | - | - | - | - | - | ref xb_job_deliverable.subcontractor_job_project_progress_report_action |

### `action_preview_sale_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1119 | Không | - | - | - | - | - | - | mở ir.actions.act_url |

### `action_quotation_send`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:871 | Không | - | - | - | - | - | - | mở mail.compose.message; gọi _find_mail_template |

### `action_quotation_sent`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:931 | Không | - | state | - | - | - | Only draft orders can be marked as sent directly. | gọi write |

### `action_renew`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:315 | Không | - | - | - | - | - | - | ref xb_sale_subscription.view_order_subscription_form; gọi _create_renew |

### `action_shorten_urls_in_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_desc_short_link | Tùy chỉnh Xboss | models/sale_order.py:7 | Không | - | - | - | - | - | - | - |

### `action_unlock`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1063 | Không | - | locked | - | - | - | - | - |

### `action_update_prices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1142 | Không | - | - | - | - | - | - | message_post; gọi message_post |

### `action_update_taxes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1127 | Không | - | - | - | - | - | - | message_post; gọi _recompute_taxes,message_post |

### `action_upsell`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order.py:326 | Không | - | - | - | - | - | - | ref xb_sale_subscription.view_order_subscription_form; gọi _prepare_upsell_order_value,_validate_order_before_upselling |

### `action_view_amendments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_amendment | Tùy chỉnh Xboss | models/sale_order.py:50 | Không | - | - | - | - | - | - | mở sale.amendment |

### `action_view_appendices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_customer_contract_extend | Tùy chỉnh Xboss | models/customer_contract.py:8 | Không | - | context, domain | - | - | - | - | - |

### `action_view_customer_ipc`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_customer_contract_odoo | Tùy chỉnh Xboss | models/customer_contract.py:90 | Không | - | domain | - | - | - | - | - |

### `action_view_delivery`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order.py:190 | Không | - | - | - | - | - | - | gọi _get_action_view_picking |

### `action_view_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1215 | Không | - | default_invoice_payment_term_id, default_partner_id, default_partner_shipping_id | - | - | - | - | ref account.view_move_form |

### `action_view_job_cost_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:92 | Không | - | context | - | - | - | - | gọi _get_job_cost_sheet |

### `action_view_job_cost_sheet_purchase_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:105 | Không | - | - | - | - | - | - | - |

### `action_view_joint_venture_advance_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_joint_venture_agreement | Tùy chỉnh Xboss | models/sale_order.py:16 | Không | - | - | - | - | - | - | - |

### `action_view_milestone`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order.py:222 | Không | - | - | - | - | - | - | ref sale_project.sale_project_milestone_view_tree; mở project.milestone |

### `action_view_project_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order.py:197 | Không | - | res_id, views | - | - | - | - | mở ir.actions.act_window_close |

### `action_view_purchase_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order.py:34 | Không | - | domain, name, res_id, view_mode | - | - | - | - | gọi _get_purchase_orders |

### `action_view_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order.py:138 | Không | - | - | - | - | - | - | ref project.view_task_tree2,project.view_task_form2,project.view_task_kanban_inherit_view_default_project; mở ir.actions.act_window_close; gọi _tasks_ids_domain |

### `action_view_timesheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:108 | Không | - | context, domain, help | - | - | - | - | mở ir.actions.act_window_close |

### `add_option_to_order_with_taxcloud`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1937 | Không | - | - | - | - | - | - | - |

### `check_partner_id`
Decorator: `api.constrains('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/sale_orders.py:39 | Không | - | - | - | - | - | The customer must be equal to the blanket order lines customer | - |

### `copy_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:827 | Có | 2/0 | - | tạo ? | - | - | - | - |

### `custom_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_sale_report | Tùy chỉnh Xboss | models/sale_order.py:6 | Có | 0/11 | contact, index_map, salesperson_contact_display, salesperson_contact_display_static_dept, salesperson_department_name | - | - | 1 | - | - |

### `get_empty_list_help`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1723 | Có | 1/0 | - | - | - | - | - | - |

### `get_portal_last_transaction`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1608 | Không | - | - | - | - | 1 | - | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:298 | Không | - | - | - | - | - | - | - |

### `inter_company_create_purchase_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/sale_order.py:52 | Không | - | client_order_ref, inter_comp_purchase_order_line_id | tạo ?; tạo ? | - | 5 | Inter company user of company %s doesn't have enough access rights | gọi write |

### `onchange`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:730 | Có | 2/0 | - | - | - | - | - | - |

### `payment_action_capture`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1593 | Không | - | - | - | - | 1 | - | - |

### `payment_action_void`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1601 | Không | - | - | - | - | 1 | - | - |

### `validate_taxes_on_sales_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order.py:1940 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_quotations_salesteams | Quotations | tree,form,calendar,graph,kanban,pivot | [] | {                 'search_default_team_id': [active_id],                 'default_team_id': active_id,                 'show_address': 1,             } | sale |
| action_quotation_form | New Quotation | form | - | {                 'search_default_team_id': [active_id],                 'default_team_id': active_id,                 'default_user_id': uid,         } | sale |
| action_orders_salesteams | Sales Orders | tree,form,calendar,graph,kanban,pivot | [('state','not in',('draft','sent','cancel'))] | {                 'search_default_team_id': [active_id],                 'default_team_id': active_id,             } | sale |
| action_orders_to_invoice_salesteams | Sales Orders | tree,form,calendar,graph,kanban,pivot | [('invoice_status','=','to invoice')] | {                 'search_default_team_id': [active_id],                 'default_team_id': active_id,             } | sale |
| act_res_partner_2_sale_order | Quotations and Sales | tree,kanban,form,graph | - | {'default_partner_id': active_id} | sale |
| action_orders | Sales Orders | tree,kanban,form,calendar,pivot,graph,activity | [('state', 'not in', ('draft', 'sent', 'cancel'))] | {} | sale |
| action_quotations_with_onboarding | Quotations | tree,kanban,form,calendar,pivot,graph,activity | - | {'search_default_my_quotation': 1} | sale |
| action_quotations | Quotations | tree,kanban,form,calendar,pivot,graph,activity | - | {'search_default_my_quotation': 1} | sale |
| action_orders_to_invoice | Orders to Invoice | tree,form,calendar,graph,pivot,kanban,activity | [('invoice_status','=','to invoice')] | {'create': False} | sale |
| action_orders_upselling | Orders to Upsell | tree,form,calendar,graph,pivot,kanban,activity | [('invoice_status','=','upselling')] | {'create': False} | sale |
| action_customer_contract_sale | Customer Contracts | tree,kanban,form,calendar,pivot,graph,activity | [('is_customer_contract','=', True)] | {                 'default_is_customer_contract': True,                  } | sale_customer_contract_odoo |
| sale_subscription_action | Subscription | kanban,tree,form,pivot,graph,activity | [('is_subscription', '=', True)] | {                 'default_is_subscription': 1             } | xb_sale_subscription |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_sale_quotations | - | - | sales_team.group_sale_salesman | sale |
| menu_sale_order | Orders | - | sales_team.group_sale_salesman | sale |
| menu_sale_order_invoice | - | - | - | sale |
| menu_sale_order_upselling | - | - | - | sale |
| menu_customer_contract | Customer Contracts | sale.sale_order_menu | sales_team.group_sale_salesman | sale_customer_contract_odoo |
| sale_subscription_menu_action | Subscriptions | sale_subscription_menu | sales_team.group_sale_salesman | xb_sale_subscription |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_saleorder | Quotation / Order | qweb-pdf | sale.report_saleorder | - | sale |
| action_report_pro_forma_invoice | PRO-FORMA Invoice | qweb-pdf | sale.report_saleorder_pro_forma | - | sale |
| timesheet_report_sale_order | Timesheets | qweb-pdf | sale_timesheet.report_timesheet_sale_order | - | sale_timesheet |
| report_cc1_sale_quotation | [CC1-KDVT-01-BM08] Other Material Quotation | controller | cc1_sale_order_quotation | - | cc1_sale_report |
| act_report_cc1_bao_gia_vat_tu_thep | [CC1-KDVT-01-BM06] Steel Material Quotation | controller | cc1_bao_gia_vat_tu_thep | - | cc1_sale_report |
| act_report_bao_gia_vat_tu_thep_trading | [CC1-KDVT-01-BM06] Steel Material Quotation (Trading) | controller | bao_gia_vat_tu_thep_trading | - | cc1_sale_report |
| act_report_bao_gia_vat_tu_thep_trading_pdf | [CC1-KDVT-01-BM06] Steel Material Quotation (Trading - PDF) | controller | bao_gia_vat_tu_thep_trading_pdf | - | cc1_sale_report |
| act_report_cc1_bao_gia_vat_tu_thep_va_khac_trading | [CC1-KDVT-01-BM06] Others And Steel Material Quotation (Trading) | controller | cc1_bao_gia_vat_tu_thep_va_khac_trading | - | cc1_sale_report |
| act_report_cc1_bao_gia_vat_tu_thep_va_khac_trading_pdf | [CC1-KDVT-01-BM06] Others And Steel Material Quotation (Trading - PDF) | controller | cc1_bao_gia_vat_tu_thep_va_khac_trading_pdf | - | cc1_sale_report |

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| cron_update_subscription_status | Subscription: Update Subscription Status | 1 hours | True | model._cron_update_subscription_status() | xb_sale_subscription |
| cron_alert_before_close_subscription | Subscription: Alert Before Close Subscription | 1 days | True | model._cron_alert_user_before_close_subscription() | xb_sale_subscription |

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| model_sale_order_action_quotation_sent | Mark Quotation as Sent | code | sale.model_sale_order | sale |
| model_sale_order_action_share | Share | code | sale.model_sale_order | sale |
| action_shorten_urls_in_name | Shorten URLs in Line's Description | code | sale.model_sale_order | xb_sale_desc_short_link |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| email_template_edi_sale | Sales: Send Quotation | {{ object.company_id.name }} {{ object.state in ('draft', 'sent') and (ctx.get('proforma') and 'Proforma' or 'Quotation') or 'Order' }} (Ref {{ object.name or 'n/a' }}) | - | {{ object.partner_id.id }} | sale |
| mail_template_sale_confirmation | Sales: Order Confirmation | {{ object.company_id.name }} {{ (object.get_portal_last_transaction().state == 'pending') and 'Pending Order' or 'Order' }} (Ref {{ object.name or 'n/a' }}) | - | {{ object.partner_id.id }} | sale |
| mail_template_sale_payment_executed | Sales: Payment Done | {{ object.company_id.name }} {{ (object.get_portal_last_transaction().state == 'pending') and 'Pending Order' or 'Order' }} (Ref {{ object.name or 'n/a' }}) | - | {{ object.partner_id.id }} | sale |
| sale.mail_template_sale_cancellation | Sales: Order Cancellation | {{ object.company_id.name }} {{ object.type_name }} Cancelled (Ref {{ object.name or 'n/a' }}) | - | {{ object.partner_id.id }} | sale |
| mail_template_request_subscription_payment | Subscription: Request Subscription Payment | [{{ object.company_id.name }}] Your Subscription {{ object.name }} needs to pay | - | {{object.partner_id.id}} | xb_sale_subscription |
| mail_template_notice_before_close_subscription | Subscription: Notice before close Subscription | [{{ object.company_id.name }}] Your Subscription {{ object.name }} is about to be expired | - | {{object.partner_id.id}} | xb_sale_subscription |
| mail_template_notice_when_renew_subscription | Subscription: Notice when renew Subscription | [{{ object.company_id.name }}] Your Subscription {{ object.name }} has been renewed | - | {{object.partner_id.id}} | xb_sale_subscription |
| mail_template_notice_when_upsell_subscription | Subscription: Upsell | [{{ object.company_id.name }}] Your Subscription {{ object.name }} has been updated | - | {{ object.partner_id.id }} | xb_sale_subscription |
| mail_template_notice_when_close_subscription | Subscription: Notice when close Subscription | [{{ object.company_id.name }}] Your Subscription {{ object.name }} has been closed | - | {{object.partner_id.id}} | xb_sale_subscription |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| sale_order_comp_rule | Sales Order multi-company | [('company_id', 'in', company_ids)] | - | - | sale |
| sale_order_rule_portal | Portal Personal Quotations/Sales Orders | [('message_partner_ids','child_of',[user.commercial_partner_id.id])] | ['base.group_portal'] | {'read': 'True', 'write': 'True', 'create': 'False', 'unlink': 'True'} | sale |
| sale_order_personal_rule | Personal Orders | ['\|',('user_id','=',user.id),('user_id','=',False)] | ['sales_team.group_sale_salesman'] | - | sale |
| sale_order_see_all | All Orders | [(1,'=',1)] | ['sales_team.group_sale_salesman_all_leads'] | - | sale |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| subcontractor.contract | Subcontractor Contract | SUB/CONTRACT/ | 5 | - | purchase_subcontractor_contract_odoo |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_portal` | R--- | sale |
| `account.group_account_readonly` | R--- | sale |
| `account.group_account_invoice` | RW-- | sale |
| `account.group_account_user` | RW-- | sale |
| `sales_team.group_sale_salesman` | RWC- | sale |
| `sales_team.group_sale_manager` | RWCD | sale |
| `stock.group_stock_user` | RW-- | sale_stock |
| `project.group_project_manager` | R--- | sale_project |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_portal` | Portal | - |
| `base.base.group_portal` | - | - |
| `sales_team.group_sale_salesman` | User: Own Documents Only | base.group_user |
| `sales_team.group_sale_salesman_all_leads` | User: All Documents | group_sale_salesman |
| `sales_team.group_sale_manager` | Administrator | group_sale_salesman_all_leads, mail.group_mail_template_editor |
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_invoice` | Billing | base.group_user |
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `project.base.group_portal` | - | group_project_milestone |
| `project.group_project_manager` | Administrator | group_project_user, mail.group_mail_template_editor |
| `stock.base.group_portal` | - | stock.group_production_lot |
| `stock.group_stock_user` | User | base.group_user |
| `website.base.group_portal` | - | website.website_page_controller_expose |
| `hr_timesheet.project.group_project_manager` | - | hr_timesheet.group_hr_timesheet_approver |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `xb_account_accountant.account.group_account_invoice` | - | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_sale_analytic/models/sale_order.py:8 update_analytic_distribution | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sudo | Trung bình | xb_inter_company_sale_purchase/models/sale_order.py:19 _action_cancel | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_inter_company_sale_purchase/models/sale_order.py:52 inter_company_create_purchase_order | Chạy quyền hệ thống (5 chỗ) |
| sudo | Trung bình | xb_inter_company_sale_purchase/models/sale_order.py:91 _generate_inter_comp_sequence | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_inter_company_sale_purchase_contract/models/sale_order.py:25 _generate_inter_comp_sequence | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_inter_company_sale_purchase/models/sale_order.py:94 _prepare_inter_comp_purchase_order_data | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_sale_backdate/models/sale_order.py:20 action_confirmation_wizard | Tham chiếu cứng: xb_sale_backdate.wizard_confirm_sale_form_view |
| sudo | Trung bình | xb_sale_desc_short_link/models/sale_order.py:15 _shorten_urls_text | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_sale_subscription/models/sale_order.py:232 _compute_subscr_date_end | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_sale_subscription/models/sale_order.py:315 action_renew | Tham chiếu cứng: xb_sale_subscription.view_order_subscription_form |
| env_ref | Trung bình | xb_sale_subscription/models/sale_order.py:326 action_upsell | Tham chiếu cứng: xb_sale_subscription.view_order_subscription_form |
| sudo | Trung bình | xb_sale_subscription/models/sale_order.py:708 _calculate_next_invoice_date | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_sale_subscription/models/sale_order.py:893 _create_sale_order_logs | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_sale_subscription/models/sale_order.py:1053 _get_mail_template_subscription | Tham chiếu cứng: xb_sale_subscription.mail_template_request_subscription_payment, xb_sale_subscription.mail_template_notice_before_close_subscription, xb_sale_subscription.mail_template_notice_when_re |
| sudo | Trung bình | cc1_sale_report/models/sale_order.py:6 custom_report | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_job_deliverable/models/sale_order.py:9 action_create_task_deliverable | Tham chiếu cứng: xb_job_deliverable.subcontractor_job_project_progress_report_action, xb_job_deliverable.project_progress_report_form |
| env_ref | Trung bình | xb_job_deliverable/models/sale_order.py:24 action_open_task_deliverable | Tham chiếu cứng: xb_job_deliverable.subcontractor_job_project_progress_report_action |
| stacked_overrides | Trung bình | action_confirm | 4 module Xboss lần lượt ghi đè hàm này (sale_blanket_order, xb_inter_company_sale_purchase, xb_sale_backdate, xb_sale_subscription); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| stacked_overrides | Trung bình | _prepare_invoice | 4 module Xboss lần lượt ghi đè hàm này (el_global_analytic_distribution, xb_sale_analytic, xb_sale_subscription, account_invoice_pricelist_sale); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| sensitive_button_no_group | Trung bình | machine_repair_management/views/machine_repair_invoice.xml machine_repair_button | Nút Manager Approval (manager_approved) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_job_costing_management/views/sale_order_views.xml view_sale_contract_form | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_job_costing_management/views/sale_order_views.xml view_sale_contract_form | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_job_costing_management/views/sale_order_views.xml view_sale_contract_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_job_costing_management/views/sale_order_views.xml view_sale_contract_form | Nút Set to Quotation (action_draft) không giới hạn nhóm trên view |
| todo_debug | Thấp | xb_sale_subscription/models/sale_order.py:232 _compute_subscr_date_end | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_sale_subscription/models/sale_order.py:340 _create_renew | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_sale_subscription/models/sale_order.py:484 _confirm_renew | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_sale_subscription/models/sale_order.py:708 _calculate_next_invoice_date | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_sale_subscription/models/sale_order.py:848 _cron_update_subscription_status | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_sale_subscription/models/sale_order.py:857 _cron_alert_user_before_close_subscription | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_sale/models/sale_order.py:16 | Trường days_to_confirm không có trên view nào đã quét |
| field_not_on_view | Thấp | sh_register_payment_so_po/models/sale.py:16 | Trường sh_amount_resisual không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_inter_company_sale_purchase/models/sale_order.py:8 | Trường auto_generated không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_inter_company_sale_purchase/models/sale_order.py:9 | Trường inter_comp_purchase_order_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_subscription/models/sale_order.py:24 | Trường mrr không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_subscription/models/sale_order.py:27 | Trường origin_subscription_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_subscription/models/sale_order.py:28 | Trường origin_subscription_child_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_subscription/models/sale_order.py:30 | Trường subscription_child_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_subscription/models/sale_order.py:42 | Trường mrr_log_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_subscription/models/sale_order.py:43 | Trường actual_sale_order_log_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_subscription/models/sale_order.py:49 | Trường subscr_invoice_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_subscription/models/sale_order.py:51 | Trường subscr_invoice_count không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_subscription/models/sale_order.py:53 | Trường amount_to_pay không có trên view nào đã quét |
| field_not_on_view | Thấp | deliverable_payment_plan/models/payment_plan.py:59 | Trường deliverable_plan_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_amendment/models/sale_order.py:21 | Trường has_amendment không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_joint_venture_agreement/models/sale_order.py:9 | Trường joint_venture_move_ids không có trên view nào đã quét |
| overrides_core | Thông tin | xb_sale_crm/models/sale_order.py:10 _rec_names_search | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_crm/models/sale_order.py:14 _compute_display_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_ipc/models/sale_order.py:12 _compute_display_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order.py:89 _compute_payment_term_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_adjust/models/sale_order.py:16 _compute_amounts | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_adjust/models/sale_order.py:9 _compute_tax_totals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_aggregated_tax/models/sale_order.py:22 _compute_tax_totals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order.py:82 _compute_type_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order.py:224 _compute_access_url | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | sale_customer_contract_odoo/models/customer_contract.py:83 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | sale_blanket_order/models/sale_orders.py:25 action_confirm | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_inter_company_sale_purchase/models/sale_order.py:26 action_confirm | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_backdate/models/sale_order.py:14 action_confirm | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order.py:374 action_confirm | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_backdate/models/sale_order.py:7 _prepare_confirmation_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order.py:378 _action_confirm | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_inter_company_sale_purchase/models/sale_order.py:19 _action_cancel | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order.py:977 _action_cancel | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | el_global_analytic_distribution/models/sale_order.py:20 _prepare_invoice | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_analytic/models/sale_order.py:17 _prepare_invoice | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order.py:778 _prepare_invoice | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | account_invoice_pricelist_sale/models/sale_order.py:9 _prepare_invoice | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order.py:666 _get_invoiceable_lines | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_picking_invoice/models/sale_order.py:24 _get_invoiceable_lines | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order.py:680 _create_invoices | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_inter_company_sale_purchase/models/sale_order.py:12 message_post | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order.py:661 _force_lines_to_invoice_policy_order | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order.py:886 _get_default_payment_link_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order.py:655 _has_to_be_paid | Ghi đè hàm chuẩn Odoo |
| cron | Thông tin | xb_sale_subscription/data/crons.xml | Cron Subscription: Update Subscription Status (1 hours) |
| cron | Thông tin | xb_sale_subscription/data/crons.xml | Cron Subscription: Alert Before Close Subscription (1 days) |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: xb_mrp_betong
