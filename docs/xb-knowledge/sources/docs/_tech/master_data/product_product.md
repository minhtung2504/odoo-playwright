# Hồ sơ kỹ thuật: `product.product`

Mô tả: Product Variant  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Ủy quyền (_inherits): `product.template` qua `product_tmpl_id`  
Thuộc tính: _description=Product Variant, _order=priority desc, default_code, name, id

## Số liệu

- Trường: 85 (Xboss 12, chuẩn bị sửa 1)
- Hàm: 177 (ghi đè hàm chuẩn 10, ghi đè không gọi super 1)
- Nút: 31 (Xboss 2); báo cáo 2; cron 0; record rule 0
- Phát hiện: {'Cao': 7, 'Trung bình': 8, 'Thấp': 1, 'Thông tin': 14}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| product | Chuẩn Odoo | define | models/product_product.py:15 |
| product | Chuẩn Odoo | extend | populate/product.py:47 |
| xb_product_import_override | Tùy chỉnh Xboss | extend | models/product_product.py:5 |
| xb_product_recurring | Tùy chỉnh Xboss | extend | models/product_product.py:8 |
| xb_product | Tùy chỉnh Xboss | extend | models/product_product.py:5 |
| account | Chuẩn Odoo | extend | models/product.py:177 |
| stock | Chuẩn Odoo | extend | models/product.py:26 |
| stock | Chuẩn Odoo | extend | populate/product.py:8 |
| hr_expense | Chuẩn Odoo | extend | models/product_product.py:4 |
| mrp | Chuẩn Odoo | extend | models/product.py:111 |
| purchase | Chuẩn Odoo | extend | models/product.py:59 |
| stock_account | Chuẩn Odoo | extend | models/product.py:98 |
| xb_product_dimensions | Tùy chỉnh Xboss | extend | models/product_product.py:6 |
| point_of_sale | Chuẩn Odoo | extend | models/product.py:93 |
| purchase_requisition | Chuẩn Odoo | extend | models/product.py:14 |
| purchase_stock | Chuẩn Odoo | extend | models/product.py:35 |
| sale | Chuẩn Odoo | extend | models/product_product.py:10 |
| sale | Chuẩn Odoo | extend | populate/product.py:8 |
| machine_repair_management | Tùy chỉnh Xboss | extend | models/product.py:5 |
| odoo_job_costing_management | Tùy chỉnh Xboss | extend | models/product.py:6 |
| xb_loan_management | Tùy chỉnh Xboss | extend | models/product_product.py:5 |
| import_bridge_adv_axis | Tùy chỉnh Xboss | extend | models/product.py:6 |
| xb_purchase_landed_cost | Tùy chỉnh Xboss | extend | models/product_template.py:11 |
| sale_project | Chuẩn Odoo | extend | models/product.py:187 |
| xb_foreign_trade_import | Tùy chỉnh Xboss | extend | models/product_product.py:5 |
| xb_stock_asset | Tùy chỉnh Xboss | extend | models/product_product.py:5 |
| sale_timesheet | Chuẩn Odoo | extend | models/product.py:143 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/product.py:41 |
| xb_stock_account_specific_identification | Tùy chỉnh Xboss | extend | models/product_product.py:11 |
| l10n_vn_xb_edi | Tùy chỉnh Xboss | extend | models/product_product.py:4 |
| xb_stock_costprice | Tùy chỉnh Xboss | extend | models/product.py:5 |
| xb_product_cost_by_warehouse_specific_identification | Tùy chỉnh Xboss | extend | models/product_product.py:12 |
| hotfix_xb_product_cost_by_warehouse_01 | Tùy chỉnh Xboss | extend | models/product_product.py:10 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Variant Price Extra | `price_extra` | Float | Chuẩn Odoo | - | - | - | compute `_compute_product_price_extra` | - | product:24 | - |
| Sales Price | `lst_price` | Float | Chuẩn Odoo | - | - | - | compute `_compute_product_lst_price` | - | product:29 | - |
| Internal Reference | `default_code` | Char | Chuẩn Odoo | - | - | - | - | - | product:34 | - |
| Reference | `code` | Char | Chuẩn Odoo | - | - | - | compute `_compute_product_code` | - | product:35 | - |
| Customer Ref | `partner_ref` | Char | Chuẩn Odoo | - | - | - | compute `_compute_partner_ref` | - | product:36 | - |
| Active | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | product:38 | - |
| Product Template | `product_tmpl_id` | Many2one | Chuẩn Odoo | True | - | - | - | product.template | product:41 | - |
| Barcode | `barcode` | Char | Chuẩn Odoo | - | - | - | - | - | product:44 | - |
| Attribute Values | `product_template_attribute_value_ids` | Many2many | Chuẩn Odoo | - | - | - | - | product.template.attribute.value | product:47 | - |
| Variant Values | `product_template_variant_value_ids` | Many2many | Chuẩn Odoo | - | - | - | - | product.template.attribute.value | product:48 | - |
| - | `combination_indices` | Char | Chuẩn Odoo | - | - | - | compute `_compute_combination_indices` (lưu) | - | product:50 | - |
| - | `is_product_variant` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_product_variant` | - | product:51 | - |
| Cost | `standard_price` | Float | Chuẩn Odoo | - | - | - | - | - | product:53 | - |
| Volume | `volume` | Float | Chuẩn bị ghi đè | - | False | - | compute `_compute_volume` (lưu) | - | product:60 | xb_product_dimensions |
| Weight | `weight` | Float | Chuẩn Odoo | - | - | - | - | - | product:61 | - |
| Number of price rules | `pricelist_item_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_variant_item_count` | - | product:63 | - |
| Documents | `product_document_ids` | One2many | Chuẩn Odoo | - | - | - | - | product.document | product:65 | - |
| Documents Count | `product_document_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_product_document_count` | - | product:70 | - |
| Product Packages | `packaging_ids` | One2many | Chuẩn Odoo | - | - | - | - | product.packaging | product:73 | - |
| Additional Product Tags | `additional_product_tag_ids` | Many2many | Chuẩn Odoo | - | - | - | - | product.tag | product:77 | - |
| - | `all_product_tag_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_all_product_tag_ids` | product.tag | product:83 | - |
| Variant Image | `image_variant_1920` | Image | Chuẩn Odoo | - | - | - | - | - | product:88 | - |
| Variant Image 1024 | `image_variant_1024` | Image | Chuẩn Odoo | - | - | - | related `image_variant_1920` | - | product:91 | - |
| Variant Image 512 | `image_variant_512` | Image | Chuẩn Odoo | - | - | - | related `image_variant_1920` | - | product:92 | - |
| Variant Image 256 | `image_variant_256` | Image | Chuẩn Odoo | - | - | - | related `image_variant_1920` | - | product:93 | - |
| Variant Image 128 | `image_variant_128` | Image | Chuẩn Odoo | - | - | - | related `image_variant_1920` | - | product:94 | - |
| Can Variant Image 1024 be zoomed | `can_image_variant_1024_be_zoomed` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_can_image_variant_1024_be_zoomed` (lưu) | - | product:95 | - |
| Image | `image_1920` | Image | Chuẩn Odoo | - | - | - | compute `_compute_image_1920` | - | product:99 | - |
| Image 1024 | `image_1024` | Image | Chuẩn Odoo | - | - | - | compute `_compute_image_1024` | - | product:100 | - |
| Image 512 | `image_512` | Image | Chuẩn Odoo | - | - | - | compute `_compute_image_512` | - | product:101 | - |
| Image 256 | `image_256` | Image | Chuẩn Odoo | - | - | - | compute `_compute_image_256` | - | product:102 | - |
| Image 128 | `image_128` | Image | Chuẩn Odoo | - | - | - | compute `_compute_image_128` | - | product:103 | - |
| Can Image 1024 be zoomed | `can_image_1024_be_zoomed` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_can_image_1024_be_zoomed` | - | product:104 | - |
| - | `tax_string` | Char | Chuẩn Odoo | - | - | - | compute `_compute_tax_string` | - | account:180 | - |
| - | `stock_quant_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.quant | stock:29 | - |
| - | `stock_move_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.move | stock:30 | - |
| Quantity On Hand | `qty_available` | Float | Chuẩn Odoo | - | - | - | compute `_compute_quantities` | - | stock:31 | - |
| Forecasted Quantity | `virtual_available` | Float | Chuẩn Odoo | - | - | - | compute `_compute_quantities` | - | stock:44 | - |
| Free To Use Quantity  | `free_qty` | Float | Chuẩn Odoo | - | - | - | compute `_compute_quantities` | - | stock:56 | - |
| Incoming | `incoming_qty` | Float | Chuẩn Odoo | - | - | - | compute `_compute_quantities` | - | stock:68 | - |
| Outgoing | `outgoing_qty` | Float | Chuẩn Odoo | - | - | - | compute `_compute_quantities` | - | stock:79 | - |
| Minimum Stock Rules | `orderpoint_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.warehouse.orderpoint | stock:91 | - |
| - | `nbr_moves_in` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_nbr_moves` | - | stock:92 | - |
| - | `nbr_moves_out` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_nbr_moves` | - | stock:93 | - |
| Reordering Rules | `nbr_reordering_rules` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_nbr_reordering_rules` | - | stock:94 | - |
| - | `reordering_min_qty` | Float | Chuẩn Odoo | - | - | - | compute `_compute_nbr_reordering_rules` | - | stock:96 | - |
| - | `reordering_max_qty` | Float | Chuẩn Odoo | - | - | - | compute `_compute_nbr_reordering_rules` | - | stock:98 | - |
| Putaway Rules | `putaway_rule_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.putaway.rule | stock:100 | - |
| Storage Category Capacity | `storage_category_capacity_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.storage.category.capacity | stock:101 | - |
| - | `show_on_hand_qty_status_button` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_qty_status_button` | - | stock:102 | - |
| - | `show_forecasted_qty_status_button` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_qty_status_button` | - | stock:103 | - |
| Barcode is valid EAN | `valid_ean` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_valid_ean` | - | stock:104 | - |
| Lot Properties | `lot_properties_definition` | PropertiesDefinition | Chuẩn Odoo | - | - | - | - | - | stock:105 | - |
| - | `standard_price_update_warning` | Char | Chuẩn Odoo | - | - | - | compute `_compute_standard_price_update_warning` | - | hr_expense:7 | - |
| BOM Product Variants | `variant_bom_ids` | One2many | Chuẩn Odoo | - | - | - | - | mrp.bom | mrp:114 | - |
| BoM Components | `bom_line_ids` | One2many | Chuẩn Odoo | - | - | - | - | mrp.bom.line | mrp:115 | - |
| # Bill of Material | `bom_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_bom_count` | - | mrp:116 | - |
| # BoM Where Used | `used_in_bom_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_used_in_bom_count` | - | mrp:118 | - |
| Manufactured | `mrp_product_qty` | Float | Chuẩn Odoo | - | - | - | compute `_compute_mrp_product_qty` | - | mrp:120 | - |
| - | `is_kits` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_kits` | - | mrp:122 | - |
| Purchased | `purchased_product_qty` | Float | Chuẩn Odoo | - | - | - | compute `_compute_purchased_product_qty` | - | purchase:63 | - |
| - | `value_svl` | Float | Chuẩn Odoo | - | - | - | compute `_compute_value_svl` | - | stock_account:101 | - |
| - | `quantity_svl` | Float | Chuẩn Odoo | - | - | - | compute `_compute_value_svl` | - | stock_account:102 | - |
| Average Cost | `avg_cost` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_value_svl` | - | stock_account:103 | - |
| Total Value | `total_value` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_value_svl` | - | stock_account:104 | - |
| Valuation Currency | `company_currency_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_value_svl` | res.currency | stock_account:105 | - |
| - | `stock_valuation_layer_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.valuation.layer | stock_account:109 | - |
| - | `valuation` | Selection | Chuẩn Odoo | - | True | - | related `categ_id.property_valuation` | - | stock_account:110 | - |
| - | `cost_method` | Selection | Chuẩn Odoo | - | True | - | related `categ_id.property_cost_method` | - | stock_account:111 | - |
| Length | `length` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_product_dimensions:10 | - |
| Width | `width` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_product_dimensions:13 | - |
| Height | `height` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_product_dimensions:16 | - |
| SF | `stowage_factor` | Float | Tùy chỉnh Xboss | - | - | 1 | - | - | xb_product_dimensions:19 | - |
| Stowage Volume | `stowage_volume` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_stowage_volume` (lưu) | - | xb_product_dimensions:23 | - |
| PO Lines | `purchase_order_line_ids` | One2many | Chuẩn Odoo | - | - | - | - | purchase.order.line | purchase_stock:39 | - |
| Sold | `sales_count` | Float | Chuẩn Odoo | - | - | - | compute `_compute_sales_count` | - | sale:13 | - |
| - | `product_catalog_product_is_in_sale_order` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_product_is_in_sale_order` | - | sale:16 | - |
| Brand | `brand` | Char | Tùy chỉnh Xboss | - | - | - | - | - | machine_repair_management:8 | - |
| Color | `color_custom` | Char | Tùy chỉnh Xboss | - | - | - | - | - | machine_repair_management:11 | - |
| Model | `model` | Char | Tùy chỉnh Xboss | - | - | - | - | - | machine_repair_management:14 | - |
| Year | `year` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | machine_repair_management:17 | - |
| Is Machine | `is_machine` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | machine_repair_management:20 | - |
| Machine Repair Request | `machine_repair_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | machine.repair.support | machine_repair_management:23 | - |
| BOQ Type | `boq_type` | Selection | Tùy chỉnh Xboss | - | - | - | related `categ_id.boq_type` | `eqp_machine` = Machinery / Equipment; `worker_resource` = Worker / Resource; `work_cost_package` = Work Cost Package; `subcontract` = Subcontract | odoo_job_costing_management:9 | xb_job_costing_management |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | product |
| `all_product_tag_ids` | compute | ['product_tag_ids', 'additional_product_tag_ids'] | product |
| `available_in_pos` | action_context | True | point_of_sale product_product_action |
| `avg_cost` | compute | ['stock_valuation_layer_ids', 'to_date', 'company'] | stock_account |
| `bom_count` | compute | - | mrp |
| `boq_type` | related | categ_id.boq_type | - |
| `can_be_expensed` | action_context | 1 | hr_expense hr_expense_product |
| `can_image_1024_be_zoomed` | compute | - | product |
| `can_image_variant_1024_be_zoomed` | compute | ['image_variant_1920', 'image_variant_1024'] | product |
| `code` | compute | ['partner_id'] | product |
| `combination_indices` | compute | ['product_template_attribute_value_ids'] | product |
| `company_currency_id` | compute | ['stock_valuation_layer_ids', 'to_date', 'company'] | stock_account |
| `cost_method` | related | categ_id.property_cost_method | - |
| `default_code` | create_override | - | xb_product |
| `detailed_type` | action_context | 'product' | stock action_product_stock_view |
| `detailed_type` | action_context | 'service' | hr_expense hr_expense_product |
| `free_qty` | compute | ['stock_move_ids.product_qty', 'stock_move_ids.state', 'stock_move_ids.quantity', 'lot_id', 'owner_id', 'package_id', 'from_date', 'to_date', 'location', 'warehouse', 'allowed_company_ids'] | stock |
| `image_1024` | compute | - | product |
| `image_128` | compute | - | product |
| `image_1920` | compute | - | product |
| `image_256` | compute | - | product |
| `image_512` | compute | - | product |
| `image_variant_1024` | related | image_variant_1920 | - |
| `image_variant_128` | related | image_variant_1920 | - |
| `image_variant_256` | related | image_variant_1920 | - |
| `image_variant_512` | related | image_variant_1920 | - |
| `incoming_qty` | compute | ['stock_move_ids.product_qty', 'stock_move_ids.state', 'stock_move_ids.quantity', 'lot_id', 'owner_id', 'package_id', 'from_date', 'to_date', 'location', 'warehouse', 'allowed_company_ids'] | stock |
| `is_kits` | compute | ['company'] | mrp |
| `is_product_variant` | compute | - | product |
| `lst_price` | compute | ['list_price', 'price_extra', 'uom'] | product |
| `mrp_product_qty` | compute | - | mrp |
| `nbr_moves_in` | compute | - | stock |
| `nbr_moves_out` | compute | - | stock |
| `nbr_reordering_rules` | compute | - | stock |
| `outgoing_qty` | compute | ['stock_move_ids.product_qty', 'stock_move_ids.state', 'stock_move_ids.quantity', 'lot_id', 'owner_id', 'package_id', 'from_date', 'to_date', 'location', 'warehouse', 'allowed_company_ids'] | stock |
| `partner_ref` | compute | ['partner_id', 'partner_id', 'display_default_code'] | l10n_vn_xb_edi |
| `price_extra` | compute | ['product_template_attribute_value_ids.price_extra'] | product |
| `pricelist_item_count` | compute | - | product |
| `product_catalog_product_is_in_sale_order` | compute | ['order_id'] | sale |
| `product_document_count` | compute | - | product |
| `product_id` | button_context | id | stock %(action_product_replenish)d |
| `product_id` | button_context | id | stock %(action_product_replenish)d |
| `product_id` | button_context | id | stock action_product_forecast_report |
| `product_id` | button_context | id | stock %(action_view_inventory_tree)d |
| `product_id` | button_context | id | stock %(stock_move_line_action)d |
| `product_id` | button_context | id | stock %(action_view_quants)d |
| `product_id` | button_context | id | stock action_product_forecast_report |
| `product_id` | button_context | id | stock_account %(stock_valuation_layer_action)d |
| `product_id` | button_context | id | stock_account %(stock_valuation_layer_report_action)d |
| `product_tmpl_id` | action_context | active_id | product product_variant_action |
| `purchased_product_qty` | compute | - | purchase |
| `qty_available` | compute | ['stock_move_ids.product_qty', 'stock_move_ids.state', 'stock_move_ids.quantity', 'lot_id', 'owner_id', 'package_id', 'from_date', 'to_date', 'location', 'warehouse', 'allowed_company_ids'] | stock |
| `quantity_svl` | compute | ['stock_valuation_layer_ids', 'to_date', 'company'] | stock_account |
| `reordering_max_qty` | compute | - | stock |
| `reordering_min_qty` | compute | - | stock |
| `sales_count` | compute | - | sale |
| `show_forecasted_qty_status_button` | compute | ['product_tmpl_id'] | mrp |
| `show_on_hand_qty_status_button` | compute | ['product_tmpl_id'] | mrp |
| `standard_price_update_warning` | onchange | ['standard_price'] | hr_expense _compute_standard_price_update_warning |
| `standard_price_update_warning` | compute | - | hr_expense |
| `stowage_factor` | field_default | 1 | xb_product_dimensions |
| `stowage_volume` | compute | ['volume', 'stowage_factor'] | xb_product_dimensions |
| `tax_string` | compute | ['lst_price', 'product_tmpl_id', 'taxes_id', 'company'] | account |
| `total_value` | compute | ['stock_valuation_layer_ids', 'to_date', 'company'] | stock_account |
| `used_in_bom_count` | compute | - | mrp |
| `valid_ean` | compute | ['barcode'] | stock |
| `valuation` | related | categ_id.property_valuation | - |
| `value_svl` | compute | ['stock_valuation_layer_ids', 'to_date', 'company'] | stock_account |
| `virtual_available` | compute | ['stock_move_ids.product_qty', 'stock_move_ids.state', 'stock_move_ids.quantity', 'lot_id', 'owner_id', 'package_id', 'from_date', 'to_date', 'location', 'warehouse', 'allowed_company_ids'] | stock |
| `volume` | compute | ['length', 'width', 'height'] | xb_product_dimensions |
| `write_date` | compute | ['product_tmpl_id.write_date'] | product |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_set_product_lst_price` | lst_price | - | product/models/product_product.py:257 |
| `_onchange_uom_id` | uom_id | - | product/models/product_product.py:340 |
| `_onchange_uom` | uom_po_id | - | product/models/product_product.py:345 |
| `_onchange_default_code` | default_code | - | product/models/product_product.py:350 |
| `_onchange_tracking` | tracking | - | stock/models/product.py:447 |
| `_compute_standard_price_update_warning` | standard_price | standard_price_update_warning | hr_expense/models/product_product.py:10 |
| `_onchange_detailed_type` | detailed_type | - | xb_loan_management/models/product_product.py:25 |
| `_onchange_type` | type | - | sale_project/models/product.py:207 |
| `_onchange_service_tracking` | service_tracking | - | sale_project/models/product.py:191 |
| `_onchange_service_fields` | type, service_type, service_policy | - | sale_timesheet/models/product.py:156 |
| `_onchange_service_policy` | service_policy | - | sale_timesheet/models/product.py:175 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `price_extra` | `_compute_product_price_extra` | Không | product_template_attribute_value_ids.price_extra | product/models/product_product.py:267 |
| `lst_price` | `_compute_product_lst_price` | Không | list_price, price_extra, uom | product/models/product_product.py:273 |
| `code` | `_compute_product_code` | Không | partner_id | product/models/product_product.py:286 |
| `partner_ref` | `_compute_partner_ref` | Không | partner_id, partner_id, display_default_code | l10n_vn_xb_edi/models/product_product.py:8 |
| `combination_indices` | `_compute_combination_indices` | Có | product_template_attribute_value_ids | product/models/product_product.py:249 |
| `is_product_variant` | `_compute_is_product_variant` | Không | - | product/models/product_product.py:253 |
| `volume` | `_compute_volume` | Có | length, width, height | xb_product_dimensions/models/product_product.py:75 |
| `pricelist_item_count` | `_compute_variant_item_count` | Không | - | product/models/product_product.py:312 |
| `product_document_count` | `_compute_product_document_count` | Không | - | product/models/product_product.py:322 |
| `all_product_tag_ids` | `_compute_all_product_tag_ids` | Không | product_tag_ids, additional_product_tag_ids | product/models/product_product.py:330 |
| `can_image_variant_1024_be_zoomed` | `_compute_can_image_variant_1024_be_zoomed` | Có | image_variant_1920, image_variant_1024 | product/models/product_product.py:108 |
| `image_1920` | `_compute_image_1920` | Không | - | product/models/product_product.py:155 |
| `image_1024` | `_compute_image_1024` | Không | - | product/models/product_product.py:163 |
| `image_512` | `_compute_image_512` | Không | - | product/models/product_product.py:168 |
| `image_256` | `_compute_image_256` | Không | - | product/models/product_product.py:173 |
| `image_128` | `_compute_image_128` | Không | - | product/models/product_product.py:178 |
| `can_image_1024_be_zoomed` | `_compute_can_image_1024_be_zoomed` | Không | - | product/models/product_product.py:183 |
| `write_date` | `_compute_write_date` | Có | product_tmpl_id.write_date | product/models/product_product.py:133 |
| `tax_string` | `_compute_tax_string` | Không | lst_price, product_tmpl_id, taxes_id, company | account/models/product.py:287 |
| `qty_available` | `_compute_quantities` | Không | stock_move_ids.product_qty, stock_move_ids.state, stock_move_ids.quantity, lot_id, owner_id, package_id, from_date, to_date, location, warehouse, allowed_company_ids | stock/models/product.py:125 |
| `virtual_available` | `_compute_quantities` | Không | stock_move_ids.product_qty, stock_move_ids.state, stock_move_ids.quantity, lot_id, owner_id, package_id, from_date, to_date, location, warehouse, allowed_company_ids | stock/models/product.py:125 |
| `free_qty` | `_compute_quantities` | Không | stock_move_ids.product_qty, stock_move_ids.state, stock_move_ids.quantity, lot_id, owner_id, package_id, from_date, to_date, location, warehouse, allowed_company_ids | stock/models/product.py:125 |
| `incoming_qty` | `_compute_quantities` | Không | stock_move_ids.product_qty, stock_move_ids.state, stock_move_ids.quantity, lot_id, owner_id, package_id, from_date, to_date, location, warehouse, allowed_company_ids | stock/models/product.py:125 |
| `outgoing_qty` | `_compute_quantities` | Không | stock_move_ids.product_qty, stock_move_ids.state, stock_move_ids.quantity, lot_id, owner_id, package_id, from_date, to_date, location, warehouse, allowed_company_ids | stock/models/product.py:125 |
| `nbr_moves_in` | `_compute_nbr_moves` | Không | - | stock/models/product.py:222 |
| `nbr_moves_out` | `_compute_nbr_moves` | Không | - | stock/models/product.py:222 |
| `nbr_reordering_rules` | `_compute_nbr_reordering_rules` | Không | - | stock/models/product.py:434 |
| `reordering_min_qty` | `_compute_nbr_reordering_rules` | Không | - | stock/models/product.py:434 |
| `reordering_max_qty` | `_compute_nbr_reordering_rules` | Không | - | stock/models/product.py:434 |
| `show_on_hand_qty_status_button` | `_compute_show_qty_status_button` | Không | product_tmpl_id | mrp/models/product.py:164 |
| `show_forecasted_qty_status_button` | `_compute_show_qty_status_button` | Không | product_tmpl_id | mrp/models/product.py:164 |
| `valid_ean` | `_compute_valid_ean` | Không | barcode | stock/models/product.py:114 |
| `standard_price_update_warning` | `_compute_standard_price_update_warning` | Không | - | hr_expense/models/product_product.py:10 |
| `bom_count` | `_compute_bom_count` | Không | - | mrp/models/product.py:124 |
| `used_in_bom_count` | `_compute_used_in_bom_count` | Không | - | mrp/models/product.py:171 |
| `mrp_product_qty` | `_compute_mrp_product_qty` | Không | - | mrp/models/product.py:199 |
| `is_kits` | `_compute_is_kits` | Không | company | mrp/models/product.py:129 |
| `purchased_product_qty` | `_compute_purchased_product_qty` | Không | - | purchase/models/product.py:66 |
| `value_svl` | `_compute_value_svl` | Không | stock_valuation_layer_ids, to_date, company | stock_account/models/product.py:157 |
| `quantity_svl` | `_compute_value_svl` | Không | stock_valuation_layer_ids, to_date, company | stock_account/models/product.py:157 |
| `avg_cost` | `_compute_value_svl` | Không | stock_valuation_layer_ids, to_date, company | stock_account/models/product.py:157 |
| `total_value` | `_compute_value_svl` | Không | stock_valuation_layer_ids, to_date, company | stock_account/models/product.py:157 |
| `company_currency_id` | `_compute_value_svl` | Không | stock_valuation_layer_ids, to_date, company | stock_account/models/product.py:157 |
| `stowage_volume` | `_compute_stowage_volume` | Có | volume, stowage_factor | xb_product_dimensions/models/product_product.py:80 |
| `sales_count` | `_compute_sales_count` | Không | - | sale/models/product_product.py:21 |
| `product_catalog_product_is_in_sale_order` | `_compute_product_is_in_sale_order` | Không | order_id | sale/models/product_product.py:54 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_barcode_uniqueness` | barcode | - | product/models/product_product.py:237 |
| `_unlink_except_active_pos_session` | - | To delete a product, make sure all point of sale sessions are closed.  Deleting a product available in a session would be like attempting to snatch a hamburger from a customer’s hand mid-bite; chaos w | point_of_sale/models/product.py:102 |
| `_unlink_except_product_import_tax_cost` | - | You can not delete product `%s`. Because it is used for import landed cost. | xb_foreign_trade_import/models/product_product.py:9 |
| `_unlink_except_master_data` | - | The %s product is required by the Timesheets app and cannot be archived nor deleted. | sale_timesheet/models/product.py:185 |
| SQL `check_possitive_length` | CHECK(length >= 0.0) | The Length must be greater than or equal to 0. | xb_product_dimensions/models/product_product.py:6 |
| SQL `width` | CHECK(width >= 0.0) | The Width must be greater than or equal to 0. | xb_product_dimensions/models/product_product.py:6 |
| SQL `check_possitive_height` | CHECK(height >= 0.0) | The Height must be greater than or equal to 0. | xb_product_dimensions/models/product_product.py:6 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Print Labels | `action_open_label_layout` | object | detailed_type not in ['consu', 'product', 'combo'] | - | - | product |
| the product template. | `open_product_template` | object | - | - | - | product |
| Configure tags | `%(product_tag_action)d` | action | - | - | - | product |
| Print Labels | `action_open_label_layout` | object | - | - | - | product |
| - | `generate_default_code` | object | - | - | - | xb_product |
| Update Quantity | `action_update_quantity_on_hand` | object | type != 'product' | stock.group_stock_manager | - | stock |
| Replenish | `%(action_product_replenish)d` | action | type not in ['consu', 'product'] | stock.group_stock_user | - | stock |
| Putaway Rules | `action_view_related_putaway_rules` | object | type == 'service' | stock.group_stock_multi_locations | - | stock |
| Update Quantity | `action_update_quantity_on_hand` | object | type != 'product' | stock.group_stock_manager | - | stock |
| Replenish | `%(action_product_replenish)d` | action | type not in ['consu', 'product'] | stock.group_stock_user | - | stock |
| - | `action_update_quantity_on_hand` | object | not show_on_hand_qty_status_button | - | - | stock |
| - | `action_product_forecast_report` | object | not show_forecasted_qty_status_button | - | - | stock |
| - | `action_view_stock_move_lines` | object | type not in ['product', 'consu'] | stock.group_stock_user | - | stock |
| - | `action_view_orderpoints` | object | type not in ['product', 'consu'] or nbr_reordering_rules != 1 | - | - | stock |
| - | `action_view_orderpoints` | object | type != 'product' or nbr_reordering_rules == 1 | - | - | stock |
| - | `action_open_product_lot` | object | tracking == 'none' | stock.group_production_lot | - | stock |
| - | `action_view_related_putaway_rules` | object | type == 'service' | stock.group_stock_multi_locations | - | stock |
| Storage Capacities | `action_view_storage_category_capacity` | object | type == 'service' | stock.group_stock_storage_categories | - | stock |
| - | `%(action_view_inventory_tree)d` | action | - | - | - | stock |
| History | `%(stock_move_line_action)d` | action | - | - | - | stock |
| Replenishment | `action_view_orderpoints` | object | - | - | - | stock |
| Locations | `%(action_view_quants)d` | action | qty_available == 0 | stock.group_stock_multi_locations | - | stock |
| Forecast | `action_product_forecast_report` | object | incoming_qty == 0 and outgoing_qty == 0 | - | - | stock |
| - | `action_view_bom` | object | type not in ['product', 'consu'] | mrp.group_mrp_user | - | mrp |
| - | `action_used_in_bom` | object | type not in ['product', 'consu'] or used_in_bom_count == 0 | mrp.group_mrp_user | - | mrp |
| - | `action_view_mos` | object | type not in ['product', 'consu'] or bom_count == 0 or mrp_product_qty == 0 | mrp.group_mrp_user | - | mrp |
| - | `action_view_po` | object | not purchase_ok | purchase.group_purchase_user | - | purchase |
| - | `%(stock_valuation_layer_action)d` | action | cost_method != 'average' | - | - | stock_account |
| - | `%(stock_valuation_layer_report_action)d` | action | cost_method != 'fifo' | - | - | stock_account |
| - | `action_view_sales` | object | not sale_ok | sales_team.group_sale_salesman | - | sale |
| Repair Request | `action_machine_repair_request` | object | - | - | - | machine_repair_management |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:373 | Có | 1/2 | - | - | - | - | - | - |
| 2 | xb_product | Tùy chỉnh Xboss | models/product_product.py:33 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 3 | stock | Chuẩn Odoo | models/product.py:595 | Có | 1/0 | active | - | - | - | - | - |
| 4 | mrp | Chuẩn Odoo | models/product.py:175 | Có | 1/0 | active | - | - | - | - | - |
| 5 | stock_account | Chuẩn Odoo | models/product.py:113 | Có | 1/0 | - | - | - | - | - | - |
| 6 | xb_loan_management | Tùy chỉnh Xboss | models/product_product.py:8 | Có | 1/0 | - | - | - | - | The product '%s' is referenced by the Interest Rate Type '%s', hence you may not be able to modify its type. If you still want to do it, you need to remove it from the interest rate type first. | ghi đè chuẩn |
| 7 | sale_project | Chuẩn Odoo | models/product.py:213 | Có | 1/0 | project_id, service_tracking | - | - | - | - | - |
| 8 | sale_timesheet | Chuẩn Odoo | models/product.py:190 | Có | 2/0 | - | - | - | - | The %s product is required by the Timesheets app and cannot be archived nor deleted. | ref sale_timesheet.time_product |

### `_filter_to_unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:416 | Không | - | - | - | - | - | - | - |
| 2 | stock | Chuẩn Odoo | models/product.py:644 | Có | 3/0 | - | - | - | - | - | - |
| 3 | sale | Chuẩn Odoo | models/product_product.py:92 | Có | 3/0 | - | - | - | - | - | - |

### `_prepare_in_svl_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:187 | Không | - | - | - | - | - | - | - |
| 2 | xb_stock_account_specific_identification | Tùy chỉnh Xboss | models/product_product.py:14 | Có | 0/2 | remaining_qty, remaining_value | - | - | - | - | ghi đè chuẩn |
| 3 | xb_product_cost_by_warehouse_specific_identification | Tùy chỉnh Xboss | models/product_product.py:15 | Có | 0/5 | remaining_qty, remaining_value | - | - | - | - | ghi đè chuẩn |

### `_prepare_out_svl_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:208 | Không | - | remaining_qty, rounding_adjustment, value | - | - | - | - | gọi _run_fifo |
| 2 | xb_stock_account_specific_identification | Tùy chỉnh Xboss | models/product_product.py:29 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn; gọi _run_specific_identification |
| 3 | xb_product_cost_by_warehouse_specific_identification | Tùy chỉnh Xboss | models/product_product.py:33 | Có | 0/6 | - | - | - | - | - | ghi đè chuẩn; gọi _run_specific_identification |

### `_run_fifo`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:362 | Không | - | standard_price | - | - | 1 | - | gọi _get_fifo_candidates,_get_qty_taken_on_candidate |
| 2 | xb_stock_asset | Tùy chỉnh Xboss | models/product_product.py:8 | Có | 3/0 | - | - | - | 2 | - | ghi đè chuẩn |
| 3 | xb_stock_account_specific_identification | Tùy chỉnh Xboss | models/product_product.py:44 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_display_name`
Decorator: `api.depends('concat_dimension_in_name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:482 | Không | - | - | - | - | 4 | - | - |
| 2 | xb_product_dimensions | Tùy chỉnh Xboss | models/product_product.py:47 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _get_dimensions_for_name |

### `_compute_partner_ref`
Decorator: `api.depends_context('partner_id', 'display_default_code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:302 | Không | - | partner_ref | - | - | - | - | - |
| 2 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/product_product.py:8 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_quantities_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:137 | Không | - | product_id | - | - | - | - | gọi _get_domain_locations |
| 2 | mrp | Chuẩn Odoo | models/product.py:220 | Có | 3/7 | product.id | - | - | - | - | - |

### `_compute_show_qty_status_button`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:108 | Không | - | show_forecasted_qty_status_button, show_on_hand_qty_status_button | - | - | - | - | - |
| 2 | mrp | Chuẩn Odoo | models/product.py:164 | Có | 0/1 | show_forecasted_qty_status_button, show_on_hand_qty_status_button | - | - | - | - | - |

### `_count_returned_sn_products`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:651 | Không | - | - | - | - | - | - | - |
| 2 | mrp | Chuẩn Odoo | models/product.py:354 | Có | 1/0 | - | - | - | - | - | - |

### `_get_invoice_policy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:245 | Không | - | - | - | - | - | - | - |
| 2 | sale | Chuẩn Odoo | models/product_product.py:89 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_get_last_lot_unit_cost`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_account_specific_identification | Tùy chỉnh Xboss | models/product_product.py:124 | Không | - | - | - | - | 1 | - | - |
| 2 | hotfix_xb_product_cost_by_warehouse_01 | Tùy chỉnh Xboss | models/product_product.py:16 | Không | - | - | - | - | 1 | - | **ghi đè không super** |

### `_get_quantity_in_progress`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:602 | Không | - | - | - | - | - | - | - |
| 2 | purchase_stock | Chuẩn Odoo | models/product.py:41 | Có | 2/4 | - | - | - | - | - | gọi _get_lines_domain |

### `_name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:543 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _search |
| 2 | xb_product_import_override | Tùy chỉnh Xboss | models/product_product.py:42 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_onchange_detailed_type`
Decorator: `api.onchange('detailed_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | point_of_sale | Chuẩn Odoo | models/product.py:97 | Không | - | - | - | - | - | - | - |
| 2 | xb_loan_management | Tùy chỉnh Xboss | models/product_product.py:25 | Không | - | - | - | - | - | - | ghi đè chuẩn; ref xb_loan_management.product_category_loan_interest |

### `_onchange_type`
Decorator: `api.onchange('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/product_product.py:46 | Không | - | - | - | - | - | - | - |
| 2 | sale_project | Chuẩn Odoo | models/product.py:207 | Có | 0/2 | - | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | populate/product.py:73 | Không | - | - | - | 1 | - | - | gọi _populate_get_product_factories |
| 2 | stock | Chuẩn Odoo | populate/product.py:15 | Có | 1/0 | - | - | - | - | - | - |

### `_populate_get_product_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | populate/product.py:55 | Không | - | - | - | - | - | - | gọi _populate_get_types |
| 2 | sale | Chuẩn Odoo | populate/product.py:11 | Có | 0/0 | - | - | - | - | - | - |

### `_populate_get_types`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | populate/product.py:52 | Không | - | - | - | - | - | - | - |
| 2 | stock | Chuẩn Odoo | populate/product.py:11 | Có | 0/1 | - | - | - | - | - | - |

### `_prepare_sellers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:651 | Không | - | - | - | - | - | - | - |
| 2 | purchase_requisition | Chuẩn Odoo | models/product.py:17 | Có | 0/1 | - | - | - | - | - | - |

### `_run_fifo_vacuum`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:442 | Không | - | remaining_qty, standard_price | tạo ?; tạo ? | - | 2 | - | gọi _create_fifo_vacuum_anglo_saxon_expense_entries |
| 2 | xb_stock_account_specific_identification | Tùy chỉnh Xboss | models/product_product.py:135 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_search_qty_available_new`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:389 | Không | - | - | - | - | - | - | gọi _search_field_by_quants |
| 2 | mrp | Chuẩn Odoo | models/product.py:365 | Có | 0/5 | - | - | - | - | - | - |

### `action_open_quants`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:553 | Không | - | - | - | - | - | - | - |
| 2 | mrp | Chuẩn Odoo | models/product.py:328 | Có | 3/2 | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:365 | Có | 1/2 | - | tạo ? | - | - | - | - |
| 2 | xb_product | Tùy chỉnh Xboss | models/product_product.py:24 | Có | 1/0 | default_code | tạo ? | - | - | - | ghi đè chuẩn |

### `get_components`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:241 | Không | - | - | - | - | - | - | - |
| 2 | mrp | Chuẩn Odoo | models/product.py:182 | Có | 2/0 | - | - | - | - | - | - |

### `view_header_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:594 | Có | 1/0 | - | - | - | - | - | - |
| 2 | stock | Chuẩn Odoo | models/product.py:455 | Có | 0/2 | - | - | - | - | - | - |

### `_calculate_vol`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_dimensions | Tùy chỉnh Xboss | models/product_product.py:59 | Không | - | - | - | - | - | - | - |

### `_change_standard_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:249 | Không | - | - | tạo stock.valuation.layer; tạo account.move | - | 4 | You cannot update the cost of a product in automated valuation as it leads to the creation of a journal entry, for which you don't have the access rights.; You must set a counterpart account on your p | - |

### `_check_barcode_uniqueness`
Decorator: `api.constrains('barcode')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:237 | Không | - | - | - | - | - | - | gọi _check_duplicated_packaging_barcodes,_check_duplicated_product_barcodes,_get_barcodes_by_company |

### `_check_duplicated_packaging_barcodes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:231 | Không | - | - | - | - | 1 | A packaging already uses the barcode | gọi _get_barcode_search_domain |

### `_check_duplicated_product_barcodes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:214 | Không | - | - | - | - | 1 | Barcode(s) already assigned:  %s | gọi _get_barcode_search_domain |

### `_compute_all_product_tag_ids`
Decorator: `api.depends('product_tag_ids', 'additional_product_tag_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:330 | Không | - | all_product_tag_ids | - | - | - | - | - |

### `_compute_average_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:804 | Không | - | - | - | - | 2 | - | - |

### `_compute_bom_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mrp | Chuẩn Odoo | models/product.py:124 | Không | - | bom_count | - | - | - | - | - |

### `_compute_can_image_1024_be_zoomed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:183 | Không | - | can_image_1024_be_zoomed | - | - | - | - | - |

### `_compute_can_image_variant_1024_be_zoomed`
Decorator: `api.depends('image_variant_1920', 'image_variant_1024')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:108 | Không | - | can_image_variant_1024_be_zoomed | - | - | - | - | - |

### `_compute_combination_indices`
Decorator: `api.depends('product_template_attribute_value_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:249 | Không | - | combination_indices | - | - | - | - | - |

### `_compute_image_1024`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:163 | Không | - | image_1024 | - | - | - | - | - |

### `_compute_image_128`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:178 | Không | - | image_128 | - | - | - | - | - |

### `_compute_image_1920`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:155 | Không | - | image_1920 | - | - | - | - | - |

### `_compute_image_256`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:173 | Không | - | image_256 | - | - | - | - | - |

### `_compute_image_512`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:168 | Không | - | image_512 | - | - | - | - | - |

### `_compute_is_kits`
Decorator: `api.depends_context('company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mrp | Chuẩn Odoo | models/product.py:129 | Không | - | is_kits | - | - | 1 | - | - |

### `_compute_is_product_variant`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:253 | Không | - | is_product_variant | - | - | - | - | - |

### `_compute_mrp_product_qty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mrp | Chuẩn Odoo | models/product.py:199 | Không | - | mrp_product_qty | - | - | - | - | - |

### `_compute_nbr_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:222 | Không | - | nbr_moves_in, nbr_moves_out | - | - | - | - | - |

### `_compute_nbr_reordering_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:434 | Không | - | nbr_reordering_rules, reordering_max_qty, reordering_min_qty | - | - | - | - | - |

### `_compute_product_code`
Decorator: `api.depends_context('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:286 | Không | - | code | - | - | - | - | - |

### `_compute_product_document_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:322 | Không | - | product_document_count | - | - | - | - | - |

### `_compute_product_is_in_sale_order`
Decorator: `api.depends_context('order_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/product_product.py:54 | Không | - | product_catalog_product_is_in_sale_order | - | - | - | - | - |

### `_compute_product_lst_price`
Decorator: `api.depends('list_price', 'price_extra')`, `api.depends_context('uom')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:273 | Không | - | lst_price | - | - | - | - | - |

### `_compute_product_price_extra`
Decorator: `api.depends('product_template_attribute_value_ids.price_extra')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:267 | Không | - | price_extra | - | - | - | - | - |

### `_compute_purchased_product_qty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/product.py:66 | Không | - | purchased_product_qty | - | - | - | - | - |

### `_compute_quantities`
Decorator: `api.depends('stock_move_ids.product_qty', 'stock_move_ids.state', 'stock_move_ids.quantity')`, `api.depends_context('lot_id', 'owner_id', 'package_id', 'from_date', 'to_date', 'location', 'warehouse', 'allowed_company_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:125 | Không | - | free_qty, incoming_qty, outgoing_qty, qty_available, virtual_available | - | - | - | - | - |

### `_compute_sales_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/product_product.py:21 | Không | - | sales_count | - | - | - | - | - |

### `_compute_standard_price_update_warning`
Decorator: `api.onchange('standard_price')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/product_product.py:10 | Không | - | standard_price_update_warning | - | - | - | - | - |

### `_compute_stowage_volume`
Decorator: `api.depends('volume', 'stowage_factor')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_dimensions | Tùy chỉnh Xboss | models/product_product.py:80 | Không | - | stowage_volume | - | - | - | - | - |

### `_compute_tax_string`
Decorator: `api.depends('lst_price', 'product_tmpl_id', 'taxes_id')`, `api.depends_context('company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/product.py:287 | Không | - | tax_string | - | - | - | - | - |

### `_compute_used_in_bom_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mrp | Chuẩn Odoo | models/product.py:171 | Không | - | used_in_bom_count | - | - | - | - | - |

### `_compute_valid_ean`
Decorator: `api.depends('barcode')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:114 | Không | - | valid_ean | - | - | - | - | - |

### `_compute_value_svl`
Decorator: `api.depends('stock_valuation_layer_ids')`, `api.depends_context('to_date', 'company')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:157 | Không | - | company_currency_id | - | - | - | - | gọi _get_valuation_layer_groups |

### `_compute_variant_item_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:312 | Không | - | pricelist_item_count | - | - | - | - | - |

### `_compute_volume`
Decorator: `api.depends('length', 'width', 'height')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_dimensions | Tùy chỉnh Xboss | models/product_product.py:75 | Không | - | volume | - | - | - | - | gọi _calculate_vol |

### `_compute_write_date`
Decorator: `api.depends('product_tmpl_id.write_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:133 | Không | - | write_date | - | - | - | - | - |

### `_convert_prepared_anglosaxon_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | models/product.py:31 | Có | 0/2 | anglo_saxon_cost, warehouse_id | - | - | - | - | - |

### `_create_fifo_vacuum_anglo_saxon_expense_entries`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:551 | Không | - | - | tạo ? | - | 1 | - | - |

### `_create_fifo_vacuum_anglo_saxon_expense_entry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:595 | Không | - | - | tạo ? | - | 2 | - | - |

### `_custom_import_fields`
Decorator: `property`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/product.py:47 | Có | 0/0 | - | - | - | - | - | - |

### `_find_last_date_of_period_from_period_start_date`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_recurring | Tùy chỉnh Xboss | models/product_product.py:160 | Không | - | - | - | - | - | - | - |

### `_generate_default_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product | Tùy chỉnh Xboss | models/product_product.py:8 | Không | - | default_code | - | - | - | - | - |

### `_get_attributes_extra_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:725 | Không | - | - | - | - | - | - | - |

### `_get_barcode_search_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:208 | Không | - | - | - | - | - | - | - |

### `_get_barcodes_by_company`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:202 | Không | - | - | - | - | - | - | - |

### `_get_contextual_discount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:817 | Không | - | - | - | - | - | - | gọi _get_contextual_price |

### `_get_contextual_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:813 | Không | - | - | - | - | - | - | - |

### `_get_dates_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:624 | Không | - | - | - | - | - | - | gọi _get_rules_from_location |

### `_get_default_uom_id`
Decorator: `tools.ormcache()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/product.py:147 | Không | - | - | - | - | - | - | ref uom.product_uom_unit |

### `_get_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:245 | Không | - | - | - | - | - | - | - |

### `_get_dimensions_for_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_dimensions | Tùy chỉnh Xboss | models/product_product.py:56 | Không | - | - | - | - | - | - | - |

### `_get_domain_locations`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:260 | Không | - | - | - | - | - | - | gọi _get_domain_locations_new |

### `_get_domain_locations_new`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:315 | Không | - | - | - | - | - | - | - |

### `_get_fifo_candidates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:355 | Không | - | - | - | - | 1 | - | gọi _get_fifo_candidates_domain |

### `_get_fifo_candidates_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:348 | Không | - | - | - | - | - | - | - |

### `_get_filtered_sellers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:655 | Không | - | - | - | - | - | - | gọi _prepare_sellers |

### `_get_lines_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/product.py:62 | Không | - | - | - | - | - | - | - |

### `_get_only_qty_available`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:632 | Không | - | - | - | - | - | - | gọi _get_domain_locations |

### `_get_placeholder_filename`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:188 | Có | 2/0 | - | - | - | - | - | - |

### `_get_product_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/product.py:182 | Không | - | - | - | - | - | - | - |

### `_get_product_price_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:706 | Không | - | no_variant_attributes_price_extra | - | - | - | - | - |

### `_get_product_recurrence_applied`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_recurring | Tùy chỉnh Xboss | models/product_product.py:11 | Không | - | - | - | - | - | - | gọi relative_compare |

### `_get_qty_taken_on_candidate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:359 | Không | - | - | - | - | - | - | - |

### `_get_recurring_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_recurring | Tùy chỉnh Xboss | models/product_product.py:79 | Không | - | - | - | - | - | - | gọi get_ratio_between_periods |

### `_get_rules_from_location`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:605 | Không | - | - | - | - | - | Invalid rule's configuration, the following rule causes an endless loop: %s | - |

### `_get_tax_included_unit_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/product.py:185 | Không | - | - | - | - | - | - | gọi _get_tax_included_unit_price_from_price |

### `_get_tax_included_unit_price_from_price`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/product.py:240 | Không | - | - | - | - | - | - | - |

### `_get_valuation_layer_group_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:118 | Không | - | - | - | - | - | - | - |

### `_get_valuation_layer_group_fields_aggregate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:129 | Không | - | - | - | - | - | - | - |

### `_get_valuation_layer_groups`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:132 | Không | - | - | - | - | - | - | gọi _get_valuation_layer_group_domain,_get_valuation_layer_group_fields_aggregate |

### `_inverse_service_policy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/product.py:200 | Không | - | - | - | - | - | - | - |

### `_is_delivered_timesheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/product.py:150 | Không | - | - | - | - | - | - | - |

### `_is_variant_possible`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:781 | Không | - | - | - | - | - | - | - |

### `_match_all_variant_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mrp | Chuẩn Odoo | models/product.py:340 | Không | - | - | - | - | - | - | - |

### `_onchange_default_code`
Decorator: `api.onchange('default_code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:350 | Không | - | - | - | - | - | - | - |

### `_onchange_service_fields`
Decorator: `api.onchange('type', 'service_type', 'service_policy')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/product.py:156 | Không | - | - | - | - | - | - | ref uom.product_uom_hour,uom.uom_categ_wtime; gọi _get_default_uom_id |

### `_onchange_service_policy`
Decorator: `api.onchange('service_policy')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/product.py:175 | Không | - | - | - | - | - | - | gọi _inverse_service_policy |

### `_onchange_service_tracking`
Decorator: `api.onchange('service_tracking')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_project | Chuẩn Odoo | models/product.py:191 | Không | - | - | - | - | - | - | - |

### `_onchange_tracking`
Decorator: `api.onchange('tracking')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:447 | Không | - | - | - | - | - | - | - |

### `_onchange_uom`
Decorator: `api.onchange('uom_po_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:345 | Không | - | - | - | - | - | - | - |

### `_onchange_uom_id`
Decorator: `api.onchange('uom_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:340 | Không | - | - | - | - | - | - | - |

### `_prepare_fifo_vacuum_valuation_layer_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:427 | Không | - | - | - | - | - | - | - |

### `_prepare_out_svl_vals_valued`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | models/product.py:8 | Không | - | remaining_qty | - | - | - | - | gọi _run_fifo |

### `_prepare_valuation_layer_field_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:141 | Không | - | - | - | - | 1 | - | - |

### `_price_compute`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:731 | Không | - | - | - | - | 1 | - | - |

### `_retrieve_product`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/product.py:295 | Không | - | - | - | - | 1 | - | - |

### `_run_specific_identification`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_account_specific_identification | Tùy chỉnh Xboss | models/product_product.py:58 | Không | - | - | - | - | 1 | - | gọi _get_last_lot_unit_cost |

### `_run_specific_identification_vacuum`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_account_specific_identification | Tùy chỉnh Xboss | models/product_product.py:140 | Không | - | remaining_qty, standard_price | tạo ?; tạo ? | - | 2 | - | gọi _create_fifo_vacuum_anglo_saxon_expense_entries |

### `_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:473 | Có | 1/0 | - | - | - | - | - | - |

### `_search_all_product_tag_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:334 | Không | - | - | - | - | - | - | - |

### `_search_field_by_quants`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:392 | Không | - | - | - | - | - | Invalid domain operator %s; Invalid domain right operand '%s'. It must be of type Integer/Float | gọi _get_domain_locations |

### `_search_free_qty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:361 | Không | - | - | - | - | - | - | gọi _search_field_by_quants,_search_product_quantity |

### `_search_incoming_qty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:353 | Không | - | - | - | - | - | - | gọi _search_product_quantity |

### `_search_is_kits`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mrp | Chuẩn Odoo | models/product.py:147 | Không | - | - | - | - | 2 | - | - |

### `_search_outgoing_qty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:357 | Không | - | - | - | - | - | - | gọi _search_product_quantity |

### `_search_product_is_in_sale_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/product_product.py:69 | Không | - | - | - | - | - | Operation not supported | - |

### `_search_product_quantity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:370 | Không | - | - | - | - | - | Invalid domain left operand %s; Invalid domain operator %s; Invalid domain right operand '%s'. It must be of type Integer/Float | - |

### `_search_qty_available`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:336 | Không | - | - | - | - | - | - | gọi _search_product_quantity,_search_qty_available_new |

### `_search_virtual_available`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:349 | Không | - | - | - | - | - | - | gọi _search_product_quantity |

### `_select_seller`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:682 | Không | - | - | - | - | - | - | gọi _get_filtered_sellers |

### `_set_image_1920`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:160 | Không | - | - | - | - | - | - | gọi _set_template_field |

### `_set_product_lst_price`
Decorator: `api.onchange('lst_price')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:257 | Không | - | list_price | - | - | - | - | - |

### `_set_template_field`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:112 | Không | - | - | - | - | - | - | - |

### `_stock_account_get_anglo_saxon_price_unit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:798 | Không | - | - | - | - | - | - | - |

### `_svl_empty_stock`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:650 | Không | - | - | - | - | - | - | - |

### `_svl_empty_stock_am`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:700 | Không | - | - | - | - | - | You don't have any stock input account defined on your product category. You must define one before processing this operation.; You don't have any stock valuation account defined on your product categ | - |

### `_svl_replenish_stock`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:685 | Không | - | - | - | - | - | - | - |

### `_svl_replenish_stock_am`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:748 | Không | - | - | - | - | - | You don't have any input valuation account defined on your product category. You must define one before processing this operation.; You don't have any stock valuation account defined on your product c | - |

### `_unlink_except_active_pos_session`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | point_of_sale | Chuẩn Odoo | models/product.py:102 | Không | - | - | - | - | 1 | To delete a product, make sure all point of sale sessions are closed.  Deleting a product available in a session would be like attempting to snatch a hamburger from a customer’s hand mid-bite; chaos w | - |

### `_unlink_except_master_data`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_timesheet | Chuẩn Odoo | models/product.py:185 | Không | - | - | - | - | - | The %s product is required by the Timesheets app and cannot be archived nor deleted. | ref sale_timesheet.time_product |

### `_unlink_except_product_import_tax_cost`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade_import | Tùy chỉnh Xboss | models/product_product.py:9 | Không | - | - | - | - | - | You can not delete product `%s`. Because it is used for import landed cost. | ref xb_foreign_trade_import.to_product_product_import_tax_cost |

### `_unlink_or_archive`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:419 | Không | - | active | - | - | 1 | - | gọi _filter_to_unlink,unlink,write |

### `_validate_to_create`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_import_override | Tùy chỉnh Xboss | models/product_product.py:8 | Có | 0/5 | - | - | - | - | - | - |

### `action_archive`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mrp | Chuẩn Odoo | models/product.py:382 | Có | 1/2 | - | - | - | - | - | mở ir.actions.client |

### `action_machine_repair_request`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | machine_repair_management | Tùy chỉnh Xboss | models/product.py:33 | Không | - | domain | - | - | - | - | - |

### `action_open_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:640 | Không | - | default_res_id, default_res_model, search_default_context_variant | - | - | - | - | - |

### `action_open_label_layout`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:604 | Không | - | - | - | - | - | - | - |

### `action_open_product_lot`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:540 | Không | - | - | - | - | - | - | - |

### `action_product_forecast_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:590 | Không | - | - | - | - | - | - | - |

### `action_revaluation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:171 | Không | - | - | - | - | - | - | ref stock_account.stock_valuation_layer_revaluation_form_view; mở stock.valuation.layer.revaluation |

### `action_update_quantity_on_hand`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:587 | Không | - | - | - | - | - | - | - |

### `action_used_in_bom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mrp | Chuẩn Odoo | models/product.py:193 | Không | - | - | - | - | - | - | - |

### `action_view_bom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mrp | Chuẩn Odoo | models/product.py:312 | Không | - | - | - | - | - | - | - |

### `action_view_mos`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mrp | Chuẩn Odoo | models/product.py:323 | Không | - | - | - | - | - | - | - |

### `action_view_orderpoints`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:494 | Không | - | default_product_id, search_default_filter_not_snoozed, search_default_product_id | - | - | - | - | - |

### `action_view_po`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase | Chuẩn Odoo | models/product.py:81 | Không | - | - | - | - | - | - | - |

### `action_view_related_putaway_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:519 | Không | - | - | - | - | - | - | - |

### `action_view_routes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:510 | Không | - | - | - | - | - | - | - |

### `action_view_sales`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale | Chuẩn Odoo | models/product_product.py:77 | Không | - | - | - | - | - | - | - |

### `action_view_stock_move_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:513 | Không | - | - | - | - | - | - | - |

### `action_view_storage_category_capacity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:528 | Không | - | default_product_id | - | - | - | - | - |

### `confirm_action_rollback_generate_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product | Tùy chỉnh Xboss | models/product_product.py:39 | Không | - | - | - | - | - | - | - |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:458 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `fields_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:465 | Có | 0/2 | - | - | - | - | - | - |

### `filter_has_routes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:654 | Không | - | - | - | - | - | - | - |

### `generate_default_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product | Tùy chỉnh Xboss | models/product_product.py:20 | Không | - | - | - | - | - | - | gọi _generate_default_code |

### `get_contextual_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:810 | Không | - | - | - | - | - | - | gọi _get_contextual_price |

### `get_empty_list_help`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:764 | Có | 1/0 | - | - | - | - | - | - |

### `get_product_info_pos`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | point_of_sale | Chuẩn Odoo | models/product.py:113 | Không | - | - | - | - | - | - | - |

### `get_product_landed_costs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_landed_cost | Tùy chỉnh Xboss | models/product_template.py:14 | Không | - | - | - | - | - | - | - |

### `get_product_multiline_description_sale`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:770 | Không | - | - | - | - | - | - | - |

### `get_ratio_between_periods`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_recurring | Tùy chỉnh Xboss | models/product_product.py:109 | Không | - | - | - | - | - | - | gọi _find_last_date_of_period_from_period_start_date |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:194 | Không | - | - | - | 1 | - | - | - |

### `open_pricelist_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:609 | Không | - | - | - | - | - | - | ref product.product_pricelist_item_tree_view_from_product; mở product.pricelist.item |

### `open_product_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:629 | Không | - | - | - | - | - | - | mở product.template |

### `price_compute`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_recurring | Tùy chỉnh Xboss | models/product_product.py:42 | Có | 0/8 | - | - | - | 1 | - | - |

### `relative_compare`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_recurring | Tùy chỉnh Xboss | models/product_product.py:32 | Không | - | - | - | - | - | - | - |

### `toggle_active`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:797 | Có | 0/4 | - | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_product.py:384 | Có | 6/4 | - | - | - | - | - | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_product_import_override | models/models.py:124 | `BaseModel` | `_validate_to_create` | `_validate_to_create` | - |
| xb_product | models/product_product.py:60 | `ProductProduct` | `get_product_multiline_description_sale` | `get_product_multiline_description_sale` | product.product |
| xb_manual_currency_exchange_rate | models/product_product.py:67 | `BaseProductProduct` | `_get_tax_included_unit_price` | `_get_tax_included_unit_price` | product.product |
| xb_product_cost_by_warehouse_specific_identification | models/product_product.py:249 | `ProductBase` | `_run_specific_identification` | `_run_specific_identification` | product.product |
| xb_product_cost_by_warehouse_specific_identification | models/product_product.py:250 | `ProductBase` | `_run_specific_identification_vacuum` | `_run_specific_identification_vacuum` | product.product |
| hotfix_xb_product_cost_by_warehouse_01 | models/product_product.py:103 | `ProductBase` | `_run_specific_identification` | `_run_specific_identification` | product.product |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| product_normal_action | Product Variants | tree,form,kanban,activity | - | - | product |
| product_variant_action | Product Variants | - | - | {'search_default_product_tmpl_id': [active_id], 'default_product_tmpl_id': active_id, 'create': False} | product |
| product_normal_action_sell | Product Variants | kanban,tree,form,activity | - | {"search_default_filter_to_sell":1} | product |
| action_product_stock_view | Stock | tree,form | [('detailed_type', '=', 'product')] | {'default_detailed_type': 'product'} | stock |
| stock_product_normal_action | Product Variants | tree,form,kanban | - | - | stock |
| act_product_location_open | Products | - | - | {'location': active_id, 'search_default_real_stock_available': 1, 'search_default_virtual_stock_available': 1,                     'search_default_virtual_stock_negative': 1, 'search_default_real_stoc | stock |
| hr_expense_product | Expense Categories | tree,kanban,form | [('can_be_expensed', '=', True)] | {"default_can_be_expensed": 1, 'default_detailed_type': 'service'} | hr_expense |
| mrp_product_variant_action | Product Variants | kanban,tree,form | - | - | mrp |
| product_product_action | Product Variants | tree,kanban,form,activity | - | {"search_default_filter_to_purchase": 1} | purchase |
| product_product_action | Product Variants | kanban,tree,form,activity | [] | {'search_default_filter_to_availabe_pos': 1, 'default_available_in_pos': True} | point_of_sale |
| action_product_machine | Machines | kanban,tree,form | [('is_machine', '=', True)] | - | machine_repair_management |
| action_product_machine_parts | Machine Parts | kanban,tree,form | [('is_machine', '=', False)] | - | machine_repair_management |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| approvals_menu_product_variant | Product Variants | - | product.group_product_variant | xb_approvals |
| product_product_menu | Product Variants | menu_stock_inventory_control | product.group_product_variant | stock |
| menu_product_stock | Stock | stock.menu_warehouse_report | - | stock |
| menu_hr_product | Expense Categories | menu_hr_expense_configuration | hr_expense.group_hr_expense_manager | hr_expense |
| product_variant_mrp | Product Variants | menu_mrp_bom | product.group_product_variant | mrp |
| product_product_menu | Product Variants | menu_purchase_products | product.group_product_variant | purchase |
| pos_config_menu_action_product_product | Product Variants | point_of_sale.pos_config_menu_catalog | product.group_product_variant | point_of_sale |
| menu_products | - | - | product.group_product_variant | sale |
| menu_machine_product_action | Machines | menu_machine_product_main | - | machine_repair_management |
| menu_machine_part_product_action | Machine Parts | menu_machine_product_main | - | machine_repair_management |
| menu_job_cost_material | Materials | menu_materials | - | odoo_job_costing_management |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_pricelist | Pricelist | qweb-pdf | product.report_pricelist | - | product |
| label_product_product | Product Label (ZPL) | qweb-text | stock.label_product_product_view | - | stock |

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_product_price_list_report | Generate Pricelist Report | code | product.model_product_product | product |

## Mẫu email

không có

## Record rule

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | product |
| `base.group_system` | RWCD | product |
| `group_account_readonly` | R--- | account |
| `account.group_account_manager` | RWCD | account |
| `stock.group_stock_user` | R--- | stock |
| `stock.group_stock_manager` | RWCD | stock |
| `hr_expense.group_hr_expense_manager` | RWCD | hr_expense |
| `mrp.group_mrp_user` | R--- | mrp |
| `mrp.group_mrp_manager` | RWCD | mrp |
| `group_purchase_user` | R--- | purchase |
| `purchase.group_purchase_manager` | RWCD | purchase |
| `group_pos_user` | R--- | point_of_sale |
| `group_pos_manager` | RWCD | point_of_sale |
| `sales_team.group_sale_salesman` | R--- | sale |
| `sales_team.group_sale_manager` | RWCD | sale |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `base.group_user` | - | group_no_one |
| `mail.base.group_system` | - | mail.group_mail_template_editor |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `sales_team.group_sale_salesman` | User: Own Documents Only | base.group_user |
| `sales_team.group_sale_manager` | Administrator | group_sale_salesman_all_leads, mail.group_mail_template_editor |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `stock.group_stock_user` | User | base.group_user |
| `stock.group_stock_manager` | Administrator | group_stock_user |
| `website.base.group_system` | - | website.group_website_designer |
| `hr_expense.group_hr_expense_manager` | Administrator | hr_expense.group_hr_expense_user |
| `mrp.base.group_user` | - | mrp.group_mrp_routings |
| `mrp.group_mrp_user` | User | stock.group_stock_user |
| `mrp.group_mrp_manager` | Administrator | group_mrp_user |
| `purchase.group_purchase_user` | User | base.group_user |
| `purchase.group_purchase_manager` | Administrator | group_purchase_user |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |
| `point_of_sale.group_pos_user` | User | - |
| `point_of_sale.group_pos_manager` | Administrator | group_pos_user, stock.group_stock_user |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `xb_account_asset.account.group_account_manager` | - | group_asset_manager |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hotfix_xb_product_cost_by_warehouse_01/models/product_product.py:16 _get_last_lot_unit_cost | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | xb_product_import_override/models/models.py:124 | Gán thay hàm BaseModel._validate_to_create = _validate_to_create: thay toàn bộ hàm, không theo thứ tự kế thừa (chưa xác định được model của class, cần kiểm tay) |
| monkey_patch | Cao | xb_product/models/product_product.py:60 | Gán thay hàm ProductProduct.get_product_multiline_description_sale = get_product_multiline_description_sale: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_manual_currency_exchange_rate/models/product_product.py:67 | Gán thay hàm BaseProductProduct._get_tax_included_unit_price = _get_tax_included_unit_price: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_product_cost_by_warehouse_specific_identification/models/product_product.py:249 | Gán thay hàm ProductBase._run_specific_identification = _run_specific_identification: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_product_cost_by_warehouse_specific_identification/models/product_product.py:250 | Gán thay hàm ProductBase._run_specific_identification_vacuum = _run_specific_identification_vacuum: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_xb_product_cost_by_warehouse_01/models/product_product.py:103 | Gán thay hàm ProductBase._run_specific_identification = _run_specific_identification: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | xb_product_recurring/models/product_product.py:42 price_compute | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_stock_asset/models/product_product.py:8 _run_fifo | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | xb_loan_management/models/product_product.py:25 _onchange_detailed_type | Tham chiếu cứng: xb_loan_management.product_category_loan_interest |
| env_ref | Trung bình | xb_foreign_trade_import/models/product_product.py:9 _unlink_except_product_import_tax_cost | Tham chiếu cứng: xb_foreign_trade_import.to_product_product_import_tax_cost |
| sudo | Trung bình | xb_stock_account_specific_identification/models/product_product.py:58 _run_specific_identification | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_stock_account_specific_identification/models/product_product.py:124 _get_last_lot_unit_cost | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_product_cost_by_warehouse_01/models/product_product.py:16 _get_last_lot_unit_cost | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_stock_account_specific_identification/models/product_product.py:140 _run_specific_identification_vacuum | Chạy quyền hệ thống (2 chỗ) |
| field_not_on_view | Thấp | machine_repair_management/models/product.py:23 | Trường machine_repair_ids không có trên view nào đã quét |
| overrides_core | Thông tin | l10n_vn_xb_edi/models/product_product.py:8 _compute_partner_ref | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_product/models/product_product.py:24 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_product/models/product_product.py:33 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_loan_management/models/product_product.py:8 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_product_dimensions/models/product_product.py:47 _compute_display_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_product_import_override/models/product_product.py:42 _name_search | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_account_specific_identification/models/product_product.py:14 _prepare_in_svl_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_product_cost_by_warehouse_specific_identification/models/product_product.py:15 _prepare_in_svl_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_account_specific_identification/models/product_product.py:29 _prepare_out_svl_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_product_cost_by_warehouse_specific_identification/models/product_product.py:33 _prepare_out_svl_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_asset/models/product_product.py:8 _run_fifo | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_account_specific_identification/models/product_product.py:44 _run_fifo | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_account_specific_identification/models/product_product.py:135 _run_fifo_vacuum | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_loan_management/models/product_product.py:25 _onchange_detailed_type | Ghi đè hàm chuẩn Odoo |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### generate_default_code

- Điểm vào: generate_default_code (hàm generate_default_code)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_product (models/product_product.py:20), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _generate_default_code
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Repair Request

- Điểm vào: Repair Request (hàm action_machine_repair_request)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. machine_repair_management (models/product.py:33), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Lưu thay đổi

- Điểm vào: Lưu thay đổi (hàm write)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. product (models/product_product.py:373), Chuẩn Odoo, gọi super
  2. xb_product (models/product_product.py:33), Tùy chỉnh Xboss, gọi super
  3. stock (models/product.py:595), Chuẩn Odoo, gọi super
  4. mrp (models/product.py:175), Chuẩn Odoo, gọi super
  5. stock_account (models/product.py:113), Chuẩn Odoo, gọi super
  6. xb_loan_management (models/product_product.py:8), Tùy chỉnh Xboss, gọi super
  7. sale_project (models/product.py:213), Chuẩn Odoo, gọi super
  8. sale_timesheet (models/product.py:190), Chuẩn Odoo, gọi super
- Báo lỗi: The product '%s' is referenced by the Interest Rate Type '%s', hence you may not be able to modify its type.
If you still want to do it, you need to remove it from the interest rate type first.; The %s product is required by the Timesheets app and cannot be archived nor deleted.
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. product (models/product_product.py:365), Chuẩn Odoo, gọi super
  2. xb_product (models/product_product.py:24), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### the product template.

- Điểm vào: the product template. (hàm open_product_template)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. product (models/product_product.py:629), Chuẩn Odoo, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Storage Capacities

- Điểm vào: Storage Capacities (hàm action_view_storage_category_capacity)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. stock (models/product.py:528), Chuẩn Odoo, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_view_stock_move_lines

- Điểm vào: action_view_stock_move_lines (hàm action_view_stock_move_lines)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. stock (models/product.py:513), Chuẩn Odoo, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_view_sales

- Điểm vào: action_view_sales (hàm action_view_sales)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. sale (models/product_product.py:77), Chuẩn Odoo, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
