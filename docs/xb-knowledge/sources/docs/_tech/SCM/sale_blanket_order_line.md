# Hồ sơ kỹ thuật: `sale.blanket.order.line`

Mô tả: Blanket Order Line  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `analytic.mixin`  
Thuộc tính: _description=Blanket Order Line

## Số liệu

- Trường: 32 (Xboss 32, chuẩn bị sửa 0)
- Hàm: 16 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 16, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| sale_blanket_order | Tùy chỉnh Xboss | define | models/blanket_orders.py:387 |
| xb_sale_blanket_order | Tùy chỉnh Xboss | extend | models/blanket_orders.py:37 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Description | `name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | sale_blanket_order:420 | - |
| - | `sequence` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | sale_blanket_order:421 | - |
| - | `order_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | sale.blanket.order | sale_blanket_order:422 | - |
| Product | `product_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.product | sale_blanket_order:423 | - |
| Unit of Measure | `product_uom` | Many2one | Tùy chỉnh Xboss | - | - | - | - | uom.uom | sale_blanket_order:428 | - |
| Price | `price_unit` | Float | Tùy chỉnh Xboss | - | - | - | - | - | sale_blanket_order:429 | - |
| - | `taxes_id` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.tax | sale_blanket_order:430 | - |
| Scheduled Date | `date_schedule` | Date | Tùy chỉnh Xboss | - | - | - | - | - | sale_blanket_order:435 | - |
| Original quantity | `original_uom_qty` | Float | Tùy chỉnh Xboss | - | - | 1 | - | - | sale_blanket_order:436 | - |
| Ordered quantity | `ordered_uom_qty` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_quantities` (lưu) | - | sale_blanket_order:439 | - |
| Invoiced quantity | `invoiced_uom_qty` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_quantities` (lưu) | - | sale_blanket_order:442 | - |
| Remaining quantity | `remaining_uom_qty` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_quantities` (lưu) | - | sale_blanket_order:445 | - |
| Remaining quantity in base UoM | `remaining_qty` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_quantities` (lưu) | - | sale_blanket_order:448 | - |
| Delivered quantity | `delivered_uom_qty` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_quantities` (lưu) | - | sale_blanket_order:453 | - |
| Sale order lines | `sale_lines` | One2many | Tùy chỉnh Xboss | - | True | - | - | sale.order.line | sale_blanket_order:456 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.company_id` | - | sale_blanket_order:463 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.currency_id` | res.currency | sale_blanket_order:466 | - |
| Customer | `partner_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.partner_id` | - | sale_blanket_order:467 | - |
| Responsible | `user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.user_id` | - | sale_blanket_order:468 | - |
| Payment Terms | `payment_term_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.payment_term_id` | - | sale_blanket_order:469 | - |
| Pricelist | `pricelist_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.pricelist_id` | - | sale_blanket_order:472 | - |
| Subtotal | `price_subtotal` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount` (lưu) | - | sale_blanket_order:474 | - |
| Total | `price_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount` (lưu) | - | sale_blanket_order:477 | - |
| Tax | `price_tax` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount` (lưu) | - | sale_blanket_order:478 | - |
| - | `display_type` | Selection | Tùy chỉnh Xboss | - | - | False | - | `line_section` = Section; `line_note` = Note | sale_blanket_order:479 | - |
| - | `pricelist_item_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_pricelist_item_id` | product.pricelist.item | sale_blanket_order:484 | - |
| Order State | `order_state` | Selection | Tùy chỉnh Xboss | - | - | - | related `order_id.state` | - | xb_sale_blanket_order:40 | - |
| - | `product_manufacturer_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | related `product_id.manufacturere_ids` | product.manufacturer | xb_sale_blanket_order:46 | - |
| Barem | `brand_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.manufacturer | xb_sale_blanket_order:47 | - |
| - | `use_secondary_unit` | Boolean | Tùy chỉnh Xboss | - | - | - | related `product_id.is_secondary_unit` | - | xb_sale_blanket_order:49 | - |
| Secondary UOM | `secondary_uom_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_secondary_uom_id` (lưu) | uom.uom | xb_sale_blanket_order:50 | - |
| Secondary Qty | `product_secondary_qty` | Float | Tùy chỉnh Xboss | - | False | - | compute `_compute_product_secondary_qty` (lưu) | - | xb_sale_blanket_order:51 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | order_id.company_id | - |
| `currency_id` | related | order_id.currency_id | - |
| `delivered_uom_qty` | compute | ['sale_lines.order_id.state', 'sale_lines.blanket_order_line', 'sale_lines.product_uom_qty', 'sale_lines.product_uom', 'sale_lines.qty_delivered', 'sale_lines.qty_invoiced', 'original_uom_qty', 'produ | sale_blanket_order |
| `display_type` | field_default | - | sale_blanket_order |
| `invoiced_uom_qty` | compute | ['sale_lines.order_id.state', 'sale_lines.blanket_order_line', 'sale_lines.product_uom_qty', 'sale_lines.product_uom', 'sale_lines.qty_delivered', 'sale_lines.qty_invoiced', 'original_uom_qty', 'produ | sale_blanket_order |
| `name` | onchange | ['product_id', 'original_uom_qty'] | xb_sale_blanket_order onchange_product |
| `order_state` | related | order_id.state | - |
| `ordered_uom_qty` | compute | ['sale_lines.order_id.state', 'sale_lines.blanket_order_line', 'sale_lines.product_uom_qty', 'sale_lines.product_uom', 'sale_lines.qty_delivered', 'sale_lines.qty_invoiced', 'original_uom_qty', 'produ | sale_blanket_order |
| `original_uom_qty` | field_default | 1 | sale_blanket_order |
| `partner_id` | related | order_id.partner_id | - |
| `payment_term_id` | related | order_id.payment_term_id | - |
| `price_subtotal` | compute | ['original_uom_qty', 'price_unit', 'taxes_id', 'order_id.partner_id', 'product_id', 'currency_id'] | sale_blanket_order |
| `price_tax` | compute | ['original_uom_qty', 'price_unit', 'taxes_id', 'order_id.partner_id', 'product_id', 'currency_id'] | sale_blanket_order |
| `price_total` | compute | ['original_uom_qty', 'price_unit', 'taxes_id', 'order_id.partner_id', 'product_id', 'currency_id'] | sale_blanket_order |
| `pricelist_id` | related | order_id.pricelist_id | - |
| `pricelist_item_id` | compute | ['product_id', 'product_uom', 'original_uom_qty'] | sale_blanket_order |
| `product_manufacturer_ids` | related | product_id.manufacturere_ids | - |
| `product_secondary_qty` | compute | ['product_uom', 'secondary_uom_id', 'original_uom_qty'] | xb_sale_blanket_order |
| `remaining_qty` | compute | ['sale_lines.order_id.state', 'sale_lines.blanket_order_line', 'sale_lines.product_uom_qty', 'sale_lines.product_uom', 'sale_lines.qty_delivered', 'sale_lines.qty_invoiced', 'original_uom_qty', 'produ | sale_blanket_order |
| `remaining_uom_qty` | compute | ['sale_lines.order_id.state', 'sale_lines.blanket_order_line', 'sale_lines.product_uom_qty', 'sale_lines.product_uom', 'sale_lines.qty_delivered', 'sale_lines.qty_invoiced', 'original_uom_qty', 'produ | sale_blanket_order |
| `secondary_uom_id` | compute | ['product_id'] | xb_sale_blanket_order |
| `use_secondary_unit` | related | product_id.is_secondary_unit | - |
| `user_id` | related | order_id.user_id | - |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_product` | product_id, original_uom_qty | name | xb_sale_blanket_order/models/blanket_orders.py:126 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `ordered_uom_qty` | `_compute_quantities` | Có | sale_lines.order_id.state, sale_lines.blanket_order_line, sale_lines.product_uom_qty, sale_lines.product_uom, sale_lines.qty_delivered, sale_lines.qty_invoiced, original_uom_qty, product_uom | sale_blanket_order/models/blanket_orders.py:642 |
| `invoiced_uom_qty` | `_compute_quantities` | Có | sale_lines.order_id.state, sale_lines.blanket_order_line, sale_lines.product_uom_qty, sale_lines.product_uom, sale_lines.qty_delivered, sale_lines.qty_invoiced, original_uom_qty, product_uom | sale_blanket_order/models/blanket_orders.py:642 |
| `remaining_uom_qty` | `_compute_quantities` | Có | sale_lines.order_id.state, sale_lines.blanket_order_line, sale_lines.product_uom_qty, sale_lines.product_uom, sale_lines.qty_delivered, sale_lines.qty_invoiced, original_uom_qty, product_uom | sale_blanket_order/models/blanket_orders.py:642 |
| `remaining_qty` | `_compute_quantities` | Có | sale_lines.order_id.state, sale_lines.blanket_order_line, sale_lines.product_uom_qty, sale_lines.product_uom, sale_lines.qty_delivered, sale_lines.qty_invoiced, original_uom_qty, product_uom | sale_blanket_order/models/blanket_orders.py:642 |
| `delivered_uom_qty` | `_compute_quantities` | Có | sale_lines.order_id.state, sale_lines.blanket_order_line, sale_lines.product_uom_qty, sale_lines.product_uom, sale_lines.qty_delivered, sale_lines.qty_invoiced, original_uom_qty, product_uom | sale_blanket_order/models/blanket_orders.py:642 |
| `price_subtotal` | `_compute_amount` | Có | original_uom_qty, price_unit, taxes_id, order_id.partner_id, product_id, currency_id | sale_blanket_order/models/blanket_orders.py:400 |
| `price_total` | `_compute_amount` | Có | original_uom_qty, price_unit, taxes_id, order_id.partner_id, product_id, currency_id | sale_blanket_order/models/blanket_orders.py:400 |
| `price_tax` | `_compute_amount` | Có | original_uom_qty, price_unit, taxes_id, order_id.partner_id, product_id, currency_id | sale_blanket_order/models/blanket_orders.py:400 |
| `pricelist_item_id` | `_compute_pricelist_item_id` | Không | product_id, product_uom, original_uom_qty | sale_blanket_order/models/blanket_orders.py:666 |
| `secondary_uom_id` | `_compute_secondary_uom_id` | Có | product_id | xb_sale_blanket_order/models/blanket_orders.py:54 |
| `product_secondary_qty` | `_compute_product_secondary_qty` | Có | product_uom, secondary_uom_id, original_uom_qty | xb_sale_blanket_order/models/blanket_orders.py:75 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_product_id_domain_constraint` | product_id | Product '%s' must be saleable.; Product '%s' must be of type Service or Storable.; Product '%s' cannot be of BOQ Type Subcontract. | xb_sale_blanket_order/models/blanket_orders.py:62 |
| `_unlink_except_if_used` | - | You cannot delete a line that has Ordered quantity. | xb_sale_blanket_order/models/blanket_orders.py:107 |
| SQL `accountable_required_fields` |              CHECK(                 display_type IS NOT NULL OR (                     product_id IS NOT NULL AND product_uom IS NOT NULL                     )             )              | Missing required fields on accountable sale order line. | sale_blanket_order/models/blanket_orders.py:387 |
| SQL `non_accountable_null_fields` |              CHECK(                 display_type IS NULL OR (                     product_id IS NULL AND price_unit = 0 AND product_uom IS NULL                     )             )              | Forbidden values on non-accountable sale order line | sale_blanket_order/models/blanket_orders.py:387 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_display_name`
Decorator: `api.depends('order_id.name', 'name', 'product_id')`, `api.depends_context('from_sale_order')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:492 | Có | 0/0 | - | - | - | - | - | - |
| 2 | xb_sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:97 | Có | 0/1 | - | - | - | - | - | - |

### `onchange_product`
Decorator: `api.onchange('product_id', 'original_uom_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:609 | Không | - | name, price_unit, product_uom, taxes_id | - | - | - | - | gọi _get_display_price |
| 2 | xb_sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:126 | Có | 0/1 | name | - | - | - | - | - |

### `_check_product_id_domain_constraint`
Decorator: `api.constrains('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:62 | Không | - | - | - | - | - | Product '%s' must be saleable.; Product '%s' must be of type Service or Storable.; Product '%s' cannot be of BOQ Type Subcontract. | - |

### `_compute_amount`
Decorator: `api.depends('original_uom_qty', 'price_unit', 'taxes_id', 'order_id.partner_id', 'product_id', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:400 | Không | - | price_subtotal, price_tax, price_total | - | - | - | - | - |

### `_compute_analytic_distribution`
Decorator: `api.depends('order_id.partner_id', 'product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:113 | Không | - | - | - | - | - | - | - |

### `_compute_pricelist_item_id`
Decorator: `api.depends('product_id', 'product_uom', 'original_uom_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:666 | Không | - | pricelist_item_id | - | - | - | - | - |

### `_compute_product_secondary_qty`
Decorator: `api.depends('product_uom', 'secondary_uom_id', 'original_uom_qty')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:75 | Không | - | product_secondary_qty | - | - | - | - | - |

### `_compute_quantities`
Decorator: `api.depends('sale_lines.order_id.state', 'sale_lines.blanket_order_line', 'sale_lines.product_uom_qty', 'sale_lines.product_uom', 'sale_lines.qty_delivered', 'sale_lines.qty_invoiced', 'original_uom_qty', 'product_uom')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:642 | Không | - | delivered_uom_qty, invoiced_uom_qty, ordered_uom_qty, remaining_qty, remaining_uom_qty | - | - | - | - | - |

### `_compute_secondary_uom_id`
Decorator: `api.depends('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:54 | Không | - | secondary_uom_id | - | - | - | - | - |

### `_get_display_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:570 | Không | - | - | - | - | - | - | gọi _get_pricelist_price_before_discount |

### `_get_pricelist_price_before_discount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:595 | Không | - | - | - | - | - | - | - |

### `_get_real_price_currency`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:508 | Không | - | - | - | - | - | - | - |

### `_unlink_except_if_used`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:107 | Không | - | - | - | - | - | You cannot delete a line that has Ordered quantity. | - |

### `_validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:683 | Không | - | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:693 | Có | 1/0 | - | tạo ? | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | sale_blanket_order | Tùy chỉnh Xboss | models/blanket_orders.py:727 | Có | 1/0 | - | - | - | - |                      You cannot change the type of a sale order line.                     Instead you should delete the current line and create a new line                     of the proper type.       | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| act_open_sale_blanket_order_lines_view_tree | Blanket Order Lines | tree,form | - | - | sale_blanket_order |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_sale_blanket_order_line | - | sale.sale_order_menu | sales_team.group_sale_salesman | sale_blanket_order |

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
| blanket_order_line_comp_rule | Blanket Order Line multi-company | ['\|',('company_id','=',False),('company_id', 'in', company_ids)] | - | - | sale_blanket_order |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `sales_team.group_sale_salesman` | RWCD | sale_blanket_order |
| `sales_team.group_sale_manager` | RWCD | sale_blanket_order |
| `account.group_account_user` | RW-- | sale_blanket_order |
| `base.group_user` | R--- | sale_blanket_order |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `sales_team.group_sale_salesman` | User: Own Documents Only | base.group_user |
| `sales_team.group_sale_manager` | Administrator | group_sale_salesman_all_leads, mail.group_mail_template_editor |
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | sale_blanket_order/models/blanket_orders.py:430 | Trường taxes_id không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/models/blanket_orders.py:466 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/models/blanket_orders.py:468 | Trường user_id không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/models/blanket_orders.py:469 | Trường payment_term_id không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/models/blanket_orders.py:472 | Trường pricelist_id không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/models/blanket_orders.py:474 | Trường price_subtotal không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/models/blanket_orders.py:477 | Trường price_total không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/models/blanket_orders.py:478 | Trường price_tax không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/models/blanket_orders.py:479 | Trường display_type không có trên view nào đã quét |
| field_not_on_view | Thấp | sale_blanket_order/models/blanket_orders.py:484 | Trường pricelist_item_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_blanket_order/models/blanket_orders.py:40 | Trường order_state không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_blanket_order/models/blanket_orders.py:46 | Trường product_manufacturer_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_blanket_order/models/blanket_orders.py:47 | Trường brand_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_blanket_order/models/blanket_orders.py:49 | Trường use_secondary_unit không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_blanket_order/models/blanket_orders.py:50 | Trường secondary_uom_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_sale_blanket_order/models/blanket_orders.py:51 | Trường product_secondary_qty không có trên view nào đã quét |

## Cần xác nhận kỹ thuật

- Module trùng tên trong source (bản Xboss được chọn nếu có): {"base_view_inheritance_extension": ["/Users/macmini/Documents/Code/xboss-odoo/pms-scm-frm/base_view_inheritance_extension", "/Users/macmini/Documents/Code/xboss-odoo/xboss/core/base_view_inheritance_extension"]}

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Lưu thay đổi

Điểm vào: Phương thức write của model sale.blanket.order.line
Chuỗi gọi theo thứ tự thực thi:
- sale_blanket_order.models.blanket_orders.py:727 (write)
- sale.models.sale_order_line.py: [?] (super().write)
Kích hoạt ngầm:
- Không có
Dữ liệu tạo/sửa/xóa:
- values: dữ liệu thay đổi từ giao diện
- display_type: trường kiểm tra loại dòng đơn hàng
Tác động phụ:
- Không có
Kiểm quyền trên đường đi:
- Không có sudo
- Không có lọc công ty
- Không có nhóm quyền cụ thể
Điểm ra:
- Giá trị trả về của hàm write (nếu không có lỗi)
Rủi ro giao dịch:
- Không có lỗi bị bắt không savepoint
- Không có commit
- Không có lỗi bị nuốt
- Không có tìm kiếm hay tạo trong vòng lặp

### Tạo mới

Điểm vào: Phương thức create của model sale.blanket.order.line
Chuỗi gọi theo thứ tự thực thi:
- sale_blanket_order.models.blanket_orders.py:693 (create)
- super().create (gọi qua super)
Kích hoạt ngầm:
- Không có (không có depends, constrains, onchange, inverse, ondelete)
Dữ liệu tạo/sửa/xóa:
- Cập nhật product_id=False, price_unit=0, product_uom=False trong vals_list nếu trường display_type có giá trị
Tác động phụ:
- Không có
Kiểm quyền trên đường đi:
- Không có (không có sudo, không có nhóm quyền, không có lọc công ty)
Điểm ra:
- Giá trị trả về từ super().create(vals_list)
Rủi ro giao dịch:
- Không có (không có lỗi bị bắt không savepoint, commit, lỗi bị nuốt, tìm kiếm hay tạo trong vòng lặp)
