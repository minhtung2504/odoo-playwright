# Hồ sơ kỹ thuật: `purchase.order.line`

Mô tả: Purchase Order Line  
Loại: model  
Kế thừa: `analytic.mixin`, `wbs.code.mixin`, `order.line.stock.mixin`  
Thuộc tính: _description=Purchase Order Line, _order=order_id, sequence, wbs_sort_key, id

## Số liệu

- Trường: 74 (Xboss 33, chuẩn bị sửa 4)
- Hàm: 90 (ghi đè hàm chuẩn 13, ghi đè không gọi super 1)
- Nút: 3 (Xboss 0); báo cáo 0; cron 0; record rule 2
- Phát hiện: {'Cao': 2, 'Trung bình': 4, 'Thấp': 33, 'Thông tin': 25}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| purchase | Chuẩn Odoo | define | models/purchase_order_line.py:12 |
| purchase | Chuẩn Odoo | extend | populate/purchase.py:64 |
| material_purchase_requisitions | Tùy chỉnh Xboss | extend | models/purchase_order.py:14 |
| project_purchase | Chuẩn Odoo | extend | models/purchase_order_line.py:7 |
| purchase_requisition | Chuẩn Odoo | extend | models/purchase.py:269 |
| purchase_stock | Chuẩn Odoo | extend | models/purchase_order_line.py:8 |
| xb_account_budget | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:5 |
| xb_purchase | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:5 |
| xb_purchase_line_numbering | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:4 |
| xb_purchase_receipt | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:4 |
| xb_vendor_price_lock | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:6 |
| odoo_job_costing_management | Tùy chỉnh Xboss | extend | models/purchase.py:15 |
| odoo_job_costing_management | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:6 |
| purchase_down_payment | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:23 |
| purchase_stock_analytic | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:7 |
| sale_purchase | Chuẩn Odoo | extend | models/purchase_order.py:70 |
| stock_landed_costs | Chuẩn Odoo | extend | models/purchase.py:3 |
| xb_product_manufacturer | Tùy chỉnh Xboss | extend | models/purchase_order.py:19 |
| xb_purchase_analytic | Tùy chỉnh Xboss | extend | models/purchase_order.py:37 |
| aspl_section_sub_total | Tùy chỉnh Xboss | extend | models/purchase_order.py:25 |
| el_global_analytic_distribution | Tùy chỉnh Xboss | extend | models/purchase_order.py:29 |
| gt_secondary_uom | Tùy chỉnh Xboss | extend | models/purchase_order.py:16 |
| xb_inter_company_sale_purchase | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:4 |
| xb_purchase_landed_cost | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:4 |
| cc1_frm | Tùy chỉnh Xboss | extend | models/purchase_order.py:14 |
| xb_account_asset_purchase | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:4 |
| xb_inter_company_sale_purchase_stock | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:4 |
| xb_product_manufacturer_secondary_uom | Tùy chỉnh Xboss | extend | models/purchase_order.py:5 |
| purchase_subcontractor_contract_odoo | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:5 |
| subcontractor_job_cost_sheet_validation | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:31 |
| xb_account_ipc | Tùy chỉnh Xboss | extend | models/purchase_order.py:98 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/purchase_order.py:321 |
| hotfix_xb_job_costing_management_3 | Tùy chỉnh Xboss | extend | models/purchase_order.py:13 |
| hotfix_xb_job_costing_management_5 | Tùy chỉnh Xboss | extend | models/purchase_order.py:79 |
| xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | extend | models/purchase_order.py:51 |
| xb_job_deliverable | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:4 |
| deliverable_payment_plan | Tùy chỉnh Xboss | extend | models/payment_plan.py:52 |
| xb_account_asset_tool | Tùy chỉnh Xboss | extend | models/purchase_order.py:68 |
| xb_purchase_amendment | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:5 |
| xb_account_adjust | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:4 |
| hotfix_xb_account_adjust_3 | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:4 |
| xb_purchase_sale_stock_auto_create_lot | Tùy chỉnh Xboss | extend | models/purchase_order_line.py:4 |
| hotfix_xb_account_aggregated_tax_3 | Tùy chỉnh Xboss | extend | models/purchase_order.py:13 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Description | `name` | Text | Chuẩn Odoo | True | False | - | compute `_compute_price_unit_and_date_planned_and_name` (lưu) | - | purchase:18 | - |
| Sequence | `sequence` | Integer | Chuẩn Odoo | - | - | 10 | - | - | purchase:20 | - |
| Quantity | `product_qty` | Float | Chuẩn Odoo | True | False | - | compute `_compute_product_qty` (lưu) | - | purchase:21 | - |
| Total Quantity | `product_uom_qty` | Float | Chuẩn Odoo | - | - | - | compute `_compute_product_uom_qty` (lưu) | - | purchase:23 | - |
| Expected Arrival | `date_planned` | Datetime | Chuẩn Odoo | - | False | - | compute `_compute_price_unit_and_date_planned_and_name` (lưu) | - | purchase:24 | - |
| Discount (%) | `discount` | Float | Chuẩn Odoo | - | False | - | compute `_compute_price_unit_and_date_planned_and_name` (lưu) | - | purchase:28 | - |
| Taxes | `taxes_id` | Many2many | Chuẩn Odoo | - | - | - | - | account.tax | purchase:33 | - |
| Unit of Measure | `product_uom` | Many2one | Chuẩn Odoo | - | - | - | - | uom.uom | purchase:41 | - |
| - | `product_uom_category_id` | Many2one | Chuẩn Odoo | - | - | - | related `product_id.uom_id.category_id` | - | purchase:42 | - |
| Product | `product_id` | Many2one | Chuẩn Odoo | - | - | - | - | product.product | purchase:43 | - |
| - | `product_type` | Selection | Chuẩn Odoo | - | True | - | related `product_id.detailed_type` | - | purchase:44 | - |
| Unit Price | `price_unit` | Float | Chuẩn Odoo | True | False | - | compute `_compute_price_unit_and_date_planned_and_name` (lưu) | - | purchase:45 | - |
| Unit Price (Discounted) | `price_unit_discounted` | Float | Chuẩn Odoo | - | - | - | compute `_compute_price_unit_discounted` | - | purchase:48 | - |
| Subtotal | `price_subtotal` | Monetary | Chuẩn bị ghi đè | - | False | - | compute `_compute_amount` (lưu) | - | purchase:50 | xb_account_adjust |
| Total | `price_total` | Monetary | Chuẩn bị ghi đè | - | False | - | compute `_compute_amount` (lưu) | - | purchase:51 | xb_account_adjust |
| Tax | `price_tax` | Monetary | Chuẩn bị ghi đè | - | False | - | compute `_compute_amount` (lưu) | - | purchase:52 | xb_account_adjust |
| Order Reference | `order_id` | Many2one | Chuẩn Odoo | True | - | - | - | purchase.order | purchase:54 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | True | - | related `order_id.company_id` | res.company | purchase:56 | - |
| - | `state` | Selection | Chuẩn Odoo | - | - | - | related `order_id.state` | - | purchase:57 | - |
| Bill Lines | `invoice_lines` | One2many | Chuẩn Odoo | - | True | - | - | account.move.line | purchase:59 | - |
| Billed Qty | `qty_invoiced` | Float | Chuẩn Odoo | - | - | - | compute `_compute_qty_invoiced` (lưu) | - | purchase:62 | - |
| Received Qty Method | `qty_received_method` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_qty_received_method` (lưu) | `manual` = Manual | purchase:64 | purchase_stock |
| Received Qty | `qty_received` | Float | Chuẩn Odoo | - | - | - | compute `_compute_qty_received` (lưu) | - | purchase:68 | - |
| Manual Received Qty | `qty_received_manual` | Float | Chuẩn Odoo | - | - | - | - | - | purchase:69 | - |
| To Invoice Quantity | `qty_to_invoice` | Float | Chuẩn Odoo | - | True | - | compute `_compute_qty_invoiced` (lưu) | - | purchase:70 | - |
| Partner | `partner_id` | Many2one | Chuẩn Odoo | - | True | - | related `order_id.partner_id` | res.partner | purchase:73 | - |
| Currency | `currency_id` | Many2one | Chuẩn Odoo | - | True | - | related `order_id.currency_id` | - | purchase:74 | - |
| Order Date | `date_order` | Datetime | Chuẩn Odoo | - | True | - | related `order_id.date_order` | - | purchase:75 | - |
| Confirmation Date | `date_approve` | Datetime | Chuẩn Odoo | - | True | - | related `order_id.date_approve` | - | purchase:76 | - |
| Packaging | `product_packaging_id` | Many2one | Chuẩn bị ghi đè | - | False | - | compute `_compute_product_packaging_id` (lưu) | product.packaging | purchase:77 | xb_product_manufacturer |
| Packaging Quantity | `product_packaging_qty` | Float | Chuẩn Odoo | - | False | - | compute `_compute_product_packaging_qty` (lưu) | - | purchase:79 | - |
| Tax calculation rounding method | `tax_calculation_rounding_method` | Selection | Chuẩn Odoo | - | True | - | related `company_id.tax_calculation_rounding_method` | - | purchase:80 | - |
| - | `display_type` | Selection | Chuẩn Odoo | - | - | False | - | `line_section` = Section; `line_note` = Note | purchase:83 | - |
| Requisitions Line | `custom_requisition_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | material.purchase.requisition.line | material_purchase_requisitions:17 | - |
| Reservation | `move_ids` | One2many | Chuẩn Odoo | - | True | - | - | stock.move | purchase_stock:26 | - |
| Orderpoint | `orderpoint_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.warehouse.orderpoint | purchase_stock:27 | - |
| Downstream moves alt | `move_dest_ids` | Many2many | Chuẩn Odoo | - | - | - | - | stock.move | purchase_stock:28 | - |
| Custom Description | `product_description_variants` | Char | Chuẩn Odoo | - | - | - | - | - | purchase_stock:29 | - |
| Propagate cancellation | `propagate_cancel` | Boolean | Chuẩn Odoo | - | - | True | - | - | purchase_stock:30 | - |
| - | `forecasted_issue` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_forecasted_issue` | - | purchase_stock:31 | - |
| Analytic JSON | `analytic_json` | Json | Tùy chỉnh Xboss | - | - | - | compute `_compute_analytic_json` (lưu) | - | xb_account_budget:8 | - |
| Is Above Budget | `is_above_budget` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_above_budget` | - | xb_account_budget:9 | - |
| Is Above Threshold | `is_above_threshold` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_above_budget` | - | xb_account_budget:10 | - |
| Budget Lines | `budget_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_budget_line_ids` | crossovered.budget.line | xb_account_budget:11 | - |
| Use Product Packaging | `use_product_packaging` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_use_product_packaging` | - | xb_purchase:8 | - |
| Sequence Edit | `sequence_edit` | Integer | Tùy chỉnh Xboss | - | True | 0 | - | - | xb_purchase_line_numbering:7 | - |
| Unit Price Lock | `price_unit_lock` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_price_unit_lock` | - | xb_vendor_price_lock:9 | - |
| Job Cost Center | `job_cost_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | job.costing | odoo_job_costing_management:9 | - |
| Job Cost Line | `job_cost_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | job.cost.line | odoo_job_costing_management:13 | - |
| Is a down payment | `is_downpayment` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | purchase_down_payment:33 | - |
| Sale Order | `sale_order_id` | Many2one | Chuẩn Odoo | - | True | - | related `sale_line_id.order_id` | - | sale_purchase:73 | - |
| Origin Sale Item | `sale_line_id` | Many2one | Chuẩn Odoo | - | - | - | - | sale.order.line | sale_purchase:74 | - |
| - | `product_manufacturer_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | related `product_id.manufacturere_ids` | - | xb_product_manufacturer:26 | - |
| Barem | `manufacturere_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.manufacturer | xb_product_manufacturer:27 | xb_job_costing_management_manufacturer |
| Section Total | `section_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_section_total` (lưu) | - | aspl_section_sub_total:28 | hotfix_xb_job_costing_management_3 |
| Secondary Qty | `secondary_qty` | Float | Tùy chỉnh Xboss | - | False | - | compute `_compute_secondary_qty` (lưu) | - | gt_secondary_uom:19 | - |
| Secondary UOM | `secondary_uom` | Many2one | Tùy chỉnh Xboss | - | True | - | - | uom.uom | gt_secondary_uom:20 | - |
| - | `use_secondary_unit` | Boolean | Tùy chỉnh Xboss | - | - | - | related `product_id.is_secondary_unit` | - | gt_secondary_uom:21 | - |
| Inter-Company Sale Order Line | `inter_comp_sale_order_line_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | sale.order.line | xb_inter_company_sale_purchase:7 | - |
| Source Purchase Landed Costs | `purchase_landed_cost_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | purchase.landed.cost | xb_purchase_landed_cost:7 | - |
| Landed Cost for POs | `landed_cost_for_po_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_landed_cost_for_po_ids` (lưu) | purchase.order | xb_purchase_landed_cost:12 | - |
| Landed Cost Adjustment Lines | `landed_cost_adjustment_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | stock.valuation.adjustment.lines | xb_purchase_landed_cost:18 | - |
| Completed | `complete_qty` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_complete_qty` (lưu) | - | purchase_subcontractor_contract_odoo:8 | xb_job_deliverable |
| Remaining | `remaining_qty` | Float | Tùy chỉnh Xboss | - | - | - | - | - | purchase_subcontractor_contract_odoo:14 | - |
| Highlight Color | `highlight_color` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_show_highlight_color` (lưu) | `none` = None; `orange` = Orange; `red` = Red | subcontractor_job_cost_sheet_validation:34 | - |
| IPC Lines | `ipc_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | construction.ipc.line | xb_account_ipc:101 | - |
| Manufacturer | `brand_manufacturer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.manufacturer | xb_job_costing_management_manufacturer:57 | - |
| Ratio (Barem) | `factor_secondary2uom_brand_display` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_factor_secondary2uom_brand_display` | - | xb_job_costing_management_manufacturer:58 | - |
| Ratio (Manufacturer) | `factor_secondary2uom_manufacturere_display` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_factor_secondary2uom_manufacturere_display` | - | xb_job_costing_management_manufacturer:59 | - |
| Barem Diff PO Line | `barem_diff_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.order.line | xb_job_costing_management_manufacturer:61 | - |
| Task Deliverables | `task_deliverable_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | task.deliverable.custom | xb_job_deliverable:7 | - |
| Procurement Type | `procurement_type` | Selection | Tùy chỉnh Xboss | - | True | - | related `order_id.procurement_type` | - | xb_account_asset_tool:71 | - |
| Amendment Lines | `purchase_amendment_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | purchase.amendment.line | xb_purchase_amendment:8 | - |
| Serial Number | `lot_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_purchase_sale_stock_auto_create_lot:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `analytic_json` | compute | ['analytic_distribution'] | xb_account_budget |
| `budget_line_ids` | compute | ['analytic_distribution'] | xb_account_budget |
| `company_id` | related | order_id.company_id | - |
| `complete_qty` | compute | ['order_id.subcontractor_id.purchaseorder_line_ids.completed_qty', 'task_deliverable_ids', 'task_deliverable_ids.status', 'qty_received'] | xb_job_deliverable |
| `currency_id` | related | order_id.currency_id | - |
| `date_approve` | related | order_id.date_approve | - |
| `date_order` | related | order_id.date_order | - |
| `date_planned` | compute | ['product_qty', 'product_uom', 'company_id', 'partner_id'] | xb_vendor_price_lock |
| `discount` | compute | ['product_qty', 'product_uom', 'company_id', 'partner_id'] | xb_vendor_price_lock |
| `display_type` | field_default | - | purchase |
| `factor_secondary2uom_brand_display` | compute | ['product_id', 'manufacturere_id'] | xb_job_costing_management_manufacturer |
| `factor_secondary2uom_manufacturere_display` | compute | ['product_id', 'brand_manufacturer_id'] | xb_job_costing_management_manufacturer |
| `forecasted_issue` | compute | ['product_uom_qty', 'date_planned'] | purchase_stock |
| `highlight_color` | compute | ['product_qty', 'complete_qty', 'price_unit', 'price_subtotal', 'job_cost_id.allow_validation_percentage', 'job_cost_line_id.cost_price', 'job_cost_line_id.total_cost', 'job_cost_line_id.control_polic | xb_job_costing_management |
| `is_above_budget` | compute | ['budget_line_ids', 'price_unit', 'product_qty', 'qty_invoiced'] | xb_account_budget |
| `is_above_threshold` | compute | ['budget_line_ids', 'price_unit', 'product_qty', 'qty_invoiced'] | xb_account_budget |
| `landed_cost_for_po_ids` | compute | ['purchase_landed_cost_ids', 'purchase_landed_cost_ids.order_id'] | xb_purchase_landed_cost |
| `name` | compute | ['product_qty', 'product_uom', 'company_id', 'partner_id'] | xb_vendor_price_lock |
| `partner_id` | related | order_id.partner_id | - |
| `price_subtotal` | compute | ['product_qty', 'price_unit', 'taxes_id', 'discount'] | purchase |
| `price_tax` | compute | ['product_qty', 'price_unit', 'taxes_id', 'discount'] | purchase |
| `price_total` | compute | ['product_qty', 'price_unit', 'taxes_id', 'discount'] | purchase |
| `price_unit` | onchange | ['product_id'] | purchase onchange_product_id |
| `price_unit` | compute | ['product_qty', 'product_uom', 'company_id', 'partner_id'] | xb_vendor_price_lock |
| `price_unit_discounted` | compute | ['discount', 'price_unit'] | purchase |
| `price_unit_lock` | compute | ['product_id', 'partner_id'] | xb_vendor_price_lock |
| `procurement_type` | related | order_id.procurement_type | - |
| `product_id` | onchange | ['product_id'] | purchase onchange_product_id_warning |
| `product_manufacturer_ids` | related | product_id.manufacturere_ids | - |
| `product_packaging_id` | compute | ['product_id', 'product_qty', 'product_uom', 'product_id', 'product_qty', 'product_uom', 'manufacturere_id'] | xb_product_manufacturer |
| `product_packaging_qty` | compute | ['product_packaging_id', 'product_uom', 'product_qty'] | purchase |
| `product_qty` | onchange | ['product_id'] | purchase onchange_product_id |
| `product_qty` | onchange | ['secondary_qty'] | xb_product_manufacturer_secondary_uom _onchange_uom_qty |
| `product_qty` | compute | ['product_packaging_qty'] | purchase |
| `product_type` | related | product_id.detailed_type | - |
| `product_uom_category_id` | related | product_id.uom_id.category_id | - |
| `product_uom_qty` | compute | ['product_uom', 'product_qty', 'product_id.uom_id'] | purchase |
| `propagate_cancel` | field_default | True | purchase_stock |
| `qty_invoiced` | compute | ['invoice_lines.move_id.state', 'invoice_lines.quantity', 'qty_received', 'product_uom_qty', 'order_id.state', 'ipc_line_ids', 'ipc_line_ids.quantity', 'ipc_line_ids.ipc_id.is_paid'] | xb_account_ipc |
| `qty_received` | compute | ['qty_received_method', 'qty_received_manual', 'move_ids.state', 'move_ids.product_uom', 'move_ids.quantity'] | purchase_stock |
| `qty_received_manual` | onchange | ['qty_received'] | purchase _inverse_qty_received |
| `qty_received_method` | compute | ['product_id', 'product_id.type'] | purchase_stock |
| `qty_to_invoice` | compute | ['invoice_lines.move_id.state', 'invoice_lines.quantity', 'qty_received', 'product_uom_qty', 'order_id.state', 'ipc_line_ids', 'ipc_line_ids.quantity', 'ipc_line_ids.ipc_id.is_paid'] | xb_account_ipc |
| `sale_order_id` | related | sale_line_id.order_id | - |
| `secondary_qty` | compute | ['secondary_uom', 'product_uom', 'product_qty', 'product_id', 'secondary_uom', 'product_uom', 'product_qty', 'product_id', 'manufacturere_id'] | xb_product_manufacturer_secondary_uom |
| `section_total` | compute | ['order_id.order_line.price_subtotal', 'order_id.order_line.sequence', 'order_id.order_line.display_type', 'order_id.order_line.wbs_code', 'order_id.order_line.wbs_sort_key', 'order_id.order_line.pric | hotfix_xb_account_aggregated_tax_3 |
| `sequence` | field_default | 10 | purchase |
| `sequence_edit` | field_default | - | xb_purchase_line_numbering |
| `state` | related | order_id.state | - |
| `tax_calculation_rounding_method` | related | company_id.tax_calculation_rounding_method | - |
| `use_product_packaging` | compute | ['product_id'] | xb_purchase |
| `use_secondary_unit` | related | product_id.is_secondary_unit | - |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_inverse_qty_received` | qty_received | qty_received_manual | purchase/models/purchase_order_line.py:190 |
| `onchange_product_id` | product_id | price_unit, product_qty | purchase/models/purchase_order_line.py:278 |
| `onchange_product_id_warning` | product_id | product_id | purchase/models/purchase_order_line.py:305 |
| `_onchange_product_packaging_id` | product_packaging_id | - | purchase/models/purchase_order_line.py:398 |
| `_onchange_product_analytic` | product_id | - | el_global_analytic_distribution/models/purchase_order.py:34 |
| `_onchange_product_uom` | product_uom, product_qty, product_id | - | gt_secondary_uom/models/purchase_order.py:36 |
| `_onchange_uom_qty` | secondary_qty | product_qty | xb_product_manufacturer_secondary_uom/models/purchase_order.py:17 |
| `_onchange_manufacturere_id` | manufacturere_id | - | xb_product_manufacturer_secondary_uom/models/purchase_order.py:25 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_price_unit_and_date_planned_and_name` | Có | product_qty, product_uom, company_id, partner_id | xb_vendor_price_lock/models/purchase_order_line.py:62 |
| `product_qty` | `_compute_product_qty` | Có | product_packaging_qty | purchase/models/purchase_order_line.py:424 |
| `product_uom_qty` | `_compute_product_uom_qty` | Có | product_uom, product_qty, product_id.uom_id | purchase/models/purchase_order_line.py:434 |
| `date_planned` | `_compute_price_unit_and_date_planned_and_name` | Có | product_qty, product_uom, company_id, partner_id | xb_vendor_price_lock/models/purchase_order_line.py:62 |
| `discount` | `_compute_price_unit_and_date_planned_and_name` | Có | product_qty, product_uom, company_id, partner_id | xb_vendor_price_lock/models/purchase_order_line.py:62 |
| `price_unit` | `_compute_price_unit_and_date_planned_and_name` | Có | product_qty, product_uom, company_id, partner_id | xb_vendor_price_lock/models/purchase_order_line.py:62 |
| `price_unit_discounted` | `_compute_price_unit_discounted` | Không | discount, price_unit | purchase/models/purchase_order_line.py:138 |
| `price_subtotal` | `_compute_amount` | Có | product_qty, price_unit, taxes_id, discount | purchase/models/purchase_order_line.py:97 |
| `price_total` | `_compute_amount` | Có | product_qty, price_unit, taxes_id, discount | purchase/models/purchase_order_line.py:97 |
| `price_tax` | `_compute_amount` | Có | product_qty, price_unit, taxes_id, discount | purchase/models/purchase_order_line.py:97 |
| `qty_invoiced` | `_compute_qty_invoiced` | Có | invoice_lines.move_id.state, invoice_lines.quantity, qty_received, product_uom_qty, order_id.state, ipc_line_ids, ipc_line_ids.quantity, ipc_line_ids.ipc_id.is_paid | xb_account_ipc/models/purchase_order.py:104 |
| `qty_received_method` | `_compute_qty_received_method` | Có | product_id, product_id.type | purchase_stock/models/purchase_order_line.py:33 |
| `qty_received` | `_compute_qty_received` | Có | qty_received_method, qty_received_manual, move_ids.state, move_ids.product_uom, move_ids.quantity | purchase_stock/models/purchase_order_line.py:51 |
| `qty_to_invoice` | `_compute_qty_invoiced` | Có | invoice_lines.move_id.state, invoice_lines.quantity, qty_received, product_uom_qty, order_id.state, ipc_line_ids, ipc_line_ids.quantity, ipc_line_ids.ipc_id.is_paid | xb_account_ipc/models/purchase_order.py:104 |
| `product_packaging_id` | `_compute_product_packaging_id` | Có | product_id, product_qty, product_uom, product_id, product_qty, product_uom, manufacturere_id | xb_product_manufacturer/models/purchase_order.py:36 |
| `product_packaging_qty` | `_compute_product_packaging_qty` | Có | product_packaging_id, product_uom, product_qty | purchase/models/purchase_order_line.py:416 |
| `forecasted_issue` | `_compute_forecasted_issue` | Không | product_uom_qty, date_planned | purchase_stock/models/purchase_order_line.py:78 |
| `analytic_json` | `_compute_analytic_json` | Có | analytic_distribution | xb_account_budget/models/purchase_order_line.py:14 |
| `is_above_budget` | `_compute_above_budget` | Không | budget_line_ids, price_unit, product_qty, qty_invoiced | xb_account_budget/models/purchase_order_line.py:50 |
| `is_above_threshold` | `_compute_above_budget` | Không | budget_line_ids, price_unit, product_qty, qty_invoiced | xb_account_budget/models/purchase_order_line.py:50 |
| `budget_line_ids` | `_compute_budget_line_ids` | Không | analytic_distribution | xb_account_budget/models/purchase_order_line.py:26 |
| `use_product_packaging` | `_compute_use_product_packaging` | Không | product_id | xb_purchase/models/purchase_order_line.py:11 |
| `price_unit_lock` | `_compute_price_unit_lock` | Không | product_id, partner_id | xb_vendor_price_lock/models/purchase_order_line.py:23 |
| `section_total` | `_compute_section_total` | Có | order_id.order_line.price_subtotal, order_id.order_line.sequence, order_id.order_line.display_type, order_id.order_line.wbs_code, order_id.order_line.wbs_sort_key, order_id.order_line.price_subtotal,  | hotfix_xb_account_aggregated_tax_3/models/purchase_order.py:17 |
| `secondary_qty` | `_compute_secondary_qty` | Có | secondary_uom, product_uom, product_qty, product_id, secondary_uom, product_uom, product_qty, product_id, manufacturere_id | xb_product_manufacturer_secondary_uom/models/purchase_order.py:9 |
| `landed_cost_for_po_ids` | `_compute_landed_cost_for_po_ids` | Có | purchase_landed_cost_ids, purchase_landed_cost_ids.order_id | xb_purchase_landed_cost/models/purchase_order_line.py:22 |
| `complete_qty` | `_compute_complete_qty` | Có | order_id.subcontractor_id.purchaseorder_line_ids.completed_qty, task_deliverable_ids, task_deliverable_ids.status, qty_received | xb_job_deliverable/models/purchase_order_line.py:12 |
| `highlight_color` | `_compute_show_highlight_color` | Có | product_qty, complete_qty, price_unit, price_subtotal, job_cost_id.allow_validation_percentage, job_cost_line_id.cost_price, job_cost_line_id.total_cost, job_cost_line_id.control_policy, product_qty,  | xb_job_costing_management/models/purchase_order.py:406 |
| `factor_secondary2uom_brand_display` | `_compute_factor_secondary2uom_brand_display` | Không | product_id, manufacturere_id | xb_job_costing_management_manufacturer/models/purchase_order.py:68 |
| `factor_secondary2uom_manufacturere_display` | `_compute_factor_secondary2uom_manufacturere_display` | Không | product_id, brand_manufacturer_id | xb_job_costing_management_manufacturer/models/purchase_order.py:83 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_unlink_except_purchase_or_done` | - | Cannot delete a purchase order line which is in state %r. | purchase/models/purchase_order_line.py:239 |
| `_check_price_unit` | price_unit, product_uom | The pricelist for product '%s' from the vendor '%s' is currently locked against non purchase manager users. Please contact your Purchase Manager in case you want to update the vendor's pricelist | xb_vendor_price_lock/models/purchase_order_line.py:51 |
| `_constrains_wbs_code` | wbs_code, order_id | - | xb_job_costing_management/models/purchase_order.py:327 |
| `_constrains_product_boq_type` | product_id | Subcontract products cannot be used on commercial purchase orders. Product: %s | xb_job_costing_management/models/purchase_order.py:331 |
| `_constrains_product_id` | product_id | - | xb_job_costing_management/models/purchase_order.py:397 |
| SQL `accountable_required_fields` | CHECK(display_type IS NOT NULL OR (product_id IS NOT NULL AND product_uom IS NOT NULL AND date_planned IS NOT NULL)) | Missing required fields on accountable purchase order line. | purchase/models/purchase_order_line.py:12 |
| SQL `non_accountable_null_fields` | CHECK(display_type IS NULL OR (product_id IS NULL AND price_unit = 0 AND product_uom_qty = 0 AND product_uom IS NULL AND date_planned is NULL)) | Forbidden values on non-accountable purchase order line | purchase/models/purchase_order_line.py:12 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Clear Selected | `action_clear_quantities` | object | - | - | - | purchase_requisition |
| Choose | `action_choose` | object | product_qty <= 0.0 | - | - | purchase_requisition |
| Clear | `action_clear_quantities` | object | product_qty <= 0.0 or state in ['cancel', 'purchase', 'done'] | - | - | purchase_requisition |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:216 | Có | 3/0 | - | - | - | - | You cannot change the type of a purchase order line. Instead you should delete the current line and create a new line of the proper type. | message_post_with_source; gọi _track_qty_received |
| 2 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:95 | Có | 5/3 | price_unit | - | - | - | - | gọi _get_stock_move_price_unit |
| 3 | xb_purchase_line_numbering | Tùy chỉnh Xboss | models/purchase_order_line.py:18 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _update_all_sequence |
| 4 | purchase_subcontractor_contract_odoo | Tùy chỉnh Xboss | models/purchase_order_line.py:44 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 5 | xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | models/purchase_order.py:97 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |
| 6 | xb_account_asset_tool | Tùy chỉnh Xboss | models/purchase_order.py:87 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 7 | xb_purchase_sale_stock_auto_create_lot | Tùy chỉnh Xboss | models/purchase_order_line.py:38 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _update_sale_line_lot_name |

### `_prepare_account_move_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:562 | Không | - | analytic_distribution | - | - | - | - | - |
| 2 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:307 | Có | 0/2 | balance | - | - | - | - | - |
| 3 | xb_purchase | Tùy chỉnh Xboss | models/purchase_order_line.py:15 | Có | 0/2 | name | - | - | - | - | ghi đè chuẩn |
| 4 | odoo_job_costing_management | Tùy chỉnh Xboss | models/purchase.py:19 | Có | 0/2 | job_cost_id, job_cost_line_id | - | - | - | - | ghi đè chuẩn |
| 5 | stock_landed_costs | Chuẩn Odoo | models/purchase.py:6 | Có | 0/2 | is_landed_costs_line | - | - | - | - | - |
| 6 | xb_account_asset_purchase | Tùy chỉnh Xboss | models/purchase_order_line.py:7 | Có | 1/2 | asset_category_id | - | - | - | - | ghi đè chuẩn |

### `create`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:202 | Có | 1/2 | - | tạo ? | - | - | - | message_post; gọi _prepare_add_missing_fields |
| 2 | project_purchase | Chuẩn Odoo | models/purchase_order_line.py:17 | Có | 0/2 | - | tạo ? | - | - | - | - |
| 3 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:90 | Có | 0/2 | - | tạo ? | - | - | - | - |
| 4 | xb_purchase_line_numbering | Tùy chỉnh Xboss | models/purchase_order_line.py:12 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 5 | xb_account_asset_tool | Tùy chỉnh Xboss | models/purchase_order.py:79 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 6 | xb_purchase_sale_stock_auto_create_lot | Tùy chỉnh Xboss | models/purchase_order_line.py:25 | Có | 0/4 | - | tạo ? | - | - | - | ghi đè chuẩn |

### `_compute_analytic_distribution`
Decorator: `api.depends('job_cost_id', 'job_cost_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:265 | Không | - | - | - | - | - | - | - |
| 2 | project_purchase | Chuẩn Odoo | models/purchase_order_line.py:10 | Có | 0/1 | - | - | - | - | - | - |
| 3 | xb_purchase_analytic | Tùy chỉnh Xboss | models/purchase_order.py:41 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn; gọi _get_department_analytic_account |
| 4 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:390 | Có | 1/1 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_section_total`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | aspl_section_sub_total | Tùy chỉnh Xboss | models/purchase_order.py:31 | Không | - | section_total | - | - | - | - | - |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:344 | Có | 2/0 | section_total | - | - | - | - | - |
| 3 | hotfix_xb_job_costing_management_3 | Tùy chỉnh Xboss | models/purchase_order.py:19 | Không | - | section_total | - | - | - | - | - |
| 4 | hotfix_xb_account_aggregated_tax_3 | Tùy chỉnh Xboss | models/purchase_order.py:17 | Có | 1/0 | - | - | - | - | - | - |

### `_compute_price_unit_and_date_planned_and_name`
Decorator: `api.depends('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:325 | Không | - | date_planned, discount, name, price_unit | - | - | - | - | gọi _get_date_planned,_get_product_purchase_description,_get_select_sellers_params |
| 2 | purchase_requisition | Chuẩn Odoo | models/purchase.py:272 | Có | 2/0 | date_planned, name, price_unit | - | - | - | - | - |
| 3 | xb_vendor_price_lock | Tùy chỉnh Xboss | models/purchase_order_line.py:62 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_qty_invoiced`
Decorator: `api.depends('ipc_line_ids', 'ipc_line_ids.quantity', 'ipc_line_ids.ipc_id.is_paid')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:143 | Không | - | qty_invoiced, qty_to_invoice | - | - | - | - | gọi _get_invoice_lines |
| 2 | xb_purchase_receipt | Tùy chỉnh Xboss | models/purchase_order_line.py:7 | Có | 0/2 | qty_invoiced, qty_to_invoice | - | - | - | - | ghi đè chuẩn |
| 3 | xb_account_ipc | Tùy chỉnh Xboss | models/purchase_order.py:104 | Có | 0/1 | qty_invoiced | - | - | - | - | ghi đè chuẩn |

### `_convert_to_tax_base_line_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:110 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_adjust | Tùy chỉnh Xboss | models/purchase_order_line.py:16 | Có | 0/3 | extra_context | - | - | - | - | ghi đè chuẩn |
| 3 | hotfix_xb_account_adjust_3 | Tùy chỉnh Xboss | models/purchase_order_line.py:7 | Có | 0/4 | extra_context | - | - | - | - | ghi đè chuẩn |

### `_prepare_ipc_line_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_subcontractor_contract_odoo | Tùy chỉnh Xboss | models/purchase_order_line.py:29 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_ipc | Tùy chỉnh Xboss | models/purchase_order.py:122 | Có | 0/6 | unit_price | - | - | - | - | - |
| 3 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:420 | Có | 0/3 | level, note, origin_uom_name, quantity, wbs_code | - | - | - | - | - |

### `_prepare_stock_move_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:272 | Không | - | - | - | - | - | - | gọi _check_orderpoint_picking_type |
| 2 | gt_secondary_uom | Tùy chỉnh Xboss | models/purchase_order.py:49 | Có | 0/2 | secondary_qty, secondary_uom | - | - | - | - | ghi đè chuẩn |
| 3 | xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | models/purchase_order.py:104 | Có | 0/2 | manufacturere_id | - | - | - | - | ghi đè chuẩn |

### `_after_create_from_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | material_purchase_requisitions | Tùy chỉnh Xboss | models/purchase_order.py:23 | Không | - | - | - | - | - | - | - |
| 2 | xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | models/purchase_order.py:111 | Có | 0/1 | - | tạo ? | - | 1 | - | - |

### `_compute_complete_qty`
Decorator: `api.depends('task_deliverable_ids', 'task_deliverable_ids.status', 'qty_received')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_subcontractor_contract_odoo | Tùy chỉnh Xboss | models/purchase_order_line.py:20 | Không | - | complete_qty | - | - | - | - | - |
| 2 | xb_job_deliverable | Tùy chỉnh Xboss | models/purchase_order_line.py:12 | Không | - | complete_qty | - | - | - | - | - |

### `_compute_product_packaging_id`
Decorator: `api.depends('product_id', 'product_qty', 'product_uom', 'manufacturere_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:385 | Không | - | product_packaging_id | - | - | - | - | - |
| 2 | xb_product_manufacturer | Tùy chỉnh Xboss | models/purchase_order.py:36 | Không | - | product_packaging_id | - | - | - | - | ghi đè chuẩn |

### `_compute_qty_received`
Decorator: `api.depends('move_ids.state', 'move_ids.product_uom', 'move_ids.quantity')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:182 | Không | - | qty_received | - | - | - | - | - |
| 2 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:51 | Có | 1/1 | qty_received | - | - | - | - | gọi _get_po_line_moves,_track_qty_received |

### `_compute_qty_received_method`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:174 | Không | - | qty_received_method | - | - | - | - | - |
| 2 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:33 | Có | 0/1 | qty_received_method | - | - | - | - | - |

### `_compute_secondary_qty`
Decorator: `api.depends('secondary_uom', 'product_uom', 'product_qty', 'product_id', 'manufacturere_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gt_secondary_uom | Tùy chỉnh Xboss | models/purchase_order.py:24 | Không | - | secondary_qty, secondary_uom | - | - | - | - | - |
| 2 | xb_product_manufacturer_secondary_uom | Tùy chỉnh Xboss | models/purchase_order.py:9 | Có | 0/0 | secondary_qty | - | - | - | - | - |

### `_compute_show_highlight_color`
Decorator: `api.depends('job_cost_line_id.control_policy', 'product_qty', 'complete_qty', 'price_unit', 'price_subtotal', 'job_cost_id.allow_validation_percentage', 'job_cost_line_id.cost_price', 'job_cost_line_id.total_cost')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | subcontractor_job_cost_sheet_validation | Tùy chỉnh Xboss | models/purchase_order_line.py:53 | Không | - | highlight_color | - | - | - | - | - |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:406 | Có | 0/0 | highlight_color | - | - | - | - | - |

### `_compute_tax_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:129 | Không | - | taxes_id | - | - | - | - | - |
| 2 | cc1_frm | Tùy chỉnh Xboss | models/purchase_order.py:17 | Có | 0/0 | taxes_id | - | - | - | - | ghi đè chuẩn |

### `_get_mismatch_material_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:438 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_job_costing_management_5 | Tùy chỉnh Xboss | models/purchase_order.py:82 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_po_line_invoice_lines_su`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:46 | Không | - | - | - | - | 1 | - | - |
| 2 | stock_landed_costs | Chuẩn Odoo | models/purchase.py:11 | Có | 0/3 | - | - | - | 1 | - | - |

### `_onchange_uom_qty`
Decorator: `api.onchange('secondary_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gt_secondary_uom | Tùy chỉnh Xboss | models/purchase_order.py:41 | Không | - | product_qty | - | - | - | - | - |
| 2 | xb_product_manufacturer_secondary_uom | Tùy chỉnh Xboss | models/purchase_order.py:17 | Có | 1/0 | product_qty | - | - | - | - | - |

### `_prepare_inter_comp_sale_order_line_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_inter_company_sale_purchase | Tùy chỉnh Xboss | models/purchase_order_line.py:9 | Không | - | - | - | - | - | - | - |
| 2 | xb_inter_company_sale_purchase_stock | Tùy chỉnh Xboss | models/purchase_order_line.py:7 | Có | 0/2 | customer_lead | - | - | - | - | - |

### `_prepare_purchase_order_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:595 | Không | - | - | - | - | - | - | gọi _get_date_planned |
| 2 | xb_product_manufacturer | Tùy chỉnh Xboss | models/purchase_order.py:49 | Có | 0/2 | manufacturere_id | - | - | - | - | ghi đè chuẩn |

### `_prepare_stock_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:220 | Không | - | - | - | - | - | - | gọi _get_move_dests_initial_demand,_get_qty_procurement,_get_stock_move_price_unit,_prepare_stock_move_vals |
| 2 | purchase_stock_analytic | Tùy chỉnh Xboss | models/purchase_order_line.py:10 | Có | 0/3 | analytic_distribution | - | - | - | - | ghi đè chuẩn |

### `_update_date_planned`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:645 | Không | - | date_planned | - | - | - | - | - |
| 2 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:395 | Có | 1/1 | - | - | - | - | - | gọi _update_move_date_deadline |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:134 | Có | 7/0 | procure_method | - | - | - | - | - |
| 2 | xb_purchase_line_numbering | Tùy chỉnh Xboss | models/purchase_order_line.py:25 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn |

### `_check_orderpoint_picking_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:265 | Không | - | - | - | - | - | For the product %s, the warehouse of the operation type (%s) is inconsistent with the location (%s) of the reordering rule (%s). Change the operation type or cancel the request for quotation. | - |

### `_check_price_unit`
Decorator: `api.constrains('price_unit', 'product_uom')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_vendor_price_lock | Tùy chỉnh Xboss | models/purchase_order_line.py:51 | Không | - | - | - | - | - | The pricelist for product '%s' from the vendor '%s' is currently locked against non purchase manager users. Please contact your Purchase Manager in case you want to update the vendor's pricelist | gọi _get_price |

### `_compute_above_budget`
Decorator: `api.depends('budget_line_ids', 'price_unit', 'product_qty', 'qty_invoiced')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/purchase_order_line.py:50 | Không | - | is_above_budget, is_above_threshold | - | - | - | - | - |

### `_compute_amount`
Decorator: `api.depends('product_qty', 'price_unit', 'taxes_id', 'discount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:97 | Không | - | price_subtotal, price_tax, price_total | - | - | - | - | gọi _convert_to_tax_base_line_dict |

### `_compute_analytic_json`
Decorator: `api.depends('analytic_distribution')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/purchase_order_line.py:14 | Không | - | analytic_json | - | - | - | - | - |

### `_compute_budget_line_ids`
Decorator: `api.depends('analytic_distribution')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_budget | Tùy chỉnh Xboss | models/purchase_order_line.py:26 | Không | - | budget_line_ids | - | - | 1 | - | - |

### `_compute_factor_secondary2uom_brand_display`
Decorator: `api.depends('product_id', 'manufacturere_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | models/purchase_order.py:68 | Không | - | factor_secondary2uom_brand_display | - | - | - | - | - |

### `_compute_factor_secondary2uom_manufacturere_display`
Decorator: `api.depends('product_id', 'brand_manufacturer_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management_manufacturer | Tùy chỉnh Xboss | models/purchase_order.py:83 | Không | - | factor_secondary2uom_manufacturere_display | - | - | - | - | - |

### `_compute_forecasted_issue`
Decorator: `api.depends('product_uom_qty', 'date_planned')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:78 | Không | - | forecasted_issue | - | - | - | - | - |

### `_compute_landed_cost_for_po_ids`
Decorator: `api.depends('purchase_landed_cost_ids', 'purchase_landed_cost_ids.order_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/purchase_order_line.py:22 | Không | - | landed_cost_for_po_ids | - | - | - | - | - |

### `_compute_price_unit_discounted`
Decorator: `api.depends('discount', 'price_unit')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:138 | Không | - | price_unit_discounted | - | - | - | - | - |

### `_compute_price_unit_lock`
Decorator: `api.depends('product_id', 'partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_vendor_price_lock | Tùy chỉnh Xboss | models/purchase_order_line.py:23 | Không | - | price_unit_lock | - | - | - | - | gọi _get_vendor_pricelist |

### `_compute_product_packaging_qty`
Decorator: `api.depends('product_packaging_id', 'product_uom', 'product_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:416 | Không | - | product_packaging_qty | - | - | - | - | - |

### `_compute_product_qty`
Decorator: `api.depends('product_packaging_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:424 | Không | - | product_qty | - | - | - | - | - |

### `_compute_product_uom_qty`
Decorator: `api.depends('product_uom', 'product_qty', 'product_id.uom_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:434 | Không | - | product_uom_qty | - | - | - | - | - |

### `_compute_use_product_packaging`
Decorator: `api.depends('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase | Tùy chỉnh Xboss | models/purchase_order_line.py:11 | Không | - | use_product_packaging | - | - | - | - | - |

### `_constrains_product_boq_type`
Decorator: `api.constrains('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:331 | Không | - | - | - | - | - | Subcontract products cannot be used on commercial purchase orders. Product: %s | - |

### `_constrains_product_id`
Decorator: `api.constrains('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:397 | Không | - | - | - | - | - | - | - |

### `_constrains_wbs_code`
Decorator: `api.constrains('wbs_code', 'order_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:327 | Không | - | - | - | - | - | - | - |

### `_convert_to_middle_of_day`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:639 | Không | - | - | - | - | - | - | - |

### `_create_or_update_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:164 | Không | - | - | tạo stock.picking | - | - | You cannot decrease the ordered quantity below the received quantity. Create a return first. | activity_schedule; gọi _create_stock_moves |

### `_create_stock_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:342 | Không | - | - | tạo stock.move | - | - | - | gọi _prepare_stock_moves |

### `_find_candidate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:351 | Không | - | - | - | - | - | - | - |

### `_get_date_planned`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:246 | Không | - | - | - | - | - | - | - |

### `_get_department_analytic_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/purchase_order.py:487 | Có | 0/0 | - | - | - | - | - | - |

### `_get_gross_price_unit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:441 | Không | - | - | - | - | - | - | - |

### `_get_invoice_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:164 | Không | - | - | - | - | - | - | - |

### `_get_move_dests_initial_demand`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:215 | Không | - | - | - | - | - | - | - |

### `_get_outgoing_incoming_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:382 | Không | - | - | - | - | - | - | - |

### `_get_po_line_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:39 | Không | - | - | - | - | - | - | - |

### `_get_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_vendor_price_lock | Tùy chỉnh Xboss | models/purchase_order_line.py:32 | Không | - | - | - | - | - | - | gọi _get_vendor_pricelist |

### `_get_product_catalog_lines_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:488 | Không | - | - | - | - | - | - | - |

### `_get_product_purchase_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:554 | Không | - | - | - | - | - | - | - |

### `_get_qty_procurement`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:253 | Không | - | - | - | - | - | - | gọi _get_outgoing_incoming_moves |

### `_get_select_sellers_params`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:671 | Không | - | - | - | - | - | - | - |

### `_get_stock_move_price_unit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:197 | Không | - | - | - | - | - | - | - |

### `_get_vendor_pricelist`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_vendor_price_lock | Tùy chỉnh Xboss | models/purchase_order_line.py:11 | Không | - | - | - | - | - | - | - |

### `_inverse_qty_received`
Decorator: `api.onchange('qty_received')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:190 | Không | - | qty_received_manual | - | - | - | - | - |

### `_onchange_manufacturere_id`
Decorator: `api.onchange('manufacturere_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_manufacturer_secondary_uom | Tùy chỉnh Xboss | models/purchase_order.py:25 | Không | - | change_secondary_qty | - | - | - | - | - |

### `_onchange_product_analytic`
Decorator: `api.onchange('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | el_global_analytic_distribution | Tùy chỉnh Xboss | models/purchase_order.py:34 | Không | - | - | - | - | - | - | - |

### `_onchange_product_packaging_id`
Decorator: `api.onchange('product_packaging_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:398 | Không | - | - | - | - | - | - | - |

### `_onchange_product_uom`
Decorator: `api.onchange('product_uom', 'product_qty', 'product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gt_secondary_uom | Tùy chỉnh Xboss | models/purchase_order.py:36 | Không | - | change_secondary_qty | - | - | - | - | - |

### `_ondelete_stock_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:11 | Không | - | - | - | 1 | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | populate/purchase.py:70 | Không | - | - | - | - | - | - | - |

### `_prepare_add_missing_fields`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:582 | Không | - | field | - | - | - | - | gọi onchange_product_id |

### `_prepare_invoice_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_down_payment | Tùy chỉnh Xboss | models/purchase_order_line.py:39 | Không | - | account_id | - | - | - | - | - |

### `_prepare_purchase_order_line_from_procurement`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:324 | Không | - | date_planned, move_dest_ids, name, orderpoint_id, product_description_variants, propagate_cancel | - | - | - | - | gọi _prepare_purchase_order_line |

### `_product_id_change`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:290 | Không | - | name, product_uom | - | - | - | - | gọi _compute_tax_id,_get_product_purchase_description |

### `_product_packaging_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_manufacturer | Tùy chỉnh Xboss | models/purchase_order.py:23 | Không | - | - | - | - | - | - | - |

### `_suggest_quantity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:469 | Không | - | product_qty, product_uom | - | - | - | - | gọi _get_select_sellers_params |

### `_track_qty_received`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:648 | Không | - | - | - | - | - | - | message_post_with_source |

### `_unlink_except_purchase_or_done`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:239 | Không | - | - | - | - | - | Cannot delete a purchase order line which is in state %r. | - |

### `_update_all_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_line_numbering | Tùy chỉnh Xboss | models/purchase_order_line.py:32 | Không | - | sequence_edit | - | - | - | - | - |

### `_update_move_date_deadline`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:156 | Không | - | - | - | - | - | - | - |

### `_update_qty_received_method`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:403 | Không | - | - | - | - | - | - | - |

### `_update_sale_line_lot_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_sale_stock_auto_create_lot | Tùy chỉnh Xboss | models/purchase_order_line.py:9 | Không | - | lot_name | - | - | - | - | - |

### `_validate_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:661 | Không | - | - | - | - | - | - | - |

### `action_add_from_catalog`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:454 | Không | - | - | - | - | - | - | - |

### `action_choose`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase.py:316 | Không | - | - | - | - | - | - | mở ir.actions.client |

### `action_clear_quantities`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase.py:301 | Không | - | product_qty | - | - | - | - | mở ir.actions.client |

### `action_product_forecast_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/purchase_order_line.py:120 | Không | - | - | - | - | - | - | - |

### `action_purchase_history`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:458 | Không | - | - | - | - | - | - | - |

### `onchange_product_id`
Decorator: `api.onchange('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:278 | Không | - | price_unit, product_qty | - | - | - | - | gọi _product_id_change,_suggest_quantity |

### `onchange_product_id_warning`
Decorator: `api.onchange('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/purchase_order_line.py:305 | Không | - | product_id | - | - | - | - | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_purchase | models/purchase_order_line.py:30 | `BasePurchaseOrderLine` | `_get_product_purchase_description` | `_get_product_purchase_description` | purchase.order.line |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_purchase_history | - | tree | - | {} | purchase |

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
| purchase_order_line_comp_rule | Purchase Order Line multi-company | [('company_id', 'in', company_ids)] | - | - | purchase |
| portal_purchase_order_line_rule | Portal Purchase Order Lines | ['\|',('order_id.message_partner_ids','child_of',[user.commercial_partner_id.id]),('order_id.partner_id','child_of',[user.commercial_partner_id.id])] | ['base.group_portal'] | - | purchase |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_purchase_user` | RWCD | purchase |
| `group_purchase_manager` | RWCD | purchase |
| `account.group_account_readonly` | R--- | purchase |
| `account.group_account_invoice` | RW-- | purchase |
| `base.group_portal` | R--- | purchase |
| `stock.group_stock_user` | R--- | purchase_stock |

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

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hotfix_xb_job_costing_management_5/models/purchase_order.py:82 _get_mismatch_material_info | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | xb_purchase/models/purchase_order_line.py:30 | Gán thay hàm BasePurchaseOrderLine._get_product_purchase_description = _get_product_purchase_description: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | xb_job_costing_management_manufacturer/models/purchase_order.py:111 _after_create_from_requisition | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_budget/models/purchase_order_line.py:26 _compute_budget_line_ids | Chạy quyền hệ thống (1 chỗ) |
| stacked_overrides | Trung bình | write | 5 module Xboss lần lượt ghi đè hàm này (xb_purchase_line_numbering, purchase_subcontractor_contract_odoo, xb_job_costing_management_manufacturer, xb_account_asset_tool, xb_purchase_sale_stock_auto_cre |
| stacked_overrides | Trung bình | _compute_section_total | 4 module Xboss lần lượt ghi đè hàm này (aspl_section_sub_total, xb_job_costing_management, hotfix_xb_job_costing_management_3, hotfix_xb_account_aggregated_tax_3); chỉ bản cuối và các tầng nó gọi supe |
| todo_debug | Thấp | xb_account_ipc/models/purchase_order.py:104 _compute_qty_invoiced | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_job_costing_management/models/purchase_order.py:420 _prepare_ipc_line_data | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | material_purchase_requisitions/models/purchase_order.py:17 | Trường custom_requisition_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_budget/models/purchase_order_line.py:8 | Trường analytic_json không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_budget/models/purchase_order_line.py:9 | Trường is_above_budget không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_budget/models/purchase_order_line.py:10 | Trường is_above_threshold không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_budget/models/purchase_order_line.py:11 | Trường budget_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase/models/purchase_order_line.py:8 | Trường use_product_packaging không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_line_numbering/models/purchase_order_line.py:7 | Trường sequence_edit không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_vendor_price_lock/models/purchase_order_line.py:9 | Trường price_unit_lock không có trên view nào đã quét |
| field_not_on_view | Thấp | purchase_down_payment/models/purchase_order_line.py:33 | Trường is_downpayment không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_product_manufacturer/models/purchase_order.py:26 | Trường product_manufacturer_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_product_manufacturer/models/purchase_order.py:27 | Trường manufacturere_id không có trên view nào đã quét |
| field_not_on_view | Thấp | aspl_section_sub_total/models/purchase_order.py:28 | Trường section_total không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/purchase_order.py:19 | Trường secondary_qty không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/purchase_order.py:20 | Trường secondary_uom không có trên view nào đã quét |
| field_not_on_view | Thấp | gt_secondary_uom/models/purchase_order.py:21 | Trường use_secondary_unit không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_inter_company_sale_purchase/models/purchase_order_line.py:7 | Trường inter_comp_sale_order_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_landed_cost/models/purchase_order_line.py:7 | Trường purchase_landed_cost_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_landed_cost/models/purchase_order_line.py:12 | Trường landed_cost_for_po_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_landed_cost/models/purchase_order_line.py:18 | Trường landed_cost_adjustment_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | purchase_subcontractor_contract_odoo/models/purchase_order_line.py:8 | Trường complete_qty không có trên view nào đã quét |
| field_not_on_view | Thấp | purchase_subcontractor_contract_odoo/models/purchase_order_line.py:14 | Trường remaining_qty không có trên view nào đã quét |
| field_not_on_view | Thấp | subcontractor_job_cost_sheet_validation/models/purchase_order_line.py:34 | Trường highlight_color không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/purchase_order.py:101 | Trường ipc_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management_manufacturer/models/purchase_order.py:57 | Trường brand_manufacturer_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management_manufacturer/models/purchase_order.py:58 | Trường factor_secondary2uom_brand_display không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management_manufacturer/models/purchase_order.py:59 | Trường factor_secondary2uom_manufacturere_display không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management_manufacturer/models/purchase_order.py:61 | Trường barem_diff_line_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_deliverable/models/purchase_order_line.py:7 | Trường task_deliverable_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset_tool/models/purchase_order.py:71 | Trường procurement_type không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_amendment/models/purchase_order_line.py:8 | Trường purchase_amendment_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_sale_stock_auto_create_lot/models/purchase_order_line.py:7 | Trường lot_name không có trên view nào đã quét |
| overrides_core | Thông tin | xb_account_adjust/models/purchase_order_line.py:16 _convert_to_tax_base_line_dict | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_account_adjust_3/models/purchase_order_line.py:7 _convert_to_tax_base_line_dict | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | cc1_frm/models/purchase_order.py:17 _compute_tax_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_receipt/models/purchase_order_line.py:7 _compute_qty_invoiced | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_ipc/models/purchase_order.py:104 _compute_qty_invoiced | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_line_numbering/models/purchase_order_line.py:12 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_asset_tool/models/purchase_order.py:79 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_sale_stock_auto_create_lot/models/purchase_order_line.py:25 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_line_numbering/models/purchase_order_line.py:18 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | purchase_subcontractor_contract_odoo/models/purchase_order_line.py:44 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_job_costing_management_manufacturer/models/purchase_order.py:97 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_asset_tool/models/purchase_order.py:87 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_sale_stock_auto_create_lot/models/purchase_order_line.py:38 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_analytic/models/purchase_order.py:41 _compute_analytic_distribution | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_job_costing_management/models/purchase_order.py:390 _compute_analytic_distribution | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_vendor_price_lock/models/purchase_order_line.py:62 _compute_price_unit_and_date_planned_and_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_product_manufacturer/models/purchase_order.py:36 _compute_product_packaging_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase/models/purchase_order_line.py:15 _prepare_account_move_line | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | odoo_job_costing_management/models/purchase.py:19 _prepare_account_move_line | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_asset_purchase/models/purchase_order_line.py:7 _prepare_account_move_line | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_product_manufacturer/models/purchase_order.py:49 _prepare_purchase_order_line | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_line_numbering/models/purchase_order_line.py:25 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | purchase_stock_analytic/models/purchase_order_line.py:10 _prepare_stock_moves | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | gt_secondary_uom/models/purchase_order.py:49 _prepare_stock_move_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_job_costing_management_manufacturer/models/purchase_order.py:104 _prepare_stock_move_vals | Ghi đè hàm chuẩn Odoo |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Tạo mới

Điểm vào: Phương thức create của model purchase.order.line
Chuỗi gọi theo thứ tự thực thi:
- create (xb_purchase_sale_stock_auto_create_lot, models/purchase_order_line.py:25)
- create (xb_account_asset_tool, models/purchase_order.py:79)
- create (xb_purchase_line_numbering, models/purchase_order_line.py:12)
- create (purchase_stock, models/purchase_order_line.py:90)
- create (project_purchase, models/purchase_order_line.py:17)
- create (purchase, models/purchase_order_line.py:202)
- _prepare_add_missing_fields (purchase, models/purchase_order_line.py:582)
- onchange_product_id (purchase, models/purchase_order_line.py: [?])
Kích hoạt ngầm:
- depends: purchase, project_purchase, purchase_stock, xb_purchase_line_numbering, xb_account_asset_tool, xb_purchase_sale_stock_auto_create_lot
- constrains: [?]
- onchange: onchange_product_id
- inverse: [?]
- ondelete: [?]
Dữ liệu tạo/sửa/xóa:
- Tạo mới bản ghi purchase.order.line với các giá trị trong vals_list.
- Cập nhật values với các trường bổ sung từ _prepare_add_missing_fields nếu không phải dòng hiển thị (display_type).
- Cập nhật giá trị mặc định cho product_id, price_unit, product_uom_qty, product_uom, date_planned nếu là dòng hiển thị.
- Cập nhật analytic_distribution sau khi tạo.
- Tạo hoặc cập nhật phiếu nhập kho (picking) nếu đơn hàng ở trạng thái 'purchase'.
- Cập nhật số thứ tự (sequence) nếu không có cấu hình bỏ qua.
- Kiểm tra và xác thực dòng nếu loại hình mua hàng là 'assets_tools'.
- Cập nhật tên lô hàng (lot_name) nếu có thông tin trong vals.
Tác động phụ:
- Ghi chatter (message_post) nếu dòng mới có sản phẩm và đơn hàng ở trạng thái 'purchase'.
- Sinh hoặc cập nhật bản ghi picking (purchase_stock).
- Cập nhật số thứ tự (xb_purchase_line_numbering).
- Thực thi kiểm tra xác thực (xb_account_asset_tool).
- Cập nhật tên lô hàng (xb_purchase_sale_stock_auto_create_lot).
Kiểm quyền trên đường đi:
- sudo bắt đầu ở bước: [?]
- Nhóm: [?]
- Lọc công ty: [?]
Điểm ra: Trả về danh sách các bản ghi purchase.order.line vừa tạo.
Rủi ro giao dịch:
- Lỗi bị bắt không savepoint: [?]
- Commit: [?]
- Lỗi bị nuốt: [?]
- Tìm kiếm hay tạo trong vòng lặp: Có (vòng lặp qua vals_list trong hàm create của module purchase).

### Clear Selected

Điểm vào: Nút Clear Selected trên chứng từ Chi tiết mua hàng
Chuỗi gọi theo thứ tự thực thi:
- action_clear_quantities (purchase.py:301, purchase_requisition)
Kích hoạt ngầm:
- depends: chưa xác định [purchase.py]
- constrains: chưa xác định [purchase.py]
- onchange: chưa xác định [purchase.py]
- inverse: chưa xác định [purchase.py]
- ondelete: chưa xác định [purchase.py]
Dữ liệu tạo/sửa/xóa:
- Cập nhật trường product_qty về 0 cho các dòng hàng có trạng thái không thuộc ['cancel', 'purchase', 'done']
Tác động phụ:
- email: không có
- chatter: không có
- việc cần làm: không có
- tệp: không có
- hệ thống ngoài: không có
Kiểm quyền trên đường đi:
- sudo bắt đầu ở bước nào: không có
- nhóm: chưa xác định [purchase.py]
- lọc công ty: chưa xác định [purchase.py]
Điểm ra:
- Trả về dictionary chứa thông báo 'display_notification' nếu có dòng hàng không được cập nhật
- Trả về False nếu tất cả các dòng đều được cập nhật
Rủi ro giao dịch:
- lỗi bị bắt không savepoint: chưa xác định [purchase.py]
- commit: chưa xác định [purchase.py]
- lỗi bị nuốt: chưa xác định [purchase.py]
- tìm kiếm hay tạo trong vòng lặp: không có

### Choose

Điểm vào: Nút Choose trên chứng từ Chi tiết mua hàng (purchase.order.line)
Chuỗi gọi theo thứ tự thực thi:
- action_choose (purchase_requisition, models/purchase.py:316)
Kích hoạt ngầm: Không có
Dữ liệu tạo/sửa/xóa:
- Lấy danh sách dòng hàng từ đơn mua hàng hiện tại và các đơn mua hàng thay thế (alternative_po_ids)
- Lọc các dòng hàng có product_qty > 0, cùng product_id với sản phẩm đang chọn và không nằm trong danh sách ID hiện tại của chứng từ
- Xóa số lượng (action_clear_quantities) của các dòng hàng thỏa mãn
Tác động phụ: Không có
Kiểm quyền trên đường đi: Không có thông tin về nhóm quyền và lọc công ty [?]
Điểm ra:
- Nếu có dòng hàng thỏa mãn: Trả về action của hàm action_clear_quantities
- Nếu không có dòng hàng thỏa mãn: Trả về action hiển thị thông báo "There are no quantities to clear."
Rủi ro giao dịch: Chưa xác định [?]
