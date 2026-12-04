# Hồ sơ kỹ thuật: `stock.location`

Mô tả: Inventory Locations  
Loại: model  
Thuộc tính: _description=Inventory Locations, _parent_name=location_id, _parent_store=True, _order=complete_name, id, _rec_name=complete_name, _rec_names_search=['complete_name', 'barcode'], _check_company_auto=True

## Số liệu

- Trường: 38 (Xboss 6, chuẩn bị sửa 2)
- Hàm: 26 (ghi đè hàm chuẩn 1, ghi đè không gọi super 1)
- Nút: 2 (Xboss 0); báo cáo 1; cron 0; record rule 1
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| stock | Chuẩn Odoo | define | models/stock_location.py:15 |
| stock | Chuẩn Odoo | extend | populate/stock.py:76 |
| stock_account | Chuẩn Odoo | extend | models/stock_location.py:7 |
| stock_no_negative | Tùy chỉnh Xboss | extend | models/stock_location.py:8 |
| xb_stock | Tùy chỉnh Xboss | extend | models/stock_location.py:4 |
| xb_foreign_trade | Tùy chỉnh Xboss | extend | models/stock_location.py:4 |
| xb_stock_asset | Tùy chỉnh Xboss | extend | models/stock_location.py:4 |
| xb_account_asset_tool | Tùy chỉnh Xboss | extend | models/stock_location.py:5 |
| xb_stock_account | Tùy chỉnh Xboss | extend | models/stock_location.py:4 |
| xb_stock_costprice | Tùy chỉnh Xboss | extend | models/stock_location.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Location Name | `name` | Char | Chuẩn Odoo | True | - | - | - | - | stock:32 | - |
| Full Location Name | `complete_name` | Char | Chuẩn Odoo | - | - | - | compute `_compute_complete_name` (lưu) | - | stock:33 | - |
| Active | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | stock:34 | - |
| Location Type | `usage` | Selection | Chuẩn bị ghi đè | True | - | internal | - | `supplier` = Vendor Location; `view` = View; `internal` = Internal Location; `customer` = Customer Location; `inventory` = Inventory Loss; `production` = Production; `transit` = Transit Location | stock:35 | xb_stock_asset |
| Parent Location | `location_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.location | stock:51 | - |
| Contains | `child_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.location | stock:54 | - |
| Internal locations among descendants | `child_internal_location_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_child_internal_location_ids` | stock.location | stock:55 | - |
| Additional Information | `comment` | Html | Chuẩn Odoo | - | - | - | - | - | stock:62 | - |
| Corridor (X) | `posx` | Integer | Chuẩn Odoo | - | - | 0 | - | - | stock:63 | - |
| Shelves (Y) | `posy` | Integer | Chuẩn Odoo | - | - | 0 | - | - | stock:64 | - |
| Height (Z) | `posz` | Integer | Chuẩn Odoo | - | - | 0 | - | - | stock:65 | - |
| - | `parent_path` | Char | Chuẩn Odoo | - | - | - | - | - | stock:66 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.company | - | res.company | stock:67 | - |
| Is a Scrap Location? | `scrap_location` | Boolean | Chuẩn Odoo | - | - | False | - | - | stock:71 | - |
| Is a Return Location? | `return_location` | Boolean | Chuẩn Odoo | - | - | - | - | - | stock:72 | - |
| Replenish Location | `replenish_location` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_replenish_location` (lưu) | - | stock:73 | - |
| Removal Strategy | `removal_strategy_id` | Many2one | Chuẩn Odoo | - | - | - | - | product.removal | stock:75 | - |
| Putaway Rules | `putaway_rule_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.putaway.rule | stock:86 | - |
| Barcode | `barcode` | Char | Chuẩn Odoo | - | - | - | - | - | stock:87 | - |
| - | `quant_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.quant | stock:88 | - |
| Inventory Frequency (Days) | `cyclic_inventory_frequency` | Integer | Chuẩn Odoo | - | - | 0 | - | - | stock:89 | - |
| Last Effective Inventory | `last_inventory_date` | Date | Chuẩn Odoo | - | True | - | - | - | stock:90 | - |
| Next Expected Inventory | `next_inventory_date` | Date | Chuẩn Odoo | - | - | - | compute `_compute_next_inventory_date` (lưu) | - | stock:91 | - |
| - | `warehouse_view_ids` | One2many | Chuẩn Odoo | - | True | - | - | stock.warehouse | stock:92 | - |
| Warehouse | `warehouse_id` | Many2one | Chuẩn bị ghi đè | - | - | - | compute `_compute_warehouse_id` (lưu) | stock.warehouse | stock:93 | xb_stock |
| Storage Category | `storage_category_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.storage.category | stock:94 | - |
| - | `outgoing_move_line_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.move.line | stock:95 | - |
| - | `incoming_move_line_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.move.line | stock:96 | - |
| Net Weight | `net_weight` | Float | Chuẩn Odoo | - | - | - | compute `_compute_weight` | - | stock:97 | - |
| Forecasted Weight | `forecast_weight` | Float | Chuẩn Odoo | - | - | - | compute `_compute_weight` | - | stock:98 | - |
| Stock Valuation Account (Incoming) | `valuation_in_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | stock_account:10 | - |
| Stock Valuation Account (Outgoing) | `valuation_out_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | stock_account:17 | - |
| - | `allow_negative_stock` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | stock_no_negative:11 | - |
| Block Valuation Entry on Return | `block_valuation_entry_on_return` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_stock:9 | - |
| Is Customs Clearance Location | `is_custom_clearance` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_foreign_trade:7 | - |
| Customs Authority | `custom_authority_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | xb_foreign_trade:11 | - |
| Account Assets Conditions | `account_assets_condition_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | stock.location.account.assets.condition | xb_account_asset_tool:8 | - |
| Valuation Account | `valuation_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_stock_account:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | stock |
| `barcode` | default_get | - | stock |
| `block_valuation_entry_on_return` | field_default | - | xb_stock |
| `child_internal_location_ids` | compute | ['child_ids.usage', 'child_ids.child_internal_location_ids'] | stock |
| `company_id` | field_default | lambda self: self.env.company | stock |
| `company_id` | button_context | company_id | stock %(location_open_putaway)d |
| `complete_name` | compute | ['name', 'location_id.complete_name', 'usage'] | stock |
| `cyclic_inventory_frequency` | field_default | - | stock |
| `forecast_weight` | compute | ['outgoing_move_line_ids.quantity_product_uom', 'incoming_move_line_ids.quantity_product_uom', 'outgoing_move_line_ids.state', 'incoming_move_line_ids.state', 'outgoing_move_line_ids.product_id.weight | stock |
| `net_weight` | compute | ['outgoing_move_line_ids.quantity_product_uom', 'incoming_move_line_ids.quantity_product_uom', 'outgoing_move_line_ids.state', 'incoming_move_line_ids.state', 'outgoing_move_line_ids.product_id.weight | stock |
| `next_inventory_date` | compute | ['cyclic_inventory_frequency', 'last_inventory_date', 'usage', 'company_id'] | stock |
| `posx` | field_default | - | stock |
| `posy` | field_default | - | stock |
| `posz` | field_default | - | stock |
| `replenish_location` | compute | ['usage'] | stock |
| `scrap_location` | field_default | - | stock |
| `scrap_location` | onchange | ['usage'] | stock _onchange_usage |
| `usage` | field_default | internal | xb_stock_asset |
| `warehouse_id` | compute | ['warehouse_view_ids', 'location_id'] | stock |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_usage` | usage | scrap_location | stock/models/stock_location.py:161 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `complete_name` | `_compute_complete_name` | Có | name, location_id.complete_name, usage | stock/models/stock_location.py:114 |
| `child_internal_location_ids` | `_compute_child_internal_location_ids` | Không | child_ids.usage, child_ids.child_internal_location_ids | stock/models/stock_location.py:155 |
| `replenish_location` | `_compute_replenish_location` | Có | usage | stock/models/stock_location.py:166 |
| `next_inventory_date` | `_compute_next_inventory_date` | Có | cyclic_inventory_frequency, last_inventory_date, usage, company_id | stock/models/stock_location.py:122 |
| `warehouse_id` | `_compute_warehouse_id` | Có | warehouse_view_ids, location_id | stock/models/stock_location.py:140 |
| `net_weight` | `_compute_weight` | Không | outgoing_move_line_ids.quantity_product_uom, incoming_move_line_ids.quantity_product_uom, outgoing_move_line_ids.state, incoming_move_line_ids.state, outgoing_move_line_ids.product_id.weight, outgoing | stock/models/stock_location.py:107 |
| `forecast_weight` | `_compute_weight` | Không | outgoing_move_line_ids.quantity_product_uom, incoming_move_line_ids.quantity_product_uom, outgoing_move_line_ids.state, incoming_move_line_ids.state, outgoing_move_line_ids.product_id.weight, outgoing | stock/models/stock_location.py:107 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_replenish_location` | replenish_location, location_id, usage | Another parent/sub replenish location %s exists, if you wish to change it, uncheck it first | stock/models/stock_location.py:172 |
| `_check_scrap_location` | scrap_location | You cannot set a location as a scrap location when it assigned as a destination location for a manufacturing type operation. | stock/models/stock_location.py:181 |
| SQL `barcode_company_uniq` | unique (barcode,company_id) | The barcode for a location must be unique per company! | stock/models/stock_location.py:15 |
| SQL `inventory_freq_nonneg` | check(cyclic_inventory_frequency >= 0) | The inventory frequency (days) for a location must be non-negative | stock/models/stock_location.py:15 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Putaway Rules | `%(location_open_putaway)d` | action | - | stock.group_stock_multi_locations | - | stock |
| Current Stock | `%(location_open_quants)d` | action | - | - | - | stock |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_should_be_valued`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/stock_location.py:25 | Không | - | - | - | - | - | - | - |
| 2 | xb_stock_costprice | Tùy chỉnh Xboss | models/stock_location.py:10 | Không | - | - | - | - | - | - | **ghi đè không super**; ghi đè chuẩn |

### `_check_access_putaway`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:376 | Không | - | - | - | - | - | - | - |

### `_check_can_be_used`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:379 | Không | - | - | - | - | - | - | gọi _get_weight |

### `_check_replenish_location`
Decorator: `api.constrains('replenish_location', 'location_id', 'usage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:172 | Không | - | - | - | - | - | Another parent/sub replenish location %s exists, if you wish to change it, uncheck it first | - |

### `_check_scrap_location`
Decorator: `api.constrains('scrap_location')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:181 | Không | - | - | - | - | - | You cannot set a location as a scrap location when it assigned as a destination location for a manufacturing type operation. | - |

### `_child_of`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:456 | Không | - | - | - | - | - | - | - |

### `_compute_child_internal_location_ids`
Decorator: `api.depends('child_ids.usage', 'child_ids.child_internal_location_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:155 | Không | - | child_internal_location_ids | - | - | - | - | - |

### `_compute_complete_name`
Decorator: `api.depends('name', 'location_id.complete_name', 'usage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:114 | Không | - | complete_name | - | - | - | - | - |

### `_compute_next_inventory_date`
Decorator: `api.depends('cyclic_inventory_frequency', 'last_inventory_date', 'usage', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:122 | Không | - | next_inventory_date | - | - | - | The selected Inventory Frequency (Days) creates a date too far into the future. | - |

### `_compute_replenish_location`
Decorator: `api.depends('usage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:166 | Không | - | replenish_location | - | - | - | - | - |

### `_compute_warehouse_id`
Decorator: `api.depends('warehouse_view_ids', 'location_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:140 | Không | - | warehouse_id | - | - | - | - | - |

### `_compute_weight`
Decorator: `api.depends('outgoing_move_line_ids.quantity_product_uom', 'incoming_move_line_ids.quantity_product_uom', 'outgoing_move_line_ids.state', 'incoming_move_line_ids.state', 'outgoing_move_line_ids.product_id.weight', 'outgoing_move_line_ids.product_id.weight', 'quant_ids.quantity', 'quant_ids.product_id.weight')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:107 | Không | - | forecast_weight, net_weight | - | - | - | - | gọi _get_weight |

### `_get_next_inventory_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:343 | Không | - | - | - | - | - | - | - |

### `_get_putaway_strategy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:262 | Không | - | - | - | - | - | - | gọi _check_access_putaway |

### `_get_recursive_children`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock | Tùy chỉnh Xboss | models/stock_location.py:16 | Không | - | - | - | - | - | - | - |

### `_get_weight`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:425 | Không | - | - | - | - | - | - | - |

### `_onchange_usage`
Decorator: `api.onchange('usage')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:161 | Không | - | scrap_location | - | - | - | - | - |

### `_populate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | populate/stock.py:82 | Có | 0/13 | location_id, storage_category_id, usage | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | populate/stock.py:149 | Không | - | - | - | - | - | - | - |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:256 | Có | 2/0 | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:250 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:26 | Có | 0/2 | barcode | - | - | - | - | - |

### `get_sublocations`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock | Tùy chỉnh Xboss | models/stock_location.py:12 | Không | - | - | - | - | - | - | - |

### `name_create`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:236 | Có | 1/0 | - | tạo ? | - | - | - | gọi create |

### `should_bypass_reservation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:372 | Không | - | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_location.py:186 | Có | 3/3 | active | - | - | - | This location's usage cannot be changed to view as it contains products.; You cannot change the location type or its use as a scrap location as there are products reserved in this location. Please unr | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_storage_category_locations | Locations | tree,form | [('storage_category_id', '=', active_id)] | - | stock |
| action_location_form | Locations | tree,form | - | {'search_default_in_location':1} | stock |
| action_prod_inv_location_form | Locations | tree,form | - | {'search_default_prod_inv_location': 1} | stock |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_location_form | - | menu_warehouse_config | stock.group_stock_multi_locations | stock |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_location_barcode | Location Barcode | qweb-pdf | stock.report_location_barcode | product.paperformat_label_sheet | stock |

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
| stock_location_comp_rule | Location multi-company | [('company_id', 'in', company_ids + [False])] | - | - | stock |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_partner_manager` | R--- | stock |
| `stock.group_stock_manager` | RWCD | stock |
| `base.group_user` | R--- | stock |
| `purchase.group_purchase_user` | R--- | purchase_stock |
| `purchase.group_purchase_manager` | R--- | purchase_stock |
| `project.group_project_user` | R--- | odoo_job_costing_management |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `base.group_partner_manager` | Contact Creation | - |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `project.base.group_user` | - | group_project_milestone |
| `project.group_project_user` | User | base.group_user |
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
| override_without_super | Cao | xb_stock_costprice/models/stock_location.py:10 _should_be_valued | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| overrides_core | Thông tin | xb_stock_costprice/models/stock_location.py:10 _should_be_valued | Ghi đè hàm chuẩn Odoo |
