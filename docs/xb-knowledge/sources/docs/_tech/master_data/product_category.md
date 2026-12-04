# Hồ sơ kỹ thuật: `product.category`

Mô tả: Product Category  
Loại: model  
Thuộc tính: _description=Product Category, _parent_name=parent_id, _parent_store=True, _rec_name=complete_name, _order=complete_name

## Số liệu

- Trường: 35 (Xboss 13, chuẩn bị sửa 4)
- Hàm: 26 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 3 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 4, 'Thấp': 4, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| product | Chuẩn Odoo | define | models/product_category.py:8 |
| product | Chuẩn Odoo | extend | populate/product.py:14 |
| xb_product | Tùy chỉnh Xboss | extend | models/product_category.py:5 |
| account | Chuẩn Odoo | extend | models/product.py:13 |
| stock | Chuẩn Odoo | extend | models/product.py:1039 |
| stock_account | Chuẩn Odoo | extend | models/product.py:853 |
| stock_no_negative | Tùy chỉnh Xboss | extend | models/product.py:8 |
| xb_account_base | Tùy chỉnh Xboss | extend | models/product_category.py:4 |
| xb_stock_equipment | Tùy chỉnh Xboss | extend | models/product_category.py:4 |
| purchase_stock | Chuẩn Odoo | extend | models/product.py:8 |
| xb_account | Tùy chỉnh Xboss | extend | models/product_category.py:8 |
| xb_stock_valuation_semi_automatic | Tùy chỉnh Xboss | extend | models/product_category.py:4 |
| xb_material_delivery | Tùy chỉnh Xboss | extend | models/product_category.py:4 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/product_category.py:7 |
| xb_stock_account | Tùy chỉnh Xboss | extend | models/product.py:24 |
| xb_stock_account_specific_identification | Tùy chỉnh Xboss | extend | models/product_category.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Chuẩn Odoo | True | - | - | - | - | product:16 | - |
| Complete Name | `complete_name` | Char | Chuẩn Odoo | - | - | - | compute `_compute_complete_name` (lưu) | - | product:17 | - |
| Parent Category | `parent_id` | Many2one | Chuẩn Odoo | - | - | - | - | product.category | product:20 | - |
| - | `parent_path` | Char | Chuẩn Odoo | - | - | - | - | - | product:21 | - |
| Child Categories | `child_id` | One2many | Chuẩn Odoo | - | - | - | - | product.category | product:22 | - |
| # Products | `product_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_product_count` | - | product:23 | - |
| Product Properties | `product_properties_definition` | PropertiesDefinition | Chuẩn Odoo | - | - | - | - | - | product:26 | - |
| Automated Sequence | `automated_sequence` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_product:8 | - |
| Short Code | `sequence_code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_product:9 | - |
| Code Generate Rule | `sequence_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.sequence | xb_product:10 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_product:11 | - |
| Income Account | `property_account_income_categ_id` | Many2one | Chuẩn bị ghi đè | - | - | - | - | account.account | account:16 | xb_account |
| Expense Account | `property_account_expense_categ_id` | Many2one | Chuẩn bị ghi đè | - | - | - | - | account.account | account:20 | xb_account |
| Routes | `route_ids` | Many2many | Chuẩn Odoo | - | - | - | - | stock.route | stock:1042 | - |
| Force Removal Strategy | `removal_strategy_id` | Many2one | Chuẩn Odoo | - | - | - | - | product.removal | stock:1045 | - |
| Total routes | `total_route_ids` | Many2many | Chuẩn Odoo | - | True | - | compute `_compute_total_route_ids` | stock.route | stock:1054 | - |
| Putaway Rules | `putaway_rule_ids` | One2many | Chuẩn Odoo | - | - | - | - | stock.putaway.rule | stock:1057 | - |
| Reserve Packagings | `packaging_reserve_method` | Selection | Chuẩn Odoo | - | - | partial | - | `full` = Reserve Only Full Packagings; `partial` = Reserve Partial Packagings | stock:1058 | - |
| stock.putaway.rule | `filter_for_stock_putaway_rule` | Boolean | Chuẩn Odoo | - | - | - | - | - | stock:1063 | - |
| Inventory Valuation | `property_valuation` | Selection | Chuẩn bị ghi đè | True | - | - | - | `manual_periodic` = Manual; `real_time` = Automated | stock_account:856 | xb_stock_valuation_semi_automatic |
| Costing Method | `property_cost_method` | Selection | Chuẩn bị ghi đè | True | - | average | - | `standard` = Standard Price; `fifo` = First In First Out (FIFO); `average` = Average Cost (AVCO) | stock_account:863 | xb_stock_account, xb_stock_account_specific_identification |
| Stock Journal | `property_stock_journal` | Many2one | Chuẩn Odoo | - | - | - | - | account.journal | stock_account:872 | - |
| Stock Input Account | `property_stock_account_input_categ_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | stock_account:875 | - |
| Stock Output Account | `property_stock_account_output_categ_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | stock_account:880 | - |
| Stock Valuation Account | `property_stock_valuation_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | stock_account:886 | - |
| - | `allow_negative_stock` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | stock_no_negative:11 | - |
| Income Refund Account | `property_account_income_refund_categ_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account_base:7 | - |
| Expense Refund Account | `property_account_expense_refund_categ_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_account_base:14 | - |
| Default Equipment Category | `property_default_equipment_category_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | maintenance.equipment.category | xb_stock_equipment:14 | - |
| Maintenance Team | `property_maintenance_team_id` | Many2one | Tùy chỉnh Xboss | - | - | _get_default_maintenance_team | - | maintenance.team | xb_stock_equipment:20 | - |
| Technician | `technician_user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | xb_stock_equipment:24 | - |
| Used By | `equipment_assign_to` | Selection | Tùy chỉnh Xboss | True | - | employee | - | `department` = Department; `employee` = Employee; `other` = Other | xb_stock_equipment:25 | - |
| Price Difference Account | `property_account_creditor_price_difference_categ` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | purchase_stock:11 | - |
| Material delivery type | `material_delivery_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | material.delivery.type | xb_material_delivery:7 | - |
| BOQ Type | `boq_type` | Selection | Tùy chỉnh Xboss | - | - | - | - | `eqp_machine` = Machinery / Equipment; `worker_resource` = Worker / Resource; `work_cost_package` = Work Cost Package; `subcontract` = Subcontract | xb_job_costing_management:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_product |
| `categ_id` | button_context | id | product %(product_template_action_all)d |
| `complete_name` | compute | ['name', 'parent_id.complete_name'] | product |
| `equipment_assign_to` | field_default | employee | xb_stock_equipment |
| `packaging_reserve_method` | field_default | partial | stock |
| `product_count` | compute | - | product |
| `property_cost_method` | field_default | average | xb_stock_account_specific_identification |
| `property_maintenance_team_id` | field_default | _get_default_maintenance_team | xb_stock_equipment |
| `sequence_id` | create_override | - | xb_product |
| `total_route_ids` | compute | - | stock |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_property_cost` | property_cost_method | - | stock_account/models/product.py:963 |
| `onchange_property_valuation` | property_valuation | - | stock_account/models/product.py:1032 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `complete_name` | `_compute_complete_name` | Có | name, parent_id.complete_name | product/models/product_category.py:29 |
| `product_count` | `_compute_product_count` | Không | - | product/models/product_category.py:36 |
| `total_route_ids` | `_compute_total_route_ids` | Không | - | stock/models/product.py:1070 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_category_recursion` | parent_id | You cannot create recursive categories. | product/models/product_category.py:46 |
| `_unlink_except_default_category` | - | You cannot delete this product category, it is the default generic category.; You cannot delete the %s product category.; You cannot delete the %s product category. | product/models/product_category.py:63 |
| `_check_valuation_accounts` | lambda self: tuple(self._get_stock_account_property_field_names() + ['property_valuation']) | The Stock Input and/or Output accounts cannot be the same as the Stock Valuation account. | stock_account/models/product.py:900 |
| `_check_boq_type` | boq_type | Cannot set BOQ Type to Subcontract: products in this category are used on commercial sales orders.; Cannot set BOQ Type to Subcontract: products in this category are used on commercial purchase orders. | xb_job_costing_management/models/product_category.py:18 |
| SQL `code_uniq` | UNIQUE(sequence_code) | Short Code must be unique! | xb_product/models/product_category.py:5 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `%(product_template_action_all)d` | action | - | - | - | product |
| Putaway Rules | `%(category_open_putaway)d` | action | - | stock.group_stock_multi_locations | - | stock |
| locations | `%(stock.action_prod_inv_location_form)d` | action | - | - | - | stock_account |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product | Tùy chỉnh Xboss | models/product_category.py:57 | Có | 1/0 | name, prefix, sequence_id | - | - | 1 | This category already contains product items, therefore you cannot modify its short code | gọi _get_sequence_prefix |
| 2 | stock_account | Chuẩn Odoo | models/product.py:974 | Có | 5/4 | - | tạo ?; tạo account.move; tạo ? | - | 3 | The action leads to the creation of a journal entry, for which you don't have the access rights. | - |
| 3 | xb_stock_account_specific_identification | Tùy chỉnh Xboss | models/product_category.py:17 | Có | 1/0 | - | - | - | - | - | gọi _can_change_cost_method |

### `_can_change_cost_method`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_account_specific_identification | Tùy chỉnh Xboss | models/product_category.py:22 | Không | - | - | - | - | - | Tracking by a lot/serial number must be applied for product '%s' that belongs to category '%s'!; You cannot change costing method of product category '%s' to 'Specific Identification'. Because quantit | - |

### `_can_generate_default_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product | Tùy chỉnh Xboss | models/product_category.py:17 | Không | - | - | - | - | - | - | - |

### `_check_boq_type`
Decorator: `api.constrains('boq_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_job_costing_management | Tùy chỉnh Xboss | models/product_category.py:18 | Không | - | - | - | - | - | Cannot set BOQ Type to Subcontract: products in this category are used on commercial sales orders.; Cannot set BOQ Type to Subcontract: products in this category are used on commercial purchase orders | - |

### `_check_category_recursion`
Decorator: `api.constrains('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_category.py:46 | Không | - | - | - | - | - | You cannot create recursive categories. | - |

### `_check_valuation_accounts`
Decorator: `api.constrains(lambda self: tuple(self._get_stock_account_property_field_names() + ['property_valuation']))`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:900 | Không | - | - | - | - | - | The Stock Input and/or Output accounts cannot be the same as the Stock Valuation account. | gọi _get_stock_account_property_field_names |

### `_compute_complete_name`
Decorator: `api.depends('name', 'parent_id.complete_name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_category.py:29 | Không | - | complete_name | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends_context('hierarchical_naming')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_category.py:56 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_product_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_category.py:36 | Không | - | product_count | - | - | - | - | - |

### `_compute_total_route_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:1070 | Không | - | total_route_ids | - | - | - | - | - |

### `_create_default_stock_accounts_properties`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:917 | Không | - | - | - | - | - | - | ref base.main_company |

### `_create_sequence`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product | Tùy chỉnh Xboss | models/product_category.py:33 | Không | - | - | tạo ir.sequence | - | - | - | gọi _get_sequence_prefix |

### `_get_default_maintenance_team`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_equipment | Tùy chỉnh Xboss | models/product_category.py:8 | Không | - | - | - | - | 1 | - | ref maintenance.equipment_team_maintenance |

### `_get_sequence_prefix`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product | Tùy chỉnh Xboss | models/product_category.py:29 | Không | - | - | - | - | - | - | - |

### `_get_stock_account_property_field_names`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:892 | Không | - | - | - | - | - | - | - |

### `_next_default_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product | Tùy chỉnh Xboss | models/product_category.py:21 | Không | - | - | - | - | - | - | gọi _can_generate_default_code |

### `_populate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | populate/product.py:21 | Có | 0/2 | - | - | - | - | - | gọi _populate_set_parents |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | populate/product.py:18 | Không | - | - | - | - | - | - | - |

### `_populate_set_parents`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | populate/product.py:27 | Không | - | parent_id | - | - | - | - | - |

### `_search_filter_for_stock_putaway_rule`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:1079 | Không | - | - | - | - | - | - | - |

### `_search_total_route_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock | Chuẩn Odoo | models/product.py:1065 | Không | - | - | - | - | 1 | - | - |

### `_unlink_except_default_category`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_category.py:63 | Không | - | - | - | - | - | You cannot delete this product category, it is the default generic category.; You cannot delete the %s product category.; You cannot delete the %s product category. | ref product.product_category_all,product.cat_expense,product.product_category_1 |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_product | Tùy chỉnh Xboss | models/product_category.py:51 | Có | 1/0 | sequence_id | tạo ? | - | 1 | - | - |

### `name_create`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | product | Chuẩn Odoo | models/product_category.py:51 | Không | - | - | tạo ? | - | - | - | gọi create |

### `onchange_property_cost`
Decorator: `api.onchange('property_cost_method')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:963 | Không | - | - | - | - | - | - | - |

### `onchange_property_valuation`
Decorator: `api.onchange('property_valuation')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | stock_account | Chuẩn Odoo | models/product.py:1032 | Không | - | - | - | - | - | - | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_stock_account | models/product.py:22 | `stock_account_ProductCategory` | `_check_valuation_accounts` | `_check_valuation_accounts` | product.category |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| product_category_action_form | Product Categories | - | - | - | product |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_product_product_categories | - | - | - | account |
| menu_product_category_config_stock | - | stock.menu_product_in_config_stock | - | stock |
| menu_product_category_config_purchase | - | purchase.menu_product_in_config_purchase | - | purchase |
| menu_product_categories | - | - | - | sale |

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

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | product |
| `base.group_system` | RWCD | product |
| `stock.group_stock_manager` | RWCD | stock |
| `purchase.group_purchase_manager` | RWCD | purchase |
| `account.group_account_user` | RWC- | xb_account_accountant |
| `account.group_account_manager` | RWCD | xb_account_accountant |
| `sales_team.group_sale_manager` | RWCD | sale |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_system` | Settings | group_erp_manager, group_sanitize_override |
| `base.group_user` | - | group_no_one |
| `mail.base.group_system` | - | mail.group_mail_template_editor |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `sales_team.group_sale_manager` | Administrator | group_sale_salesman_all_leads, mail.group_mail_template_editor |
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `stock.group_stock_manager` | Administrator | group_stock_user |
| `website.base.group_system` | - | website.group_website_designer |
| `purchase.group_purchase_manager` | Administrator | group_purchase_user |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `xb_account_asset.account.group_account_manager` | - | group_asset_manager |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| monkey_patch | Cao | xb_stock_account/models/product.py:22 | Gán thay hàm stock_account_ProductCategory._check_valuation_accounts = _check_valuation_accounts: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | xb_product/models/product_category.py:51 create | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_product/models/product_category.py:57 write | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_stock_equipment/models/product_category.py:8 _get_default_maintenance_team | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_stock_equipment/models/product_category.py:8 _get_default_maintenance_team | Tham chiếu cứng: maintenance.equipment_team_maintenance |
| field_not_on_view | Thấp | xb_product/models/product_category.py:10 | Trường sequence_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_product/models/product_category.py:11 | Trường active không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/product_category.py:7 | Trường property_account_income_refund_categ_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_base/models/product_category.py:14 | Trường property_account_expense_refund_categ_id không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Lưu thay đổi

- Điểm vào: Lưu thay đổi (hàm write)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_product (models/product_category.py:57), Tùy chỉnh Xboss, gọi super
  2. stock_account (models/product.py:974), Chuẩn Odoo, gọi super
  3. xb_stock_account_specific_identification (models/product_category.py:17), Tùy chỉnh Xboss, gọi super
- Tạo bản ghi: account.move
- Báo lỗi: This category already contains product items, therefore you cannot modify its short code; The action leads to the creation of a journal entry, for which you don't have the access rights.
- Hàm phụ được gọi: _get_sequence_prefix; _can_change_cost_method
- Chạy quyền hệ thống (sudo) ở: xb_product:57, stock_account:974
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_product (models/product_category.py:51), Tùy chỉnh Xboss, gọi super
- Chạy quyền hệ thống (sudo) ở: xb_product:51
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
