# Hồ sơ kỹ thuật: `stock.lot`

Mô tả: Lot/Serial  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Lot/Serial, _check_company_auto=True, _order=name, id

## Số liệu

- Trường: 21 (Xboss 5, chuẩn bị sửa 1)
- Hàm: 31 (ghi đè hàm chuẩn 2, ghi đè không gọi super 0)
- Nút: 5 (Xboss 1); báo cáo 2; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 4, 'Thông tin': 2}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| stock | Chuẩn Odoo | define | models/stock_lot.py:23 |
| product_lot_sequence | Tùy chỉnh Xboss | extend | models/stock_lot.py:7 |
| xb_stock_equipment | Tùy chỉnh Xboss | extend | models/stock_lot.py:4 |
| purchase_stock | Chuẩn Odoo | extend | models/stock.py:220 |
| xb_purchase_sale_stock_auto_create_lot | Tùy chỉnh Xboss | extend | models/stock_lot.py:4 |
| xb_purchase_receipt_lot | Tùy chỉnh Xboss | extend | models/stock_lot.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Lot/Serial Number | `name` | Char | Chuẩn bị ghi đè | True | - | lambda self: self._default_name() | - | - | stock:34 | product_lot_sequence |
| Internal Reference | `ref` | Char | Chuẩn Odoo | - | - | - | - | - | stock:37 | - |
| Product | `product_id` | Many2one | Chuẩn Odoo | True | - | - | - | product.product | stock:38 | - |
| Unit of Measure | `product_uom_id` | Many2one | Chuẩn Odoo | - | - | - | related `product_id.uom_id` | uom.uom | stock:43 | - |
| Quants | `quant_ids` | One2many | Chuẩn Odoo | - | True | - | - | stock.quant | stock:46 | - |
| On Hand Quantity | `product_qty` | Float | Chuẩn Odoo | - | - | - | compute `_product_qty` | - | stock:47 | - |
| Description | `note` | Html | Chuẩn Odoo | - | - | - | - | - | stock:48 | - |
| - | `display_complete` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_display_complete` | - | stock:49 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | True | - | lambda self: self.env.company.id | - | res.company | stock:50 | - |
| Transfers | `delivery_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_delivery_ids` | stock.picking | stock:51 | - |
| Delivery order count | `delivery_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_delivery_ids` | - | stock:52 | - |
| - | `last_delivery_partner_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_last_delivery_partner_id` | res.partner | stock:53 | - |
| Properties | `lot_properties` | Properties | Chuẩn Odoo | - | - | - | - | - | stock:54 | - |
| Location | `location_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_single_location` (lưu) | stock.location | stock:55 | - |
| Equipments | `equipment_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | maintenance.equipment | xb_stock_equipment:7 | - |
| Equipment | `equipment_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_equipment_id` (lưu) | maintenance.equipment | xb_stock_equipment:10 | - |
| Maintenances | `maintenance_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | maintenance.request | xb_stock_equipment:12 | - |
| - | `maintenance_history_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_maintenance_history_count` | - | xb_stock_equipment:13 | - |
| Purchase Orders | `purchase_order_ids` | Many2many | Chuẩn Odoo | - | True | - | compute `_compute_purchase_order_ids` | purchase.order | purchase_stock:223 | - |
| Purchase order count | `purchase_order_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_purchase_order_ids` | - | purchase_stock:224 | - |
| Invoice Description | `invoice_description` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_purchase_sale_stock_auto_create_lot:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company.id | stock |
| `company_id` | action_context | allowed_company_ids[0] | stock action_production_lot_form |
| `company_id` | action_context | allowed_company_ids[0] | stock action_product_production_lot_form |
| `delivery_count` | compute | - | stock |
| `delivery_ids` | compute | - | stock |
| `display_complete` | compute | ['name'] | stock |
| `equipment_id` | compute | ['equipment_ids'] | xb_stock_equipment |
| `last_delivery_partner_id` | compute | - | stock |
| `location_id` | compute | ['quant_ids', 'quant_ids.quantity'] | stock |
| `maintenance_history_count` | compute | ['maintenance_ids'] | xb_stock_equipment |
| `name` | field_default | lambda self: self._default_name() | product_lot_sequence |
| `name` | onchange | ['product_id'] | product_lot_sequence onchange_product_id |
| `product_qty` | compute | ['quant_ids', 'quant_ids.quantity'] | stock |
| `product_uom_id` | related | product_id.uom_id | - |
| `purchase_order_count` | compute | ['name'] | purchase_stock |
| `purchase_order_ids` | compute | ['name'] | purchase_stock |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_product_id` | product_id | name | product_lot_sequence/models/stock_lot.py:28 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `product_qty` | `_product_qty` | Không | quant_ids, quant_ids.quantity | stock/models/stock_lot.py:180 |
| `display_complete` | `_compute_display_complete` | Không | name | stock/models/stock_lot.py:112 |
| `delivery_ids` | `_compute_delivery_ids` | Không | - | stock/models/stock_lot.py:121 |
| `delivery_count` | `_compute_delivery_ids` | Không | - | stock/models/stock_lot.py:121 |
| `last_delivery_partner_id` | `_compute_last_delivery_partner_id` | Không | - | stock/models/stock_lot.py:127 |
| `location_id` | `_compute_single_location` | Có | quant_ids, quant_ids.quantity | stock/models/stock_lot.py:138 |
| `equipment_id` | `_compute_equipment_id` | Có | equipment_ids | xb_stock_equipment/models/stock_lot.py:21 |
| `maintenance_history_count` | `_compute_maintenance_history_count` | Không | maintenance_ids | xb_stock_equipment/models/stock_lot.py:16 |
| `purchase_order_ids` | `_compute_purchase_order_ids` | Không | name | purchase_stock/models/stock.py:227 |
| `purchase_order_count` | `_compute_purchase_order_ids` | Không | name | purchase_stock/models/stock.py:227 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_unique_lot` | name, product_id, company_id | The combination of serial number and product must be unique across a company. Following combination contains duplicates:  | stock/models/stock_lot.py:92 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `action_lot_open_transfers` | object | delivery_count == 0 | - | - | stock |
| - | `action_lot_open_quants` | object | - | - | - | stock |
| - | `%(action_stock_report)d` | action | - | - | - | stock |
| - | `action_view_maintenances_history` | object | maintenance_history_count == 0 | - | - | xb_stock_equipment |
| - | `action_view_po` | object | purchase_order_count == 0 or not display_complete | - | - | purchase_stock |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_next_serial`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:81 | Không | - | - | - | - | - | - | - |
| 2 | product_lot_sequence | Tùy chỉnh Xboss | models/stock_lot.py:58 | Có | 3/0 | - | - | - | - | - | ghi đè chuẩn; số CT stock.lot.serial; gọi _get_sequence_policy |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:152 | Có | 2/0 | - | tạo ? | - | - | - | - |
| 2 | product_lot_sequence | Tùy chỉnh Xboss | models/stock_lot.py:38 | Có | 2/0 | - | tạo ? | - | - | - | ghi đè chuẩn; số CT stock.lot.serial; gọi _get_sequence_policy |

### `_check_create`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:104 | Không | - | - | - | - | - | You are not allowed to create a lot or serial number with this operation type. To change this, go on the operation type and tick the box "Create New Lots/Serial Numbers". | - |

### `_check_unique_lot`
Decorator: `api.constrains('name', 'product_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:92 | Không | - | - | - | - | - | The combination of serial number and product must be unique across a company. Following combination contains duplicates:  | - |

### `_compute_delivery_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:121 | Không | - | delivery_count, delivery_ids | - | - | - | - | gọi _find_delivery_ids_by_lot_iterative |

### `_compute_display_complete`
Decorator: `api.depends('name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:112 | Không | - | display_complete | - | - | - | - | - |

### `_compute_equipment_id`
Decorator: `api.depends('equipment_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_equipment | Tùy chỉnh Xboss | models/stock_lot.py:21 | Không | - | equipment_id | - | - | - | - | - |

### `_compute_last_delivery_partner_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:127 | Không | - | last_delivery_partner_id | - | - | - | - | - |

### `_compute_maintenance_history_count`
Decorator: `api.depends('maintenance_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_equipment | Tùy chỉnh Xboss | models/stock_lot.py:16 | Không | - | maintenance_history_count | - | - | - | - | - |

### `_compute_purchase_order_ids`
Decorator: `api.depends('name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/stock.py:227 | Không | - | purchase_order_count, purchase_order_ids | - | - | - | - | - |

### `_compute_single_location`
Decorator: `api.depends('quant_ids', 'quant_ids.quantity')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:138 | Không | - | location_id | - | - | - | - | - |

### `_default_name`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product_lot_sequence | Tùy chỉnh Xboss | models/stock_lot.py:21 | Không | - | - | - | - | - | - | số CT stock.lot.serial; gọi _get_sequence_policy |

### `_find_delivery_ids_by_lot`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:252 | Không | - | - | - | - | - | - | gọi _get_outgoing_domain |

### `_find_delivery_ids_by_lot_iterative`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:296 | Không | - | - | - | - | - | - | gọi _get_outgoing_domain |

### `_get_outgoing_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:245 | Không | - | - | - | - | - | - | - |

### `_get_sequence_policy`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product_lot_sequence | Tùy chỉnh Xboss | models/stock_lot.py:13 | Không | - | - | - | - | 1 | - | - |

### `_product_qty`
Decorator: `api.depends('quant_ids', 'quant_ids.quantity')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:180 | Không | - | product_qty | - | - | - | - | - |

### `_read_group_location_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:30 | Không | - | - | - | - | - | - | - |

### `_search_max_lot_suffix`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_receipt_lot | Tùy chỉnh Xboss | models/stock_lot.py:11 | Không | - | - | - | - | - | - | - |

### `_search_product_qty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:186 | Không | - | - | - | - | - | Invalid domain operator %s; Invalid domain right operand '%s'. It must be of type Integer/Float | - |

### `_set_single_location`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:143 | Không | - | - | - | - | - | You can only move a lot/serial to a new location if it exists in a single location. | - |

### `action_lot_open_quants`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:218 | Không | - | - | - | - | - | - | - |

### `action_lot_open_transfers`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:224 | Không | - | domain, name, res_id, view_mode | - | - | - | - | - |

### `action_view_maintenances_history`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_equipment | Tùy chỉnh Xboss | models/stock_lot.py:28 | Không | - | - | - | - | - | - | - |

### `action_view_po`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_stock | Chuẩn Odoo | models/stock.py:242 | Không | - | - | - | - | - | - | - |

### `copy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:172 | Có | 2/0 | - | - | - | - | - | - |

### `generate_lot_name`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_receipt_lot | Tùy chỉnh Xboss | models/stock_lot.py:54 | Không | - | - | - | - | - | - | gọi generate_lot_name_by_prefix |

### `generate_lot_name_by_prefix`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_receipt_lot | Tùy chỉnh Xboss | models/stock_lot.py:43 | Không | - | - | - | - | - | - | gọi _search_max_lot_suffix |

### `generate_lot_names`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:60 | Không | - | - | - | - | - | - | - |

### `onchange_product_id`
Decorator: `api.onchange('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product_lot_sequence | Tùy chỉnh Xboss | models/stock_lot.py:28 | Không | - | name | - | - | - | - | gọi _get_sequence_policy |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_lot.py:157 | Có | 2/0 | - | - | - | - | You are not allowed to change the product linked to a serial or lot number if some stock moves have already been created with that number. This would lead to inconsistencies in your stock.; Changing t | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_production_lot_form | Lots/Serial Numbers | - | - | {'search_default_group_by_product': 1, 'display_complete': True, 'default_company_id': allowed_company_ids[0]} | stock |
| action_product_production_lot_form | Lots/Serial Numbers | - | - | {'search_default_group_by_product': 1, 'display_complete': True, 'default_company_id': allowed_company_ids[0]} | stock |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_production_lot_form | - | menu_stock_inventory_control | stock.group_production_lot | stock |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_lot_label | Lot/Serial Number (PDF) | qweb-pdf | stock.report_lot_label | product.paperformat_label_sheet | stock |
| label_lot_template | Lot/Serial Number (ZPL) | qweb-text | stock.label_lot_template_view | - | stock |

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

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| stock.lot.serial | Serial Numbers | - | 7 | - | stock |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `stock.group_stock_user` | RWCD | stock |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `stock.group_stock_user` | User | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | product_lot_sequence/models/stock_lot.py:13 _get_sequence_policy | Chạy quyền hệ thống (1 chỗ) |
| field_not_on_view | Thấp | xb_stock_equipment/models/stock_lot.py:7 | Trường equipment_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_equipment/models/stock_lot.py:10 | Trường equipment_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_equipment/models/stock_lot.py:12 | Trường maintenance_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_sale_stock_auto_create_lot/models/stock_lot.py:7 | Trường invoice_description không có trên view nào đã quét |
| overrides_core | Thông tin | product_lot_sequence/models/stock_lot.py:58 _get_next_serial | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | product_lot_sequence/models/stock_lot.py:38 create | Ghi đè hàm chuẩn Odoo |
