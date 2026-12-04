# Hồ sơ kỹ thuật: `sale.blanket.order`

Mô tả: Blanket Order  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Blanket Order, _check_company_auto=True

## Số liệu

- Trường: 34 (Xboss 34, chuẩn bị sửa 0)
- Hàm: 24 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 6 (Xboss 6); báo cáo 1; cron 1; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 4, 'Thấp': 2, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| sale_blanket_order | Tùy chỉnh Xboss | define | models/blanket_orders.py:10 |
| xb_sale_blanket_order | Tùy chỉnh Xboss | extend | models/blanket_orders.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Tùy chỉnh Xboss | - | True | Draft | - | - | sale_blanket_order:41 | - |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.partner | sale_blanket_order:42 | - |
| Order lines | `line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | sale.blanket.order.line | sale_blanket_order:46 | - |
| Sale Blanket Order Line count | `line_count` | Integer | Tùy chỉnh Xboss | - | True | - | compute `_compute_line_count` | - | sale_blanket_order:49 | - |
| Product | `product_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `line_ids.product_id` | product.product | sale_blanket_order:54 | - |
| Pricelist | `pricelist_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | product.pricelist | sale_blanket_order:59 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `pricelist_id.currency_id` | res.currency | sale_blanket_order:64 | - |
| Analytic Account | `analytic_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.analytic.account | sale_blanket_order:65 | - |
| Payment Terms | `payment_term_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.payment.term | sale_blanket_order:72 | - |
| - | `confirmed` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | sale_blanket_order:76 | - |
| - | `state` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_state` (lưu) | `draft` = Draft; `open` = Open; `done` = Done; `expired` = Expired | sale_blanket_order:77 | - |
| - | `validity_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | sale_blanket_order:88 | - |
| Customer Reference | `client_order_ref` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sale_blanket_order:89 | - |
| - | `note` | Text | Tùy chỉnh Xboss | - | - | _default_note | - | - | sale_blanket_order:93 | - |
| Salesperson | `user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | sale_blanket_order:94 | - |
| Sales Team | `team_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env['crm.team']._get_default_team_id() | - | crm.team | sale_blanket_order:98 | - |
| Tags | `tag_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | crm.tag | sale_blanket_order:104 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | sale_blanket_order:111 | - |
| - | `sale_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_sale_count` | - | sale_blanket_order:117 | - |
| Fiscal Position | `fiscal_position_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.fiscal.position | sale_blanket_order:119 | - |
| Untaxed Amount | `amount_untaxed` | Monetary | Tùy chỉnh Xboss | - | True | - | compute `_compute_amount_all` (lưu) | - | sale_blanket_order:125 | - |
| Taxes | `amount_tax` | Monetary | Tùy chỉnh Xboss | - | True | - | compute `_compute_amount_all` (lưu) | - | sale_blanket_order:132 | - |
| Total | `amount_total` | Monetary | Tùy chỉnh Xboss | - | True | - | compute `_compute_amount_all` (lưu) | - | sale_blanket_order:135 | - |
| Original quantity | `original_uom_qty` | Float | Tùy chỉnh Xboss | - | - | 0.0 | compute `_compute_uom_qty` | - | sale_blanket_order:140 | - |
| Ordered quantity | `ordered_uom_qty` | Float | Tùy chỉnh Xboss | - | - | 0.0 | compute `_compute_uom_qty` | - | sale_blanket_order:146 | - |
| Invoiced quantity | `invoiced_uom_qty` | Float | Tùy chỉnh Xboss | - | - | 0.0 | compute `_compute_uom_qty` | - | sale_blanket_order:152 | - |
| Remaining quantity | `remaining_uom_qty` | Float | Tùy chỉnh Xboss | - | - | 0.0 | compute `_compute_uom_qty` | - | sale_blanket_order:158 | - |
| Delivered quantity | `delivered_uom_qty` | Float | Tùy chỉnh Xboss | - | - | 0.0 | compute `_compute_uom_qty` | - | sale_blanket_order:164 | - |
| Project | `project_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.project | xb_sale_blanket_order:8 | - |
| Number | `number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_sale_blanket_order:12 | - |
| Start Date | `start_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_sale_blanket_order:16 | - |
| Signed Date | `signed_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_sale_blanket_order:19 | - |
| - | `display_manufacturer` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_product_manufacturer` | - | xb_sale_blanket_order:24 | - |
| - | `display_secondary_uom` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_secondary_uom` | - | xb_sale_blanket_order:25 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `amount_tax` | compute | ['line_ids.price_total'] | sale_blanket_order |
| `amount_total` | compute | ['line_ids.price_total'] | sale_blanket_order |
| `amount_untaxed` | compute | ['line_ids.price_total'] | sale_blanket_order |
| `company_id` | field_default | lambda self: self.env.company | sale_blanket_order |
| `currency_id` | related | pricelist_id.currency_id | - |
| `delivered_uom_qty` | field_default | - | sale_blanket_order |
| `delivered_uom_qty` | compute | - | sale_blanket_order |
| `display_manufacturer` | compute | ['line_ids', 'line_ids.product_id'] | xb_sale_blanket_order |
| `display_secondary_uom` | compute | ['line_ids', 'line_ids.product_id'] | xb_sale_blanket_order |
| `fiscal_position_id` | onchange | ['partner_id'] | sale_blanket_order onchange_partner_id |
| `invoiced_uom_qty` | field_default | - | sale_blanket_order |
| `invoiced_uom_qty` | compute | - | sale_blanket_order |
| `line_count` | compute | ['line_ids'] | sale_blanket_order |
| `name` | field_default | Draft | sale_blanket_order |
| `note` | field_default | _default_note | sale_blanket_order |
| `ordered_uom_qty` | field_default | - | sale_blanket_order |
| `ordered_uom_qty` | compute | - | sale_blanket_order |
| `original_uom_qty` | field_default | - | sale_blanket_order |
| `original_uom_qty` | compute | - | sale_blanket_order |
| `payment_term_id` | onchange | ['partner_id'] | sale_blanket_order onchange_partner_id |
| `product_id` | related | line_ids.product_id | - |
| `remaining_uom_qty` | field_default | - | sale_blanket_order |
| `remaining_uom_qty` | compute | - | sale_blanket_order |
| `sale_count` | compute | - | sale_blanket_order |
| `state` | compute | ['line_ids.remaining_uom_qty', 'validity_date', 'confirmed'] | sale_blanket_order |
| `team_id` | field_default | lambda self: self.env['crm.team']._get_default_team_id() | sale_blanket_order |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_partner_id` | partner_id | fiscal_position_id, payment_term_id | sale_blanket_order/models/blanket_orders.py:218 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `line_count` | `_compute_line_count` | Không | line_ids | sale_blanket_order/models/blanket_orders.py:175 |
| `state` | `_compute_state` | Có | line_ids.remaining_uom_qty, validity_date, confirmed | sale_blanket_order/models/blanket_orders.py:187 |
| `sale_count` | `_compute_sale_count` | Không | - | sale_blanket_order/models/blanket_orders.py:178 |
| `amount_untaxed` | `_compute_amount_all` | Có | line_ids.price_total | sale_blanket_order/models/blanket_orders.py:27 |
| `amount_tax` | `_compute_amount_all` | Có | line_ids.price_total | sale_blanket_order/models/blanket_orders.py:27 |
| `amount_total` | `_compute_amount_all` | Có | line_ids.price_total | sale_blanket_order/models/blanket_orders.py:27 |
| `original_uom_qty` | `_compute_uom_qty` | Không | - | sale_blanket_order/models/blanket_orders.py:209 |
| `ordered_uom_qty` | `_compute_uom_qty` | Không | - | sale_blanket_order/models/blanket_orders.py:209 |
| `invoiced_uom_qty` | `_compute_uom_qty` | Không | - | sale_blanket_order/models/blanket_orders.py:209 |
| `remaining_uom_qty` | `_compute_uom_qty` | Không | - | sale_blanket_order/models/blanket_orders.py:209 |
| `delivered_uom_qty` | `_compute_uom_qty` | Không | - | sale_blanket_order/models/blanket_orders.py:209 |
| `display_manufacturer` | `_compute_display_product_manufacturer` | Không | line_ids, line_ids.product_id | xb_sale_blanket_order/models/blanket_orders.py:28 |
| `display_secondary_uom` | `_compute_display_secondary_uom` | Không | line_ids, line_ids.product_id | xb_sale_blanket_order/models/blanket_orders.py:33 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Create Sale Order | `%(action_create_sale_order)d` | action | state != 'open' | - | - | sale_blanket_order |
| To Draft | `set_to_draft` | object | state not in ['expired', 'done'] | - | - | sale_blanket_order |
| Cancel | `action_cancel` | object | state != 'open' | - | - | sale_blanket_order |
| Confirm | `action_confirm` | object | state != 'draft' | - | - | sale_blanket_order |
| - | `action_view_sale_orders` | object | - | - | - | sale_blanket_order |
| - | `action_view_sale_blanket_order_line` | object | not line_count | - | - | sale_blanket_order |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_active_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:293 | Không | - | - | - | - | - | - | gọi _get_sale_orders |

### `_compute_amount_all`
Decorator: `api.depends('line_ids.price_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:27 | Không | - | amount_tax, amount_total, amount_untaxed | - | - | - | - | - |

### `_compute_display_product_manufacturer`
Decorator: `api.depends('line_ids', 'line_ids.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:28 | Không | - | display_manufacturer | - | - | - | - | - |

### `_compute_display_secondary_uom`
Decorator: `api.depends('line_ids', 'line_ids.product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:33 | Không | - | display_secondary_uom | - | - | - | - | - |

### `_compute_line_count`
Decorator: `api.depends('line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:175 | Không | - | line_count | - | - | - | - | - |

### `_compute_sale_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:178 | Không | - | sale_count | - | - | - | - | - |

### `_compute_state`
Decorator: `api.depends('line_ids.remaining_uom_qty', 'validity_date', 'confirmed')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:187 | Không | - | state | - | - | - | - | - |

### `_compute_uom_qty`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:209 | Không | - | delivered_uom_qty, invoiced_uom_qty, ordered_uom_qty, original_uom_qty, remaining_uom_qty | - | - | - | - | - |

### `_default_note`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:17 | Không | - | - | - | - | 1 | - | - |

### `_get_sale_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:171 | Không | - | - | - | - | - | - | - |

### `_search_delivered_uom_qty`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:369 | Không | - | - | - | - | - | - | - |

### `_search_invoiced_uom_qty`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:360 | Không | - | - | - | - | - | - | - |

### `_search_ordered_uom_qty`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:351 | Không | - | - | - | - | - | - | - |

### `_search_original_uom_qty`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:342 | Không | - | - | - | - | - | - | - |

### `_search_remaining_uom_qty`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:378 | Không | - | - | - | - | - | - | - |

### `_validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:264 | Không | - | - | - | - | - | - | - |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:300 | Không | - | state | - | - | - | You can not delete a blanket order with opened sale orders! Try to cancel them before. | gọi _check_active_orders |

### `action_confirm`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:283 | Không | - | confirmed, name | - | - | - | - | số CT sale.blanket.order; gọi _validate |

### `action_view_sale_blanket_order_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:323 | Không | - | - | - | - | - | - | - |

### `action_view_sale_orders`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:313 | Không | - | - | - | - | - | - | gọi _get_sale_orders |

### `expire_orders`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:333 | Không | - | - | - | - | - | - | - |

### `onchange_partner_id`
Decorator: `api.onchange('partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:218 | Không | - | fiscal_position_id, payment_term_id, team_id, user_id | - | - | - | - | - |

### `set_to_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:278 | Không | - | confirmed, state | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:252 | Có | 1/0 | - | - | - | - | You can not delete an open blanket or with active sale orders! Try to cancel it before. | gọi _check_active_orders |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| act_open_blanket_order_view | Blanket Orders | tree,form | [] | {} | sale_blanket_order |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_blanket_order_config | - | sale.sale_order_menu | sales_team.group_sale_manager | sale_blanket_order |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| report_blanket_order | Blanket Order | qweb-pdf | sale_blanket_order.report_blanketorder | - | sale_blanket_order |

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| expired_blanket_orders_cron | Expire Blanket Orders | 1 days | - | model.expire_orders() | sale_blanket_order |

## Hành động tự động

không có

## Server action

không có

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| blanket_order_comp_rule | Blanket Order multi-company | ['\|',('company_id','=',False),('company_id', 'in', company_ids)] | - | - | sale_blanket_order |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| sale.blanket.order | Blanket Order | BO | 3 | - | sale_blanket_order |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `sales_team.group_sale_salesman` | RWC- | sale_blanket_order |
| `sales_team.group_sale_manager` | RWCD | sale_blanket_order |
| `account.group_account_user` | RW-- | sale_blanket_order |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `sales_team.group_sale_salesman` | User: Own Documents Only | base.group_user |
| `sales_team.group_sale_manager` | Administrator | group_sale_salesman_all_leads, mail.group_mail_template_editor |
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | sale_blanket_order/models/blanket_orders.py:17 _default_note | Chạy quyền hệ thống (1 chỗ) |
| sensitive_button_no_group | Trung bình | sale_blanket_order/views/sale_blanket_order_views.xml view_blanket_order_form | Nút To Draft (set_to_draft) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | sale_blanket_order/views/sale_blanket_order_views.xml view_blanket_order_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | sale_blanket_order/views/sale_blanket_order_views.xml view_blanket_order_form | Nút Confirm (action_confirm) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | sale_blanket_order/models/blanket_orders.py:76 | Trường confirmed không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/models/blanket_orders.py:119 | Trường fiscal_position_id không có trên view nào đã quét |
| cron | Thông tin | sale_blanket_order/data/ir_cron.xml | Cron Expire Blanket Orders (1 days) |

## Cần xác nhận kỹ thuật

- Module trùng tên trong source (bản Xboss được chọn nếu có): {"base_view_inheritance_extension": ["/Users/macmini/Documents/Code/xboss-odoo/pms-scm-frm/base_view_inheritance_extension", "/Users/macmini/Documents/Code/xboss-odoo/xboss/core/base_view_inheritance_extension"]}

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Cancel

Điểm vào: Nút Cancel trên chứng từ Hợp đồng nguyên tắc (sale.blanket.order)
Chuỗi gọi theo thứ tự thực thi:
- action_cancel (sale_blanket_order, models/blanket_orders.py:300)
- _check_active_orders (sale_blanket_order, models/blanket_orders.py:293)
- _get_sale_orders (sale_blanket_order, [?])
Kích hoạt ngầm:
- Không có (không có depends, constrains, onchange, inverse, ondelete)
Dữ liệu tạo/sửa/xóa:
- Cập nhật trường state thành "expired"
Tác động phụ:
- Không có
Kiểm quyền trên đường đi:
- Không có sudo
- Không có lọc công ty
- Không có nhóm quyền cụ thể
Điểm ra:
- True
Rủi ro giao dịch:
- Không có lỗi bị bắt không savepoint
- Không có commit
- Không có lỗi bị nuốt
- Không có tìm kiếm hay tạo trong vòng lặp

### To Draft

Điểm vào: Nút hoặc hành động kích hoạt hàm set_to_draft trên model sale.blanket.order
Chuỗi gọi theo thứ tự thực thi:
- set_to_draft (sale_blanket_order, models/blanket_orders.py:278)
- write (sale_blanket_order, models/blanket_orders.py:278)
Kích hoạt ngầm:
- Không có dữ kiện [?]
Dữ liệu tạo/sửa/xóa:
- Cập nhật trường state thành draft
- Cập nhật trường confirmed thành False
Tác động phụ:
- Không có dữ kiện [?]
Kiểm quyền trên đường đi:
- Không có dữ kiện [?]
Điểm ra:
- True
Rủi ro giao dịch:
- Không có dữ kiện [?]

### action_view_sale_orders

Điểm vào: Nút Xem đơn hàng trên chứng từ Hợp đồng nguyên tắc
Chuỗi gọi theo thứ tự thực thi:
- action_view_sale_orders (sale_blanket_order, models/blanket_orders.py:313)
- _get_sale_orders (sale_blanket_order, models/blanket_orders.py:171)
Kích hoạt ngầm: Không có
Dữ liệu tạo/sửa/xóa: Không có
Tác động phụ: Không có
Kiểm quyền trên đường đi: Không có
Điểm ra: action (ir.actions.act_window hoặc ir.actions.act_window_close)
Rủi ro giao dịch: Không có

### action_view_sale_blanket_order_line

Điểm vào: Nút Xem dòng sản phẩm trên chứng từ Hợp đồng nguyên tắc (sale.blanket.order)
Chuỗi gọi theo thứ tự thực thi:
- action_view_sale_blanket_order_line (sale_blanket_order, models/blanket_orders.py:323)
Kích hoạt ngầm: Không có
Dữ liệu tạo/sửa/xóa: Không có
Tác động phụ: Không có
Kiểm quyền trên đường đi: Không có
Điểm ra: Đối tượng action (ir.actions.act_window) với domain lọc theo ID của các dòng sản phẩm liên kết
Rủi ro giao dịch: Không có

### Confirm

Điểm vào: Nút Confirm trên chứng từ sale.blanket.order
Chuỗi gọi theo thứ tự thực thi:
- action_confirm (sale_blanket_order, models/blanket_orders.py:283)
- _validate (sale_blanket_order, models/blanket_orders.py:264)
Kích hoạt ngầm:
- Không có
Dữ liệu tạo/sửa/xóa:
- Cập nhật trường confirmed thành True
- Cập nhật trường name với giá trị từ ir.sequence
- Gọi hàm _validate trên line_ids
Tác động phụ:
- Không có
Kiểm quyền trên đường đi:
- Không có sudo
- Không có lọc công ty (ngoại trừ việc gọi with_company trên ir.sequence)
- Không có kiểm tra nhóm quyền cụ thể trong code
Điểm ra: True
Rủi ro giao dịch:
- Lỗi UserError được ném từ _validate nếu không thỏa mãn điều kiện (Validity date, Partner, line_ids)
- Việc gọi sequence_obj.next_by_code nằm trong vòng lặp for order in self
- Không có thông tin về savepoint hoặc commit trong đoạn code này [?]

### Xóa

Điểm vào: Nút Xóa trên giao diện hoặc lệnh xóa từ hệ thống
Chuỗi gọi theo thứ tự thực thi:
- sale_blanket_order.models.blanket_orders.unlink (models/blanket_orders.py:252)
- sale_blanket_order.models.blanket_orders._check_active_orders (models/blanket_orders.py:293)
- sale_blanket_order.models.blanket_orders._get_sale_orders (chưa xác định [models/blanket_orders.py])
- sale_blanket_order.models.blanket_orders.unlink (gọi super)
Kích hoạt ngầm:
- constrains: chưa xác định [models/blanket_orders.py]
- ondelete: chưa xác định [models/blanket_orders.py]
Dữ liệu tạo/sửa/xóa:
- Kiểm tra trường state của bản ghi đang xóa
- Lọc bản ghi dựa trên trường sale_count
- Lấy danh sách đơn hàng từ hàm _get_sale_orders
- Xóa bản ghi nếu thỏa mãn điều kiện state trong ("draft", "expired") và không có đơn hàng nào có state khác "cancel"
Tác động phụ:
- không có
Kiểm quyền trên đường đi:
- Nhóm quyền có quyền xóa
- Không chạy với quyền hệ thống (không bỏ qua phân quyền)
- Lọc công ty: chưa xác định [models/blanket_orders.py]
Điểm ra:
- Trả về kết quả của hàm super().unlink()
Rủi ro giao dịch:
- Lỗi bị nuốt: không có
- Tìm kiếm hay tạo trong vòng lặp: Có (vòng lặp qua self trong hàm unlink và vòng lặp qua sale_count trong hàm _check_active_orders)
- Lỗi bị bắt không savepoint: chưa xác định [models/blanket_orders.py]
