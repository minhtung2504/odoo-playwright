# Hồ sơ kỹ thuật: `stock.picking.type`

Mô tả: Picking Type  
Loại: model  
Thuộc tính: _description=Picking Type, _order=sequence, id, _rec_names_search=['name', 'warehouse_id.name'], _check_company_auto=True

## Số liệu

- Trường: 60 (Xboss 15, chuẩn bị sửa 1)
- Hàm: 32 (ghi đè hàm chuẩn 3, ghi đè không gọi super 0)
- Nút: 2 (Xboss 1); báo cáo 2; cron 0; record rule 0
- Phát hiện: {'Cao': 2, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 3}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| stock | Chuẩn Odoo | define | models/stock_picking.py:20 |
| stock | Chuẩn Odoo | extend | populate/stock.py:321 |
| stock_picking_auto_create_lot | Tùy chỉnh Xboss | extend | models/stock_picking_type.py:6 |
| xb_product_return_reason_stock | Tùy chỉnh Xboss | extend | models/stock_picking_type.py:4 |
| xb_stock_barcode | Tùy chỉnh Xboss | extend | models/stock_picking_type.py:4 |
| xb_stock_equipment | Tùy chỉnh Xboss | extend | models/stock_picking_type.py:4 |
| xb_stock | Tùy chỉnh Xboss | extend | models/stock_picking_type.py:3 |
| cc1_scm | Tùy chỉnh Xboss | extend | models/stock_picking_type.py:48 |
| hotfix_cc1_scm | Tùy chỉnh Xboss | extend | models/stock_picking_type.py:48 |
| xb_foreign_trade | Tùy chỉnh Xboss | extend | models/stock_picking_type.py:4 |
| xb_stock_inter_transfer | Tùy chỉnh Xboss | extend | models/stock_picking_type.py:4 |
| cc1_stock_report | Tùy chỉnh Xboss | extend | models/stock_picking_type.py:3 |
| xb_stock_asset | Tùy chỉnh Xboss | extend | models/stock_picking_type.py:4 |
| deltatech_picking_transit | Tùy chỉnh Xboss | extend | models/stock_picking_type.py:6 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/stock_picking.py:85 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Operation Type | `name` | Char | Chuẩn Odoo | True | - | - | - | - | stock:27 | - |
| Color | `color` | Integer | Chuẩn Odoo | - | - | - | - | - | stock:28 | - |
| Sequence | `sequence` | Integer | Chuẩn Odoo | - | - | - | - | - | stock:29 | - |
| Reference Sequence | `sequence_id` | Many2one | Chuẩn Odoo | - | - | - | - | ir.sequence | stock:30 | - |
| Sequence Prefix | `sequence_code` | Char | Chuẩn Odoo | True | - | - | - | - | stock:33 | - |
| Default Source Location | `default_location_src_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_default_location_src_id` (lưu) | stock.location | stock:34 | - |
| Default Destination Location | `default_location_dest_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_default_location_dest_id` (lưu) | stock.location | stock:38 | - |
| Default returns location | `default_location_return_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.location | stock:42 | - |
| Type of Operation | `code` | Selection | Chuẩn bị ghi đè | True | - | incoming | - | `incoming` = Receipt; `outgoing` = Delivery; `internal` = Internal Transfer | stock:45 | xb_stock_asset |
| Operation Type for Returns | `return_picking_type_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.picking.type | stock:46 | - |
| Move Entire Packages | `show_entire_packs` | Boolean | Chuẩn Odoo | - | - | - | - | - | stock:49 | - |
| Warehouse | `warehouse_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_warehouse_id` (lưu) | stock.warehouse | stock:50 | - |
| Active | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | stock:53 | - |
| Create New Lots/Serial Numbers | `use_create_lots` | Boolean | Chuẩn Odoo | - | False | True | compute `_compute_use_create_lots` (lưu) | - | stock:54 | - |
| Use Existing Lots/Serial Numbers | `use_existing_lots` | Boolean | Chuẩn Odoo | - | False | True | compute `_compute_use_existing_lots` (lưu) | - | stock:58 | - |
| Print Label | `print_label` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_print_label` (lưu) | - | stock:62 | - |
| Show Detailed Operations | `show_operations` | Boolean | Chuẩn Odoo | - | - | False | - | - | stock:66 | - |
| Pre-fill Detailed Operations | `show_reserved` | Boolean | Chuẩn Odoo | - | - | True | compute `_compute_show_reserved` (lưu) | - | stock:69 | - |
| Reservation Method | `reservation_method` | Selection | Chuẩn Odoo | True | - | at_confirm | - | `at_confirm` = At Confirmation; `manual` = Manually; `by_date` = Before scheduled date | stock:75 | - |
| Days | `reservation_days_before` | Integer | Chuẩn Odoo | - | - | - | - | - | stock:79 | - |
| Days when starred | `reservation_days_before_priority` | Integer | Chuẩn Odoo | - | - | - | - | - | stock:80 | - |
| Show Reception Report at Validation | `auto_show_reception_report` | Boolean | Chuẩn Odoo | - | - | - | - | - | stock:81 | - |
| Auto Print Delivery Slip | `auto_print_delivery_slip` | Boolean | Chuẩn Odoo | - | - | - | - | - | stock:84 | - |
| Auto Print Return Slip | `auto_print_return_slip` | Boolean | Chuẩn Odoo | - | - | - | - | - | stock:87 | - |
| Auto Print Product Labels | `auto_print_product_labels` | Boolean | Chuẩn Odoo | - | - | - | - | - | stock:91 | - |
| Product Label Format to auto-print | `product_label_format` | Selection | Chuẩn Odoo | - | - | 2x7xprice | - | `dymo` = Dymo; `2x7xprice` = 2 x 7 with price; `4x7xprice` = 4 x 7 with price; `4x12` = 4 x 12; `4x12xprice` = 4 x 12 with price; `zpl` = ZPL Labels; `zplxprice` = ZPL Labels with price | stock:94 | - |
| Auto Print Lot/SN Labels | `auto_print_lot_labels` | Boolean | Chuẩn Odoo | - | - | - | - | - | stock:102 | - |
| Lot Label Format to auto-print | `lot_label_format` | Selection | Chuẩn Odoo | - | - | 4x12_lots | - | `4x12_lots` = 4 x 12 - One per lot/SN; `4x12_units` = 4 x 12 - One per unit; `zpl_lots` = ZPL Labels - One per lot/SN; `zpl_units` = ZPL Labels - One per unit | stock:105 | - |
| Auto Print Reception Report | `auto_print_reception_report` | Boolean | Chuẩn Odoo | - | - | - | - | - | stock:111 | - |
| Auto Print Reception Report Labels | `auto_print_reception_report_labels` | Boolean | Chuẩn Odoo | - | - | - | - | - | stock:114 | - |
| Auto Print Packages | `auto_print_packages` | Boolean | Chuẩn Odoo | - | - | - | - | - | stock:117 | - |
| Auto Print Package Label | `auto_print_package_label` | Boolean | Chuẩn Odoo | - | - | - | - | - | stock:121 | - |
| Package Label to Print | `package_label_to_print` | Selection | Chuẩn Odoo | - | - | pdf | - | `pdf` = PDF; `zpl` = ZPL | stock:124 | - |
| - | `count_picking_draft` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_picking_count` | - | stock:128 | - |
| - | `count_picking_ready` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_picking_count` | - | stock:129 | - |
| - | `count_picking` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_picking_count` | - | stock:130 | - |
| - | `count_picking_waiting` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_picking_count` | - | stock:131 | - |
| - | `count_picking_late` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_picking_count` | - | stock:132 | - |
| - | `count_picking_backorders` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_picking_count` | - | stock:133 | - |
| - | `hide_reservation_method` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_hide_reservation_method` | - | stock:134 | - |
| Barcode | `barcode` | Char | Chuẩn Odoo | - | - | - | - | - | stock:135 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | True | - | lambda s: s.env.company.id | - | res.company | stock:136 | - |
| - | `show_picking_type` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_picking_type` | - | stock:146 | - |
| Picking Properties | `picking_properties_definition` | PropertiesDefinition | Chuẩn Odoo | - | - | - | - | - | stock:148 | - |
| - | `auto_create_lot` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | stock_picking_auto_create_lot:9 | - |
| Return Reason Required | `return_reason_required` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_product_return_reason_stock:7 | - |
| Can create equipment | `can_create_equipment` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_stock_equipment:7 | - |
| - | `manual_inventory_sequence` | Boolean | Tùy chỉnh Xboss | - | - | - | related `company_id.manual_inventory_sequence` | - | cc1_scm:51 | hotfix_cc1_scm |
| Foreign Trade | `is_foreign_trade` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_is_foreign_trade` (lưu) | - | xb_foreign_trade:7 | - |
| Customs Clearance Type | `custom_clearance_type` | Selection | Tùy chỉnh Xboss | - | - | - | - | `import` = Import; `export` = Export | xb_foreign_trade:12 | - |
| Is Clearance Location | `is_custom_clearance` | Boolean | Tùy chỉnh Xboss | - | - | - | related `default_location_dest_id.is_custom_clearance` | - | xb_foreign_trade:17 | - |
| Customs Authority | `custom_authority_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_custom_authority_id` (lưu) | res.partner | xb_foreign_trade:21 | - |
| Template Reports | `template_reports` | Many2many | Tùy chỉnh Xboss | - | - | - | - | report.template.union | cc1_stock_report:6 | - |
| Template for Picking | `template_report_picking_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | report.template.union | cc1_stock_report:7 | - |
| Template for Delivery | `template_report_delivery_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | report.template.union | cc1_stock_report:8 | - |
| Two Step Transfer Use | `two_step_transfer_use` | Selection | Tùy chỉnh Xboss | - | - | - | - | `reception` = Reception; `delivery` = Delivery | deltatech_picking_transit:9 | - |
| Auto Second Transfer | `auto_second_transfer` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | deltatech_picking_transit:12 | - |
| Project | `project_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.project | xb_job_costing_management:88 | - |
| Project | `project_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | project.project | xb_job_costing_management:89 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | stock |
| `auto_create_lot` | onchange | ['code'] | stock_picking_auto_create_lot _onchange_code |
| `code` | field_default | incoming | xb_stock_asset |
| `company_id` | field_default | lambda s: s.env.company.id | stock |
| `count_picking` | compute | - | stock |
| `count_picking_backorders` | compute | - | stock |
| `count_picking_draft` | compute | - | stock |
| `count_picking_late` | compute | - | stock |
| `count_picking_ready` | compute | - | stock |
| `count_picking_waiting` | compute | - | stock |
| `create_backorder` | field_default | ask | stock |
| `custom_authority_id` | compute | ['custom_clearance_type', 'default_location_dest_id.custom_authority_id'] | xb_foreign_trade |
| `default_location_dest_id` | compute | ['code'] | stock |
| `default_location_src_id` | compute | ['code'] | stock |
| `hide_reservation_method` | compute | ['code'] | stock |
| `is_custom_clearance` | related | default_location_dest_id.is_custom_clearance | - |
| `is_foreign_trade` | compute | ['code'] | xb_foreign_trade |
| `lot_label_format` | field_default | 4x12_lots | stock |
| `manual_inventory_sequence` | related | company_id.manual_inventory_sequence | - |
| `package_label_to_print` | field_default | pdf | stock |
| `print_label` | compute | ['code'] | stock |
| `product_label_format` | field_default | 2x7xprice | stock |
| `reservation_method` | field_default | at_confirm | stock |
| `return_reason_required` | field_default | - | xb_product_return_reason_stock |
| `sequence_id` | create_override | - | stock |
| `show_operations` | field_default | - | stock |
| `show_picking_type` | compute | ['code', 'code'] | xb_stock_asset |
| `show_reserved` | field_default | True | stock |
| `show_reserved` | compute | ['code'] | stock |
| `use_create_lots` | field_default | True | stock |
| `use_create_lots` | onchange | ['code'] | stock_picking_auto_create_lot _onchange_code |
| `use_create_lots` | compute | ['code'] | stock |
| `use_existing_lots` | field_default | True | stock |
| `use_existing_lots` | onchange | ['code'] | stock_picking_auto_create_lot _onchange_code |
| `use_existing_lots` | compute | ['code'] | stock |
| `warehouse_id` | compute | ['company_id'] | stock |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_picking_code` | code | - | stock/models/stock_picking.py:294 |
| `_onchange_sequence_code` | sequence_code | - | stock/models/stock_picking.py:320 |
| `_onchange_code` | code | auto_create_lot, use_create_lots, use_existing_lots | stock_picking_auto_create_lot/models/stock_picking_type.py:12 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `default_location_src_id` | `_compute_default_location_src_id` | Có | code | stock/models/stock_picking.py:268 |
| `default_location_dest_id` | `_compute_default_location_dest_id` | Có | code | stock/models/stock_picking.py:277 |
| `warehouse_id` | `_compute_warehouse_id` | Có | company_id | stock/models/stock_picking.py:303 |
| `use_create_lots` | `_compute_use_create_lots` | Có | code | stock/models/stock_picking.py:247 |
| `use_existing_lots` | `_compute_use_existing_lots` | Có | code | stock/models/stock_picking.py:253 |
| `print_label` | `_compute_print_label` | Có | code | stock/models/stock_picking.py:286 |
| `show_reserved` | `_compute_show_reserved` | Có | code | stock/models/stock_picking.py:314 |
| `count_picking_draft` | `_compute_picking_count` | Không | - | stock/models/stock_picking.py:220 |
| `count_picking_ready` | `_compute_picking_count` | Không | - | stock/models/stock_picking.py:220 |
| `count_picking` | `_compute_picking_count` | Không | - | stock/models/stock_picking.py:220 |
| `count_picking_waiting` | `_compute_picking_count` | Không | - | stock/models/stock_picking.py:220 |
| `count_picking_late` | `_compute_picking_count` | Không | - | stock/models/stock_picking.py:220 |
| `count_picking_backorders` | `_compute_picking_count` | Không | - | stock/models/stock_picking.py:220 |
| `hide_reservation_method` | `_compute_hide_reservation_method` | Không | code | stock/models/stock_picking.py:216 |
| `show_picking_type` | `_compute_show_picking_type` | Không | code, code | xb_stock_asset/models/stock_picking_type.py:11 |
| `is_foreign_trade` | `_compute_is_foreign_trade` | Có | code | xb_foreign_trade/models/stock_picking_type.py:46 |
| `custom_authority_id` | `_compute_custom_authority_id` | Có | custom_clearance_type, default_location_dest_id.custom_authority_id | xb_foreign_trade/models/stock_picking_type.py:31 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_default_location` | default_location_dest_id | You cannot set a scrap location as the destination location for a manufacturing type operation. | stock/models/stock_picking.py:337 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `get_action_picking_tree_ready` | object | - | - | - | stock |
| - | `get_action_ready_picking_tree` | object | - | - | - | xb_stock_barcode |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_display_name`
Decorator: `api.depends('warehouse_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:238 | Không | - | - | - | - | - | - | - |
| 2 | xb_stock | Tùy chỉnh Xboss | models/stock_picking_type.py:7 | Không | - | - | - | - | - | - | ghi đè chuẩn |

### `_compute_show_picking_type`
Decorator: `api.depends('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:377 | Không | - | show_picking_type | - | - | - | - | - |
| 2 | xb_stock_asset | Tùy chỉnh Xboss | models/stock_picking_type.py:11 | Có | 0/1 | show_picking_type | - | - | - | - | ghi đè chuẩn |

### `_get_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:342 | Không | - | - | - | - | - | - | - |
| 2 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_picking_type.py:7 | Có | 0/2 | create | - | - | - | - | ghi đè chuẩn |

### `_check_default_location`
Decorator: `api.constrains('default_location_dest_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:337 | Không | - | - | - | - | - | You cannot set a scrap location as the destination location for a manufacturing type operation. | - |

### `_compute_custom_authority_id`
Decorator: `api.depends('custom_clearance_type', 'default_location_dest_id.custom_authority_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_picking_type.py:31 | Không | - | custom_authority_id | - | - | - | - | - |

### `_compute_default_location_dest_id`
Decorator: `api.depends('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:277 | Không | - | default_location_dest_id | - | - | - | - | ref stock.stock_location_customers |

### `_compute_default_location_src_id`
Decorator: `api.depends('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:268 | Không | - | default_location_src_id | - | - | - | - | ref stock.stock_location_suppliers |

### `_compute_hide_reservation_method`
Decorator: `api.depends('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:216 | Không | - | hide_reservation_method | - | - | - | - | - |

### `_compute_is_foreign_trade`
Decorator: `api.depends('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_picking_type.py:46 | Không | - | is_foreign_trade | - | - | - | - | - |

### `_compute_picking_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:220 | Không | - | - | - | - | - | - | - |

### `_compute_print_label`
Decorator: `api.depends('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:286 | Không | - | print_label | - | - | - | - | - |

### `_compute_show_reserved`
Decorator: `api.depends('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:314 | Không | - | show_reserved | - | - | - | - | - |

### `_compute_use_create_lots`
Decorator: `api.depends('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:247 | Không | - | use_create_lots | - | - | - | - | - |

### `_compute_use_existing_lots`
Decorator: `api.depends('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:253 | Không | - | use_existing_lots | - | - | - | - | - |

### `_compute_warehouse_id`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:303 | Không | - | warehouse_id | - | - | - | - | - |

### `_inverse_custom_authority_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_picking_type.py:38 | Không | - | - | - | - | - | - | - |

### `_name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:259 | Có | 2/0 | - | - | - | - | - | - |

### `_onchange_code`
Decorator: `api.onchange('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_picking_auto_create_lot | Tùy chỉnh Xboss | models/stock_picking_type.py:12 | Không | - | auto_create_lot, use_create_lots, use_existing_lots | - | - | - | - | - |

### `_onchange_picking_code`
Decorator: `api.onchange('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:294 | Không | - | - | - | - | - | - | - |

### `_onchange_sequence_code`
Decorator: `api.onchange('sequence_code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:320 | Không | - | - | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | populate/stock.py:327 | Không | - | default_location_dest_id, default_location_src_id, warehouse_id | - | - | - | - | - |

### `_update_buy_picking_types`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_equipment | Tùy chỉnh Xboss | models/stock_picking_type.py:10 | Không | - | can_create_equipment | - | - | - | - | - |

### `copy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:169 | Có | 4/0 | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:151 | Có | 1/0 | sequence_id | tạo ?; tạo ir.sequence; tạo ir.sequence | - | 2 | - | - |

### `get_action_picking_tree_backorder`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:361 | Không | - | - | - | - | - | - | gọi _get_action |

### `get_action_picking_tree_late`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:358 | Không | - | - | - | - | - | - | gọi _get_action |

### `get_action_picking_tree_ready`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:367 | Không | - | - | - | - | - | - | gọi _get_action |

### `get_action_picking_tree_waiting`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:364 | Không | - | - | - | - | - | - | gọi _get_action |

### `get_action_picking_type_operations`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:370 | Không | - | - | - | - | - | - | gọi _get_action |

### `get_action_ready_picking_tree`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_barcode | Tùy chỉnh Xboss | models/stock_picking_type.py:7 | Không | - | - | - | - | - | - | - |

### `get_stock_picking_action_picking_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:373 | Không | - | - | - | - | - | - | gọi _get_action |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_picking.py:178 | Có | 3/0 | company_id, name, padding, prefix | - | - | 2 | Changing the company of this record is forbidden at this point, you should rather archive it and create a new one. | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| cc1_scm | models/stock_picking_type.py:46 | `BasePickingType` | `write` | `write` | stock.picking.type |
| hotfix_cc1_scm | models/stock_picking_type.py:46 | `BasePickingType` | `write` | `write` | stock.picking.type |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_picking_type_list | Operations Types | tree,form | - | - | stock |
| stock_picking_type_action | Inventory Overview | kanban,form | - | - | stock |
| stock_picking_type_kanban_action | Operations | kanban,form | - | {             'form_view_initial_mode': 'edit',             'force_detailed_view': True,             } | xb_stock_barcode |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_pickingtype | Operations Types | stock.menu_warehouse_config | - | stock |
| stock_picking_type_menu | Overview | menu_stock_root | - | stock |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_picking_type_label | Operation type (PDF) | qweb-pdf | stock.report_picking_type_label | product.paperformat_label_sheet | stock |
| label_picking_type | Operation type (ZPL) | qweb-text | stock.label_picking_type_view | - | stock |

## Cron

không có

## Hành động tự động

không có

## Server action

không có

## Mẫu email

không có

## Record rule

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | stock |
| `stock.group_stock_user` | R--- | stock |
| `stock.group_stock_manager` | RWCD | stock |
| `project.group_project_user` | R--- | odoo_job_costing_management |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `project.base.group_user` | - | group_project_milestone |
| `project.group_project_user` | User | base.group_user |
| `stock.base.group_user` | - | stock.group_production_lot |
| `stock.group_stock_user` | User | base.group_user |
| `stock.group_stock_manager` | Administrator | group_stock_user |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_product_return_reason_stock.stock.group_stock_user` | - | xb_product_return_reason.group_return_reason_manager |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| monkey_patch | Cao | cc1_scm/models/stock_picking_type.py:46 | Gán thay hàm BasePickingType.write = write: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | hotfix_cc1_scm/models/stock_picking_type.py:46 | Gán thay hàm BasePickingType.write = write: thay toàn bộ hàm, không theo thứ tự kế thừa |
| field_not_on_view | Thấp | xb_job_costing_management/models/stock_picking.py:88 | Trường project_id không có trên view nào đã quét |
| overrides_core | Thông tin | xb_stock/models/stock_picking_type.py:7 _compute_display_name | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_inter_transfer/models/stock_picking_type.py:7 _get_action | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_asset/models/stock_picking_type.py:11 _compute_show_picking_type | Ghi đè hàm chuẩn Odoo |
