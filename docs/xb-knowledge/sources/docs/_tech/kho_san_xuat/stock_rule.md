# Hồ sơ kỹ thuật: `stock.rule`

Mô tả: Stock Rule  
Loại: model  
Thuộc tính: _description=Stock Rule, _order=sequence, id, _check_company_auto=True

## Số liệu

- Trường: 23 (Xboss 0, chuẩn bị sửa 0)
- Hàm: 15 (ghi đè hàm chuẩn 3, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 4}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| stock | Chuẩn Odoo | define | models/stock_rule.py:30 |
| stock_analytic | Tùy chỉnh Xboss | extend | models/stock_rule.py:4 |
| sale_stock | Chuẩn Odoo | extend | models/stock.py:82 |
| xb_product_manufacturer | Tùy chỉnh Xboss | extend | models/stock.py:58 |
| gt_secondary_uom | Tùy chỉnh Xboss | extend | models/stock.py:214 |
| xb_stock_inter_transfer | Tùy chỉnh Xboss | extend | models/stock_rule.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Chuẩn Odoo | True | - | - | - | - | stock:44 | - |
| Active | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | stock:47 | - |
| Propagation of Procurement Group | `group_propagation_option` | Selection | Chuẩn Odoo | - | - | propagate | - | `none` = Leave Empty; `propagate` = Propagate; `fixed` = Fixed | stock:50 | - |
| Fixed Procurement Group | `group_id` | Many2one | Chuẩn Odoo | - | - | - | - | procurement.group | stock:54 | - |
| Action | `action` | Selection | Chuẩn Odoo | True | - | pull | - | `pull` = Pull From; `push` = Push To; `pull_push` = Pull & Push | stock:55 | - |
| Sequence | `sequence` | Integer | Chuẩn Odoo | - | - | 20 | - | - | stock:58 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.company | - | res.company | stock:59 | - |
| Destination Location | `location_dest_id` | Many2one | Chuẩn Odoo | True | - | - | - | stock.location | stock:62 | - |
| Source Location | `location_src_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.location | stock:63 | - |
| Route | `route_id` | Many2one | Chuẩn Odoo | True | - | - | - | stock.route | stock:64 | - |
| Route Company | `route_company_id` | Many2one | Chuẩn Odoo | - | - | - | related `route_id.company_id` | - | stock:65 | - |
| Supply Method | `procure_method` | Selection | Chuẩn Odoo | True | - | make_to_stock | - | `make_to_stock` = Take From Stock; `make_to_order` = Trigger Another Rule; `mts_else_mto` = Take From Stock, if unavailable, Trigger Another Rule | stock:66 | - |
| Route Sequence | `route_sequence` | Integer | Chuẩn Odoo | - | - | - | related `route_id.sequence` | - | stock:74 | - |
| Operation Type | `picking_type_id` | Many2one | Chuẩn Odoo | True | - | - | - | stock.picking.type | stock:75 | - |
| - | `picking_type_code_domain` | Char | Chuẩn Odoo | - | - | - | compute `_compute_picking_type_code_domain` | - | stock:79 | - |
| Lead Time | `delay` | Integer | Chuẩn Odoo | - | - | 0 | - | - | stock:80 | - |
| Partner Address | `partner_address_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.partner | stock:81 | - |
| Cancel Next Move | `propagate_cancel` | Boolean | Chuẩn Odoo | - | - | False | - | - | stock:85 | - |
| Propagation of carrier | `propagate_carrier` | Boolean | Chuẩn Odoo | - | - | False | - | - | stock:88 | - |
| Warehouse | `warehouse_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.warehouse | stock:91 | - |
| Warehouse to Propagate | `propagate_warehouse_id` | Many2one | Chuẩn Odoo | - | - | - | - | stock.warehouse | stock:92 | - |
| Automatic Move | `auto` | Selection | Chuẩn Odoo | True | - | manual | - | `manual` = Manual Operation; `transparent` = Automatic No Step Added | stock:95 | - |
| - | `rule_message` | Html | Chuẩn Odoo | - | - | - | compute `_compute_action_message` | - | stock:101 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `action` | field_default | pull | stock |
| `active` | field_default | True | stock |
| `auto` | field_default | manual | stock |
| `company_id` | field_default | lambda self: self.env.company | stock |
| `company_id` | default_get | - | stock |
| `company_id` | onchange | ['route_id', 'company_id'] | stock _onchange_route |
| `delay` | field_default | - | stock |
| `group_propagation_option` | field_default | propagate | stock |
| `location_dest_id` | onchange | ['picking_type_id'] | stock _onchange_picking_type |
| `location_src_id` | onchange | ['picking_type_id'] | stock _onchange_picking_type |
| `picking_type_code_domain` | compute | ['action'] | stock |
| `picking_type_id` | onchange | ['route_id', 'company_id'] | stock _onchange_route |
| `procure_method` | field_default | make_to_stock | stock |
| `propagate_cancel` | field_default | - | stock |
| `propagate_carrier` | field_default | - | stock |
| `route_company_id` | related | route_id.company_id | - |
| `route_sequence` | related | route_id.sequence | - |
| `rule_message` | compute | ['action', 'location_dest_id', 'location_src_id', 'picking_type_id', 'procure_method'] | stock |
| `sequence` | field_default | 20 | stock |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_picking_type` | picking_type_id | location_dest_id, location_src_id | stock/models/stock_rule.py:118 |
| `_onchange_route` | route_id, company_id | company_id, picking_type_id | stock/models/stock_rule.py:127 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `picking_type_code_domain` | `_compute_picking_type_code_domain` | Không | action | stock/models/stock_rule.py:179 |
| `rule_message` | `_compute_action_message` | Không | action, location_dest_id, location_src_id, picking_type_id, procure_method | stock/models/stock_rule.py:165 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_company_consistency` | company_id | Rule %s belongs to %s while the route belongs to %s. | stock/models/stock_rule.py:111 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_custom_move_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_rule.py:289 | Không | - | - | - | - | - | - | - |
| 2 | stock_analytic | Tùy chỉnh Xboss | models/stock_rule.py:7 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |
| 3 | sale_stock | Chuẩn Odoo | models/stock.py:85 | Có | 0/2 | - | - | - | - | - | - |

### `_get_stock_move_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_rule.py:295 | Không | - | to_refund | - | - | - | - | gọi _get_custom_move_fields |
| 2 | xb_product_manufacturer | Tùy chỉnh Xboss | models/stock.py:61 | Có | 0/2 | manufacturere_id, secondary_qty | - | - | - | - | ghi đè chuẩn |
| 3 | gt_secondary_uom | Tùy chỉnh Xboss | models/stock.py:217 | Có | 0/2 | secondary_qty, secondary_uom | - | - | - | - | ghi đè chuẩn |

### `_push_prepare_move_copy_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_rule.py:213 | Không | - | - | - | - | 3 | - | - |
| 2 | xb_stock_inter_transfer | Tùy chỉnh Xboss | models/stock_rule.py:9 | Có | 0/2 | res_origin_move_id | - | - | - | - | ghi đè chuẩn |

### `_check_company_consistency`
Decorator: `api.constrains('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_rule.py:111 | Không | - | - | - | - | - | Rule %s belongs to %s while the route belongs to %s. | - |

### `_compute_action_message`
Decorator: `api.depends('action', 'location_dest_id', 'location_src_id', 'picking_type_id', 'procure_method')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_rule.py:165 | Không | - | rule_message | - | - | - | - | - |

### `_compute_picking_type_code_domain`
Decorator: `api.depends('action')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_rule.py:179 | Không | - | picking_type_code_domain | - | - | - | - | - |

### `_get_lead_days`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_rule.py:367 | Không | - | - | - | - | 1 | - | - |

### `_get_message_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_rule.py:144 | Không | - | - | - | - | - | - | gọi _get_message_values |

### `_get_message_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_rule.py:134 | Không | - | - | - | - | - | - | - |

### `_onchange_picking_type`
Decorator: `api.onchange('picking_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_rule.py:118 | Không | - | location_dest_id, location_src_id | - | - | - | - | - |

### `_onchange_route`
Decorator: `api.onchange('route_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_rule.py:127 | Không | - | company_id, picking_type_id | - | - | - | - | - |

### `_run_pull`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_rule.py:234 | Không | - | - | tạo stock.move | - | 1 | - | - |

### `_run_push`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_rule.py:182 | Không | - | date, location_dest_id, move_dest_ids, procure_method | - | - | 1 | - | gọi _push_prepare_move_copy_values |

### `copy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_rule.py:103 | Có | 3/0 | - | - | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/stock_rule.py:38 | Có | 0/2 | company_id | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_rules_form | Rules | tree,form | - | - | stock |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_rules_form | - | menu_warehouse_config | stock.group_adv_location | stock |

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
| product_pulled_flow_comp_rule | product_pulled_flow multi-company | [('company_id', 'in', company_ids + [False])] | - | - | stock |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `stock.group_stock_user` | R--- | stock |
| `stock.group_stock_manager` | RWCD | stock |
| `base.group_user` | R--- | stock |
| `sales_team.group_sale_manager` | RWCD | sale_stock |
| `sales_team.group_sale_salesman` | R--- | sale_stock |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `sales_team.group_sale_salesman` | User: Own Documents Only | base.group_user |
| `sales_team.group_sale_manager` | Administrator | group_sale_salesman_all_leads, mail.group_mail_template_editor |
| `stock.base.group_user` | - | stock.group_production_lot |
| `stock.group_stock_user` | User | base.group_user |
| `stock.group_stock_manager` | Administrator | group_stock_user |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| overrides_core | Thông tin | xb_stock_inter_transfer/models/stock_rule.py:9 _push_prepare_move_copy_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | stock_analytic/models/stock_rule.py:7 _get_custom_move_fields | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_product_manufacturer/models/stock.py:61 _get_stock_move_values | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | gt_secondary_uom/models/stock.py:217 _get_stock_move_values | Ghi đè hàm chuẩn Odoo |
