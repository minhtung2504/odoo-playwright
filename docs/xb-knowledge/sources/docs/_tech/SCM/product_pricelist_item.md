# Hồ sơ kỹ thuật: `product.pricelist.item`

Mô tả: Pricelist Rule  
Loại: model  
Thuộc tính: _description=Pricelist Rule, _order=applied_on, min_quantity desc, categ_id desc, id desc, _check_company_auto=True

## Số liệu

- Trường: 24 (Xboss 1, chuẩn bị sửa 0)
- Hàm: 21 (ghi đè hàm chuẩn 2, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 4}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| product | Chuẩn Odoo | define | models/product_pricelist_item.py:9 |
| product | Chuẩn Odoo | extend | populate/product_pricelist.py:37 |
| xb_product_recurring | Tùy chỉnh Xboss | extend | models/product_pricelist_item.py:5 |
| xb_sale_subscription | Tùy chỉnh Xboss | extend | models/product_pricelist_item.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Pricelist | `pricelist_id` | Many2one | Chuẩn Odoo | True | - | _default_pricelist_id | - | product.pricelist | product:20 | - |
| - | `company_id` | Many2one | Chuẩn Odoo | - | - | - | related `pricelist_id.company_id` | - | product:27 | - |
| - | `currency_id` | Many2one | Chuẩn Odoo | - | - | - | related `pricelist_id.currency_id` | - | product:28 | - |
| Start Date | `date_start` | Datetime | Chuẩn Odoo | - | - | - | - | - | product:30 | - |
| End Date | `date_end` | Datetime | Chuẩn Odoo | - | - | - | - | - | product:34 | - |
| Min. Quantity | `min_quantity` | Float | Chuẩn Odoo | - | - | 0 | - | - | product:39 | - |
| Apply On | `applied_on` | Selection | Chuẩn Odoo | True | - | 3_global | - | `3_global` = All Products; `2_product_category` = Product Category; `1_product` = Product; `0_product_variant` = Product Variant | product:47 | - |
| Product Category | `categ_id` | Many2one | Chuẩn Odoo | - | - | - | - | product.category | product:59 | - |
| Product | `product_tmpl_id` | Many2one | Chuẩn Odoo | - | - | - | - | product.template | product:64 | - |
| Product Variant | `product_id` | Many2one | Chuẩn Odoo | - | - | - | - | product.product | product:69 | - |
| Based on | `base` | Selection | Chuẩn Odoo | True | - | list_price | - | `list_price` = Sales Price; `standard_price` = Cost; `pricelist` = Other Pricelist | product:75 | - |
| Other Pricelist | `base_pricelist_id` | Many2one | Chuẩn Odoo | - | - | - | - | product.pricelist | product:88 | - |
| - | `compute_price` | Selection | Chuẩn Odoo | True | - | fixed | - | `fixed` = Fixed Price; `percentage` = Discount; `formula` = Formula | product:90 | - |
| Fixed Price | `fixed_price` | Float | Chuẩn Odoo | - | - | - | - | - | product:98 | - |
| Percentage Price | `percent_price` | Float | Chuẩn Odoo | - | - | - | - | - | product:99 | - |
| Price Discount | `price_discount` | Float | Chuẩn Odoo | - | - | 0 | - | - | product:103 | - |
| Price Rounding | `price_round` | Float | Chuẩn Odoo | - | - | - | - | - | product:108 | - |
| Price Surcharge | `price_surcharge` | Float | Chuẩn Odoo | - | - | - | - | - | product:114 | - |
| Min. Price Margin | `price_min_margin` | Float | Chuẩn Odoo | - | - | - | - | - | product:119 | - |
| Max. Price Margin | `price_max_margin` | Float | Chuẩn Odoo | - | - | - | - | - | product:123 | - |
| Name | `name` | Char | Chuẩn Odoo | - | - | - | compute `_compute_name_and_price` | - | product:129 | - |
| Price | `price` | Char | Chuẩn Odoo | - | - | - | compute `_compute_name_and_price` | - | product:133 | - |
| - | `rule_tip` | Char | Chuẩn Odoo | - | - | - | compute `_compute_rule_tip` | - | product:137 | - |
| Applied For | `applied_for` | Selection | Tùy chỉnh Xboss | True | - | all | - | `all` = All Price; `sale` = Sale Price; `recurring` = Recurring Price | xb_product_recurring:8 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `applied_for` | field_default | all | xb_product_recurring |
| `applied_on` | field_default | 3_global | product |
| `applied_on` | create_override | - | product |
| `base` | field_default | list_price | product |
| `company_id` | related | pricelist_id.company_id | - |
| `compute_price` | field_default | fixed | product |
| `currency_id` | related | pricelist_id.currency_id | - |
| `fixed_price` | onchange | ['compute_price'] | product _onchange_compute_price |
| `min_quantity` | field_default | - | product |
| `name` | compute | ['applied_on', 'categ_id', 'product_tmpl_id', 'product_id', 'compute_price', 'fixed_price', 'pricelist_id', 'percent_price', 'price_discount', 'price_surcharge'] | product |
| `percent_price` | onchange | ['compute_price'] | product _onchange_compute_price |
| `price` | compute | ['applied_on', 'categ_id', 'product_tmpl_id', 'product_id', 'compute_price', 'fixed_price', 'pricelist_id', 'percent_price', 'price_discount', 'price_surcharge'] | product |
| `price_discount` | field_default | - | product |
| `pricelist_id` | field_default | _default_pricelist_id | product |
| `product_id` | onchange | ['product_tmpl_id'] | product _onchange_product_tmpl_id |
| `product_tmpl_id` | onchange | ['product_id'] | product _onchange_product_id |
| `rule_tip` | compute | ['lang', 'compute_price', 'price_discount', 'price_surcharge', 'base', 'price_round'] | product |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_compute_price` | compute_price | fixed_price, percent_price | product/models/product_pricelist_item.py:221 |
| `_onchange_product_id` | product_id | product_tmpl_id | product/models/product_pricelist_item.py:237 |
| `_onchange_product_tmpl_id` | product_tmpl_id | product_id | product/models/product_pricelist_item.py:248 |
| `_onchange_rule_content` | product_id, product_tmpl_id, categ_id | - | product/models/product_pricelist_item.py:255 |
| `_onchange_price_round` | price_round | - | product/models/product_pricelist_item.py:266 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name_and_price` | Không | applied_on, categ_id, product_tmpl_id, product_id, compute_price, fixed_price, pricelist_id, percent_price, price_discount, price_surcharge | product/models/product_pricelist_item.py:143 |
| `price` | `_compute_name_and_price` | Không | applied_on, categ_id, product_tmpl_id, product_id, compute_price, fixed_price, pricelist_id, percent_price, price_discount, price_surcharge | product/models/product_pricelist_item.py:143 |
| `rule_tip` | `_compute_rule_tip` | Không | lang, compute_price, price_discount, price_surcharge, base, price_round | product/models/product_pricelist_item.py:164 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_recursion` | base_pricelist_id, pricelist_id, base | You cannot assign the Main Pricelist as Other Pricelist in PriceList Item | product/models/product_pricelist_item.py:192 |
| `_check_date_range` | date_start, date_end | %s: end date (%s) should be greater than start date (%s) | product/models/product_pricelist_item.py:197 |
| `_check_margin` | price_min_margin, price_max_margin | The minimum margin should be lower than the maximum margin. | product/models/product_pricelist_item.py:204 |
| `_check_product_consistency` | product_id, product_tmpl_id, categ_id | Please specify the category for which this rule should be applied; Please specify the product for which this rule should be applied; Please specify the product variant for which this rule should be applied | product/models/product_pricelist_item.py:209 |
| `_check_product_template` | product_tmpl_id | You cannot create price list rule for %s. Because this product is not recurring product | xb_product_recurring/models/product_pricelist_item.py:14 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_base_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:410 | Không | - | - | - | - | - | - | - |
| 2 | xb_product_recurring | Tùy chỉnh Xboss | models/product_pricelist_item.py:41 | Có | 3/0 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_sale_subscription | Tùy chỉnh Xboss | models/product_pricelist_item.py:45 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn; gọi _compute_product_price_with_recurring_context |

### `_compute_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:354 | Không | - | - | - | - | - | - | gọi _compute_base_price |
| 2 | xb_product_recurring | Tùy chỉnh Xboss | models/product_pricelist_item.py:24 | Có | 3/5 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_sale_subscription | Tùy chỉnh Xboss | models/product_pricelist_item.py:39 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; gọi _compute_product_price_with_recurring_context |

### `_check_date_range`
Decorator: `api.constrains('date_start', 'date_end')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:197 | Không | - | - | - | - | - | %s: end date (%s) should be greater than start date (%s) | - |

### `_check_margin`
Decorator: `api.constrains('price_min_margin', 'price_max_margin')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:204 | Không | - | - | - | - | - | The minimum margin should be lower than the maximum margin. | - |

### `_check_product_consistency`
Decorator: `api.constrains('product_id', 'product_tmpl_id', 'categ_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:209 | Không | - | - | - | - | - | Please specify the category for which this rule should be applied; Please specify the product for which this rule should be applied; Please specify the product variant for which this rule should be ap | - |

### `_check_product_template`
Decorator: `api.constrains('product_tmpl_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product_recurring | Tùy chỉnh Xboss | models/product_pricelist_item.py:14 | Không | - | - | - | - | - | You cannot create price list rule for %s. Because this product is not recurring product | - |

### `_check_recursion`
Decorator: `api.constrains('base_pricelist_id', 'pricelist_id', 'base')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:192 | Không | - | - | - | - | - | You cannot assign the Main Pricelist as Other Pricelist in PriceList Item | - |

### `_compute_name_and_price`
Decorator: `api.depends('applied_on', 'categ_id', 'product_tmpl_id', 'product_id', 'compute_price', 'fixed_price', 'pricelist_id', 'percent_price', 'price_discount', 'price_surcharge')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:143 | Không | - | name, price | - | - | - | - | - |

### `_compute_price_before_discount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:442 | Không | - | - | - | - | - | - | - |

### `_compute_product_price_with_recurring_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_sale_subscription | Tùy chỉnh Xboss | models/product_pricelist_item.py:7 | Không | - | - | - | - | - | - | - |

### `_compute_rule_tip`
Decorator: `api.depends_context('lang')`, `api.depends('compute_price', 'price_discount', 'price_surcharge', 'base', 'price_round')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:164 | Không | - | rule_tip | - | - | - | - | - |

### `_default_pricelist_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:15 | Không | - | - | - | - | - | - | - |

### `_is_applicable_for`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:311 | Không | - | - | - | - | - | - | - |

### `_onchange_compute_price`
Decorator: `api.onchange('compute_price')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:221 | Không | - | fixed_price, percent_price, base, price_discount, price_max_margin, price_min_margin, price_round, price_surcharge | - | - | - | - | - |

### `_onchange_price_round`
Decorator: `api.onchange('price_round')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:266 | Không | - | - | - | - | - | The rounding method must be strictly positive. | - |

### `_onchange_product_id`
Decorator: `api.onchange('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:237 | Không | - | product_tmpl_id, applied_on | - | - | - | - | - |

### `_onchange_product_tmpl_id`
Decorator: `api.onchange('product_tmpl_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:248 | Không | - | product_id | - | - | - | - | - |

### `_onchange_rule_content`
Decorator: `api.onchange('product_id', 'product_tmpl_id', 'categ_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:255 | Không | - | applied_on | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | populate/product_pricelist.py:42 | Không | - | base, categ_id, fixed_price, percent_price, price_discount, product_id, product_tmpl_id | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:273 | Có | 1/0 | applied_on | tạo ? | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_pricelist_item.py:295 | Có | 1/0 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| product_pricelist_item_action | Price Rules | tree,form | - | - | product |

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
| product_pricelist_item_comp_rule | product pricelist item company rule | ['\|', ('company_id', 'parent_of', company_ids), ('company_id', '=', False)] | - | - | product |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | product |
| `base.group_system` | RWCD | product |
| `sales_team.group_sale_manager` | RWCD | sale |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `base.group_user` | - | group_no_one |
| `mail.base.group_system` | - | mail.group_mail_template_editor |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `sales_team.group_sale_manager` | Administrator | group_sale_salesman_all_leads, mail.group_mail_template_editor |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| overrides_core | Thông tin | xb_product_recurring/models/product_pricelist_item.py:24 _compute_price | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/product_pricelist_item.py:39 _compute_price | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_product_recurring/models/product_pricelist_item.py:41 _compute_base_price | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_sale_subscription/models/product_pricelist_item.py:45 _compute_base_price | Ghi đè hàm chuẩn Odoo |
