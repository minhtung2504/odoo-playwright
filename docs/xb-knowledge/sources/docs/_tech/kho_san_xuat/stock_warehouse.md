# Hồ sơ kỹ thuật: `stock.warehouse`

Mô tả: Warehouse  
Loại: model  
Thuộc tính: _description=Warehouse, _order=sequence,id, _check_company_auto=True

## Số liệu

- Trường: 48 (Xboss 20, chuẩn bị sửa 0)
- Hàm: 56 (ghi đè hàm chuẩn 16, ghi đè không gọi super 0)
- Nút: 2 (Xboss 1); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 6, 'Thấp': 4, 'Thông tin': 27}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| stock | Chuẩn Odoo | define | models/stock_warehouse.py:24 |
| stock | Chuẩn Odoo | extend | populate/stock.py:19 |
| purchase_stock | Chuẩn Odoo | extend | models/stock.py:16 |
| xb_foreign_trade | Tùy chỉnh Xboss | extend | models/stock_warehouse.py:4 |
| xb_product_cost_by_warehouse | Tùy chỉnh Xboss | extend | models/stock_warehouse.py:4 |
| xb_stock_inter_transfer | Tùy chỉnh Xboss | extend | models/stock_warehouse.py:7 |
| xb_stock_asset | Tùy chỉnh Xboss | extend | models/stock_warehouse.py:4 |
| xb_stock_valuation_semi_automatic_by_warehouse | Tùy chỉnh Xboss | extend | models/stock_warehouse.py:4 |
| xb_product_cost_by_warehouse_specific_identification | Tùy chỉnh Xboss | extend | models/stock_warehouse.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Warehouse | `name` | Char | Chuẩn Odoo | True | - | _default_name | - | - | stock:36 | - |
| Active | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | stock:37 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | True | True | lambda self: self.env.company | - | res.company | stock:38 | - |
| Address | `partner_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.company.partner_id | - | res.partner | stock:42 | - |
| View Location | `view_location_id` | Many2one | Chuẩn Odoo | True | - | - | - | stock.location | stock:43 | - |
| Location Stock | `lot_stock_id` | Many2one | Chuẩn Odoo | True | - | - | - | stock.location | stock:47 | - |
| Short Name | `code` | Char | Chuẩn Odoo | True | - | - | - | - | stock:51 | - |
| Routes | `route_ids` | Many2many | Chuẩn Odoo | - | - | - | - | stock.route | stock:52 | - |
| Incoming Shipments | `reception_steps` | Selection | Chuẩn Odoo | True | - | one_step | - | `one_step` = Receive goods directly (1 step); `two_steps` = Receive goods in input and then stock (2 steps); `three_steps` = Receive goods in input, then quality and then stock (3 steps) | stock:57 | - |
| Outgoing Shipments | `delivery_steps` | Selection | Chuẩn Odoo | True | - | ship_only | - | `ship_only` = Deliver goods directly (1 step); `pick_ship` = Send goods in output and then deliver (2 steps); `pick_pack_ship` = Pack goods, send goods in output and then deliver (3 steps) | stock:63 | - |
| Input Location | `wh_input_stock_loc_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.location | stock:69 | - |
| Quality Control Location | `wh_qc_stock_loc_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.location | stock:70 | - |
| Output Location | `wh_output_stock_loc_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.location | stock:71 | - |
| Packing Location | `wh_pack_stock_loc_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.location | stock:72 | - |
| MTO rule | `mto_pull_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.rule | stock:73 | - |
| Pick Type | `pick_type_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.picking.type | stock:74 | - |
| Pack Type | `pack_type_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.picking.type | stock:75 | - |
| Out Type | `out_type_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.picking.type | stock:76 | - |
| In Type | `in_type_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.picking.type | stock:77 | - |
| Internal Type | `int_type_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.picking.type | stock:78 | - |
| Crossdock Route | `crossdock_route_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.route | stock:79 | - |
| Receipt Route | `reception_route_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.route | stock:80 | - |
| Delivery Route | `delivery_route_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.route | stock:81 | - |
| Resupply From | `resupply_wh_ids` | Many2many | Chuẩn Odoo | - | - | - | - | stock.warehouse | stock:82 | - |
| Resupply Routes | `resupply_route_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.route | stock:85 | - |
| - | `sequence` | Integer | Chuẩn Odoo | - | - | 10 | - | - | stock:88 | - |
| Buy to Resupply | `buy_to_resupply` | Boolean | Chuẩn Odoo | - | - | True | - | - | purchase_stock:19 | - |
| Buy rule | `buy_pull_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.rule | purchase_stock:21 | - |
| Enable Foreign Import/Export | `import_to_resupply` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_foreign_trade:7 | - |
| Foreign Import rule | `buy_import_pull_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.rule | xb_foreign_trade:12 | - |
| Foreign MTO rule | `foreign_mto_pull_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.rule | xb_foreign_trade:17 | - |
| Import - Custom Location | `imp_custom_zone_loc_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.location | xb_foreign_trade:21 | - |
| Export - Custom Location | `exp_custom_zone_loc_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.location | xb_foreign_trade:27 | - |
| Foreign Import Type | `imp_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.picking.type | xb_foreign_trade:33 | - |
| Import Customs Clearance | `imp_custom_zone_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.picking.type | xb_foreign_trade:38 | - |
| Export Customs Clearance | `exp_custom_zone_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.picking.type | xb_foreign_trade:43 | - |
| Foreign Export Type | `exp_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.picking.type | xb_foreign_trade:48 | - |
| Import Route | `import_route_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.route | xb_foreign_trade:53 | - |
| Export Route | `export_route_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.route | xb_foreign_trade:58 | - |
| Inventory Valuation | `property_valuation` | Selection | Tùy chỉnh Xboss | - | - | - | - | `manual_periodic` = Manual; `real_time` = Automated | xb_product_cost_by_warehouse:7 | xb_stock_valuation_semi_automatic_by_warehouse |
| Costing Method | `property_cost_method` | Selection | Tùy chỉnh Xboss | - | - | - | - | `standard` = Standard Price; `fifo` = First In First Out (FIFO); `average` = Average Cost (AVCO) | xb_product_cost_by_warehouse:14 | xb_product_cost_by_warehouse_specific_identification |
| Stock Journal | `property_stock_journal` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_product_cost_by_warehouse:23 | - |
| Stock Valuation Account | `property_stock_valuation_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_product_cost_by_warehouse:26 | - |
| Inter-Warehouse Transfer | `int_wh_steps` | Selection | Tùy chỉnh Xboss | - | True | int_one_step | - | `INT_WH_STEP` | xb_stock_inter_transfer:13 | - |
| Internal Receipt | `int_wh_receipt_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.picking.type | xb_stock_inter_transfer:14 | - |
| Internal Delivery | `int_wh_delivery_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.picking.type | xb_stock_inter_transfer:15 | - |
| Inter-Warehouse Rule | `int_wh_rule_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.rule | xb_stock_inter_transfer:16 | - |
| Asset Allocation Type | `asset_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | stock.picking.type | xb_stock_asset:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | stock |
| `buy_to_resupply` | field_default | True | purchase_stock |
| `company_id` | field_default | lambda self: self.env.company | stock |
| `company_id` | create_override | - | stock |
| `delivery_steps` | field_default | ship_only | stock |
| `field_name` | create_override | - | stock |
| `import_to_resupply` | create_override | - | xb_foreign_trade |
| `int_wh_steps` | field_default | int_one_step | xb_stock_inter_transfer |
| `int_wh_steps` | create_override | - | xb_stock_inter_transfer |
| `location_id` | create_override | - | stock |
| `name` | field_default | _default_name | stock |
| `partner_id` | field_default | lambda self: self.env.company.partner_id | stock |
| `reception_steps` | field_default | one_step | stock |
| `sequence` | field_default | 10 | stock |
| `view_location_id` | create_override | - | stock |
| `warehouse_id` | create_override | - | stock |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_company_id` | company_id | - | stock/models/stock_warehouse.py:96 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `warehouse_name_uniq` | unique(name, company_id) | The name of the warehouse must be unique per company! | stock/models/stock_warehouse.py:24 |
| SQL `warehouse_code_uniq` | unique(code, company_id) | The short name of the warehouse must be unique per company! | stock/models/stock_warehouse.py:24 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Routes | `action_view_all_routes` | object | - | - | - | stock |
| locations | `%(stock.action_prod_inv_location_form)d` | action | - | - | - | xb_product_cost_by_warehouse |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_all_routes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:1094 | Không | - | - | - | - | - | - | - |
| 2 | purchase_stock | Chuẩn Odoo | models/stock.py:47 | Có | 0/2 | - | - | - | - | - | - |
| 3 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:361 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |
| 4 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_warehouse.py:140 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_get_picking_type_create_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:987 | Không | - | - | - | - | - | - | gọi _get_input_output_locations |
| 2 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:157 | Có | 0/3 | exp_custom_zone_type_id, exp_type_id, imp_custom_zone_type_id, imp_type_id | - | - | - | - | ghi đè chuẩn; ref xb_foreign_trade.xb_stock_location_customers_export; gọi _get_input_output_locations |
| 3 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_warehouse.py:78 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _get_inter_warehouse_picking_type_create_values |
| 4 | xb_stock_asset | Tùy chỉnh Xboss | models/stock_warehouse.py:21 | Có | 0/2 | asset_type_id | - | - | - | - | ghi đè chuẩn |

### `_get_picking_type_update_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:957 | Không | - | - | - | - | - | - | gọi _get_input_output_locations |
| 2 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:132 | Có | 0/3 | exp_custom_zone_type_id, exp_type_id, imp_custom_zone_type_id, imp_type_id | - | - | - | - | ghi đè chuẩn; gọi _get_input_output_locations |
| 3 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_warehouse.py:120 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _get_inter_warehouse_picking_type_update_values |
| 4 | xb_stock_asset | Tùy chỉnh Xboss | models/stock_warehouse.py:36 | Có | 0/2 | asset_type_id | - | - | - | - | ghi đè chuẩn; ref xb_stock_asset.stock_location_asset |

### `_get_sequence_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:1046 | Không | - | - | - | - | - | - | - |
| 2 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:103 | Có | 0/2 | exp_custom_zone_type_id, exp_type_id, imp_custom_zone_type_id, imp_type_id | - | - | - | - | ghi đè chuẩn |
| 3 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_warehouse.py:60 | Có | 0/2 | int_wh_delivery_id, int_wh_receipt_id | - | - | - | - | ghi đè chuẩn |
| 4 | xb_stock_asset | Tùy chỉnh Xboss | models/stock_warehouse.py:11 | Có | 0/2 | asset_type_id | - | - | - | - | ghi đè chuẩn |

### `_update_name_and_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:922 | Không | - | name | - | - | 1 | - | - |
| 2 | purchase_stock | Chuẩn Odoo | models/stock.py:63 | Có | 0/3 | name | - | - | - | - | - |
| 3 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:343 | Có | 0/2 | name | - | - | - | - | ghi đè chuẩn |
| 4 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_warehouse.py:145 | Có | 0/2 | name | - | - | - | - | ghi đè chuẩn |

### `get_rules_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:774 | Không | - | - | - | - | - | - | gọi _get_partner_locations |
| 2 | purchase_stock | Chuẩn Odoo | models/stock.py:52 | Có | 0/2 | - | - | - | - | - | - |
| 3 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:264 | Có | 0/5 | foreign_export, foreign_import | - | - | - | - | ghi đè chuẩn; ref xb_foreign_trade.xb_stock_location_customers_export; gọi _get_input_output_locations,_get_partner_locations |
| 4 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_warehouse.py:18 | Có | 0/3 | int_one_step, int_two_step | - | - | - | - | ghi đè chuẩn; gọi _get_transit_locations |

### `_get_global_route_rules_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:402 | Không | - | - | - | - | - | - | gọi _generate_global_route_rules_values |
| 2 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:220 | Có | 0/4 | buy_import_pull_id, foreign_mto_pull_id | - | - | - | - | ghi đè chuẩn; gọi _find_or_create_global_route,_format_rulename,_get_input_output_locations |
| 3 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_warehouse.py:34 | Có | 0/5 | warehouse_ids | - | - | - | - | ghi đè chuẩn; gọi _find_global_route,_format_rulename,_get_transit_locations |

### `_get_routes_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:500 | Không | - | - | - | - | - | - | gọi _format_routename |
| 2 | purchase_stock | Chuẩn Odoo | models/stock.py:58 | Có | 0/2 | - | - | - | - | - | gọi _get_receive_routes_values |
| 3 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:283 | Có | 0/3 | export_route_id, import_route_id | - | - | - | - | ghi đè chuẩn; gọi _format_routename,_get_receive_routes_values |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:109 | Có | 1/3 | company_id, field_name, location_id, view_location_id, warehouse_id | tạo ?; tạo stock.location; tạo stock.location | - | - | - | ref stock.stock_location_locations; gọi _check_multiwarehouse_group,_get_locations_values,_update_partner_data |
| 2 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:398 | Có | 1/0 | import_to_resupply | tạo ? | - | - | - | ghi đè chuẩn |
| 3 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_warehouse.py:156 | Có | 1/0 | int_wh_steps | tạo ? | - | - | - | ghi đè chuẩn |

### `_create_or_update_sequences_and_picking_types`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:323 | Không | - | name, company_id, return_picking_type_id | tạo ?; tạo ? | - | 2 | - | gọi _get_picking_type_create_values,_get_picking_type_update_values,_get_sequence_values |
| 2 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_warehouse.py:167 | Có | 0/4 | return_picking_type_id | - | - | - | - | ghi đè chuẩn |

### `_generate_global_route_rules_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:419 | Không | - | - | - | - | - | - | gọi _find_or_create_global_route,_format_rulename,get_rules_dict |
| 2 | purchase_stock | Chuẩn Odoo | models/stock.py:23 | Có | 0/3 | buy_pull_id | - | - | - | - | gọi _find_or_create_global_route,_format_rulename |

### `_get_locations_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:627 | Không | - | - | - | - | - | - | gọi _valid_barcode |
| 2 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:78 | Có | 0/7 | exp_custom_zone_loc_id, imp_custom_zone_loc_id | - | - | - | - | ghi đè chuẩn; gọi _valid_barcode |

### `_get_rule_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:834 | Không | - | - | - | - | - | - | gọi _format_rulename |
| 2 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:330 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn; gọi get_rules_dict |

### `_update_location_delivery`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:950 | Không | - | active | - | - | - | - | - |
| 2 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:358 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_update_location_reception`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:946 | Không | - | active | - | - | - | - | - |
| 2 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:352 | Có | 0/3 | active | - | - | - | - | ghi đè chuẩn |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:289 | Có | 0/2 | - | - | - | - | - | gọi _check_multiwarehouse_group |
| 2 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:393 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn; gọi _delete_foreign_trade_stuff |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:163 | Có | 10/4 | active, depend | - | - | - | Changing the company of this record is forbidden at this point, you should rather archive it and create a new one.; You still have ongoing operations for picking types %s in warehouse %s; %s use defau | gọi _check_multiwarehouse_group |
| 2 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:366 | Có | 1/2 | - | - | - | - | - | ghi đè chuẩn; gọi switch_foreign_trade |

### `_check_delivery_resupply`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:884 | Không | - | active, location_src_id, procure_method | tạo ? | - | - | - | gọi _find_global_route,_get_global_route_rules_values,_get_rule_values |

### `_check_multiwarehouse_group`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:294 | Không | - | implied_ids, users | tạo res.config.settings | 1 | 1 | - | ref base.group_user,stock.group_stock_multi_warehouses,stock.group_stock_multi_locations |

### `_check_reception_resupply`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:910 | Không | - | - | ghi stock.rule | - | - | - | - |

### `_create_missing_foreign_trade_picking_types`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:65 | Không | - | - | - | - | - | - | - |

### `_create_missing_locations`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:697 | Không | - | - | tạo stock.location | - | - | - | - |

### `_create_or_update_global_routes_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:368 | Không | - | warehouse_id | tạo stock.rule | - | - | - | gọi _get_global_route_rules_values |

### `_create_or_update_route`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:448 | Không | - | active, route_id | tạo stock.route | - | - | - | gọi _find_existing_rule_or_create,_get_routes_values,_get_rule_values,get_rules_dict |

### `_create_or_update_sequences_and_inter_warehouse_picking_types`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_warehouse.py:176 | Không | - | name, return_picking_type_id | tạo ?; tạo ? | - | 2 | - | gọi _get_inter_warehouse_picking_type_create_values,_get_inter_warehouse_picking_type_update_values,_get_sequence_values |

### `_default_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:32 | Không | - | - | - | - | - | - | - |

### `_delete_foreign_trade_stuff`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:381 | Không | - | - | - | - | - | - | - |

### `_find_existing_rule_or_create`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:611 | Không | - | active | tạo stock.rule | - | - | - | - |

### `_find_global_route`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:384 | Không | - | - | - | - | - | - | gọi _find_or_create_global_route |

### `_find_or_create_global_route`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:387 | Không | - | - | - | - | 2 | Can't find any generic route %s. | ref xml_id |

### `_format_routename`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:1088 | Không | - | - | - | - | - | - | gọi _get_route_name |

### `_format_rulename`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:1080 | Không | - | - | - | - | - | - | - |

### `_get_input_output_locations`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:750 | Không | - | - | - | - | - | - | - |

### `_get_inter_warehouse_picking_type_create_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_warehouse.py:83 | Không | - | - | - | - | - | - | gọi _get_transit_locations |

### `_get_inter_warehouse_picking_type_update_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_warehouse.py:126 | Không | - | - | - | - | - | - | - |

### `_get_inter_warehouse_route_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:820 | Không | - | - | - | - | - | - | - |

### `_get_partner_locations`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:758 | Không | - | - | - | - | - | Can't find any customer or supplier location. | ref stock.stock_location_customers,stock.stock_location_suppliers |

### `_get_receive_routes_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:575 | Không | - | - | - | - | - | - | gọi _format_routename |

### `_get_receive_rules_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:804 | Không | - | - | - | - | - | - | - |

### `_get_route_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:771 | Không | - | - | - | - | - | - | - |

### `_get_supply_pull_rules_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:865 | Không | - | active | - | - | - | - | gọi _get_rule_values |

### `_get_transit_locations`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:754 | Không | - | - | - | - | - | - | ref stock.stock_location_inter_wh |

### `_get_warehouse_id_from_context`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:671 | Không | - | - | - | - | - | - | - |

### `_onchange_company_id`
Decorator: `api.onchange('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:96 | Không | - | - | - | - | - | - | ref base.group_user,stock.group_stock_multi_warehouses,stock.group_stock_multi_locations |

### `_populate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | populate/stock.py:25 | Có | 2/0 | - | tạo res.config.settings | 1 | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | populate/stock.py:38 | Không | - | - | - | - | - | - | - |

### `_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_warehouse.py:216 | Có | 2/1 | - | - | - | 1 | - | - |

### `_update_partner_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:312 | Không | - | - | ghi res.partner; ghi res.partner | - | - | - | - |

### `_update_reception_delivery_resupply`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:874 | Không | - | - | - | - | - | - | - |

### `_valid_barcode`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:690 | Không | - | - | - | - | - | - | - |

### `action_view_all_routes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:1099 | Không | - | - | - | - | - | - | mở stock.route; gọi _get_all_routes |

### `copy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:154 | Có | 4/0 | - | - | - | - | - | - |

### `create_resupply_routes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:715 | Không | - | active | tạo ?; tạo ?; tạo ? | - | - | - | gọi _get_input_output_locations,_get_inter_warehouse_route_values,_get_supply_pull_rules_values,_get_transit_locations |

### `fetch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_warehouse.py:224 | Có | 0/1 | - | - | - | 1 | - | - |

### `get_current_warehouses`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_warehouse.py:1112 | Không | - | - | - | - | - | - | - |

### `switch_foreign_trade`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade | Tùy chỉnh Xboss | models/stock_warehouse.py:374 | Không | - | active | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_warehouse_form | Warehouses | - | - | - | stock |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_warehouse_form | - | menu_warehouse_config | - | stock |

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
| stock_warehouse_comp_rule | Warehouse multi-company | [('company_id', 'in', company_ids)] | - | - | stock |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `stock.group_stock_manager` | RWCD | stock |
| `base.group_user` | R--- | stock |
| `purchase.group_purchase_user` | R--- | purchase_stock |
| `purchase.group_purchase_manager` | R--- | purchase_stock |
| `sales_team.group_sale_salesman` | R--- | sale_stock |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `sales_team.group_sale_salesman` | User: Own Documents Only | base.group_user |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `stock.group_stock_manager` | Administrator | group_stock_user |
| `purchase.group_purchase_user` | User | base.group_user |
| `purchase.group_purchase_manager` | Administrator | group_purchase_user |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| env_ref | Trung bình | xb_foreign_trade/models/stock_warehouse.py:264 get_rules_dict | Tham chiếu cứng: xb_foreign_trade.xb_stock_location_customers_export |
| env_ref | Trung bình | xb_stock_asset/models/stock_warehouse.py:36 _get_picking_type_update_values | Tham chiếu cứng: xb_stock_asset.stock_location_asset |
| env_ref | Trung bình | xb_foreign_trade/models/stock_warehouse.py:157 _get_picking_type_create_values | Tham chiếu cứng: xb_foreign_trade.xb_stock_location_customers_export |
| sudo | Trung bình | xb_stock_inter_transfer/models/stock_warehouse.py:176 _create_or_update_sequences_and_inter_warehouse_picking_types | Chạy quyền hệ thống (2 chỗ) |
| sudo | Trung bình | xb_stock_inter_transfer/models/stock_warehouse.py:216 _search | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_stock_inter_transfer/models/stock_warehouse.py:224 fetch | Chạy quyền hệ thống (1 chỗ) |
| todo_debug | Thấp | xb_foreign_trade/models/stock_warehouse.py:343 _update_name_and_code | Có TODO/FIXME hoặc lệnh print |
| field_not_on_view | Thấp | xb_stock_inter_transfer/models/stock_warehouse.py:13 | Trường int_wh_steps không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_inter_transfer/models/stock_warehouse.py:16 | Trường int_wh_rule_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_asset/models/stock_warehouse.py:7 | Trường asset_type_id không có trên view nào đã quét |
| overrides_core | Thông tin | xb_foreign_trade/models/stock_warehouse.py:398 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_inter_transfer/models/stock_warehouse.py:156 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/stock_warehouse.py:366 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/stock_warehouse.py:393 unlink | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_inter_transfer/models/stock_warehouse.py:167 _create_or_update_sequences_and_picking_types | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/stock_warehouse.py:220 _get_global_route_rules_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_inter_transfer/models/stock_warehouse.py:34 _get_global_route_rules_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/stock_warehouse.py:283 _get_routes_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/stock_warehouse.py:78 _get_locations_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/stock_warehouse.py:264 get_rules_dict | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_inter_transfer/models/stock_warehouse.py:18 get_rules_dict | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/stock_warehouse.py:330 _get_rule_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/stock_warehouse.py:343 _update_name_and_code | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_inter_transfer/models/stock_warehouse.py:145 _update_name_and_code | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/stock_warehouse.py:352 _update_location_reception | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/stock_warehouse.py:358 _update_location_delivery | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/stock_warehouse.py:132 _get_picking_type_update_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_inter_transfer/models/stock_warehouse.py:120 _get_picking_type_update_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_asset/models/stock_warehouse.py:36 _get_picking_type_update_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/stock_warehouse.py:157 _get_picking_type_create_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_inter_transfer/models/stock_warehouse.py:78 _get_picking_type_create_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_asset/models/stock_warehouse.py:21 _get_picking_type_create_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/stock_warehouse.py:103 _get_sequence_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_inter_transfer/models/stock_warehouse.py:60 _get_sequence_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_asset/models/stock_warehouse.py:11 _get_sequence_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_foreign_trade/models/stock_warehouse.py:361 _get_all_routes | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_stock_inter_transfer/models/stock_warehouse.py:140 _get_all_routes | Ghi đè hàm chuẩn Odoo |
