# Hồ sơ kỹ thuật: `stock.picking`

Mô tả: Transfer  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `barcodes.barcode_events_mixin`, `analytic.mixin`  
Thuộc tính: _description=Transfer, _order=priority desc, scheduled_date asc, id desc

## Số liệu

- Trường: 99 (Xboss 39, chuẩn bị sửa 1)
- Hàm: 146 (ghi đè hàm chuẩn 7, ghi đè không gọi super 1)
- Nút: 39 (Xboss 16); báo cáo 12; cron 0; record rule 1
- Phát hiện: {'Cao': 2, 'Trung bình': 16, 'Thấp': 13, 'Thông tin': 20}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| stock | Chuẩn Odoo | define | models/stock_picking.py:382 |
| stock | Chuẩn Odoo | extend | populate/stock.py:370 |
| stock_account | Chuẩn Odoo | extend | models/stock_picking.py:9 |
| stock_picking_auto_create_lot | Tùy chỉnh Xboss | extend | models/stock_picking.py:7 |
| xb_material_requisition | Tùy chỉnh Xboss | extend | models/stock_picking.py:3 |
| xb_product_return_reason_stock | Tùy chỉnh Xboss | extend | models/stock_picking.py:4 |
| xb_stock_barcode | Tùy chỉnh Xboss | extend | models/stock_picking.py:13 |
| xb_stock_equipment | Tùy chỉnh Xboss | extend | models/stock_picking.py:4 |
| material_purchase_requisitions | Tùy chỉnh Xboss | extend | models/stock_picking.py:5 |
| purchase_stock | Chuẩn Odoo | extend | models/stock.py:8 |
| stock_analytic | Tùy chỉnh Xboss | extend | models/stock_picking.py:7 |
| xb_stock_account_moves_link | Tùy chỉnh Xboss | extend | models/stock_picking.py:4 |
| sale_stock | Chuẩn Odoo | extend | models/stock.py:91 |
| xb_product_manufacturer | Tùy chỉnh Xboss | extend | models/stock.py:6 |
| construction_waste_management | Tùy chỉnh Xboss | extend | models/stock_picking.py:5 |
| gt_secondary_uom | Tùy chỉnh Xboss | extend | models/stock.py:6 |
| job_order_material_consumption | Tùy chỉnh Xboss | extend | models/stock_picking.py:7 |
| odoo_contact_approval | Tùy chỉnh Xboss | extend | models/stock_picking.py:25 |
| xb_foreign_trade | Tùy chỉnh Xboss | extend | models/stock_picking.py:4 |
| xb_stock_inter_transfer | Tùy chỉnh Xboss | extend | models/stock_picking.py:9 |
| xb_stock_picking_invoice | Tùy chỉnh Xboss | extend | models/stock_picking.py:6 |
| cc1_stock_report | Tùy chỉnh Xboss | extend | models/stock_picking.py:81 |
| xb_foreign_trade_import | Tùy chỉnh Xboss | extend | models/stock_picking.py:4 |
| xb_material_delivery | Tùy chỉnh Xboss | extend | models/stock_picking.py:6 |
| xb_stock_analytic | Tùy chỉnh Xboss | extend | models/stock_picking.py:7 |
| xb_stock_asset | Tùy chỉnh Xboss | extend | models/stock_picking.py:6 |
| deltatech_picking_transit | Tùy chỉnh Xboss | extend | models/stock_picking.py:9 |
| xb_stock_asset_equipment | Tùy chỉnh Xboss | extend | models/stock_picking.py:4 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/stock_picking.py:6 |
| hotfix_xb_job_costing_management_5 | Tùy chỉnh Xboss | extend | models/stock_picking.py:5 |
| xb_job_costing_management_foreign_trade | Tùy chỉnh Xboss | extend | models/stock_picking.py:3 |
| stock_move_backdating | Tùy chỉnh Xboss | extend | models/stock_picking.py:8 |
| xb_stock_account_specific_identification | Tùy chỉnh Xboss | extend | models/stock_picking.py:5 |
| hotfix_stock_move_backdating_02 | Tùy chỉnh Xboss | extend | models/stock_picking.py:4 |
| xb_purchase_warning_date | Tùy chỉnh Xboss | extend | models/stock_picking.py:8 |
| xb_sale_warning_date | Tùy chỉnh Xboss | extend | models/stock_picking.py:7 |
| xb_purchase_sale_stock_auto_create_lot | Tùy chỉnh Xboss | extend | models/stock_picking.py:4 |
| xb_purchase_receipt_lot | Tùy chỉnh Xboss | extend | models/stock_picking.py:4 |
| xb_purchase_vendor_bill_ocr | Tùy chỉnh Xboss | extend | models/stock_picking.py:5 |
| xb_trading_out_lot_restriction | Tùy chỉnh Xboss | extend | models/stock_picking.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Reference | `name` | Char | Chuẩn Odoo | - | True | / | - | - | stock:397 | - |
| Source Document | `origin` | Char | Chuẩn Odoo | - | - | - | - | - | stock:400 | - |
| Notes | `note` | Html | Chuẩn Odoo | - | - | - | - | - | stock:403 | - |
| Back Order of | `backorder_id` | Many2one | Chuẩn Odoo | - | True | - | - | stock.picking | stock:404 | - |
| Back Orders | `backorder_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.picking | stock:409 | - |
| Return of | `return_id` | Many2one | Chuẩn Odoo | - | True | - | - | stock.picking | stock:410 | - |
| Returns | `return_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.picking | stock:412 | - |
| # Returns | `return_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_return_count` | - | stock:413 | - |
| Shipping Policy | `move_type` | Selection | Chuẩn Odoo | True | - | direct | - | `direct` = As soon as possible; `one` = When all products are ready | stock:415 | - |
| Status | `state` | Selection | Chuẩn Odoo | - | True | - | compute `_compute_state` (lưu) | `draft` = Draft; `waiting` = Waiting Another Operation; `confirmed` = Waiting; `assigned` = Ready; `done` = Done; `cancel` = Cancelled | stock:419 | - |
| Procurement Group | `group_id` | Many2one | Chuẩn Odoo | - | True | - | related `move_ids.group_id` | procurement.group | stock:434 | - |
| Priority | `priority` | Selection | Chuẩn Odoo | - | - | 0 | - | `PROCUREMENT_PRIORITIES` | stock:437 | - |
| Scheduled Date | `scheduled_date` | Datetime | Chuẩn Odoo | - | - | fields.Datetime.now | compute `_compute_scheduled_date` (lưu) | - | stock:440 | - |
| Deadline | `date_deadline` | Datetime | Chuẩn Odoo | - | - | - | compute `_compute_date_deadline` (lưu) | - | stock:444 | - |
| Is late | `has_deadline_issue` | Boolean | Chuẩn Odoo | - | - | False | compute `_compute_has_deadline_issue` (lưu) | - | stock:447 | - |
| Creation Date | `date` | Datetime | Chuẩn Odoo | - | - | fields.Datetime.now | - | - | stock:450 | - |
| Date of Transfer | `date_done` | Datetime | Chuẩn Odoo | - | True | - | - | - | stock:454 | - |
| Delay Alert Date | `delay_alert_date` | Datetime | Chuẩn Odoo | - | - | - | compute `_compute_delay_alert_date` | - | stock:455 | - |
| JSON data for the popover widget | `json_popover` | Char | Chuẩn Odoo | - | - | - | compute `_compute_json_popover` | - | stock:456 | - |
| Source Location | `location_id` | Many2one | Chuẩn Odoo | True | False | - | compute `_compute_location_id` (lưu) | stock.location | stock:457 | - |
| Destination Location | `location_dest_id` | Many2one | Chuẩn Odoo | True | False | - | compute `_compute_location_id` (lưu) | stock.location | stock:461 | - |
| Stock Moves | `move_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.move | stock:465 | - |
| Stock move | `move_ids_without_package` | One2many | Chuẩn Odoo | - | - | - | - | stock.move | stock:466 | - |
| Has Scrap Moves | `has_scrap_move` | Boolean | Chuẩn Odoo | - | - | - | compute `_has_scrap_move` | - | stock:468 | - |
| Operation Type | `picking_type_id` | Many2one | Chuẩn Odoo | True | - | _default_picking_type_id | - | stock.picking.type | stock:470 | - |
| - | `picking_type_code` | Selection | Chuẩn Odoo | - | True | - | related `picking_type_id.code` | - | stock:474 | - |
| - | `picking_type_entire_packs` | Boolean | Chuẩn Odoo | - | - | - | related `picking_type_id.show_entire_packs` | - | stock:477 | - |
| - | `use_create_lots` | Boolean | Chuẩn Odoo | - | - | - | related `picking_type_id.use_create_lots` | - | stock:478 | - |
| - | `use_existing_lots` | Boolean | Chuẩn Odoo | - | - | - | related `picking_type_id.use_existing_lots` | - | stock:479 | - |
| - | `hide_picking_type` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_hide_picking_type` | - | stock:480 | - |
| Contact | `partner_id` | Many2one | Chuẩn bị ghi đè | - | - | - | - | res.partner | stock:481 | odoo_contact_approval |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | True | - | related `picking_type_id.company_id` | res.company | stock:484 | - |
| Responsible | `user_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.user | - | res.users | stock:487 | - |
| Operations | `move_line_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.move.line | stock:491 | - |
| Operations without package | `move_line_ids_without_package` | One2many | Chuẩn Odoo | - | - | - | - | stock.move.line | stock:492 | - |
| Has Pack Operations | `move_line_exist` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_move_line_exist` | - | stock:493 | - |
| Has Packages | `has_packages` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_has_packages` | - | stock:496 | - |
| - | `show_check_availability` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_check_availability` | - | stock:499 | - |
| - | `show_allocation` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_allocation` | - | stock:502 | - |
| Assign Owner | `owner_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.partner | stock:505 | - |
| Printed | `printed` | Boolean | Chuẩn Odoo | - | - | - | - | - | stock:509 | - |
| Signature | `signature` | Image | Chuẩn Odoo | - | - | - | - | - | stock:510 | - |
| Is Signed | `is_signed` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_signed` | - | stock:511 | - |
| - | `is_locked` | Boolean | Chuẩn Odoo | - | - | True | - | - | stock:512 | - |
| Product | `product_id` | Many2one | Chuẩn Odoo | - | True | - | related `move_ids.product_id` | product.product | stock:516 | - |
| Lot/Serial Number | `lot_id` | Many2one | Chuẩn Odoo | - | True | - | related `move_line_ids.lot_id` | stock.lot | stock:517 | - |
| - | `show_operations` | Boolean | Chuẩn Odoo | - | - | - | related `picking_type_id.show_operations` | - | stock:519 | - |
| - | `show_reserved` | Boolean | Chuẩn Odoo | - | - | - | related `picking_type_id.show_reserved` | - | stock:520 | - |
| - | `show_lots_text` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_lots_text` | - | stock:521 | - |
| - | `has_tracking` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_has_tracking` | - | stock:522 | - |
| - | `package_level_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.package_level | stock:523 | - |
| - | `package_level_ids_details` | One2many | Chuẩn Odoo | - | - | - | - | stock.package_level | stock:524 | - |
| Product Availability | `products_availability` | Char | Chuẩn Odoo | - | - | - | compute `_compute_products_availability` | - | stock:525 | - |
| - | `products_availability_state` | Selection | Chuẩn Odoo | - | - | - | compute `_compute_products_availability` | `available` = Available; `expected` = Expected; `late` = Late | stock:528 | - |
| - | `show_set_qty_button` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_qty_button` | - | stock:533 | - |
| - | `show_clear_qty_button` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_qty_button` | - | stock:534 | - |
| Properties | `picking_properties` | Properties | Chuẩn Odoo | - | - | - | - | - | stock:536 | - |
| - | `country_code` | Char | Chuẩn Odoo | - | - | - | related `company_id.account_fiscal_country_id.code` | - | stock_account:12 | - |
| - | `material_requisition_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | material.requisition | xb_material_requisition:6 | - |
| Return Reasons | `return_reason_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_return_reason_ids` (lưu) | product.return.reason | xb_product_return_reason_stock:7 | - |
| Equipments | `equipment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_equipments` | maintenance.equipment | xb_stock_equipment:7 | - |
| Equipments Count | `equipments_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_equipments` | - | xb_stock_equipment:11 | - |
| Purchase Requisition | `custom_requisition_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | material.purchase.requisition | material_purchase_requisitions:8 | - |
| Purchase Orders | `purchase_id` | Many2one | Chuẩn Odoo | - | True | - | related `move_ids.purchase_line_id.order_id` | purchase.order | purchase_stock:11 | - |
| Account Move Lines | `account_move_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.move.line | xb_stock_account_moves_link:7 | - |
| Journal Entries | `account_move_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.move | xb_stock_account_moves_link:10 | - |
| Journal Entries Count | `account_moves_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_account_moves_count` | - | xb_stock_account_moves_link:13 | - |
| Sales Order | `sale_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_sale_id` (lưu) | sale.order | sale_stock:94 | - |
| - | `display_manufacturer` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_manufacturer` | - | xb_product_manufacturer:9 | - |
| Waste Material | `waste_management_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | construction.waste.management | construction_waste_management:8 | - |
| Job Order | `custom_task_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | project.task | construction_waste_management:14 | - |
| - | `display_secondary_uom` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_secondary_uom` | - | gt_secondary_uom:9 | - |
| Project | `project_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_project_id` (lưu) | project.project | job_order_material_consumption:10 | xb_job_costing_management |
| Job Order | `task_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | job_order_material_consumption:16 | - |
| Customs Declaration Required | `custom_dec_required` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_custom_dec_required` (lưu) | - | xb_foreign_trade:7 | - |
| Destination Warehouse | `dest_warehouse_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.warehouse | xb_stock_inter_transfer:14 | - |
| Is Inter Transfer | `is_inter_transfer` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_inter_transfer` | - | xb_stock_inter_transfer:15 | - |
| - | `domain_dest_wh` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_domain_dest_wh` | - | xb_stock_inter_transfer:16 | - |
| Related Picking Count | `related_picking_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_related_picking_count` | - | xb_stock_inter_transfer:17 | - |
| Invoices | `invoice_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | account.move | xb_stock_picking_invoice:9 | - |
| - | `invoice_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_invoice_count` | - | xb_stock_picking_invoice:12 | - |
| Customs Clearance Import Request | `custom_declaration_import_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | compute `_compute_custom_declaration_import_ids` | custom.declaration.import | xb_foreign_trade_import:7 | - |
| # of Customs Clearance Import Request | `custom_dec_import_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_custom_dec_import_count` | - | xb_foreign_trade_import:14 | - |
| - | `material_delivery_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_material_delivery_count` | - | xb_material_delivery:9 | - |
| - | `is_asset_allocation` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_asset_allocation` | - | xb_stock_asset:9 | - |
| - | `is_transit_transfer` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_transit_transfer` | - | deltatech_picking_transit:12 | - |
| - | `sub_location_existent` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_sub_location_existent` | - | deltatech_picking_transit:13 | - |
| - | `second_transfer_created` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | deltatech_picking_transit:14 | - |
| - | `source_transfer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.picking | deltatech_picking_transit:18 | - |
| - | `destination_transfer_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.picking | deltatech_picking_transit:20 | - |
| Source Transfers | `source_transfer_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | stock.picking | deltatech_picking_transit:21 | - |
| - | `can_assign_equipment` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_assign_equipment` (lưu) | - | xb_stock_asset_equipment:7 | - |
| IPC | `ipc_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | construction.ipc | xb_job_costing_management:16 | - |
| Returned IPC | `return_ipc_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | construction.ipc | xb_job_costing_management:17 | - |
| IPC Description | `ipc_description` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_job_costing_management:18 | - |
| - | `is_subcontract_ref` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_is_subcontract_ref` | - | xb_job_costing_management:20 | - |
| Forced Effective Date | `date_backdating` | Datetime | Tùy chỉnh Xboss | - | - | - | compute `_compute_date_backdating` (lưu) | - | stock_move_backdating:11 | - |
| Vendor Inbound Bills | `vendor_inbound_bill_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | vendor.inbound.bill | xb_purchase_vendor_bill_ocr:8 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_moves_count` | compute | - | xb_stock_account_moves_link |
| `can_assign_equipment` | compute | ['picking_type_id', 'move_line_ids.lot_id'] | xb_stock_asset_equipment |
| `company_id` | related | picking_type_id.company_id | - |
| `company_id` | action_context | allowed_company_ids[0] | stock action_picking_tree_all |
| `company_id` | action_context | allowed_company_ids[0] | stock action_picking_tree_incoming |
| `company_id` | action_context | allowed_company_ids[0] | stock action_picking_tree_outgoing |
| `company_id` | action_context | allowed_company_ids[0] | stock action_picking_tree_internal |
| `company_id` | action_context | allowed_company_ids[0] | xb_stock_asset action_picking_tree_asset_allocation |
| `country_code` | related | company_id.account_fiscal_country_id.code | - |
| `create_second_transfer_automatically` | related | picking_type_id.auto_second_transfer | - |
| `custom_dec_import_count` | compute | - | xb_foreign_trade_import |
| `custom_dec_required` | compute | ['location_dest_id.is_custom_clearance'] | xb_foreign_trade |
| `custom_declaration_import_ids` | compute | ['move_ids.custom_declaration_import_line_id'] | xb_foreign_trade_import |
| `date` | field_default | fields.Datetime.now | stock |
| `date_backdating` | compute | ['move_line_ids.date_backdating'] | stock_move_backdating |
| `date_deadline` | compute | ['move_ids.date_deadline', 'move_type'] | stock |
| `delay_alert_date` | compute | ['move_ids.delay_alert_date'] | stock |
| `dest_warehouse_id` | onchange | ['picking_type_id', 'partner_id'] | xb_stock_inter_transfer _onchange_picking_type |
| `display_manufacturer` | compute | ['move_ids_without_package', 'move_ids_without_package.product_id'] | xb_product_manufacturer |
| `display_secondary_uom` | compute | ['move_ids_without_package', 'move_ids_without_package.product_id'] | gt_secondary_uom |
| `domain_dest_wh` | compute | ['picking_type_id', 'company_id'] | xb_stock_inter_transfer |
| `equipment_ids` | compute | - | xb_stock_equipment |
| `equipments_count` | compute | - | xb_stock_equipment |
| `group_id` | related | move_ids.group_id | - |
| `has_deadline_issue` | field_default | - | stock |
| `has_deadline_issue` | compute | ['date_deadline', 'scheduled_date'] | stock |
| `has_packages` | compute | - | stock |
| `has_scrap_move` | compute | - | stock |
| `has_tracking` | compute | - | stock |
| `hide_picking_type` | compute | ['state'] | stock |
| `invoice_count` | compute | ['invoice_ids'] | xb_stock_picking_invoice |
| `is_asset_allocation` | compute | ['picking_type_id'] | xb_stock_asset |
| `is_inter_transfer` | compute | ['picking_type_id'] | xb_stock_inter_transfer |
| `is_locked` | field_default | True | stock |
| `is_signed` | compute | ['signature'] | stock |
| `is_subcontract_ref` | compute | ['purchase_id'] | xb_job_costing_management |
| `is_transit_transfer` | onchange | ['picking_type_id'] | deltatech_picking_transit _compute_is_transit_transfer |
| `is_transit_transfer` | compute | - | deltatech_picking_transit |
| `json_popover` | compute | - | stock |
| `location_dest_id` | button_context | location_dest_id | stock action_picking_move_tree |
| `location_dest_id` | compute | ['picking_type_id', 'partner_id', 'dest_warehouse_id'] | xb_stock_inter_transfer |
| `location_id` | button_context | location_id | stock action_picking_move_tree |
| `location_id` | compute | ['picking_type_id', 'partner_id', 'dest_warehouse_id'] | xb_stock_inter_transfer |
| `lot_id` | related | move_line_ids.lot_id | - |
| `material_delivery_count` | compute | - | xb_material_delivery |
| `move_line_exist` | compute | - | stock |
| `move_type` | field_default | direct | stock |
| `name` | field_default | / | stock |
| `name` | create_override | - | stock |
| `partner_id` | onchange | ['picking_type_id', 'location_id'] | xb_stock_inter_transfer _onchange_default_partner_by_internal |
| `picking_id` | button_context | id | stock action_picking_move_tree |
| `picking_ids` | button_context | [id] | stock action_view_reception_report |
| `picking_type_code` | related | picking_type_id.code | - |
| `picking_type_entire_packs` | related | picking_type_id.show_entire_packs | - |
| `picking_type_id` | field_default | _default_picking_type_id | stock |
| `picking_type_id` | action_context | active_id | stock action_picking_form |
| `picking_type_id` | action_context | active_id | xb_stock_barcode stock_picking_kanban_action |
| `picking_type_id` | button_context | picking_type_id | stock action_picking_move_tree |
| `priority` | field_default | 0 | stock |
| `product_id` | related | move_ids.product_id | - |
| `products_availability` | compute | ['state', 'picking_type_code', 'scheduled_date', 'move_ids', 'move_ids.forecast_availability', 'move_ids.forecast_expected_date'] | stock |
| `products_availability_state` | compute | ['state', 'picking_type_code', 'scheduled_date', 'move_ids', 'move_ids.forecast_availability', 'move_ids.forecast_expected_date'] | stock |
| `project_id` | compute | ['sale_id.contract_project_id'] | xb_job_costing_management |
| `purchase_id` | related | move_ids.purchase_line_id.order_id | - |
| `related_picking_count` | compute | - | xb_stock_inter_transfer |
| `return_count` | compute | ['return_ids'] | stock |
| `return_reason_ids` | compute | ['move_ids', 'move_ids.return_reason_id'] | xb_product_return_reason_stock |
| `sale_id` | compute | ['group_id'] | sale_stock |
| `scheduled_date` | field_default | fields.Datetime.now | stock |
| `scheduled_date` | create_override | - | stock |
| `scheduled_date` | compute | ['move_ids.state', 'move_ids.date', 'move_type'] | stock |
| `second_transfer_created` | field_default | - | deltatech_picking_transit |
| `show_allocation` | compute | ['state', 'move_ids', 'picking_type_id'] | stock |
| `show_check_availability` | compute | ['state', 'move_ids.product_uom_qty', 'picking_type_code'] | stock |
| `show_clear_qty_button` | compute | - | stock |
| `show_lots_text` | compute | ['move_line_ids', 'picking_type_id.use_create_lots', 'picking_type_id.use_existing_lots', 'state'] | stock |
| `show_operations` | related | picking_type_id.show_operations | - |
| `show_reserved` | related | picking_type_id.show_reserved | - |
| `show_set_qty_button` | compute | - | stock |
| `state` | compute | ['move_type', 'move_ids.state', 'move_ids.picking_id'] | stock |
| `sub_location_existent` | compute | - | deltatech_picking_transit |
| `use_create_lots` | related | picking_type_id.use_create_lots | - |
| `use_existing_lots` | related | picking_type_id.use_existing_lots | - |
| `user_id` | field_default | lambda self: self.env.user | stock |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_picking_type` | picking_type_id, partner_id | dest_warehouse_id | xb_stock_inter_transfer/models/stock_picking.py:53 |
| `_onchange_locations` | location_id, location_dest_id | - | stock/models/stock_picking.py:828 |
| `_onchange_default_partner_by_internal` | picking_type_id, location_id | partner_id | xb_stock_inter_transfer/models/stock_picking.py:60 |
| `_compute_is_transit_transfer` | picking_type_id | is_transit_transfer | deltatech_picking_transit/models/stock_picking.py:158 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `return_count` | `_compute_return_count` | Không | return_ids | stock/models/stock_picking.py:767 |
| `state` | `_compute_state` | Có | move_type, move_ids.state, move_ids.picking_id | stock/models/stock_picking.py:627 |
| `scheduled_date` | `_compute_scheduled_date` | Có | move_ids.state, move_ids.date, move_type | stock/models/stock_picking.py:676 |
| `date_deadline` | `_compute_date_deadline` | Có | move_ids.date_deadline, move_type | stock/models/stock_picking.py:687 |
| `has_deadline_issue` | `_compute_has_deadline_issue` | Có | date_deadline, scheduled_date | stock/models/stock_picking.py:555 |
| `delay_alert_date` | `_compute_delay_alert_date` | Không | move_ids.delay_alert_date | stock/models/stock_picking.py:565 |
| `json_popover` | `_compute_json_popover` | Không | - | stock/models/stock_picking.py:611 |
| `location_id` | `_compute_location_id` | Có | picking_type_id, partner_id, dest_warehouse_id | xb_stock_inter_transfer/models/stock_picking.py:67 |
| `location_dest_id` | `_compute_location_id` | Có | picking_type_id, partner_id, dest_warehouse_id | xb_stock_inter_transfer/models/stock_picking.py:67 |
| `has_scrap_move` | `_has_scrap_move` | Không | - | stock/models/stock_picking.py:700 |
| `hide_picking_type` | `_compute_hide_picking_type` | Không | state | stock/models/stock_picking.py:560 |
| `move_line_exist` | `_compute_move_line_exist` | Không | - | stock/models/stock_picking.py:705 |
| `has_packages` | `_compute_has_packages` | Không | - | stock/models/stock_picking.py:709 |
| `show_check_availability` | `_compute_show_check_availability` | Không | state, move_ids.product_uom_qty, picking_type_code | stock/models/stock_picking.py:717 |
| `show_allocation` | `_compute_show_allocation` | Không | state, move_ids, picking_type_id | stock/models/stock_picking.py:735 |
| `is_signed` | `_compute_is_signed` | Không | signature | stock/models/stock_picking.py:572 |
| `show_lots_text` | `_compute_show_lots_text` | Không | move_line_ids, picking_type_id.use_create_lots, picking_type_id.use_existing_lots, state | stock/models/stock_picking.py:600 |
| `has_tracking` | `_compute_has_tracking` | Không | - | stock/models/stock_picking.py:550 |
| `products_availability` | `_compute_products_availability` | Không | state, picking_type_code, scheduled_date, move_ids, move_ids.forecast_availability, move_ids.forecast_expected_date | stock/models/stock_picking.py:577 |
| `products_availability_state` | `_compute_products_availability` | Không | state, picking_type_code, scheduled_date, move_ids, move_ids.forecast_availability, move_ids.forecast_expected_date | stock/models/stock_picking.py:577 |
| `show_set_qty_button` | `_compute_show_qty_button` | Không | - | stock/models/stock_picking.py:546 |
| `show_clear_qty_button` | `_compute_show_qty_button` | Không | - | stock/models/stock_picking.py:546 |
| `return_reason_ids` | `_compute_return_reason_ids` | Có | move_ids, move_ids.return_reason_id | xb_product_return_reason_stock/models/stock_picking.py:11 |
| `equipment_ids` | `_compute_equipments` | Không | - | xb_stock_equipment/models/stock_picking.py:15 |
| `equipments_count` | `_compute_equipments` | Không | - | xb_stock_equipment/models/stock_picking.py:15 |
| `account_moves_count` | `_compute_account_moves_count` | Không | - | xb_stock_account_moves_link/models/stock_picking.py:16 |
| `sale_id` | `_compute_sale_id` | Có | group_id | sale_stock/models/stock.py:97 |
| `display_manufacturer` | `_compute_display_manufacturer` | Không | move_ids_without_package, move_ids_without_package.product_id | xb_product_manufacturer/models/stock.py:12 |
| `display_secondary_uom` | `_compute_display_secondary_uom` | Không | move_ids_without_package, move_ids_without_package.product_id | gt_secondary_uom/models/stock.py:12 |
| `project_id` | `_compute_project_id` | Có | sale_id.contract_project_id | xb_job_costing_management/models/stock_picking.py:35 |
| `custom_dec_required` | `_compute_custom_dec_required` | Có | location_dest_id.is_custom_clearance | xb_foreign_trade/models/stock_picking.py:14 |
| `is_inter_transfer` | `_compute_is_inter_transfer` | Không | picking_type_id | xb_stock_inter_transfer/models/stock_picking.py:45 |
| `domain_dest_wh` | `_compute_domain_dest_wh` | Không | picking_type_id, company_id | xb_stock_inter_transfer/models/stock_picking.py:32 |
| `related_picking_count` | `_compute_related_picking_count` | Không | - | xb_stock_inter_transfer/models/stock_picking.py:19 |
| `invoice_count` | `_compute_invoice_count` | Không | invoice_ids | xb_stock_picking_invoice/models/stock_picking.py:15 |
| `custom_declaration_import_ids` | `_compute_custom_declaration_import_ids` | Không | move_ids.custom_declaration_import_line_id | xb_foreign_trade_import/models/stock_picking.py:37 |
| `custom_dec_import_count` | `_compute_custom_dec_import_count` | Không | - | xb_foreign_trade_import/models/stock_picking.py:20 |
| `material_delivery_count` | `_compute_material_delivery_count` | Không | - | xb_material_delivery/models/stock_picking.py:12 |
| `is_asset_allocation` | `_compute_is_asset_allocation` | Không | picking_type_id | xb_stock_asset/models/stock_picking.py:13 |
| `is_transit_transfer` | `_compute_is_transit_transfer` | Không | - | deltatech_picking_transit/models/stock_picking.py:158 |
| `sub_location_existent` | `_compute_sub_location_existent` | Không | - | deltatech_picking_transit/models/stock_picking.py:133 |
| `can_assign_equipment` | `_compute_can_assign_equipment` | Có | picking_type_id, move_line_ids.lot_id | xb_stock_asset_equipment/models/stock_picking.py:11 |
| `is_subcontract_ref` | `_compute_is_subcontract_ref` | Không | purchase_id | xb_job_costing_management/models/stock_picking.py:30 |
| `date_backdating` | `_compute_date_backdating` | Có | move_line_ids.date_backdating | stock_move_backdating/models/stock_picking.py:20 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_constrains_location_diff_warehouse` | location_id, location_dest_id, company_id | Your company was config disallow "Transfer goods directly" ! | xb_stock_inter_transfer/models/stock_picking.py:109 |
| SQL `name_uniq` | unique(name, company_id) | Reference must be unique per company! | stock/models/stock_picking.py:382 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Unreserve | `do_unreserve` | object | - | - | - | stock |
| Check Availability | `action_assign` | object | - | - | - | stock |
| Mark as Todo | `action_confirm` | object | state != 'draft' | base.group_user | - | stock |
| Check Availability | `action_assign` | object | not show_check_availability | base.group_user | - | stock |
| Validate | `button_validate` | object | state in ('draft', 'confirmed', 'done', 'cancel') | stock.group_stock_user | - | stock |
| Validate | `button_validate` | object | state in ('waiting', 'assigned', 'done', 'cancel') | stock.group_stock_user | - | stock |
| Print | `do_print_picking` | object | state != 'assigned' | stock.group_stock_user | - | stock |
| Print Labels | `action_open_label_type` | object | - | - | - | stock |
| Print | `%(action_report_delivery)d` | action | state != 'done' | base.group_user | - | stock |
| Return | `%(act_stock_return_picking)d` | action | state != 'done' | base.group_user | - | stock |
| Cancel | `action_cancel` | object | state not in ('assigned', 'confirmed', 'draft', 'waiting') | base.group_user | Are you sure you want to cancel this transfer? | stock |
| - | `action_see_returns` | object | return_count == 0 | - | - | stock |
| Scraps | `action_see_move_scrap` | object | not has_scrap_move | - | - | stock |
| Packages | `action_see_packages` | object | not has_packages | - | - | stock |
| - | `%(action_stock_report)d` | action | state != 'done' or not has_tracking | stock.group_production_lot | - | stock |
| - | `action_view_reception_report` | object | not show_allocation | stock.group_reception_report | - | stock |
| - | `action_picking_move_tree` | object | (is_locked or state == 'done') or state == 'done' and is_locked | base.group_no_one | - | stock |
| - | `action_detailed_operations` | object | - | - | - | stock |
| - | `action_assign_serial` | object | not display_assign_serial | - | - | stock |
| - | `action_product_forecast_report` | object | quantity == 0 and forecast_availability <= 0 or (parent.picking_type_code == 'outgoing' and state != 'draft') | - | - | stock |
| - | `action_product_forecast_report` | object | quantity > 0 or forecast_availability > 0 or (parent.picking_type_code == 'outgoing' and state != 'draft') | - | - | stock |
| Put in Pack | `action_put_in_pack` | object | state in ('draft', 'done', 'cancel') | stock.group_tracking_lot | - | stock |
| - | `action_view_stock_valuation_layers` | object | state != 'done' | base.group_no_one | - | stock_account |
| - | `action_view_equipments` | object | equipments_count == 0 | maintenance.group_equipment_manager | - | xb_stock_equipment |
| Journal Entries | `action_view_account_moves` | object | - | account.group_account_user | - | xb_stock_account_moves_link |
| - | `action_open_related_transfer` | object | related_picking_count <= 0 | - | - | xb_stock_inter_transfer |
| - | `action_view_invoices` | object | invoice_count == 0 | - | - | xb_stock_picking_invoice |
| Print | `action_print_union_report` | object | picking_type_code != 'incoming' or not is_locked | - | - | cc1_stock_report |
| Print | `action_print_union_report` | object | picking_type_code != 'outgoing' or not is_locked | - | - | cc1_stock_report |
| Create Customs Clearance Request | `%(action_picking_custom_dec_import_po_create)d` | action | custom_dec_import_count or not custom_dec_required or state not in ('assigned','done') or not purchase_id | xb_foreign_trade.group_foreign_trade_user | - | xb_foreign_trade_import |
| - | `%(action_custom_declaration_import_picking)d` | action | not custom_dec_import_count | xb_foreign_trade.group_foreign_trade_user,stock.group_stock_user | - | xb_foreign_trade_import |
| - | `action_view_material_deliveries` | object | material_delivery_count == 0 | xb_material_delivery.group_material_delivery_user | - | xb_material_delivery |
| - | `update_analytic_distribution` | object | state in ['done', 'cancel'] | analytic.group_analytic_accounting | - | xb_stock_analytic |
| Assets | `action_view_account_assets` | object | not is_asset_allocation | xb_account_asset.group_asset_manager | - | xb_stock_asset |
| Create Transfer | `open_transfer_wizard` | object | - | - | - | deltatech_picking_transit |
| Reassign Location | `reassign_location` | object | not sub_location_existent | - | - | deltatech_picking_transit |
| Create Transfer | `open_transfer_wizard` | object | not is_transit_transfer or create_second_transfer_automatically or second_transfer_created or state != 'done' | - | - | deltatech_picking_transit |
| Fill Actual Movement Date | `%(action_view_fill_backdating)d` | action | state not in ('assigned','partially_available') | - | - | stock_move_backdating |
| Fill Actual Movement Date | `%(action_view_fill_backdating)d` | action | state not in ('assigned','partially_available') | - | - | stock_move_backdating |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `button_validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1134 | Không | - | - | - | - | - | - | mở ir.actions.client; gọi _get_autoprint_report_actions,_pre_action_done_hook,_sanity_check |
| 2 | stock_picking_auto_create_lot | Tùy chỉnh Xboss | models/stock_picking.py:30 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn; gọi _set_auto_lot |
| 3 | stock_analytic | Tùy chỉnh Xboss | models/stock_picking.py:10 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |
| 4 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_picking.py:117 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |
| 5 | xb_stock_asset | Tùy chỉnh Xboss | models/stock_picking.py:26 | Có | 1/0 | - | - | - | - | Source Location or Destination Location of the transfer with this operation type must be configured in Location Type 'Asset Allocation'.; No quantity available in stock with Lots/Serial Numbers '%s'!; | ghi đè chuẩn |
| 6 | deltatech_picking_transit | Tùy chỉnh Xboss | models/stock_picking.py:180 | Có | 1/0 | - | - | - | - | You must set a partner before validating the picking when you are using 2 step picking with auto create on the second transfer.; No warehouse found for partner %s; No 2 step reception found for wareho | ghi đè chuẩn; gọi _get_transit_lot_names |
| 7 | xb_job_costing_management | Tùy chỉnh Xboss | models/stock_picking.py:78 | Có | 0/3 | - | - | - | 1 | - | ghi đè chuẩn |
| 8 | hotfix_xb_job_costing_management_5 | Tùy chỉnh Xboss | models/stock_picking.py:38 | Có | 0/3 | - | - | - | 1 | - | ghi đè chuẩn |
| 9 | xb_stock_account_specific_identification | Tùy chỉnh Xboss | models/stock_picking.py:8 | Có | 0/2 | - | - | - | - | Tracking by a lot/serial number must be applied for product '%s' with specific identification costing method! | ghi đè chuẩn |
| 10 | xb_purchase_warning_date | Tùy chỉnh Xboss | models/stock_picking.py:11 | Có | 0/2 | - | - | - | - | Please fill 'Actual Movement Date' before validating. Use the 'Fill Actual Movement Date' button to set the delivery date. | ghi đè chuẩn |
| 11 | xb_sale_warning_date | Tùy chỉnh Xboss | models/stock_picking.py:10 | Có | 0/2 | - | - | - | - | Please fill 'Actual Movement Date' before validating. Use the 'Fill Actual Movement Date' button to set the delivery date. | ghi đè chuẩn |

### `_action_done`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:978 | Không | - | date_done, owner_id, priority, restrict_partner_id | - | - | - | - | gọi _send_confirmation_email,write |
| 2 | stock_picking_auto_create_lot | Tùy chỉnh Xboss | models/stock_picking.py:26 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn; gọi _set_auto_lot |
| 3 | xb_material_requisition | Tùy chỉnh Xboss | models/stock_picking.py:8 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; message_post |
| 4 | sale_stock | Chuẩn Odoo | models/stock.py:113 | Có | 0/4 | - | tạo sale.order.line | - | - | - | - |
| 5 | stock_move_backdating | Tùy chỉnh Xboss | models/stock_picking.py:48 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn |
| 6 | hotfix_stock_move_backdating_02 | Tùy chỉnh Xboss | models/stock_picking.py:7 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn |

### `_set_auto_lot`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_picking_auto_create_lot | Tùy chỉnh Xboss | models/stock_picking.py:10 | Không | - | - | - | - | - | - | - |
| 2 | xb_purchase_sale_stock_auto_create_lot | Tùy chỉnh Xboss | models/stock_picking.py:7 | Có | 4/0 | lot_name | - | - | - | - | - |
| 3 | xb_purchase_receipt_lot | Tùy chỉnh Xboss | models/stock_picking.py:48 | Có | 2/0 | - | - | - | - | - | - |
| 4 | xb_trading_out_lot_restriction | Tùy chỉnh Xboss | models/stock_picking.py:7 | Có | 0/5 | lot_name | - | - | - | - | - |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:926 | Không | - | - | - | - | - | - | - |
| 2 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_picking.py:86 | Có | 1/0 | - | - | - | 1 | You must input Destination Warehouse ! | ghi đè chuẩn |
| 3 | xb_purchase_sale_stock_auto_create_lot | Tùy chỉnh Xboss | models/stock_picking.py:59 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_compute_analytic_distribution`
Decorator: `api.depends('project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_analytic | Tùy chỉnh Xboss | models/stock_picking.py:21 | Có | 1/2 | - | - | - | - | - | - |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | models/stock_picking.py:13 | Có | 0/0 | - | - | - | - | - | - |

### `_compute_location_id`
Decorator: `api.depends('dest_warehouse_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:743 | Không | - | location_dest_id, location_id | - | - | - | - | - |
| 2 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_picking.py:67 | Có | 0/1 | location_dest_id | - | - | 1 | - | ghi đè chuẩn |

### `_create_backorder`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1294 | Không | - | picked, picking_id | - | - | - | - | message_post |
| 2 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_picking.py:114 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_log_less_quantities_than_expected`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1416 | Không | - | - | - | - | - | - | gọi _less_quantities_than_expected_add_documents,_log_activity,_log_activity_get_documents |
| 2 | sale_stock | Chuẩn Odoo | models/stock.py:147 | Có | 4/0 | - | - | - | 1 | - | gọi _log_activity |

### `_onchange_picking_type`
Decorator: `api.onchange('picking_type_id', 'partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:799 | Không | - | partner_id | - | - | - | - | - |
| 2 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_picking.py:53 | Có | 0/2 | dest_warehouse_id | - | - | - | - | ghi đè chuẩn |

### `_pre_action_done_hook`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1196 | Không | - | - | - | - | - | - | gọi _check_backorder,_should_show_transfers |
| 2 | xb_material_delivery | Tùy chỉnh Xboss | models/stock_picking.py:27 | Có | 2/0 | - | - | - | 1 | Some site deliveries of this receipt are not settled yet: %s. Validate the receipt once the supplier has answered (and discrepancies are closed), or cancel these deliveries. | ghi đè chuẩn |

### `schedule_activity_for_material_requisition`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/stock_picking.py:41 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_job_costing_management_5 | Tùy chỉnh Xboss | models/stock_picking.py:8 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_action_generate_backorder_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1233 | Không | - | - | - | - | - | - | ref stock.view_backorder_confirmation; mở stock.backorder.confirmation |

### `_add_product`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_barcode | Tùy chỉnh Xboss | models/stock_picking.py:197 | Không | - | move_line_ids_without_package, state | - | - | - | - | gọi _prepare_stock_move_line_vals |

### `_attach_sign`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1639 | Không | - | - | - | - | - | - | message_post |

### `_auto_init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/stock.py:101 | Có | 1/0 | - | - | - | - | - | - |

### `_autoconfirm_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1266 | Không | - | - | - | - | - | - | - |

### `_backdating_update_picking_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_move_backdating | Tùy chỉnh Xboss | models/stock_picking.py:31 | Không | - | date_done | - | - | - | - | - |

### `_backdating_update_stock_valuation_layers_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_move_backdating | Tùy chỉnh Xboss | models/stock_picking.py:41 | Không | - | - | - | - | - | - | - |

### `_check_backorder`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1251 | Không | - | - | - | - | - | - | - |

### `_check_destinations`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1477 | Không | - | - | tạo stock.package.destination | - | - | - | ref stock.stock_package_destination_form_view; mở stock.package.destination |

### `_check_entire_pack`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1024 | Không | - | location_dest_id, result_package_id | tạo stock.package_level | - | - | - | - |

### `_check_move_lines_map_quant_package`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1015 | Không | - | - | - | - | - | - | - |

### `_compute_account_moves_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_account_moves_link | Tùy chỉnh Xboss | models/stock_picking.py:16 | Không | - | account_moves_count | - | - | - | - | - |

### `_compute_can_assign_equipment`
Decorator: `api.depends('picking_type_id', 'move_line_ids.lot_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_asset_equipment | Tùy chỉnh Xboss | models/stock_picking.py:11 | Không | - | can_assign_equipment | - | - | 1 | - | - |

### `_compute_custom_dec_import_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade_import | Tùy chỉnh Xboss | models/stock_picking.py:20 | Không | - | custom_dec_import_count | - | 1 | - | - | - |

### `_compute_custom_dec_required`
Decorator: `api.depends('location_dest_id.is_custom_clearance')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_picking.py:14 | Không | - | custom_dec_required | - | - | - | - | - |

### `_compute_custom_declaration_import_ids`
Decorator: `api.depends('move_ids.custom_declaration_import_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade_import | Tùy chỉnh Xboss | models/stock_picking.py:37 | Không | - | custom_declaration_import_ids | - | - | - | - | - |

### `_compute_date_backdating`
Decorator: `api.depends('move_line_ids.date_backdating')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_move_backdating | Tùy chỉnh Xboss | models/stock_picking.py:20 | Không | - | date_backdating | - | - | - | - | - |

### `_compute_date_deadline`
Decorator: `api.depends('move_ids.date_deadline', 'move_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:687 | Không | - | date_deadline | - | - | - | - | - |

### `_compute_delay_alert_date`
Decorator: `api.depends('move_ids.delay_alert_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:565 | Không | - | delay_alert_date | - | - | - | - | - |

### `_compute_display_manufacturer`
Decorator: `api.depends('move_ids_without_package', 'move_ids_without_package.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_manufacturer | Tùy chỉnh Xboss | models/stock.py:12 | Không | - | display_manufacturer | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('ipc_description')`, `api.depends_context('show_ipc_description')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management_foreign_trade | Tùy chỉnh Xboss | models/stock_picking.py:8 | Có | 0/2 | - | - | - | - | - | - |

### `_compute_display_secondary_uom`
Decorator: `api.depends('move_ids_without_package', 'move_ids_without_package.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | gt_secondary_uom | Tùy chỉnh Xboss | models/stock.py:12 | Không | - | display_secondary_uom | - | - | - | - | - |

### `_compute_domain_dest_wh`
Decorator: `api.depends('picking_type_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_picking.py:32 | Không | - | domain_dest_wh | - | - | - | - | gọi _get_dest_warehouse_domain |

### `_compute_equipments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_equipment | Tùy chỉnh Xboss | models/stock_picking.py:15 | Không | - | equipment_ids, equipments_count | - | - | - | - | - |

### `_compute_has_deadline_issue`
Decorator: `api.depends('date_deadline', 'scheduled_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:555 | Không | - | has_deadline_issue | - | - | - | - | - |

### `_compute_has_packages`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:709 | Không | - | has_packages | - | - | - | - | - |

### `_compute_has_tracking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:550 | Không | - | has_tracking | - | - | - | - | - |

### `_compute_hide_picking_type`
Decorator: `api.depends('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:560 | Không | - | hide_picking_type | - | - | - | - | - |

### `_compute_invoice_count`
Decorator: `api.depends('invoice_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_picking_invoice | Tùy chỉnh Xboss | models/stock_picking.py:15 | Không | - | invoice_count | - | - | - | - | - |

### `_compute_is_asset_allocation`
Decorator: `api.depends('picking_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_asset | Tùy chỉnh Xboss | models/stock_picking.py:13 | Không | - | is_asset_allocation | - | - | - | - | - |

### `_compute_is_inter_transfer`
Decorator: `api.depends('picking_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_picking.py:45 | Không | - | is_inter_transfer | - | - | - | - | - |

### `_compute_is_signed`
Decorator: `api.depends('signature')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:572 | Không | - | is_signed | - | - | - | - | - |

### `_compute_is_subcontract_ref`
Decorator: `api.depends('purchase_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/stock_picking.py:30 | Không | - | is_subcontract_ref | - | - | - | - | - |

### `_compute_is_transit_transfer`
Decorator: `api.onchange('picking_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deltatech_picking_transit | Tùy chỉnh Xboss | models/stock_picking.py:158 | Không | - | is_transit_transfer | - | - | - | - | gọi action_toggle_is_locked |

### `_compute_json_popover`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:611 | Không | - | json_popover | - | - | - | - | - |

### `_compute_material_delivery_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_material_delivery | Tùy chỉnh Xboss | models/stock_picking.py:12 | Không | - | material_delivery_count | - | - | - | - | - |

### `_compute_move_line_exist`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:705 | Không | - | move_line_exist | - | - | - | - | - |

### `_compute_products_availability`
Decorator: `api.depends('state', 'picking_type_code', 'scheduled_date', 'move_ids', 'move_ids.forecast_availability', 'move_ids.forecast_expected_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:577 | Không | - | products_availability, products_availability_state | - | - | - | - | - |

### `_compute_project_id`
Decorator: `api.depends('sale_id.contract_project_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/stock_picking.py:35 | Không | - | project_id | - | - | - | - | - |

### `_compute_related_picking_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_picking.py:19 | Không | - | related_picking_count | - | - | - | - | gọi _get_related_picking |

### `_compute_return_count`
Decorator: `api.depends('return_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:767 | Không | - | return_count | - | - | - | - | - |

### `_compute_return_reason_ids`
Decorator: `api.depends('move_ids', 'move_ids.return_reason_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_return_reason_stock | Tùy chỉnh Xboss | models/stock_picking.py:11 | Không | - | return_reason_ids | - | - | - | - | - |

### `_compute_sale_id`
Decorator: `api.depends('group_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_stock | Chuẩn Odoo | models/stock.py:97 | Không | - | sale_id | - | - | - | - | - |

### `_compute_scheduled_date`
Decorator: `api.depends('move_ids.state', 'move_ids.date', 'move_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:676 | Không | - | scheduled_date | - | - | - | - | - |

### `_compute_show_allocation`
Decorator: `api.depends('state', 'move_ids', 'picking_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:735 | Không | - | show_allocation | - | - | - | - | - |

### `_compute_show_check_availability`
Decorator: `api.depends('state', 'move_ids.product_uom_qty', 'picking_type_code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:717 | Không | - | show_check_availability | - | - | - | - | - |

### `_compute_show_lots_text`
Decorator: `api.depends('move_line_ids', 'picking_type_id.use_create_lots', 'picking_type_id.use_existing_lots', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:600 | Không | - | show_lots_text | - | - | - | - | - |

### `_compute_show_qty_button`
Decorator: `api.depends()`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:546 | Không | - | show_clear_qty_button, show_set_qty_button | - | - | - | - | - |

### `_compute_state`
Decorator: `api.depends('move_type', 'move_ids.state', 'move_ids.picking_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:627 | Không | - | state, all_cancel, all_cancel_done, all_done_are_scrapped, any_cancel_and_not_scrapped, any_draft | - | - | - | - | - |

### `_compute_sub_location_existent`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deltatech_picking_transit | Tùy chỉnh Xboss | models/stock_picking.py:133 | Không | - | sub_location_existent | - | - | 1 | - | - |

### `_constrains_location_diff_warehouse`
Decorator: `api.constrains('location_id', 'location_dest_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_picking.py:109 | Không | - | - | - | - | - | Your company was config disallow "Transfer goods directly" ! | - |

### `_create_backorder_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1285 | Không | - | - | - | - | - | - | gọi copy |

### `_default_picking_type_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:388 | Không | - | - | - | - | - | - | - |

### `_generate_po_lot_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_receipt_lot | Tùy chỉnh Xboss | models/stock_picking.py:7 | Không | - | - | - | - | - | - | - |

### `_get_autoprint_report_actions`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1674 | Không | - | - | tạo product.label.layout; tạo lot.label.layout | - | - | - | ref stock.action_report_delivery,stock.return_label_report,stock.stock_reception_report_action,stock.action_report_picking_packages,stock.label_picking |

### `_get_department_analytic_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/stock_picking.py:9 | Có | 0/0 | - | - | - | - | - | - |

### `_get_dest_warehouse_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_picking.py:36 | Không | - | - | - | - | - | - | - |

### `_get_entire_pack_location_dest`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1018 | Không | - | - | - | - | - | - | - |

### `_get_impacted_pickings`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1451 | Không | - | - | - | - | - | - | - |

### `_get_invoice_commercial_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_picking_invoice | Tùy chỉnh Xboss | models/stock_picking.py:19 | Không | - | - | - | - | - | - | - |

### `_get_lot_move_lines_for_sanity_check`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1062 | Không | - | - | - | - | - | - | - |

### `_get_moves_to_backorder`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1281 | Không | - | - | - | - | - | - | - |

### `_get_related_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_picking.py:24 | Không | - | - | - | - | - | - | - |

### `_get_report_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_stock_report | Tùy chỉnh Xboss | models/stock_picking.py:88 | Không | - | - | - | - | - | - | ref stock.action_report_picking,stock.action_report_picking,stock.action_report_delivery |

### `_get_report_lang`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1671 | Không | - | - | - | - | - | - | - |

### `_get_show_allocation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:771 | Không | - | - | - | - | - | - | - |

### `_get_transit_lot_names`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deltatech_picking_transit | Tùy chỉnh Xboss | models/stock_picking.py:171 | Không | - | - | - | - | - | - | - |

### `_get_union_template_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_stock_report | Tùy chỉnh Xboss | models/stock_picking.py:84 | Không | - | - | - | - | - | - | - |

### `_get_without_quantities_error_message`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1221 | Không | - | - | - | - | - | - | - |

### `_has_scrap_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:700 | Không | - | has_scrap_move | - | - | - | - | - |

### `_is_to_external_location`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:922 | Không | - | - | - | - | - | - | - |

### `_less_quantities_than_expected_add_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1448 | Không | - | - | - | - | - | - | - |

### `_log_activity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1387 | Không | - | - | - | - | 1 | - | activity_schedule |

### `_log_activity_get_documents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1318 | Không | - | - | - | - | - | You have to define a groupby method and pass them as arguments.; Unknown stream. | - |

### `_onchange_default_partner_by_internal`
Decorator: `api.onchange('picking_type_id', 'location_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_picking.py:60 | Không | - | partner_id | - | - | - | - | - |

### `_onchange_locations`
Decorator: `api.onchange('location_id', 'location_dest_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:828 | Không | - | location_dest_id, location_id | - | - | - | - | - |

### `_package_move_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1537 | Không | - | - | - | - | - | You cannot pack products into the same package when they are from different transfers with different operation types. | - |

### `_phieu_xuat_kho_print_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_stock_report | Tùy chỉnh Xboss | models/stock_picking.py:173 | Không | - | - | - | - | - | - | - |

### `_po_lot_ordinal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_receipt_lot | Tùy chỉnh Xboss | models/stock_picking.py:16 | Không | - | - | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | populate/stock.py:376 | Không | - | location_dest_id, location_id | - | - | - | - | - |

### `_post_put_in_pack_hook`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1525 | Không | - | close_on_report_download | - | - | - | - | ref stock.action_report_quant_package_barcode_small,stock.label_package_template |

### `_pre_put_in_pack_hook`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1474 | Không | - | - | - | - | - | - | gọi _check_destinations |

### `_prepare_stock_move_line_package_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_barcode | Tùy chỉnh Xboss | models/stock_picking.py:30 | Không | - | package_id | - | - | - | - | gọi _prepare_stock_move_line_vals |

### `_prepare_stock_move_line_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_barcode | Tùy chỉnh Xboss | models/stock_picking.py:17 | Không | - | - | - | - | - | - | - |

### `_put_in_pack`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1500 | Không | - | location_dest_id, result_package_id | tạo stock.quant.package; tạo stock.package_level | - | - | - | - |

### `_sanity_check`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1090 | Không | - | - | - | - | - | You can’t validate an empty transfer. Please add some products to move before proceeding.; -; You need to supply a Lot/Serial number for products %s.; - | gọi _get_without_quantities_error_message,_should_show_transfers |

### `_search_delay_alert_date`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:794 | Không | - | - | - | - | - | - | - |

### `_send_confirmation_email`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1005 | Không | - | - | - | - | - | - | message_post_with_source |

### `_set_scheduled_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:694 | Không | - | date | - | - | - | You cannot change the Scheduled Date on a done or cancelled transfer. | - |

### `_should_show_transfers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1217 | Không | - | - | - | - | - | - | - |

### `_show_date_mismatch_wizard_delivery`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_warning_date | Tùy chỉnh Xboss | models/stock_picking.py:39 | Không | - | - | tạo wizard.warning.sale | - | - | - | mở wizard.warning.sale |

### `_show_date_mismatch_wizard_receipt`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_warning_date | Tùy chỉnh Xboss | models/stock_picking.py:41 | Không | - | - | tạo wizard.warning.purchase | - | - | - | mở wizard.warning.purchase |

### `_try_add_destination_location`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_barcode | Tùy chỉnh Xboss | models/stock_picking.py:303 | Không | - | location_dest_id, move_line_ids, location_processed | - | - | - | - | gọi _prepare_stock_move_line_package_vals |

### `_try_add_destination_package`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_barcode | Tùy chỉnh Xboss | models/stock_picking.py:282 | Không | - | move_line_ids, result_package_id | - | - | - | - | gọi _prepare_stock_move_line_package_vals |

### `_try_add_package_product`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_barcode | Tùy chỉnh Xboss | models/stock_picking.py:263 | Không | - | - | - | - | - | - | gọi _add_product |

### `_try_add_product`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_barcode | Tùy chỉnh Xboss | models/stock_picking.py:229 | Không | - | - | - | - | - | - | gọi _add_product |

### `_try_add_product_lot`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_barcode | Tùy chỉnh Xboss | models/stock_picking.py:239 | Không | - | - | - | - | - | - | mở ir.actions.client |

### `_try_add_source_package`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_barcode | Tùy chỉnh Xboss | models/stock_picking.py:269 | Không | - | - | - | - | - | - | - |

### `action_assign`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:936 | Không | - | - | - | - | - | Nothing to check the availability for. | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:952 | Không | - | is_locked | - | - | - | - | gọi write |

### `action_detailed_operations`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:958 | Không | - | - | - | - | - | - | ref stock.view_stock_move_line_detailed_operation_tree; mở stock.move.line |

### `action_open_label_layout`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1612 | Không | - | - | - | - | - | - | ref stock.product_label_layout_form_picking; mở product.label.layout |

### `action_open_label_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1626 | Không | - | - | - | - | - | - | ref stock.picking_label_type_form; mở picking.label.type; gọi action_open_label_layout |

### `action_open_related_transfer`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_picking.py:75 | Không | - | create | - | - | 1 | - | ref stock.action_picking_tree_all; gọi _get_related_picking |

### `action_picking_move_tree`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1600 | Không | - | - | - | - | - | - | ref stock.view_picking_move_tree |

### `action_print_union_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_stock_report | Tùy chỉnh Xboss | models/stock_picking.py:97 | Không | - | res_id | tạo stock.picking.print.report.wizard | - | - | Don't have a template. You need to add a template print in Stock Picking Type | ref stock.action_report_delivery,cc1_stock_report.stock_template_report_wizard_action; gọi _get_report_id,do_print_picking |

### `action_put_in_pack`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1554 | Không | - | - | - | - | - | There is nothing eligible to put in a pack. Either there are no quantities to put in a pack or all products are already in a pack. | gọi _package_move_lines,_post_put_in_pack_hook,_pre_put_in_pack_hook,_put_in_pack |

### `action_see_move_scrap`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1584 | Không | - | - | - | - | - | - | - |

### `action_see_packages`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1592 | Không | - | - | - | - | - | - | - |

### `action_see_returns`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1654 | Không | - | - | - | - | - | - | mở stock.picking,stock.picking |

### `action_toggle_is_locked`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1246 | Không | - | is_locked | - | - | - | - | - |

### `action_view_account_assets`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_asset | Tùy chỉnh Xboss | models/stock_picking.py:20 | Không | - | - | - | - | - | - | - |

### `action_view_account_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_account_moves_link | Tùy chỉnh Xboss | models/stock_picking.py:22 | Không | - | - | - | - | - | - | ref account.view_move_form |

### `action_view_equipments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_equipment | Tùy chỉnh Xboss | models/stock_picking.py:20 | Không | - | - | - | - | - | - | - |

### `action_view_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_picking_invoice | Tùy chỉnh Xboss | models/stock_picking.py:26 | Không | - | create, res_id, views | - | - | - | - | - |

### `action_view_material_deliveries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_material_delivery | Tùy chỉnh Xboss | models/stock_picking.py:18 | Không | - | - | - | - | - | - | mở material.delivery |

### `action_view_reception_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1609 | Không | - | - | - | - | - | - | - |

### `action_view_stock_valuation_layers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/stock_picking.py:14 | Không | - | - | - | - | - | - | - |

### `button_scrap`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1566 | Không | - | - | - | - | - | - | ref stock.stock_scrap_form_view2; mở stock.scrap |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_picking.py:95 | Có | 4/0 | dest_warehouse_id | - | - | 2 | - | - |

### `copy_move_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deltatech_picking_transit | Tùy chỉnh Xboss | models/stock_picking.py:89 | Không | - | lot_id, move_line_ids | - | - | - | - | gọi copy |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:841 | Có | 2/4 | name, scheduled_date | tạo ? | - | - | - | - |

### `create_second_transfer_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deltatech_picking_transit | Tùy chỉnh Xboss | models/stock_picking.py:45 | Không | - | second_transfer_created, source_transfer_id, source_transfer_ids, partner_id | tạo stock.picking | - | - | - | message_post,message_post_with_source |

### `custom_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_stock_report | Tùy chỉnh Xboss | models/stock_picking.py:130 | Có | 0/17 | phieu | - | - | - | - | - |

### `do_print_picking`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:911 | Không | - | printed | - | - | - | The Picking Operations report has been deleted so you cannot print at this time unless the report is restored. | ref stock.action_report_picking; gọi write |

### `do_unreserve`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:1130 | Không | - | - | - | - | - | - | - |

### `get_candidates_from_barcode`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_barcode | Tùy chỉnh Xboss | models/stock_picking.py:39 | Không | - | move_id, picking_id, state | tạo stock.move.line; tạo stock.move.line | - | - | - | gọi _prepare_stock_move_line_vals |

### `on_barcode_scanned`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_barcode | Tùy chỉnh Xboss | models/stock_picking.py:128 | Không | - | - | - | - | - | - | mở ir.actions.client; gọi _try_add_destination_location,_try_add_destination_package,_try_add_package_product,_try_add_product,_try_add_product_lot,_try_add_source_package |

### `open_transfer_wizard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deltatech_picking_transit | Tùy chỉnh Xboss | models/stock_picking.py:29 | Không | - | - | - | - | - | Some pickings have already created second transfer.; There are multiple picking types. Please select pickings with the same picking type. | mở stock.picking.transfer.wizard |

### `reassign_location`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | deltatech_picking_transit | Tùy chỉnh Xboss | models/stock_picking.py:145 | Không | - | location_id | - | - | - | - | - |

### `scan_new_product`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_barcode | Tùy chỉnh Xboss | models/stock_picking.py:96 | Không | - | - | - | - | - | - | gọi get_candidates_from_barcode,on_barcode_scanned |

### `should_print_delivery_address`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:918 | Không | - | - | - | - | - | - | gọi _is_to_external_location |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:906 | Có | 2/0 | - | - | - | - | - | - |

### `update_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_analytic | Tùy chỉnh Xboss | models/stock_picking.py:11 | Không | - | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:872 | Có | 3/8 | name | - | - | - | Changing the operation type of this record is forbidden at this point. | gọi _autoconfirm_picking |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_picking_tree_all | Transfers | tree,kanban,form,calendar | - | {'contact_display': 'partner_address', 'default_company_id': allowed_company_ids[0]} | stock |
| action_picking_tree_incoming | Receipts | tree,kanban,form,calendar,activity | - | {'contact_display': 'partner_address', 'default_company_id': allowed_company_ids[0], 'restricted_picking_type_code': 'incoming', 'search_default_reception': 1} | stock |
| action_picking_tree_outgoing | Deliveries | tree,kanban,form,calendar,activity | - | {'contact_display': 'partner_address', 'default_company_id': allowed_company_ids[0], 'restricted_picking_type_code': 'outgoing', 'search_default_delivery': 1} | stock |
| action_picking_tree_internal | Internal Transfers | tree,kanban,form,calendar | - | {'contact_display': 'partner_address', 'default_company_id': allowed_company_ids[0], 'restricted_picking_type_code': 'internal', 'search_default_internal': 1} | stock |
| stock_picking_action_picking_type | All Transfers | tree,kanban,form,calendar | - | {'contact_display': 'partner_address'} | stock |
| action_picking_tree_ready | To Do | tree,kanban,form,calendar | - | {'contact_display': 'partner_address', 'search_default_available': 1} | stock |
| action_picking_tree_waiting | Waiting Transfers | tree,kanban,form,calendar | - | {'contact_display': 'partner_address', 'search_default_waiting': 1} | stock |
| action_picking_tree_late | Late Transfers | tree,kanban,form,calendar | - | {'contact_display': 'partner_address', 'search_default_planning_issues': 1} | stock |
| action_picking_tree_backorder | Backorders | tree,kanban,form,calendar | - | {'contact_display': 'partner_address', 'search_default_backorder': 1} | stock |
| action_picking_form | New Transfer | form | - | {                     'search_default_picking_type_id': [active_id],                     'default_picking_type_id': active_id,                     'contact_display': 'partner_address',             } | stock |
| do_view_pickings | Transfers for Groups | tree,form | [('group_id','=',active_id)] | - | stock |
| stock_picking_form_action | Picking | form | - | {             'form_view_initial_mode': 'edit',             'force_detailed_view': True,             } | xb_stock_barcode |
| stock_picking_kanban_action | Operations | kanban,tree,form | - | {             'form_view_initial_mode': 'edit',             'search_default_picking_type_id': [active_id],             'default_picking_type_id': active_id,             'contact_display': 'partner_add | xb_stock_barcode |
| action_picking_tree_all_const | Material Requisitions / BOQ | tree,kanban,form,calendar | [('picking_type_id.code','=','outgoing')] | {                     'picking_type_id.code': 'outgoing',             } | odoo_job_costing_management |
| action_picking_tree_asset_allocation | Asset Transfers | tree,kanban,form,calendar | - | {'contact_display': 'partner_address', 'default_company_id': allowed_company_ids[0], 'restricted_picking_type_code': 'asset_allocation', 'search_default_asset_allocation': 1} | xb_stock_asset |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| in_picking | Receipts | menu_stock_transfers | stock.group_stock_manager,stock.group_stock_user | stock |
| out_picking | Deliveries | menu_stock_transfers | stock.group_stock_manager,stock.group_stock_user | stock |
| int_picking | Internal | menu_stock_transfers | stock.group_stock_multi_locations | stock |
| asset_allocation_picking | Asset Transfers | stock.menu_stock_transfers | stock.group_stock_multi_locations | xb_stock_asset |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| return_label_report | Return slip | qweb-pdf | stock.report_return_slip | - | stock |
| stock_reception_report_action | Reception Report | qweb-pdf | stock.report_reception | - | stock |
| action_report_picking | Picking Operations | qweb-pdf | stock.report_picking | - | stock |
| action_report_delivery | Delivery Slip | qweb-pdf | stock.report_deliveryslip | - | stock |
| action_report_picking_packages | Packages | qweb-pdf | stock.report_picking_packages | - | stock |
| act_report_phieu_xuat_kho_xlsx | Accounting Delivery Report (XLSX) | controller | cc1_phieu_xuat_kho_xlsx | - | cc1_stock_report |
| act_report_phieu_xuat_kho_pdf | Accounting Delivery Report (PDF) | controller | cc1_phieu_xuat_kho_pdf | - | cc1_stock_report |
| action_print_cc1_picking_qweb | CC1-KDVT-01-BM20_HANDOVER_AND_RECEIPT_OF_GOODS_REPORT | qweb-pdf | cc1_stock_report.cc1_picking_qweb_template | - | cc1_stock_report |
| act_report_bien_ban_giao_nhan_khac_xlsx | [CC1-KDVT] BIEN BAN GIAO NHAN VAT TU KHAC - XLSX | controller | cc1_bien_ban_giao_nhan_khac_xlsx | - | cc1_stock_report |
| act_report_bien_ban_giao_nhan_khac_pdf | [CC1-KDVT] BIEN BAN GIAO NHAN VAT TU KHAC - PDF | controller | cc1_bien_ban_giao_nhan_khac_pdf | - | cc1_stock_report |
| act_report_bien_ban_giao_nhan_thep_xlsx | [CC1-KDVT] BIEN BAN GIAO NHAN VAT TU THEP - XLSX | controller | cc1_bien_ban_giao_nhan_thep_xlsx | - | cc1_stock_report |
| act_report_bien_ban_giao_nhan_thep_pdf | [CC1-KDVT] BIEN BAN GIAO NHAN VAT TU THEP - PDF | controller | cc1_bien_ban_giao_nhan_thep_pdf | - | cc1_stock_report |

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_validate_picking | Validate | code | stock.model_stock_picking | stock |
| action_unreserve_picking | Unreserve | code | stock.model_stock_picking | stock |
| action_toggle_is_locked | Lock/Unlock | code | stock.model_stock_picking | stock |
| action_scrap | Scrap | code | stock.model_stock_picking | stock |

## Mẫu email

| id | name | subject | email_to | partner_to | module |
|---|---|---|---|---|---|
| mail_template_data_delivery_confirmation | Shipping: Send by Email | {{ object.company_id.name }} Delivery Order (Ref {{ object.name or 'n/a' }}) | - | {{ object.partner_id.email and object.partner_id.id or object.partner_id.parent_id.id }} | stock |

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| stock_picking_rule_portal | Portal Follower Transfers | ['\|', '\|', ('message_partner_ids', 'in', [user.partner_id.id]), ('partner_id', '=', user.partner_id.id), ('sale_id.partner_id', '=', user.partner_id.id)] | ['base.group_portal'] | - | sale_stock |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `stock.group_stock_user` | RWCD | stock |
| `stock.group_stock_manager` | RWCD | stock |
| `account.group_account_readonly` | R--- | stock_account |
| `account.group_account_invoice` | RWC- | stock_account |
| `purchase.group_purchase_user` | RWCD | purchase_stock |
| `purchase.group_purchase_manager` | RWCD | purchase_stock |
| `project.group_project_user` | RWCD | odoo_job_costing_management |
| `sales_team.group_sale_salesman` | RWC- | sale_stock |
| `sales_team.group_sale_manager` | RWCD | sale_stock |
| `base.group_portal` | R--- | sale_stock |
| `group_material_delivery_user` | R--- | xb_material_delivery |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_portal` | Portal | - |
| `base.base.group_portal` | - | - |
| `sales_team.group_sale_salesman` | User: Own Documents Only | base.group_user |
| `sales_team.group_sale_manager` | Administrator | group_sale_salesman_all_leads, mail.group_mail_template_editor |
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_invoice` | Billing | base.group_user |
| `project.base.group_portal` | - | group_project_milestone |
| `project.group_project_user` | User | base.group_user |
| `stock.base.group_portal` | - | stock.group_production_lot |
| `stock.group_stock_user` | User | base.group_user |
| `stock.group_stock_manager` | Administrator | group_stock_user |
| `website.base.group_portal` | - | website.website_page_controller_expose |
| `purchase.group_purchase_user` | User | base.group_user |
| `purchase.group_purchase_manager` | Administrator | group_purchase_user |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_invoice` | - | - |
| `xb_product_return_reason_stock.stock.group_stock_user` | - | xb_product_return_reason.group_return_reason_manager |
| `xb_material_delivery.group_material_delivery_user` | Site staff | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_foreign_trade_import/models/stock_picking.py:20 _compute_custom_dec_import_count | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | hotfix_xb_job_costing_management_5/models/stock_picking.py:8 schedule_activity_for_material_requisition | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| sudo | Trung bình | xb_stock_inter_transfer/models/stock_picking.py:67 _compute_location_id | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_stock_inter_transfer/models/stock_picking.py:86 action_confirm | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_job_costing_management/models/stock_picking.py:78 button_validate | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_job_costing_management_5/models/stock_picking.py:38 button_validate | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_material_delivery/models/stock_picking.py:27 _pre_action_done_hook | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_stock_account_moves_link/models/stock_picking.py:22 action_view_account_moves | Tham chiếu cứng: account.view_move_form |
| sudo | Trung bình | xb_stock_inter_transfer/models/stock_picking.py:75 action_open_related_transfer | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_stock_inter_transfer/models/stock_picking.py:75 action_open_related_transfer | Tham chiếu cứng: stock.action_picking_tree_all |
| sudo | Trung bình | xb_stock_inter_transfer/models/stock_picking.py:95 copy | Chạy quyền hệ thống (2 chỗ) |
| env_ref | Trung bình | cc1_stock_report/models/stock_picking.py:88 _get_report_id | Tham chiếu cứng: stock.action_report_picking, stock.action_report_picking, stock.action_report_delivery |
| env_ref | Trung bình | cc1_stock_report/models/stock_picking.py:97 action_print_union_report | Tham chiếu cứng: stock.action_report_delivery, cc1_stock_report.stock_template_report_wizard_action |
| sudo | Trung bình | deltatech_picking_transit/models/stock_picking.py:133 _compute_sub_location_existent | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_stock_asset_equipment/models/stock_picking.py:11 _compute_can_assign_equipment | Chạy quyền hệ thống (1 chỗ) |
| stacked_overrides | Trung bình | _action_done | 4 module Xboss lần lượt ghi đè hàm này (stock_picking_auto_create_lot, xb_material_requisition, stock_move_backdating, hotfix_stock_move_backdating_02); chỉ bản cuối và các tầng nó gọi super mới có hi |
| stacked_overrides | Trung bình | button_validate | 10 module Xboss lần lượt ghi đè hàm này (stock_picking_auto_create_lot, stock_analytic, xb_stock_inter_transfer, xb_stock_asset, deltatech_picking_transit, xb_job_costing_management...); chỉ bản cuối  |
| stacked_overrides | Trung bình | _set_auto_lot | 4 module Xboss lần lượt ghi đè hàm này (stock_picking_auto_create_lot, xb_purchase_sale_stock_auto_create_lot, xb_purchase_receipt_lot, xb_trading_out_lot_restriction); chỉ bản cuối và các tầng nó gọi |
| todo_debug | Thấp | xb_stock_barcode/models/stock_picking.py:96 scan_new_product | Có TODO/FIXME hoặc lệnh print |
| todo_debug | Thấp | xb_stock_barcode/models/stock_picking.py:128 on_barcode_scanned | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_material_requisition/models/stock_picking.py:6 | Trường material_requisition_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_equipment/models/stock_picking.py:7 | Trường equipment_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_account_moves_link/models/stock_picking.py:7 | Trường account_move_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_account_moves_link/models/stock_picking.py:10 | Trường account_move_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_picking_invoice/models/stock_picking.py:9 | Trường invoice_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_foreign_trade_import/models/stock_picking.py:7 | Trường custom_declaration_import_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | deltatech_picking_transit/models/stock_picking.py:18 | Trường source_transfer_id không có trên view nào đã quét |
| field_not_on_view | Thấp | deltatech_picking_transit/models/stock_picking.py:20 | Trường destination_transfer_id không có trên view nào đã quét |
| field_not_on_view | Thấp | deltatech_picking_transit/models/stock_picking.py:21 | Trường source_transfer_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/stock_picking.py:17 | Trường return_ipc_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_vendor_bill_ocr/models/stock_picking.py:8 | Trường vendor_inbound_bill_ids không có trên view nào đã quét |
| overrides_core | Thông tin | xb_stock_inter_transfer/models/stock_picking.py:67 _compute_location_id | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_inter_transfer/models/stock_picking.py:53 _onchange_picking_type | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_inter_transfer/models/stock_picking.py:86 action_confirm | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_sale_stock_auto_create_lot/models/stock_picking.py:59 action_confirm | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | stock_picking_auto_create_lot/models/stock_picking.py:26 _action_done | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_material_requisition/models/stock_picking.py:8 _action_done | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | stock_move_backdating/models/stock_picking.py:48 _action_done | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_stock_move_backdating_02/models/stock_picking.py:7 _action_done | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | stock_picking_auto_create_lot/models/stock_picking.py:30 button_validate | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | stock_analytic/models/stock_picking.py:10 button_validate | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_inter_transfer/models/stock_picking.py:117 button_validate | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_asset/models/stock_picking.py:26 button_validate | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | deltatech_picking_transit/models/stock_picking.py:180 button_validate | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_job_costing_management/models/stock_picking.py:78 button_validate | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_job_costing_management_5/models/stock_picking.py:38 button_validate | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_account_specific_identification/models/stock_picking.py:8 button_validate | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_purchase_warning_date/models/stock_picking.py:11 button_validate | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_warning_date/models/stock_picking.py:10 button_validate | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_material_delivery/models/stock_picking.py:27 _pre_action_done_hook | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_inter_transfer/models/stock_picking.py:114 _create_backorder | Ghi đè hàm chuẩn Odoo |

## Cần xác nhận kỹ thuật

- Module trùng tên trong source (bản Xboss được chọn nếu có): {"base_view_inheritance_extension": ["/Users/macmini/Documents/Code/xboss-odoo/pms-scm-frm/base_view_inheritance_extension", "/Users/macmini/Documents/Code/xboss-odoo/xboss/core/base_view_inheritance_extension"]}
