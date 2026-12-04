# Hồ sơ kỹ thuật: `sale.order.line`

Mô tả: Sales Order Line  
Loại: model  
Kế thừa: `analytic.mixin`, `subscription.line.mixin`, `wbs.code.mixin`, `order.line.stock.mixin`  
Thuộc tính: _description=Sales Order Line, _rec_names_search=['name', 'order_id.name'], _order=order_id, sequence, wbs_sort_key, id, _check_company_auto=True

## Số liệu

- Trường: 88 (Xboss 22, chuẩn bị sửa 6)
- Hàm: 168 (ghi đè hàm chuẩn 17, ghi đè không gọi super 1)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 5
- Phát hiện: {'Cao': 3, 'Trung bình': 1, 'Thấp': 23, 'Thông tin': 23}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| sale | Chuẩn Odoo | define | models/sale_order_line.py:14 |
| sale | Chuẩn Odoo | extend | populate/sale_order.py:53 |
| sale_customer_contract_odoo | Tùy chỉnh Xboss | extend | models/sale_order_line.py:5 |
| sale_management | Chuẩn Odoo | extend | models/sale_order_line.py:7 |
| sale_purchase | Chuẩn Odoo | extend | models/sale_order_line.py:12 |
| sale_stock | Chuẩn Odoo | extend | models/sale_order_line.py:12 |
| xb_product_manufacturer | Tùy chỉnh Xboss | extend | models/sale_order.py:15 |
| xb_sale | Tùy chỉnh Xboss | extend | models/sale_order_line.py:15 |
| aspl_section_sub_total | Tùy chỉnh Xboss | extend | models/sale_order.py:25 |
| el_global_analytic_distribution | Tùy chỉnh Xboss | extend | models/sale_order.py:28 |
| gt_secondary_uom | Tùy chỉnh Xboss | extend | models/sale_order.py:16 |
| product_approval_management | Tùy chỉnh Xboss | extend | models/sale_order_line.py:24 |
| sale_blanket_order | Tùy chỉnh Xboss | extend | models/sale_orders.py:51 |
| sale_service | Chuẩn Odoo | extend | models/sale_order_line.py:11 |
| xb_inter_company_sale_purchase | Tùy chỉnh Xboss | extend | models/sale_order_line.py:4 |
| xb_sale_analytic | Tùy chỉnh Xboss | extend | models/sale_order.py:25 |
| xb_sale_desc_short_link | Tùy chỉnh Xboss | extend | models/sale_order_line.py:4 |
| xb_sale_subscription | Tùy chỉnh Xboss | extend | models/sale_order_line.py:10 |
| sale_project | Chuẩn Odoo | extend | models/sale_order_line.py:12 |
| xb_product_manufacturer_secondary_uom | Tùy chỉnh Xboss | extend | models/sale_order.py:6 |
| sale_timesheet | Chuẩn Odoo | extend | models/sale_order.py:160 |
| xb_sale_blanket_order | Tùy chỉnh Xboss | extend | models/sale_order_line.py:31 |
| cc1_sales | Tùy chỉnh Xboss | extend | models/sale_order_line.py:3 |
| xb_sale_qty_change_no_recompute | Tùy chỉnh Xboss | extend | models/sale_order_line.py:3 |
| xb_account_ipc | Tùy chỉnh Xboss | extend | models/sale_order.py:24 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/sale_order.py:118 |
| xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | extend | models/sale_order.py:4 |
| xb_job_deliverable | Tùy chỉnh Xboss | extend | models/sale_order_line.py:4 |
| deliverable_payment_plan | Tùy chỉnh Xboss | extend | models/payment_plan.py:48 |
| xb_sale_amendment | Tùy chỉnh Xboss | extend | models/sale_order_line.py:5 |
| xb_account_adjust | Tùy chỉnh Xboss | extend | models/sale_order_line.py:4 |
| hotfix_xb_account_adjust_3 | Tùy chỉnh Xboss | extend | models/sale_order_line.py:4 |
| xb_purchase_sale_stock_auto_create_lot | Tùy chỉnh Xboss | extend | models/sale_order_line.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Order Reference | `order_id` | Many2one | Chuẩn Odoo | True | - | - | - | sale.order | sale:36 | - |
| Sequence | `sequence` | Integer | Chuẩn Odoo | - | - | 10 | - | - | sale:40 | - |
| - | `company_id` | Many2one | Chuẩn Odoo | - | - | - | related `order_id.company_id` | - | sale:43 | - |
| - | `currency_id` | Many2one | Chuẩn Odoo | - | - | - | related `order_id.currency_id` | - | sale:46 | - |
| Customer | `order_partner_id` | Many2one | Chuẩn Odoo | - | - | - | related `order_id.partner_id` | - | sale:50 | - |
| Salesperson | `salesman_id` | Many2one | Chuẩn Odoo | - | - | - | related `order_id.user_id` | - | sale:54 | - |
| Order Status | `state` | Selection | Chuẩn Odoo | - | - | - | related `order_id.state` | - | sale:58 | - |
| - | `tax_country_id` | Many2one | Chuẩn Odoo | - | - | - | related `order_id.tax_country_id` | - | sale:62 | - |
| - | `display_type` | Selection | Chuẩn Odoo | - | - | False | - | `line_section` = Section; `line_note` = Note | sale:65 | - |
| Is a down payment | `is_downpayment` | Boolean | Chuẩn Odoo | - | - | - | - | - | sale:71 | - |
| Is expense | `is_expense` | Boolean | Chuẩn Odoo | - | - | - | - | - | sale:75 | - |
| Product | `product_id` | Many2one | Chuẩn bị ghi đè | - | - | - | - | product.product | sale:80 | product_approval_management |
| Product Template | `product_template_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_product_template_id` | product.template | sale:85 | - |
| - | `product_uom_category_id` | Many2one | Chuẩn Odoo | - | - | - | related `product_id.uom_id.category_id` | - | sale:95 | - |
| Custom Values | `product_custom_attribute_value_ids` | One2many | Chuẩn Odoo | - | False | - | compute `_compute_custom_attribute_values` (lưu) | product.attribute.custom.value | sale:97 | - |
| Extra Values | `product_no_variant_attribute_value_ids` | Many2many | Chuẩn Odoo | - | False | - | compute `_compute_no_variant_attribute_values` (lưu) | product.template.attribute.value | sale:104 | - |
| Description | `name` | Text | Chuẩn Odoo | True | False | - | compute `_compute_name` (lưu) | - | sale:110 | - |
| Quantity | `product_uom_qty` | Float | Chuẩn Odoo | True | False | 1.0 | compute `_compute_product_uom_qty` (lưu) | - | sale:115 | - |
| Unit of Measure | `product_uom` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_product_uom` (lưu) | uom.uom | sale:120 | - |
| Taxes | `tax_id` | Many2many | Chuẩn Odoo | - | False | - | compute `_compute_tax_id` (lưu) | account.tax | sale:128 | - |
| - | `pricelist_item_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_pricelist_item_id` | product.pricelist.item | sale:137 | - |
| Unit Price | `price_unit` | Float | Chuẩn Odoo | True | False | - | compute `_compute_price_unit` (lưu) | - | sale:141 | - |
| Discount (%) | `discount` | Float | Chuẩn Odoo | - | False | - | compute `_compute_discount` (lưu) | - | sale:147 | - |
| Subtotal | `price_subtotal` | Monetary | Chuẩn bị ghi đè | - | False | - | compute `_compute_amount` (lưu) | - | sale:153 | xb_account_adjust |
| Total Tax | `price_tax` | Float | Chuẩn bị ghi đè | - | False | - | compute `_compute_amount` (lưu) | - | sale:157 | xb_account_adjust |
| Total | `price_total` | Monetary | Chuẩn bị ghi đè | - | False | - | compute `_compute_amount` (lưu) | - | sale:161 | xb_account_adjust |
| Price Reduce Tax excl | `price_reduce_taxexcl` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_price_reduce_taxexcl` (lưu) | - | sale:165 | - |
| Price Reduce Tax incl | `price_reduce_taxinc` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_price_reduce_taxinc` (lưu) | - | sale:169 | - |
| Packaging | `product_packaging_id` | Many2one | Chuẩn bị ghi đè | - | False | - | compute `_compute_product_packaging_id` (lưu) | product.packaging | sale:175 | xb_product_manufacturer |
| Packaging Quantity | `product_packaging_qty` | Float | Chuẩn Odoo | - | False | - | compute `_compute_product_packaging_qty` (lưu) | - | sale:182 | - |
| Lead Time | `customer_lead` | Float | Chuẩn Odoo | True | False | - | compute `_compute_customer_lead` (lưu) | - | sale:187 | sale_stock |
| Method to update delivered qty | `qty_delivered_method` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_qty_delivered_method` (lưu) | `manual` = Manual; `analytic` = Analytic From Expenses | sale:193 | sale_stock, sale_project, sale_timesheet |
| Delivery Quantity | `qty_delivered` | Float | Chuẩn bị ghi đè | - | False | 0.0 | compute `_compute_qty_delivered` (lưu) | - | sale:206 | xb_sale_subscription |
| Invoiced Quantity | `qty_invoiced` | Float | Chuẩn Odoo | - | - | - | compute `_compute_qty_invoiced` (lưu) | - | sale:214 | - |
| Quantity To Invoice | `qty_to_invoice` | Float | Chuẩn Odoo | - | - | - | compute `_compute_qty_to_invoice` (lưu) | - | sale:219 | - |
| Analytic lines | `analytic_line_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.analytic.line | sale:225 | sale_timesheet |
| Invoice Lines | `invoice_lines` | Many2many | Chuẩn Odoo | - | - | - | - | account.move.line | sale:229 | - |
| Invoice Status | `invoice_status` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_invoice_status` (lưu) | `upselling` = Upselling Opportunity; `invoiced` = Fully Invoiced; `to invoice` = To Invoice; `no` = Nothing to Invoice | sale:234 | - |
| Untaxed Invoiced Amount | `untaxed_amount_invoiced` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_untaxed_amount_invoiced` (lưu) | - | sale:245 | - |
| Untaxed Amount To Invoice | `untaxed_amount_to_invoice` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_untaxed_amount_to_invoice` (lưu) | - | sale:249 | - |
| - | `product_type` | Selection | Chuẩn Odoo | - | - | - | related `product_id.detailed_type` | - | sale:255 | - |
| Can Edit Product | `product_updatable` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_product_updatable` | - | sale:256 | - |
| - | `product_uom_readonly` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_product_uom_readonly` | - | sale:259 | - |
| Tax calculation rounding method | `tax_calculation_rounding_method` | Selection | Chuẩn Odoo | - | True | - | related `company_id.tax_calculation_rounding_method` | - | sale:261 | - |
| Completed | `complete_qty` | Float | Tùy chỉnh Xboss | - | True | - | compute `_compute_complete_qty` (lưu) | - | sale_customer_contract_odoo:8 | xb_job_deliverable |
| Remaining | `remaining_qty` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_remaining_qty` (lưu) | - | sale_customer_contract_odoo:13 | - |
| Optional Products Lines | `sale_order_option_ids` | One2many | Chuẩn Odoo | - | - | - | - | sale.order.option | sale_management:11 | - |
| Generated Purchase Lines | `purchase_line_ids` | One2many | Chuẩn Odoo | - | True | - | - | purchase.order.line | sale_purchase:15 | - |
| Number of generated purchase items | `purchase_line_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_purchase_count` | - | sale_purchase:16 | - |
| Route | `route_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.route | sale_stock:16 | - |
| Stock Moves | `move_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.move | sale_stock:17 | - |
| - | `virtual_available_at_date` | Float | Chuẩn Odoo | - | - | - | compute `_compute_qty_at_date` | - | sale_stock:18 | - |
| - | `scheduled_date` | Datetime | Chuẩn Odoo | - | - | - | compute `_compute_qty_at_date` | - | sale_stock:19 | - |
| - | `forecast_expected_date` | Datetime | Chuẩn Odoo | - | - | - | compute `_compute_qty_at_date` | - | sale_stock:20 | - |
| - | `free_qty_today` | Float | Chuẩn Odoo | - | - | - | compute `_compute_qty_at_date` | - | sale_stock:21 | - |
| - | `qty_available_today` | Float | Chuẩn Odoo | - | - | - | compute `_compute_qty_at_date` | - | sale_stock:22 | - |
| - | `warehouse_id` | Many2one | Chuẩn Odoo | - | - | - | related `order_id.warehouse_id` | - | sale_stock:23 | - |
| - | `qty_to_deliver` | Float | Chuẩn Odoo | - | - | - | compute `_compute_qty_to_deliver` | - | sale_stock:24 | - |
| - | `is_mto` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_mto` | - | sale_stock:25 | - |
| - | `display_qty_widget` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_qty_to_deliver` | - | sale_stock:26 | - |
| - | `product_manufacturer_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | related `product_id.manufacturere_ids` | - | xb_product_manufacturer:22 | - |
| Barem | `manufacturere_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.manufacturer | xb_product_manufacturer:23 | xb_job_costing_management_manufacturer |
| Amount Paid | `amount_paid` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount_paid` (lưu) | - | xb_sale:18 | - |
| Amount Unpaid | `amount_unpaid` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount_unpaid` (lưu) | - | xb_sale:19 | - |
| Use Product Packaging | `use_product_packaging` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_use_product_packaging` | - | xb_sale:20 | - |
| Section Total | `section_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_section_total` (lưu) | - | aspl_section_sub_total:28 | - |
| Secondary Qty | `secondary_qty` | Float | Tùy chỉnh Xboss | - | False | - | compute `_compute_secondary_qty` (lưu) | - | gt_secondary_uom:19 | - |
| Secondary UOM | `secondary_uom` | Many2one | Tùy chỉnh Xboss | - | True | - | - | uom.uom | gt_secondary_uom:20 | - |
| - | `use_secondary_unit` | Boolean | Tùy chỉnh Xboss | - | - | - | related `product_id.is_secondary_unit` | - | gt_secondary_uom:21 | - |
| Blanket Order line | `blanket_order_line` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sale.blanket.order.line | sale_blanket_order:54 | - |
| Is a Service | `is_service` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_service` (lưu) | - | sale_service:15 | - |
| Inter-Company Purchase Order Line | `inter_comp_purchase_order_line_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | purchase.order.line | xb_inter_company_sale_purchase:7 | - |
| Monthly Recurring Revenue | `mrr` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_mrr` (lưu) | - | xb_sale_subscription:14 | - |
| Is Subscription Line | `line_is_subscription` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_line_is_subscription` (lưu) | - | xb_sale_subscription:15 | - |
| Generated Project | `project_id` | Many2one | Chuẩn Odoo | - | - | - | - | project.project | sale_project:16 | - |
| Generated Task | `task_id` | Many2one | Chuẩn Odoo | - | - | - | - | project.task | sale_project:19 | - |
| Reached Milestones | `reached_milestones_ids` | One2many | Chuẩn Odoo | - | - | - | - | project.milestone | sale_project:23 | - |
| - | `remaining_hours_available` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_remaining_hours_available` | - | sale_timesheet:165 | - |
| Remaining Hours on SO | `remaining_hours` | Float | Chuẩn Odoo | - | - | - | compute `_compute_remaining_hours` (lưu) | - | sale_timesheet:166 | - |
| Has Displayed Warning Upsell | `has_displayed_warning_upsell` | Boolean | Chuẩn Odoo | - | - | - | - | - | sale_timesheet:167 | - |
| Timesheets | `timesheet_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.analytic.line | sale_timesheet:168 | - |
| - | `blanket_uom_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `blanket_order_line.product_uom` | uom.uom | xb_sale_blanket_order:40 | - |
| - | `technical_price_unit` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_sale_qty_change_no_recompute:6 | - |
| IPC Lines | `ipc_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | construction.ipc.line | xb_account_ipc:27 | - |
| Manufacturer | `brand_manufacturer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.manufacturer | xb_job_costing_management_manufacturer:10 | - |
| Task Deliverables | `task_deliverable_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | task.deliverable.custom | xb_job_deliverable:7 | - |
| Amendment Lines | `sale_amendment_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | sale.amendment.line | xb_sale_amendment:8 | - |
| Serial Number | `lot_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_purchase_sale_stock_auto_create_lot:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `amount_paid` | compute | ['invoice_lines', 'invoice_lines.move_id.amount_paid'] | xb_sale |
| `amount_unpaid` | compute | ['amount_paid', 'price_total'] | xb_sale |
| `blanket_uom_id` | related | blanket_order_line.product_uom | - |
| `company_id` | related | order_id.company_id | - |
| `complete_qty` | compute | ['task_deliverable_ids.status'] | xb_job_deliverable |
| `currency_id` | related | order_id.currency_id | - |
| `customer_lead` | compute | ['product_id'] | sale_stock |
| `discount` | compute | ['product_id', 'product_uom', 'product_uom_qty'] | sale |
| `display_qty_widget` | compute | ['product_type', 'product_uom_qty', 'qty_delivered', 'state', 'move_ids', 'product_uom'] | sale_stock |
| `display_type` | field_default | - | sale |
| `forecast_expected_date` | compute | ['product_id', 'customer_lead', 'product_uom_qty', 'product_uom', 'order_id.commitment_date', 'move_ids', 'move_ids.forecast_expected_date', 'move_ids.forecast_availability', 'warehouse_id'] | sale_stock |
| `free_qty_today` | compute | ['product_id', 'customer_lead', 'product_uom_qty', 'product_uom', 'order_id.commitment_date', 'move_ids', 'move_ids.forecast_expected_date', 'move_ids.forecast_availability', 'warehouse_id'] | sale_stock |
| `invoice_status` | compute | ['state', 'product_uom_qty', 'qty_delivered', 'qty_to_invoice', 'qty_invoiced'] | sale_stock |
| `is_mto` | compute | ['product_id', 'route_id', 'order_id.warehouse_id', 'product_id.route_ids'] | sale_stock |
| `is_service` | compute | ['product_id.type'] | sale_service |
| `line_is_subscription` | compute | ['order_id.is_subscription', 'product_id'] | xb_sale_subscription |
| `mrr` | compute | ['line_is_subscription', 'subscr_date_start', 'subscr_date_end', 'price_subtotal', 'state', 'order_id.recurrence_id'] | xb_sale_subscription |
| `name` | create_override | - | xb_sale_desc_short_link |
| `name` | compute | ['product_id', 'product_id'] | sale_management |
| `order_partner_id` | related | order_id.partner_id | - |
| `price_reduce_taxexcl` | compute | ['price_subtotal', 'product_uom_qty'] | sale |
| `price_reduce_taxinc` | compute | ['price_total', 'product_uom_qty'] | sale |
| `price_subtotal` | compute | ['product_uom_qty', 'discount', 'price_unit', 'tax_id'] | sale |
| `price_tax` | compute | ['product_uom_qty', 'discount', 'price_unit', 'tax_id'] | sale |
| `price_total` | compute | ['product_uom_qty', 'discount', 'price_unit', 'tax_id'] | sale |
| `price_unit` | onchange | ['product_uom', 'product_uom_qty'] | xb_sale_qty_change_no_recompute product_uom_change |
| `price_unit` | onchange | ['blanket_order_line'] | xb_sale_qty_change_no_recompute onchange_blanket_order_line |
| `price_unit` | compute | ['product_id', 'product_uom', 'product_uom_qty', 'product_id', 'product_uom', 'product_uom_qty'] | xb_sale_qty_change_no_recompute |
| `pricelist_item_id` | compute | ['product_id', 'product_uom', 'product_uom_qty'] | sale |
| `product_custom_attribute_value_ids` | compute | ['product_id'] | sale |
| `product_id` | onchange | ['product_id'] | sale _onchange_product_id_warning |
| `product_id` | onchange | ['blanket_order_line'] | xb_sale_qty_change_no_recompute onchange_blanket_order_line |
| `product_manufacturer_ids` | related | product_id.manufacturere_ids | - |
| `product_no_variant_attribute_value_ids` | compute | ['product_id'] | sale |
| `product_packaging_id` | compute | ['product_id', 'product_uom_qty', 'product_uom', 'product_id', 'product_uom_qty', 'product_uom', 'manufacturere_id'] | xb_product_manufacturer |
| `product_packaging_qty` | compute | ['product_packaging_id', 'product_uom', 'product_uom_qty'] | sale |
| `product_template_id` | compute | ['product_id'] | sale |
| `product_type` | related | product_id.detailed_type | - |
| `product_uom` | compute | ['product_id'] | sale |
| `product_uom_category_id` | related | product_id.uom_id.category_id | - |
| `product_uom_qty` | field_default | 1.0 | sale |
| `product_uom_qty` | create_override | - | sale |
| `product_uom_qty` | onchange | ['secondary_qty'] | xb_product_manufacturer_secondary_uom _onchange_uom_qty |
| `product_uom_qty` | compute | ['display_type', 'product_id', 'product_packaging_qty'] | sale |
| `product_uom_readonly` | compute | ['state', 'state'] | xb_job_deliverable |
| `product_updatable` | compute | ['product_id', 'state', 'qty_invoiced', 'qty_delivered', 'move_ids', 'product_id.type'] | sale_project |
| `purchase_line_count` | compute | ['purchase_line_ids'] | sale_purchase |
| `qty_available_today` | compute | ['product_id', 'customer_lead', 'product_uom_qty', 'product_uom', 'order_id.commitment_date', 'move_ids', 'move_ids.forecast_expected_date', 'move_ids.forecast_availability', 'warehouse_id'] | sale_stock |
| `qty_delivered` | field_default | - | xb_sale_subscription |
| `qty_delivered` | compute | ['qty_delivered_method', 'analytic_line_ids.so_line', 'analytic_line_ids.unit_amount', 'analytic_line_ids.product_uom_id', 'move_ids.state', 'move_ids.scrapped', 'move_ids.quantity', 'move_ids.product | xb_account_ipc |
| `qty_delivered_method` | compute | ['is_expense', 'product_id', 'product_id', 'product_id'] | sale_timesheet |
| `qty_invoiced` | compute | ['invoice_lines.move_id.state', 'invoice_lines.quantity', 'ipc_line_ids', 'ipc_line_ids.quantity', 'ipc_line_ids.ipc_id.is_paid'] | xb_account_ipc |
| `qty_to_deliver` | compute | ['product_type', 'product_uom_qty', 'qty_delivered', 'state', 'move_ids', 'product_uom'] | sale_stock |
| `qty_to_invoice` | compute | ['qty_invoiced', 'qty_delivered', 'product_uom_qty', 'state', 'order_id.next_invoice_date'] | xb_sale_subscription |
| `remaining_hours` | compute | ['remaining_hours_available', 'qty_delivered', 'product_uom_qty', 'product_uom'] | sale_timesheet |
| `remaining_hours_available` | compute | ['product_id.service_policy', 'product_uom.category_id'] | sale_timesheet |
| `remaining_qty` | compute | ['complete_qty', 'qty_delivered'] | sale_customer_contract_odoo |
| `salesman_id` | related | order_id.user_id | - |
| `scheduled_date` | compute | ['product_id', 'customer_lead', 'product_uom_qty', 'product_uom', 'order_id.commitment_date', 'move_ids', 'move_ids.forecast_expected_date', 'move_ids.forecast_availability', 'warehouse_id'] | sale_stock |
| `secondary_qty` | compute | ['product_uom', 'product_uom_qty', 'secondary_qty', 'product_id', 'product_uom', 'product_uom_qty', 'secondary_qty', 'product_id', 'manufacturere_id'] | xb_product_manufacturer_secondary_uom |
| `section_total` | compute | ['order_id.order_line.price_subtotal', 'order_id.order_line.sequence', 'order_id.order_line.display_type', 'order_id.order_line.wbs_code', 'order_id.order_line.wbs_sort_key'] | xb_job_costing_management |
| `sequence` | field_default | 10 | sale |
| `state` | related | order_id.state | - |
| `tax_calculation_rounding_method` | related | company_id.tax_calculation_rounding_method | - |
| `tax_country_id` | related | order_id.tax_country_id | - |
| `tax_id` | onchange | ['blanket_order_line'] | xb_sale_qty_change_no_recompute onchange_blanket_order_line |
| `tax_id` | compute | ['product_id', 'company_id'] | cc1_sales |
| `technical_price_unit` | onchange | ['product_uom', 'product_uom_qty'] | xb_sale_qty_change_no_recompute product_uom_change |
| `technical_price_unit` | onchange | ['blanket_order_line'] | xb_sale_qty_change_no_recompute onchange_blanket_order_line |
| `untaxed_amount_invoiced` | compute | ['invoice_lines', 'invoice_lines.price_total', 'invoice_lines.move_id.state', 'invoice_lines.move_id.move_type'] | sale |
| `untaxed_amount_to_invoice` | compute | ['state', 'product_id', 'untaxed_amount_invoiced', 'qty_delivered', 'product_uom_qty', 'price_unit'] | sale |
| `use_product_packaging` | compute | ['product_id'] | xb_sale |
| `use_secondary_unit` | related | product_id.is_secondary_unit | - |
| `virtual_available_at_date` | compute | ['product_id', 'customer_lead', 'product_uom_qty', 'product_uom', 'order_id.commitment_date', 'move_ids', 'move_ids.forecast_expected_date', 'move_ids.forecast_availability', 'warehouse_id'] | sale_stock |
| `warehouse_id` | related | order_id.warehouse_id | - |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_product_id_warning` | product_id | product_id | sale/models/sale_order_line.py:957 |
| `_onchange_product_packaging_id` | product_packaging_id | - | sale/models/sale_order_line.py:974 |
| `_onchange_service_product_uom_qty` | product_uom_qty | - | sale_purchase/models/sale_order_line.py:26 |
| `_onchange_product_analytic` | product_id | - | el_global_analytic_distribution/models/sale_order.py:33 |
| `_onchange_product_uom` | product_uom, product_uom_qty, product_id | - | gt_secondary_uom/models/sale_order.py:36 |
| `_onchange_uom_qty` | secondary_qty | product_uom_qty | xb_product_manufacturer_secondary_uom/models/sale_order.py:18 |
| `onchange_product_id` | product_id, order_partner_id | - | xb_sale_qty_change_no_recompute/models/sale_order_line.py:27 |
| `product_uom_change` | product_uom, product_uom_qty | price_unit, technical_price_unit | xb_sale_qty_change_no_recompute/models/sale_order_line.py:85 |
| `onchange_blanket_order_line` | blanket_order_line | price_unit, product_id, tax_id, technical_price_unit | xb_sale_qty_change_no_recompute/models/sale_order_line.py:117 |
| `_onchange_manufacturere_id` | manufacturere_id | - | xb_product_manufacturer_secondary_uom/models/sale_order.py:26 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `product_template_id` | `_compute_product_template_id` | Không | product_id | sale/models/sale_order_line.py:278 |
| `product_custom_attribute_value_ids` | `_compute_custom_attribute_values` | Có | product_id | sale/models/sale_order_line.py:286 |
| `product_no_variant_attribute_value_ids` | `_compute_no_variant_attribute_values` | Có | product_id | sale/models/sale_order_line.py:300 |
| `name` | `_compute_name` | Có | product_id, product_id | sale_management/models/sale_order_line.py:14 |
| `product_uom_qty` | `_compute_product_uom_qty` | Có | display_type, product_id, product_packaging_qty | sale/models/sale_order_line.py:398 |
| `product_uom` | `_compute_product_uom` | Có | product_id | sale/models/sale_order_line.py:414 |
| `tax_id` | `_compute_tax_id` | Có | product_id, company_id | cc1_sales/models/sale_order_line.py:6 |
| `pricelist_item_id` | `_compute_pricelist_item_id` | Không | product_id, product_uom, product_uom_qty | sale/models/sale_order_line.py:450 |
| `price_unit` | `_compute_price_unit` | Có | product_id, product_uom, product_uom_qty, product_id, product_uom, product_uom_qty | xb_sale_qty_change_no_recompute/models/sale_order_line.py:66 |
| `discount` | `_compute_discount` | Có | product_id, product_uom, product_uom_qty | sale/models/sale_order_line.py:573 |
| `price_subtotal` | `_compute_amount` | Có | product_uom_qty, discount, price_unit, tax_id | sale/models/sale_order_line.py:624 |
| `price_tax` | `_compute_amount` | Có | product_uom_qty, discount, price_unit, tax_id | sale/models/sale_order_line.py:624 |
| `price_total` | `_compute_amount` | Có | product_uom_qty, discount, price_unit, tax_id | sale/models/sale_order_line.py:624 |
| `price_reduce_taxexcl` | `_compute_price_reduce_taxexcl` | Có | price_subtotal, product_uom_qty | sale/models/sale_order_line.py:643 |
| `price_reduce_taxinc` | `_compute_price_reduce_taxinc` | Có | price_total, product_uom_qty | sale/models/sale_order_line.py:648 |
| `product_packaging_id` | `_compute_product_packaging_id` | Có | product_id, product_uom_qty, product_uom, product_id, product_uom_qty, product_uom, manufacturere_id | xb_product_manufacturer/models/sale_order.py:32 |
| `product_packaging_qty` | `_compute_product_packaging_qty` | Có | product_packaging_id, product_uom, product_uom_qty | sale/models/sale_order_line.py:666 |
| `customer_lead` | `_compute_customer_lead` | Có | product_id | sale_stock/models/sale_order_line.py:247 |
| `qty_delivered_method` | `_compute_qty_delivered_method` | Có | is_expense, product_id, product_id, product_id | sale_timesheet/models/sale_order.py:222 |
| `qty_delivered` | `_compute_qty_delivered` | Có | qty_delivered_method, analytic_line_ids.so_line, analytic_line_ids.unit_amount, analytic_line_ids.product_uom_id, move_ids.state, move_ids.scrapped, move_ids.quantity, move_ids.product_uom, qty_delive | xb_account_ipc/models/sale_order.py:30 |
| `qty_invoiced` | `_compute_qty_invoiced` | Có | invoice_lines.move_id.state, invoice_lines.quantity, ipc_line_ids, ipc_line_ids.quantity, ipc_line_ids.ipc_id.is_paid | xb_account_ipc/models/sale_order.py:49 |
| `qty_to_invoice` | `_compute_qty_to_invoice` | Có | qty_invoiced, qty_delivered, product_uom_qty, state, order_id.next_invoice_date | xb_sale_subscription/models/sale_order_line.py:120 |
| `invoice_status` | `_compute_invoice_status` | Có | state, product_uom_qty, qty_delivered, qty_to_invoice, qty_invoiced | sale_stock/models/sale_order_line.py:187 |
| `untaxed_amount_invoiced` | `_compute_untaxed_amount_invoiced` | Có | invoice_lines, invoice_lines.price_total, invoice_lines.move_id.state, invoice_lines.move_id.move_type | sale/models/sale_order_line.py:852 |
| `untaxed_amount_to_invoice` | `_compute_untaxed_amount_to_invoice` | Có | state, product_id, untaxed_amount_invoiced, qty_delivered, product_uom_qty, price_unit | sale/models/sale_order_line.py:872 |
| `product_updatable` | `_compute_product_updatable` | Không | product_id, state, qty_invoiced, qty_delivered, move_ids, product_id.type | sale_project/models/sale_order_line.py:99 |
| `product_uom_readonly` | `_compute_product_uom_readonly` | Không | state, state | xb_job_deliverable/models/sale_order_line.py:18 |
| `complete_qty` | `_compute_complete_qty` | Có | task_deliverable_ids.status | xb_job_deliverable/models/sale_order_line.py:12 |
| `remaining_qty` | `_compute_remaining_qty` | Có | complete_qty, qty_delivered | sale_customer_contract_odoo/models/sale_order_line.py:20 |
| `purchase_line_count` | `_compute_purchase_count` | Không | purchase_line_ids | sale_purchase/models/sale_order_line.py:19 |
| `virtual_available_at_date` | `_compute_qty_at_date` | Không | product_id, customer_lead, product_uom_qty, product_uom, order_id.commitment_date, move_ids, move_ids.forecast_expected_date, move_ids.forecast_availability, warehouse_id | sale_stock/models/sale_order_line.py:48 |
| `scheduled_date` | `_compute_qty_at_date` | Không | product_id, customer_lead, product_uom_qty, product_uom, order_id.commitment_date, move_ids, move_ids.forecast_expected_date, move_ids.forecast_availability, warehouse_id | sale_stock/models/sale_order_line.py:48 |
| `forecast_expected_date` | `_compute_qty_at_date` | Không | product_id, customer_lead, product_uom_qty, product_uom, order_id.commitment_date, move_ids, move_ids.forecast_expected_date, move_ids.forecast_availability, warehouse_id | sale_stock/models/sale_order_line.py:48 |
| `free_qty_today` | `_compute_qty_at_date` | Không | product_id, customer_lead, product_uom_qty, product_uom, order_id.commitment_date, move_ids, move_ids.forecast_expected_date, move_ids.forecast_availability, warehouse_id | sale_stock/models/sale_order_line.py:48 |
| `qty_available_today` | `_compute_qty_at_date` | Không | product_id, customer_lead, product_uom_qty, product_uom, order_id.commitment_date, move_ids, move_ids.forecast_expected_date, move_ids.forecast_availability, warehouse_id | sale_stock/models/sale_order_line.py:48 |
| `qty_to_deliver` | `_compute_qty_to_deliver` | Không | product_type, product_uom_qty, qty_delivered, state, move_ids, product_uom | sale_stock/models/sale_order_line.py:32 |
| `is_mto` | `_compute_is_mto` | Không | product_id, route_id, order_id.warehouse_id, product_id.route_ids | sale_stock/models/sale_order_line.py:131 |
| `display_qty_widget` | `_compute_qty_to_deliver` | Không | product_type, product_uom_qty, qty_delivered, state, move_ids, product_uom | sale_stock/models/sale_order_line.py:32 |
| `amount_paid` | `_compute_amount_paid` | Có | invoice_lines, invoice_lines.move_id.amount_paid | xb_sale/models/sale_order_line.py:23 |
| `amount_unpaid` | `_compute_amount_unpaid` | Có | amount_paid, price_total | xb_sale/models/sale_order_line.py:52 |
| `use_product_packaging` | `_compute_use_product_packaging` | Không | product_id | xb_sale/models/sale_order_line.py:57 |
| `section_total` | `_compute_section_total` | Có | order_id.order_line.price_subtotal, order_id.order_line.sequence, order_id.order_line.display_type, order_id.order_line.wbs_code, order_id.order_line.wbs_sort_key | xb_job_costing_management/models/sale_order.py:141 |
| `secondary_qty` | `_compute_secondary_qty` | Có | product_uom, product_uom_qty, secondary_qty, product_id, product_uom, product_uom_qty, secondary_qty, product_id, manufacturere_id | xb_product_manufacturer_secondary_uom/models/sale_order.py:10 |
| `is_service` | `_compute_is_service` | Có | product_id.type | sale_service/models/sale_order_line.py:18 |
| `mrr` | `_compute_mrr` | Có | line_is_subscription, subscr_date_start, subscr_date_end, price_subtotal, state, order_id.recurrence_id | xb_sale_subscription/models/sale_order_line.py:53 |
| `line_is_subscription` | `_compute_line_is_subscription` | Có | order_id.is_subscription, product_id | xb_sale_subscription/models/sale_order_line.py:29 |
| `remaining_hours_available` | `_compute_remaining_hours_available` | Không | product_id.service_policy, product_uom.category_id | sale_timesheet/models/sale_order.py:204 |
| `remaining_hours` | `_compute_remaining_hours` | Có | remaining_hours_available, qty_delivered, product_uom_qty, product_uom | sale_timesheet/models/sale_order.py:212 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_unlink_except_confirmed` | - | Once a sales order is confirmed, you can't remove one of its lines (we need to track if something gets invoiced or delivered).                 Set the quantity to 0 instead. | sale/models/sale_order_line.py:1109 |
| `check_product_id` | product_id | The product in the blanket order and in the sales order must match category and unit of measure | xb_sale_blanket_order/models/sale_order_line.py:48 |
| `check_currency` | currency_id | The currency of the blanket order must match with that of the sale order. | sale_blanket_order/models/sale_orders.py:176 |
| `_check_subscription_product` | product_id, line_is_subscription | You cannot add a subscription product into a non-subscription order. Please check the "Is Subscription" box on the order and try again. | xb_sale_subscription/models/sale_order_line.py:22 |
| `_constrains_wbs_code` | wbs_code, order_id | - | xb_job_costing_management/models/sale_order.py:124 |
| `_constrains_product_boq_type` | product_id | Subcontract products cannot be used on commercial sales orders. Product: %s | xb_job_costing_management/models/sale_order.py:128 |
| SQL `accountable_required_fields` | CHECK(display_type IS NOT NULL OR (product_id IS NOT NULL AND product_uom IS NOT NULL)) | Missing required fields on accountable sale order line. | sale/models/sale_order_line.py:14 |
| SQL `non_accountable_null_fields` | CHECK(display_type IS NULL OR (product_id IS NULL AND price_unit = 0 AND product_uom_qty = 0 AND product_uom IS NULL AND customer_lead = 0)) | Forbidden values on non-accountable sale order line | sale/models/sale_order_line.py:14 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:994 | Có | 1/3 | product_uom_qty | tạo ? | - | - | - | message_post; gọi default_get |
| 2 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:43 | Có | 0/2 | - | tạo ? | - | - | - | - |
| 3 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:214 | Có | 0/2 | - | tạo ? | - | - | - | - |
| 4 | xb_sale_desc_short_link | Tùy chỉnh Xboss | models/sale_order_line.py:14 | Có | 1/0 | name | tạo ? | - | 1 | - | ghi đè chuẩn |
| 5 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:143 | Có | 0/2 | - | tạo ? | - | - | This upsell order is fully invoiced and cannot be edited anymore. You should create a new upsell order instead. | ghi đè chuẩn |
| 6 | sale_project | Chuẩn Odoo | models/sale_order_line.py:134 | Có | 0/3 | - | tạo ? | - | 1 | - | message_post |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1013 | Có | 5/2 | - | - | - | 1 | You cannot change the type of a sale order line. Instead you should delete the current line and create a new line of the proper type.; You cannot modify the product of this order line.; It is forbidde | gọi _get_protected_fields |
| 2 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:51 | Có | 5/3 | - | - | - | 2 | - | gọi _purchase_service_get_company |
| 3 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:219 | Có | 4/3 | - | - | - | - | - | - |
| 4 | xb_sale_desc_short_link | Tùy chỉnh Xboss | models/sale_order_line.py:7 | Có | 2/0 | name | - | - | - | - | ghi đè chuẩn |
| 5 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:159 | Có | 0/1 | order_line | - | - | - | This upsell order is fully invoiced and cannot be edited anymore. You should create a new upsell order instead. | ghi đè chuẩn |
| 6 | sale_project | Chuẩn Odoo | models/sale_order_line.py:155 | Có | 0/2 | allocated_hours | - | - | - | - | gọi _convert_qty_company_hours |

### `_compute_qty_delivered`
Decorator: `api.depends('ipc_line_ids', 'ipc_line_ids.quantity', 'ipc_line_ids.ipc_id.is_approved')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:700 | Không | - | qty_delivered | - | - | - | - | - |
| 2 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:170 | Có | 0/1 | qty_delivered | - | - | - | - | gọi _get_outgoing_incoming_moves |
| 3 | sale_project | Chuẩn Odoo | models/sale_order_line.py:116 | Có | 1/4 | qty_delivered | - | - | - | - | - |
| 4 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:230 | Có | 0/4 | qty_delivered | - | - | 1 | - | - |
| 5 | xb_account_ipc | Tùy chỉnh Xboss | models/sale_order.py:30 | Có | 0/1 | qty_delivered | - | - | - | - | ghi đè chuẩn |

### `_compute_price_unit`
Decorator: `api.depends('product_id', 'product_uom', 'product_uom_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:463 | Không | - | price_unit | - | - | - | - | gọi _get_display_price,_is_discount_line |
| 2 | sale_management | Chuẩn Odoo | models/sale_order_line.py:33 | Có | 1/0 | - | - | - | - | - | gọi _lines_without_price_recomputation |
| 3 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:110 | Có | 2/0 | price_unit | - | - | - | - | ghi đè chuẩn |
| 4 | xb_sale_qty_change_no_recompute | Tùy chỉnh Xboss | models/sale_order_line.py:66 | Không | - | price_unit, technical_price_unit | - | - | - | - | ghi đè chuẩn; gọi _is_discount_line,_reset_price_unit,has_manual_price |

### `_compute_qty_delivered_method`
Decorator: `api.depends('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:680 | Không | - | qty_delivered_method | - | - | - | - | - |
| 2 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:158 | Có | 0/1 | qty_delivered_method | - | - | - | - | - |
| 3 | sale_project | Chuẩn Odoo | models/sale_order_line.py:106 | Có | 2/0 | qty_delivered_method | - | - | - | - | - |
| 4 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:222 | Có | 0/1 | qty_delivered_method | - | - | - | - | - |

### `_prepare_procurement_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1183 | Không | - | - | - | - | - | - | - |
| 2 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:258 | Có | 0/5 | company_id, date_deadline, date_planned, group_id, partner_id, product_description_variants, product_packaging_id, route_ids, sale_line_id, sequence, warehouse_id | - | - | - | - | gọi _expected_date |
| 3 | xb_product_manufacturer | Tùy chỉnh Xboss | models/sale_order.py:45 | Có | 0/2 | manufacturere_id | - | - | - | - | ghi đè chuẩn |
| 4 | gt_secondary_uom | Tùy chỉnh Xboss | models/sale_order.py:49 | Có | 0/2 | secondary_qty, secondary_uom | - | - | - | - | ghi đè chuẩn |

### `_compute_product_updatable`
Decorator: `api.depends('product_id.type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:933 | Không | - | product_updatable | - | - | - | - | - |
| 2 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:240 | Có | 0/1 | product_updatable | - | - | - | - | - |
| 3 | sale_project | Chuẩn Odoo | models/sale_order_line.py:99 | Có | 0/1 | product_updatable | - | - | - | - | - |

### `_convert_to_tax_base_line_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:603 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_adjust | Tùy chỉnh Xboss | models/sale_order_line.py:16 | Có | 3/0 | extra_context, price_subtotal, price_tax, price_total | - | - | - | - | ghi đè chuẩn |
| 3 | hotfix_xb_account_adjust_3 | Tùy chỉnh Xboss | models/sale_order_line.py:7 | Có | 4/0 | extra_context, price_subtotal, price_tax, price_total, round_base | - | - | - | - | ghi đè chuẩn |

### `_get_sale_order_line_multiline_description_sale`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:343 | Không | - | - | - | - | - | - | gọi _get_sale_order_line_multiline_description_variants |
| 2 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:256 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _get_recurrence_text |
| 3 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:186 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_prepare_invoice_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1145 | Không | - | account_id | - | - | - | - | gọi _set_analytic_distribution |
| 2 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:333 | Có | 0/2 | name, quantity, subscription_from, subscription_to | - | - | - | Cannot create invoice for subscription order %s. Please check the start date and end date of period you want to invoice. | ghi đè chuẩn |
| 3 | sale_project | Chuẩn Odoo | models/sale_order_line.py:376 | Có | 0/2 | analytic_distribution | - | - | - | - | - |

### `_prepare_ipc_line_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_customer_contract_odoo | Tùy chỉnh Xboss | models/sale_order_line.py:24 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_ipc | Tùy chỉnh Xboss | models/sale_order.py:67 | Có | 0/4 | unit_price | - | - | - | - | - |
| 3 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:235 | Có | 0/2 | level, note, origin_uom_name, wbs_code | - | - | - | - | - |

### `onchange_product_id`
Decorator: `api.onchange('product_id', 'order_partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/sale_orders.py:108 | Không | - | - | - | - | - | - | gọi get_assigned_bo_line |
| 2 | xb_sale_blanket_order | Tùy chỉnh Xboss | models/sale_order_line.py:62 | Không | - | - | - | - | - | - | gọi get_assigned_bo_line |
| 3 | xb_sale_qty_change_no_recompute | Tùy chỉnh Xboss | models/sale_order_line.py:27 | Có | 2/0 | - | - | - | - | - | gọi _reset_price_unit |

### `_additional_name_per_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1212 | Không | - | - | - | - | - | - | - |
| 2 | sale_service | Chuẩn Odoo | models/sale_order_line.py:37 | Có | 0/4 | - | - | - | - | - | - |

### `_compute_analytic_distribution`
Decorator: `api.depends('order_id.partner_id', 'product_id', 'order_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:920 | Không | - | - | - | - | - | - | - |
| 2 | xb_sale_analytic | Tùy chỉnh Xboss | models/sale_order.py:29 | Có | 1/1 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_customer_lead`
Decorator: `api.depends('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:676 | Không | - | customer_lead | - | - | - | - | - |
| 2 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:247 | Có | 0/1 | customer_lead | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('remaining_hours_available', 'remaining_hours')`, `api.depends_context('with_remaining_hours', 'company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:268 | Không | - | - | - | - | 1 | - | gọi _additional_name_per_id |
| 2 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:172 | Có | 0/2 | - | - | - | - | - | ref uom.product_uom_hour,uom.product_uom_day |

### `_compute_invoice_status`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:807 | Không | - | invoice_status | - | - | - | - | - |
| 2 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:187 | Có | 1/1 | invoice_status | - | - | - | - | - |

### `_compute_name`
Decorator: `api.depends('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:314 | Không | - | name | - | - | - | - | gọi _get_downpayment_state,_get_invoice_lines,_get_sale_order_line_multiline_description_sale |
| 2 | sale_management | Chuẩn Odoo | models/sale_order_line.py:14 | Có | 0/1 | name | - | - | - | - | gọi _use_template_name |

### `_compute_product_packaging_id`
Decorator: `api.depends('product_id', 'product_uom_qty', 'product_uom', 'manufacturere_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:653 | Không | - | product_packaging_id | - | - | - | - | - |
| 2 | xb_product_manufacturer | Tùy chỉnh Xboss | models/sale_order.py:32 | Không | - | product_packaging_id | - | - | - | - | ghi đè chuẩn |

### `_compute_product_uom_readonly`
Decorator: `api.depends('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:947 | Không | - | product_uom_readonly | - | - | - | - | - |
| 2 | xb_job_deliverable | Tùy chỉnh Xboss | models/sale_order_line.py:18 | Có | 0/0 | product_uom_readonly | - | - | - | - | ghi đè chuẩn |

### `_compute_qty_invoiced`
Decorator: `api.depends('ipc_line_ids', 'ipc_line_ids.quantity', 'ipc_line_ids.ipc_id.is_paid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:764 | Không | - | qty_invoiced | - | - | - | - | gọi _get_invoice_lines |
| 2 | xb_account_ipc | Tùy chỉnh Xboss | models/sale_order.py:49 | Có | 0/1 | qty_invoiced | - | - | - | - | ghi đè chuẩn |

### `_compute_qty_to_invoice`
Decorator: `api.depends('order_id.next_invoice_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:792 | Không | - | qty_to_invoice | - | - | - | - | - |
| 2 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:120 | Có | 0/1 | qty_to_invoice | - | - | - | - | ghi đè chuẩn |

### `_compute_secondary_qty`
Decorator: `api.depends('product_uom', 'product_uom_qty', 'secondary_qty', 'product_id', 'manufacturere_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gt_secondary_uom | Tùy chỉnh Xboss | models/sale_order.py:24 | Không | - | secondary_qty, secondary_uom | - | - | - | - | - |
| 2 | xb_product_manufacturer_secondary_uom | Tùy chỉnh Xboss | models/sale_order.py:10 | Có | 0/0 | secondary_qty | - | - | - | - | - |

### `_compute_section_total`
Decorator: `api.depends('order_id.order_line.wbs_code', 'order_id.order_line.wbs_sort_key')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | aspl_section_sub_total | Tùy chỉnh Xboss | models/sale_order.py:31 | Không | - | section_total | - | - | - | - | - |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:141 | Có | 2/0 | section_total | - | - | - | - | - |

### `_compute_tax_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:420 | Không | - | tax_id | - | - | - | - | gọi _get_custom_compute_tax_cache_key |
| 2 | cc1_sales | Tùy chỉnh Xboss | models/sale_order_line.py:6 | Có | 0/0 | tax_id | - | - | - | - | ghi đè chuẩn |

### `_convert_qty_company_hours`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order_line.py:171 | Không | - | - | - | - | - | - | - |
| 2 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:249 | Không | - | - | - | - | - | - | **ghi đè không super**; ref uom.product_uom_unit,uom.product_uom_hour |

### `_get_action_per_item`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order_line.py:407 | Không | - | - | - | - | - | - | - |
| 2 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:347 | Có | 0/5 | - | - | - | - | - | ref sale_timesheet.timesheet_action_from_sales_order_item |

### `_get_display_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:490 | Không | - | - | - | - | - | - | gọi _get_pricelist_price,_get_pricelist_price_before_discount |
| 2 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:264 | Có | 3/0 | - | - | - | - | - | ghi đè chuẩn |

### `_get_product_catalog_lines_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1228 | Không | - | warning | - | - | - | - | - |
| 2 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:395 | Có | 0/2 | deliveredQty | - | - | - | - | - |

### `_get_protected_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1059 | Không | - | - | - | - | - | - | - |
| 2 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:414 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_is_discount_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:847 | Không | - | - | - | - | - | - | - |
| 2 | xb_sale_qty_change_no_recompute | Tùy chỉnh Xboss | models/sale_order_line.py:8 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `_onchange_uom_qty`
Decorator: `api.onchange('secondary_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gt_secondary_uom | Tùy chỉnh Xboss | models/sale_order.py:41 | Không | - | product_uom_qty | - | - | - | - | - |
| 2 | xb_product_manufacturer_secondary_uom | Tùy chỉnh Xboss | models/sale_order.py:18 | Có | 1/0 | product_uom_qty | - | - | - | - | - |

### `_prepare_material_job_cost_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:191 | Không | - | - | - | - | - | - | - |
| 2 | xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | models/sale_order.py:12 | Có | 1/5 | - | - | - | - | - | - |

### `_timesheet_create_project`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order_line.py:195 | Không | - | name, partner_id, project_id, sale_line_id, sale_order_id | tạo project.project; tạo project.task.type | - | - | - | gọi _timesheet_create_project_prepare_values,write |
| 2 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:262 | Có | 0/9 | allocated_hours, allow_timesheets | - | - | - | - | ref uom.product_uom_unit,uom.product_uom_hour |

### `_timesheet_create_project_prepare_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order_line.py:174 | Không | - | - | - | - | - | - | - |
| 2 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:294 | Có | 0/2 | allow_billable | - | - | - | - | - |

### `_update_line_quantity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1070 | Không | - | - | - | - | - | - | message_post |
| 2 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:381 | Có | 3/0 | - | - | - | - | The ordered quantity of a sale order line cannot be decreased below the amount already delivered. Instead, create a return in your inventory. | - |

### `check_product_id`
Decorator: `api.constrains('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/sale_orders.py:162 | Không | - | - | - | - | - | The product in the blanket order and in the sales order must match | - |
| 2 | xb_sale_blanket_order | Tùy chỉnh Xboss | models/sale_order_line.py:48 | Không | - | - | - | - | - | The product in the blanket order and in the sales order must match category and unit of measure | - |

### `has_valued_move_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1318 | Không | - | - | - | - | - | - | - |
| 2 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:418 | Có | 0/0 | - | - | - | - | - | - |

### `onchange_blanket_order_line`
Decorator: `api.onchange('blanket_order_line')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/sale_orders.py:143 | Không | - | price_unit, product_id, tax_id | - | - | - | - | gọi _compute_tax_id |
| 2 | xb_sale_qty_change_no_recompute | Tùy chỉnh Xboss | models/sale_order_line.py:117 | Không | - | price_unit, product_id, tax_id, technical_price_unit | - | - | - | - | gọi _compute_tax_id,has_manual_price |

### `product_uom_change`
Decorator: `api.onchange('product_uom', 'product_uom_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/sale_orders.py:115 | Không | - | price_unit | - | - | - | - | gọi _get_display_price,get_assigned_bo_line |
| 2 | xb_sale_qty_change_no_recompute | Tùy chỉnh Xboss | models/sale_order_line.py:85 | Không | - | price_unit, technical_price_unit | - | - | - | - | gọi _get_display_price,get_assigned_bo_line,has_manual_price |

### `_action_launch_stock_rule`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:329 | Không | - | move_type, partner_id | tạo procurement.group | - | - | - | gọi _create_procurement,_get_procurement_group,_get_qty_procurement,_prepare_procurement_group_vals,_prepare_procurement_values |

### `_add_missing_default_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order_line.py:88 | Có | 0/2 | - | - | - | - | - | - |

### `_add_precomputed_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_qty_change_no_recompute | Tùy chỉnh Xboss | models/sale_order_line.py:12 | Có | 0/1 | technical_price_unit | - | - | - | - | - |

### `_auto_init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_service | Chuẩn Odoo | models/sale_order_line.py:22 | Có | 1/0 | - | - | 1 | - | - | - |

### `_can_be_edited_on_portal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_management | Chuẩn Odoo | models/sale_order_line.py:48 | Không | - | - | - | - | - | - | - |

### `_can_be_invoiced_alone`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:837 | Không | - | - | - | - | - | - | - |

### `_check_line_unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1091 | Không | - | - | - | - | - | - | - |

### `_check_subscription_product`
Decorator: `api.constrains('product_id', 'line_is_subscription')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:22 | Không | - | - | - | - | - | You cannot add a subscription product into a non-subscription order. Please check the "Is Subscription" box on the order and try again. | - |

### `_compute_amount`
Decorator: `api.depends('product_uom_qty', 'discount', 'price_unit', 'tax_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:624 | Không | - | price_subtotal, price_tax, price_total | - | - | - | - | gọi _convert_to_tax_base_line_dict |

### `_compute_amount_paid`
Decorator: `api.depends('invoice_lines', 'invoice_lines.move_id.amount_paid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale | Tùy chỉnh Xboss | models/sale_order_line.py:23 | Không | - | amount_paid | - | - | - | - | gọi _get_invoice_lines |

### `_compute_amount_unpaid`
Decorator: `api.depends('amount_paid', 'price_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale | Tùy chỉnh Xboss | models/sale_order_line.py:52 | Không | - | amount_unpaid | - | - | - | - | - |

### `_compute_complete_qty`
Decorator: `api.depends('task_deliverable_ids.status')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_deliverable | Tùy chỉnh Xboss | models/sale_order_line.py:12 | Không | - | complete_qty | - | - | - | - | - |

### `_compute_custom_attribute_values`
Decorator: `api.depends('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:286 | Không | - | product_custom_attribute_value_ids | - | - | - | - | - |

### `_compute_discount`
Decorator: `api.depends('product_id', 'product_uom', 'product_uom_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:573 | Không | - | discount | - | - | - | - | gọi _get_pricelist_price,_get_pricelist_price_before_discount |

### `_compute_is_mto`
Decorator: `api.depends('product_id', 'route_id', 'order_id.warehouse_id', 'product_id.route_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:131 | Không | - | is_mto | - | - | - | - | nuốt lỗi |

### `_compute_is_service`
Decorator: `api.depends('product_id.type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_service | Chuẩn Odoo | models/sale_order_line.py:18 | Không | - | is_service | - | - | - | - | - |

### `_compute_line_is_subscription`
Decorator: `api.depends('order_id.is_subscription', 'product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:29 | Không | - | line_is_subscription | - | - | - | - | - |

### `_compute_mrr`
Decorator: `api.depends('line_is_subscription', 'subscr_date_start', 'subscr_date_end', 'price_subtotal', 'state', 'order_id.recurrence_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:53 | Không | - | mrr | - | - | - | - | gọi _get_mrr |

### `_compute_no_variant_attribute_values`
Decorator: `api.depends('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:300 | Không | - | product_no_variant_attribute_value_ids | - | - | - | - | - |

### `_compute_price_reduce_taxexcl`
Decorator: `api.depends('price_subtotal', 'product_uom_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:643 | Không | - | price_reduce_taxexcl | - | - | - | - | - |

### `_compute_price_reduce_taxinc`
Decorator: `api.depends('price_total', 'product_uom_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:648 | Không | - | price_reduce_taxinc | - | - | - | - | - |

### `_compute_pricelist_item_id`
Decorator: `api.depends('product_id', 'product_uom', 'product_uom_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:450 | Không | - | pricelist_item_id | - | - | - | - | gọi _get_order_date |

### `_compute_product_packaging_qty`
Decorator: `api.depends('product_packaging_id', 'product_uom', 'product_uom_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:666 | Không | - | product_packaging_qty | - | - | - | - | - |

### `_compute_product_template_id`
Decorator: `api.depends('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:278 | Không | - | product_template_id | - | - | - | - | - |

### `_compute_product_uom`
Decorator: `api.depends('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:414 | Không | - | product_uom | - | - | - | - | - |

### `_compute_product_uom_qty`
Decorator: `api.depends('display_type', 'product_id', 'product_packaging_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:398 | Không | - | product_uom_qty | - | - | - | - | - |

### `_compute_purchase_count`
Decorator: `api.depends('purchase_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:19 | Không | - | purchase_line_count | - | - | 1 | - | - |

### `_compute_qty_at_date`
Decorator: `api.depends('product_id', 'customer_lead', 'product_uom_qty', 'product_uom', 'order_id.commitment_date', 'move_ids', 'move_ids.forecast_expected_date', 'move_ids.forecast_availability', 'warehouse_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:48 | Không | - | forecast_expected_date, free_qty_today, qty_available_today, scheduled_date, virtual_available_at_date | - | - | - | - | gọi _expected_date |

### `_compute_qty_to_deliver`
Decorator: `api.depends('product_type', 'product_uom_qty', 'qty_delivered', 'state', 'move_ids', 'product_uom')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:32 | Không | - | display_qty_widget, qty_to_deliver | - | - | - | - | - |

### `_compute_remaining_hours`
Decorator: `api.depends('remaining_hours_available', 'qty_delivered', 'product_uom_qty', 'product_uom')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:212 | Không | - | remaining_hours | - | - | - | - | ref uom.product_uom_hour |

### `_compute_remaining_hours_available`
Decorator: `api.depends('product_id.service_policy', 'product_uom.category_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:204 | Không | - | remaining_hours_available | - | - | - | - | ref uom.product_uom_hour |

### `_compute_remaining_qty`
Decorator: `api.depends('complete_qty', 'qty_delivered')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_customer_contract_odoo | Tùy chỉnh Xboss | models/sale_order_line.py:20 | Không | - | remaining_qty | - | - | - | - | - |

### `_compute_subscr_dates`
Decorator: `api.depends('line_is_subscription', 'order_id.subscr_date_start', 'order_id.subscr_date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:37 | Không | - | - | - | - | - | - | - |

### `_compute_untaxed_amount_invoiced`
Decorator: `api.depends('invoice_lines', 'invoice_lines.price_total', 'invoice_lines.move_id.state', 'invoice_lines.move_id.move_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:852 | Không | - | untaxed_amount_invoiced | - | - | - | - | gọi _get_invoice_lines |

### `_compute_untaxed_amount_to_invoice`
Decorator: `api.depends('state', 'product_id', 'untaxed_amount_invoiced', 'qty_delivered', 'product_uom_qty', 'price_unit')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:872 | Không | - | untaxed_amount_to_invoice | - | - | - | - | gọi _get_invoice_lines |

### `_compute_use_product_packaging`
Decorator: `api.depends('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale | Tùy chỉnh Xboss | models/sale_order_line.py:57 | Không | - | use_product_packaging | - | - | - | - | - |

### `_constrains_product_boq_type`
Decorator: `api.constrains('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:128 | Không | - | - | - | - | - | Subcontract products cannot be used on commercial sales orders. Product: %s | - |

### `_constrains_wbs_code`
Decorator: `api.constrains('wbs_code', 'order_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/sale_order.py:124 | Không | - | - | - | - | - | - | - |

### `_convert_to_sol_currency`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1295 | Không | - | - | - | - | - | - | - |

### `_create_procurement`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:323 | Không | - | - | - | - | - | - | - |

### `_create_purchase_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:231 | Không | - | - | tạo purchase.order | - | - | - | gọi _purchase_service_prepare_order_values |

### `_expected_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1122 | Không | - | - | - | - | - | - | - |

### `_find_recurrence_text`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:238 | Không | - | - | - | - | - | - | - |

### `_generate_milestone`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order_line.py:365 | Không | - | - | tạo project.milestone | - | - | - | - |

### `_get_action_add_from_catalog_extra_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:390 | Có | 0/2 | - | - | - | - | - | - |

### `_get_assigned_bo_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/sale_orders.py:58 | Không | - | - | - | - | - | - | - |

### `_get_custom_compute_tax_cache_key`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:445 | Không | - | - | - | - | - | - | - |

### `_get_delivered_quantity_by_analytic`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:729 | Không | - | so_line.id | - | - | - | - | - |

### `_get_direct_total_qty_delivered`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:402 | Không | - | - | - | - | - | - | - |

### `_get_direct_total_qty_invoiced`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:386 | Không | - | - | - | - | - | - | gọi _get_invoice_lines |

### `_get_downpayment_line_price_unit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1198 | Không | - | - | - | - | - | - | - |

### `_get_downpayment_state`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:713 | Không | - | - | - | - | - | - | gọi _get_invoice_lines |

### `_get_eligible_bo_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/sale_orders.py:86 | Không | - | - | - | - | - | - | gọi _get_eligible_bo_lines_domain |

### `_get_eligible_bo_lines_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/sale_orders.py:75 | Không | - | - | - | - | - | - | - |

### `_get_invoice_line_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1133 | Không | - | - | - | - | - | - | - |

### `_get_invoice_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:781 | Không | - | - | - | - | - | - | - |

### `_get_mrr`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:57 | Không | - | - | - | - | - | - | - |

### `_get_mrr_sale_order_line_log_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:426 | Không | - | - | - | - | - | - | gọi _prepare_line_value_for_mrr_log |

### `_get_order_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:486 | Không | - | - | - | - | - | - | - |

### `_get_outgoing_incoming_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:295 | Không | - | - | - | - | - | - | - |

### `_get_partner_display`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1207 | Không | - | - | - | - | - | - | - |

### `_get_pricelist_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:515 | Không | - | - | - | - | - | - | gọi _get_order_date,_get_product_price_context |

### `_get_pricelist_price_before_discount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:555 | Không | - | - | - | - | - | - | gọi _get_order_date,_get_product_price_context |

### `_get_pricelist_price_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:545 | Không | - | - | - | - | - | - | gọi _get_order_date |

### `_get_procurement_group`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:312 | Không | - | - | - | - | - | - | - |

### `_get_product_from_sol_name_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order_line.py:25 | Không | - | - | - | - | - | - | - |

### `_get_product_price_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:534 | Không | - | - | - | - | - | - | - |

### `_get_qty_procurement`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:283 | Không | - | - | - | - | - | - | gọi _get_outgoing_incoming_moves |

### `_get_recurrence_text`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:243 | Không | - | - | - | - | - | - | - |

### `_get_sale_order_line_multiline_description_variants`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:356 | Không | - | - | - | - | - | - | - |

### `_get_so_lines_new_project`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order_line.py:282 | Không | - | - | - | - | - | - | - |

### `_get_so_lines_task_global_project`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order_line.py:279 | Không | - | - | - | - | - | - | - |

### `_inverse_customer_lead`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:252 | Không | - | - | - | - | - | - | - |

### `_inverse_subscr_dates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:46 | Không | - | - | - | - | - | - | gọi _compute_price_unit,_update_recurrence_text |

### `_is_delivery`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1220 | Không | - | - | - | - | - | - | - |

### `_is_not_sellable_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1224 | Không | - | - | - | - | - | - | - |

### `_lines_without_price_recomputation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_management | Chuẩn Odoo | models/sale_order_line.py:39 | Không | - | - | - | - | - | - | - |

### `_match_or_create_purchase_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:235 | Không | - | - | - | - | - | - | gọi _create_purchase_order,_purchase_service_match_purchase_order |

### `_onchange_manufacturere_id`
Decorator: `api.onchange('manufacturere_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_manufacturer_secondary_uom | Tùy chỉnh Xboss | models/sale_order.py:26 | Không | - | change_secondary_qty | - | - | - | - | - |

### `_onchange_product_analytic`
Decorator: `api.onchange('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | el_global_analytic_distribution | Tùy chỉnh Xboss | models/sale_order.py:33 | Không | - | - | - | - | - | - | - |

### `_onchange_product_id_warning`
Decorator: `api.onchange('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:957 | Không | - | product_id | - | - | - | - | - |

### `_onchange_product_packaging_id`
Decorator: `api.onchange('product_packaging_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:974 | Không | - | - | - | - | - | - | - |

### `_onchange_product_uom`
Decorator: `api.onchange('product_uom', 'product_uom_qty', 'product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gt_secondary_uom | Tùy chỉnh Xboss | models/sale_order.py:36 | Không | - | change_secondary_qty | - | - | - | - | - |

### `_onchange_service_product_uom_qty`
Decorator: `api.onchange('product_uom_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:26 | Không | - | - | - | - | - | - | gọi _purchase_service_get_company |

### `_populate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | populate/sale_order.py:58 | Có | 0/2 | - | - | - | - | - | gọi confirm_sale_order |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | populate/sale_order.py:76 | Không | - | - | - | - | - | - | - |

### `_prepare_inter_comp_purchase_order_line_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/sale_order_line.py:9 | Không | - | - | - | - | - | - | - |

### `_prepare_line_value_for_mrr_log`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:437 | Không | - | - | - | - | - | - | gọi _should_merge_order_line_when_update |

### `_prepare_procurement_group_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/sale_order_line.py:315 | Không | - | - | - | - | - | - | - |

### `_prepare_subscription_so_line_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:315 | Không | - | - | - | - | - | - | - |

### `_product_packaging_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_manufacturer | Tùy chỉnh Xboss | models/sale_order.py:19 | Không | - | - | - | - | - | - | - |

### `_purchase_decrease_ordered_qty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:75 | Không | - | - | - | - | - | - | - |

### `_purchase_get_date_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:114 | Không | - | - | - | - | - | - | - |

### `_purchase_increase_ordered_qty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:99 | Không | - | product_qty | - | - | - | - | gọi _purchase_service_create |

### `_purchase_service_create`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:247 | Không | - | origin | tạo purchase.order.line | - | - | - | gọi _match_or_create_purchase_order,_purchase_service_get_company,_purchase_service_match_supplier,_purchase_service_prepare_line_values |

### `_purchase_service_generation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:280 | Không | - | - | - | - | - | - | gọi _purchase_service_create,_purchase_service_get_company |

### `_purchase_service_get_company`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:119 | Không | - | - | - | - | - | - | - |

### `_purchase_service_get_price_unit_and_taxes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:143 | Không | - | - | - | - | 1 | - | - |

### `_purchase_service_get_product_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:159 | Không | - | partner_id, seller_id | - | - | - | - | - |

### `_purchase_service_match_purchase_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:224 | Không | - | - | - | - | - | - | - |

### `_purchase_service_match_supplier`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:217 | Không | - | - | - | - | - | There is no vendor associated to the product %s. Please define a vendor for this product. | gọi _retrieve_purchase_partner |

### `_purchase_service_prepare_line_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:174 | Không | - | - | - | - | - | - | gọi _purchase_service_get_price_unit_and_taxes,_purchase_service_get_product_name |

### `_purchase_service_prepare_order_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:122 | Không | - | - | - | - | 1 | - | gọi _purchase_get_date_order,_purchase_service_get_company |

### `_recompute_qty_to_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:300 | Không | - | invoice_status, qty_to_invoice | - | - | 1 | - | - |

### `_reset_price_unit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_qty_change_no_recompute | Tùy chỉnh Xboss | models/sale_order_line.py:33 | Không | - | price_unit, technical_price_unit | - | - | - | - | gọi _get_display_price |

### `_retrieve_purchase_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_purchase | Chuẩn Odoo | models/sale_order_line.py:241 | Không | - | - | - | - | - | - | - |

### `_search_product_template_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:282 | Không | - | - | - | - | - | - | - |

### `_sellable_lines_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1321 | Không | - | - | - | - | - | - | - |

### `_set_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1172 | Không | - | - | - | - | - | - | - |

### `_should_merge_order_line_when_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:327 | Không | - | - | - | - | - | - | - |

### `_timesheet_compute_delivered_quantity_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/sale_order.py:238 | Không | - | - | - | - | - | - | - |

### `_timesheet_create_task`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order_line.py:263 | Không | - | task_id | tạo project.task | - | 1 | - | message_post; gọi _timesheet_create_task_prepare_values,write |

### `_timesheet_create_task_prepare_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order_line.py:242 | Không | - | - | - | - | - | - | gọi _convert_qty_company_hours |

### `_timesheet_service_generation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order_line.py:285 | Không | - | project_id | - | - | - | - | gọi _get_so_lines_new_project,_get_so_lines_task_global_project |

### `_unlink_except_confirmed`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1109 | Không | - | - | - | - | - | Once a sales order is confirmed, you can't remove one of its lines (we need to track if something gets invoiced or delivered).                 Set the quantity to 0 instead. | gọi _check_line_unlink |

### `_update_recurrence_text`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/sale_order_line.py:220 | Không | - | name | - | - | - | - | gọi _find_recurrence_text,_get_recurrence_text |

### `_use_template_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_management | Chuẩn Odoo | models/sale_order_line.py:25 | Không | - | - | - | - | - | - | - |

### `_validate_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1190 | Không | - | - | - | - | - | - | - |

### `action_add_from_catalog`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1116 | Không | - | - | - | - | - | - | - |

### `check_currency`
Decorator: `api.constrains('currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/sale_orders.py:176 | Không | - | - | - | - | - | The currency of the blanket order must match with that of the sale order. | - |

### `compute_uom_qty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/sale_order_line.py:1130 | Không | - | - | - | - | - | - | - |

### `confirm_sale_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | populate/sale_order.py:63 | Không | - | - | - | - | - | - | gọi filter_confirmable_sale_orders |

### `default_get`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order_line.py:32 | Có | 0/2 | - | tạo sale.order | - | - | - | nuốt lỗi; gọi _get_product_from_sol_name_domain |

### `filter_confirmable_sale_orders`
Decorator: `classmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | populate/sale_order.py:73 | Không | - | - | - | - | - | - | - |

### `get_assigned_bo_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/sale_orders.py:93 | Không | - | blanket_order_line | - | - | - | - | gọi _get_assigned_bo_line,_get_eligible_bo_lines,onchange_blanket_order_line |

### `has_manual_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_qty_change_no_recompute | Tùy chỉnh Xboss | models/sale_order_line.py:18 | Không | - | - | - | - | - | - | - |

### `name_create`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/sale_order_line.py:79 | Có | 1/0 | - | - | - | - | - | - |

### `shorten_urls_in_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_desc_short_link | Tùy chỉnh Xboss | models/sale_order_line.py:21 | Không | - | name | - | - | - | - | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_sale | models/sale_order_line.py:12 | `SaleOrderLineBase` | `_set_analytic_distribution` | `_set_analytic_distribution` | sale.order.line |
| xb_sale_blanket_order | models/sale_order_line.py:29 | `SaleOrderLine` | `_get_eligible_bo_lines_domain` | `_get_eligible_bo_lines_domain` | sale.order.line |

## Action mở màn hình

không có

## Menu

không có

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

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| sale_order_line_comp_rule | Sales Order Line multi-company | [('company_id', 'in', company_ids)] | - | - | sale |
| sale_order_line_rule_portal | Portal Sales Orders Line | [('order_id.message_partner_ids','child_of',[user.commercial_partner_id.id])] | ['base.group_portal'] | - | sale |
| sale_order_line_personal_rule | Personal Order Lines | ['\|',('salesman_id','=',user.id),('salesman_id','=',False)] | ['sales_team.group_sale_salesman'] | - | sale |
| sale_order_line_see_all | All Orders Lines | [(1,'=',1)] | ['sales_team.group_sale_salesman_all_leads'] | - | sale |
| sale_order_line_rule_project_manager | Project Manager Sales Orders Line | [('state', '=', 'sale'), ('is_service', '=', True), '\|', ('project_id','!=', False), ('task_id','!=', False)] | ['project.group_project_manager'] | {'read': '1', 'write': '0', 'create': '0', 'unlink': '0'} | sale_project |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_portal` | R--- | sale |
| `account.group_account_readonly` | R--- | sale |
| `account.group_account_invoice` | RW-- | sale |
| `account.group_account_user` | RW-- | sale |
| `sales_team.group_sale_salesman` | RWCD | sale |
| `stock.group_stock_user` | RW-- | sale_stock |
| `project.group_project_manager` | R--- | sale_project |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_portal` | Portal | - |
| `base.base.group_portal` | - | - |
| `sales_team.group_sale_salesman` | User: Own Documents Only | base.group_user |
| `sales_team.group_sale_salesman_all_leads` | User: All Documents | group_sale_salesman |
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
| `xb_stock_costprice.account.group_account_user` | - | xb_stock_costprice.group_invoicing_cgos_computation |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | xb_sale_qty_change_no_recompute/models/sale_order_line.py:8 _is_discount_line | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | xb_sale/models/sale_order_line.py:12 | Gán thay hàm SaleOrderLineBase._set_analytic_distribution = _set_analytic_distribution: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_sale_blanket_order/models/sale_order_line.py:29 | Gán thay hàm SaleOrderLine._get_eligible_bo_lines_domain = _get_eligible_bo_lines_domain: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | xb_sale_desc_short_link/models/sale_order_line.py:14 create | Chạy quyền hệ thống (1 chỗ) |
| todo_debug | Thấp | xb_account_ipc/models/sale_order.py:30 _compute_qty_delivered | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_account_ipc/models/sale_order.py:49 _compute_qty_invoiced | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_sale_subscription/models/sale_order_line.py:57 _get_mrr | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_product_manufacturer/models/sale_order.py:22 | Trường product_manufacturer_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_product_manufacturer/models/sale_order.py:23 | Trường manufacturere_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale/models/sale_order_line.py:18 | Trường amount_paid không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale/models/sale_order_line.py:19 | Trường amount_unpaid không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale/models/sale_order_line.py:20 | Trường use_product_packaging không có trên view nào đã quét |
| field_not_on_view | Thấp | aspl_section_sub_total/models/sale_order.py:28 | Trường section_total không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/sale_order.py:19 | Trường secondary_qty không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/sale_order.py:20 | Trường secondary_uom không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/sale_order.py:21 | Trường use_secondary_unit không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/models/sale_orders.py:54 | Trường blanket_order_line không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_inter_company_sale_purchase/models/sale_order_line.py:7 | Trường inter_comp_purchase_order_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_subscription/models/sale_order_line.py:14 | Trường mrr không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_subscription/models/sale_order_line.py:15 | Trường line_is_subscription không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_blanket_order/models/sale_order_line.py:40 | Trường blanket_uom_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_qty_change_no_recompute/models/sale_order_line.py:6 | Trường technical_price_unit không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/sale_order.py:27 | Trường ipc_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management_manufacturer/models/sale_order.py:10 | Trường brand_manufacturer_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_deliverable/models/sale_order_line.py:7 | Trường task_deliverable_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_amendment/models/sale_order_line.py:8 | Trường sale_amendment_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_sale_stock_auto_create_lot/models/sale_order_line.py:7 | Trường lot_name không có trên view nào đã quét |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order_line.py:256 _get_sale_order_line_multiline_description_sale | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_job_costing_management/models/sale_order.py:186 _get_sale_order_line_multiline_description_sale | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_sales/models/sale_order_line.py:6 _compute_tax_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order_line.py:110 _compute_price_unit | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_qty_change_no_recompute/models/sale_order_line.py:66 _compute_price_unit | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order_line.py:264 _get_display_price | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_adjust/models/sale_order_line.py:16 _convert_to_tax_base_line_dict | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_account_adjust_3/models/sale_order_line.py:7 _convert_to_tax_base_line_dict | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_product_manufacturer/models/sale_order.py:32 _compute_product_packaging_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_ipc/models/sale_order.py:30 _compute_qty_delivered | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_ipc/models/sale_order.py:49 _compute_qty_invoiced | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order_line.py:120 _compute_qty_to_invoice | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_qty_change_no_recompute/models/sale_order_line.py:8 _is_discount_line | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_analytic/models/sale_order.py:29 _compute_analytic_distribution | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_job_deliverable/models/sale_order_line.py:18 _compute_product_uom_readonly | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_desc_short_link/models/sale_order_line.py:14 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order_line.py:143 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_desc_short_link/models/sale_order_line.py:7 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order_line.py:159 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order_line.py:414 _get_protected_fields | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/sale_order_line.py:333 _prepare_invoice_line | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_product_manufacturer/models/sale_order.py:45 _prepare_procurement_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | gt_secondary_uom/models/sale_order.py:49 _prepare_procurement_values | Ghi đè hàm chuẩn Odoo |

## Cần xác nhận kỹ thuật

- Module trùng tên trong source (bản Xboss được chọn nếu có): {"base_view_inheritance_extension": ["/Users/macmini/Documents/Code/xboss-odoo/pms-scm-frm/base_view_inheritance_extension", "/Users/macmini/Documents/Code/xboss-odoo/xboss/core/base_view_inheritance_extension"]}

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Tạo mới

Điểm vào: Phương thức create của model sale.order.line
Chuỗi gọi theo thứ tự thực thi:
- xb_sale_desc_short_link: create (models/sale_order_line.py:14)
- sale: create (models/sale_order_line.py:994)
- sale_purchase: create (models/sale_order_line.py:43)
- sale_stock: create (models/sale_order_line.py:214)
- sale_project: create (models/sale_order_line.py:134)
- xb_sale_subscription: create (models/sale_order_line.py:143)
Kích hoạt ngầm:
- sale: default_get (models/sale_order_line.py:32)
- sale_project: sudo (models/sale_order_line.py:141)
- xb_sale_subscription: UserError (models/sale_order_line.py:150)
Dữ liệu tạo/sửa/xóa:
- vals['name']: Cập nhật bằng cách rút gọn URL nếu có tên và đơn bán (xb_sale_desc_short_link)
- vals['product_uom_qty']: Gán bằng 0.0 nếu là dòng sản phẩm hiển thị (sale)
- lines.order_id: Cập nhật dữ liệu đăng ký/upsell (xb_sale_subscription)
- project.sale_line_id: Gán dòng dịch vụ vào dự án nếu có link dự án trong context (sale_project)
Tác động phụ:
- sale: message_post (models/sale_order_line.py:1006)
- sale_project: message_post (models/sale_order_line.py:145)
- sale_project: _timesheet_service_generation (lệnh gọi qua sudo)
- sale_stock: _action_launch_stock_rule
- sale_purchase: _purchase_service_generation
- sale: _create_analytic_account
Kiểm quyền trên đường đi:
- xb_sale_desc_short_link: sudo bắt đầu tại dòng 17 (models/sale_order_line.py:17)
- sale_project: sudo bắt đầu tại dòng 141 (models/sale_order_line.py:141)
- sale_project: check_access_rule('write') tại dòng 60 (models/sale_order_line.py:60)
Điểm ra: Trả về danh sách các bản ghi sale.order.line đã tạo
Rủi ro giao dịch:
- sale_project: Có sử dụng `next()` để tìm kiếm dòng dịch vụ trong danh sách lines (có thể gây lỗi nếu không tìm thấy và không có giá trị mặc định)
- sale_project: `assert` dòng dịch vụ (lỗi nếu không có dòng dịch vụ nào trong danh sách)
- sale_project: `check_access_rule` trong `default_get` có `except AccessError` để xóa key (lỗi bị nuốt)
- sale: `default_get` có `except AccessError` để xóa key (lỗi bị nuốt)
- sale_project: `check_access_rule` tại dòng 64 (lỗi bị nuốt)

### Lưu thay đổi

Điểm vào: Phương thức write của model sale.order.line
Chuỗi gọi theo thứ tự thực thi:
- write (xb_sale_subscription, models/sale_order_line.py:159)
- write (sale_project, models/sale_order.py:155)
- write (sale_stock, models/sale_order_line.py:219)
- write (sale_purchase, models/sale_order_line.py:51)
- write (sale, models/sale_order_line.py:1013)
- write (xb_sale_desc_short_link, models/sale_order_line.py:7)
Kích hoạt ngầm:
- depends: sale, sale_purchase, sale_stock, sale_project, xb_sale_subscription, xb_sale_desc_short_link
- constrains: [?]
- onchange: [?]
- inverse: [?]
- ondelete: [?]
Dữ liệu tạo/sửa/xóa:
- values: Các trường dữ liệu thay đổi từ giao diện (ví dụ: product_uom_qty, name, product_id...)
- product_uom_qty: Cập nhật số lượng dựa trên độ chính xác của đơn vị đo lường (Product Unit of Measure)
- product_id: Kiểm tra quyền cập nhật của sản phẩm trước khi cho phép thay đổi
- name: Tự động rút gọn nếu có yêu cầu trong context
- allocated_hours: Cập nhật dựa trên hàm _convert_qty_company_hours nếu sản phẩm là dịch vụ
- mrr: Cập nhật dựa trên sự thay đổi của product_uom_qty cho đơn hàng upselling
Tác động phụ:
- Bút toán Nợ/Có: Theo cấu hình hệ thống
- Cập nhật số lượng đặt hàng: Gọi _purchase_increase_ordered_qty hoặc _purchase_decrease_ordered_qty
- Cập nhật đóng gói: Cập nhật product_packaging_id cho các move_ids liên quan
- Kích hoạt quy tắc tồn kho: Gọi _action_launch_stock_rule
- Ghi chatter: [?]
- Email: [?]
Kiểm quyền trên đường đi:
- sudo: Bắt đầu tại bước kiểm tra trường bị khóa (sale, models/sale_order_line.py:1042)
- Nhóm: [?]
- Lọc công ty: [?]
Điểm ra: Giá trị trả về của hàm write (thường là bản ghi đã cập nhật)
Rủi ro giao dịch:
- Lỗi bị bắt không savepoint: [?]
- Commit: [?]
- Lỗi bị nuốt: [?]
- Tìm kiếm hay tạo trong vòng lặp: Có (vòng lặp qua self trong các hàm write của sale, sale_purchase, sale_stock, sale_project, xb_sale_subscription)
