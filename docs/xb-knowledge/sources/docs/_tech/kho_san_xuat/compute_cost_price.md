# Hồ sơ kỹ thuật: `compute.cost.price`

Mô tả: Compute Cost Price Wizard  
Loại: transient  
Kế thừa: `stock.average.cost.price`  
Thuộc tính: _description=Compute Cost Price Wizard

## Số liệu

- Trường: 10 (Xboss 10, chuẩn bị sửa 0)
- Hàm: 24 (ghi đè hàm chuẩn 0, ghi đè không gọi super 4)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 4, 'Trung bình': 2, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_stock_costprice | Tùy chỉnh Xboss | define | wizard/compute_cost_price_wizard.py:13 |
| hotfix_xb_stock_costprice | Tùy chỉnh Xboss | extend | wizard/compute_cost_price_wizard.py:12 |
| hotfix_xb_stock_costprice2 | Tùy chỉnh Xboss | extend | wizard/compute_cost_price_wizard.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `period` | Selection | Tùy chỉnh Xboss | - | - | lambda self: self.env.user.company_id.period | - | `monthly` = Monthly; `quarterly` = Quarterly | xb_stock_costprice:32 | - |
| Category | `category_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | product.category | xb_stock_costprice:33 | - |
| - | `product_ids` | Many2many | Tùy chỉnh Xboss | False | False | - | - | product.product | xb_stock_costprice:34 | hotfix_xb_stock_costprice2 |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.company | - | res.company | xb_stock_costprice:36 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `company_id.currency_id` | res.currency | xb_stock_costprice:37 | - |
| Warehouse | `warehouse_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | stock.warehouse | xb_stock_costprice:38 | - |
| Excluded Location | `excluded_location_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | stock.location | xb_stock_costprice:39 | - |
| - | `mode` | Selection | Tùy chỉnh Xboss | True | - | all | - | `all` = All Products; `products` = Specific Products; `categories` = Specific Categories | xb_stock_costprice:41 | - |
| Date From | `date_from` | Date | Tùy chỉnh Xboss | True | - | - | - | - | xb_stock_costprice:42 | - |
| Date To | `date_to` | Date | Tùy chỉnh Xboss | True | - | - | - | - | xb_stock_costprice:43 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | xb_stock_costprice |
| `currency_id` | related | company_id.currency_id | - |
| `date_from` | default_get | - | xb_stock_costprice |
| `date_from` | onchange | ['date_from'] | xb_stock_costprice onchange_date_from |
| `date_from` | onchange | ['date_to'] | xb_stock_costprice onchange_date_to |
| `date_to` | default_get | - | xb_stock_costprice |
| `date_to` | onchange | ['date_from'] | xb_stock_costprice onchange_date_from |
| `date_to` | onchange | ['date_to'] | xb_stock_costprice onchange_date_to |
| `mode` | field_default | all | xb_stock_costprice |
| `period` | field_default | lambda self: self.env.user.company_id.period | xb_stock_costprice |
| `warehouse_ids` | onchange | ['company_id'] | xb_stock_costprice onchange_company_id |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_company_id` | company_id | warehouse_ids | xb_stock_costprice/wizard/compute_cost_price_wizard.py:46 |
| `onchange_date_from` | date_from | date_from, date_to | xb_stock_costprice/wizard/compute_cost_price_wizard.py:54 |
| `onchange_date_to` | date_to | date_from, date_to | xb_stock_costprice/wizard/compute_cost_price_wizard.py:63 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Compute | `action_compute_all_and_update` | object | - | - | - | xb_stock_costprice |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_action_compute_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:303 | Không | - | - | - | - | - | - | gọi _compute_and_update_avg_cost,_compute_and_update_avg_cost_multi_warehouse,_create_account_move_for_landed_cost,_get_list_product,_verify_data |
| 2 | hotfix_xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:15 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _compute_and_update_avg_cost,_compute_and_update_avg_cost_multi_warehouse,_get_list_product,_verify_data |

### `_get_compute_cost_price_product`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:285 | Không | - | - | - | - | - | - | gọi _get_product_domain |
| 2 | hotfix_xb_stock_costprice2 | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:29 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _get_product_domain |

### `_get_list_product`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:288 | Không | - | - | - | - | - | - | gọi _get_basic_domain,_get_compute_cost_price_product |
| 2 | hotfix_xb_stock_costprice2 | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:32 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _get_basic_domain,_get_compute_cost_price_product |

### `_get_product_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:275 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_stock_costprice2 | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:19 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_check_account_and_journal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:249 | Không | - | - | - | - | - | Product "%s" : Please check "Stock Output Account", "Stock Valuation Account", "Stock Journal" | - |

### `_check_diff_price_allocation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:222 | Không | - | context | - | - | - | - | ref xb_stock_costprice.price_difference_allocation_action |

### `_compute_and_update_avg_cost`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:173 | Không | - | - | - | - | - | - | gọi _create_history_avg_cost,_update_and_create_entry_cost,_update_anglo_saxon_cost |

### `_compute_and_update_avg_cost_multi_warehouse`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:207 | Không | - | - | - | - | - | - | gọi _create_history_avg_cost,_update_and_create_entry_cost,_update_anglo_saxon_cost |

### `_compute_product_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_stock_costprice2 | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:13 | Không | - | - | - | - | - | - | - |

### `_create_account_move_for_landed_cost`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:295 | Không | - | - | - | - | - | - | - |

### `_create_history_avg_cost`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:99 | Không | - | quantity, total_value, unit_cost | tạo stock.history.avg.cost | - | - | - | gọi _get_basic_domain,_update_and_create_entry_cost |

### `_exception_avg_cost_price`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:96 | Không | - | - | - | - | - | - | - |

### `_get_basic_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:268 | Có | 0/2 | - | - | - | - | - | - |

### `_get_svl_beginning_period`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:80 | Có | 4/0 | - | - | - | - | - | gọi _get_basic_domain |

### `_set_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:71 | Không | - | - | - | - | - | - | - |

### `_update_and_create_entry_cost`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:127 | Không | - | history_cost_price, line_ids, unit_cost, value | - | - | - | - | - |

### `_update_anglo_saxon_cost`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:183 | Không | - | line_ids | - | - | - | - | - |

### `_verify_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:257 | Không | - | - | - | - | - | - | gọi _check_account_and_journal,_check_diff_price_allocation |

### `action_compute_all_and_update`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:328 | Không | - | - | - | - | - | - | ref account.action_move_line_form; gọi _action_compute_update |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:19 | Có | 0/2 | date_from, date_to | - | - | - | - | - |

### `onchange_company_id`
Decorator: `api.onchange('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:46 | Không | - | warehouse_ids | - | - | - | - | - |

### `onchange_date_from`
Decorator: `api.onchange('date_from')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:54 | Không | - | date_from, date_to | - | - | - | - | gọi _set_date |

### `onchange_date_to`
Decorator: `api.onchange('date_to')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_costprice | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:63 | Không | - | date_from, date_to | - | - | - | - | gọi _set_date |

### `onchange_history_cost`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_stock_costprice2 | Tùy chỉnh Xboss | wizard/compute_cost_price_wizard.py:16 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_view_compute_cost_price_wizard | Product Costing | form | - | - | xb_stock_costprice |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_compute_cost_price | Product Costing | xb_stock_costprice.menu_stock_product_cost_avg | - | xb_stock_costprice |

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
| `xb_stock_costprice.cogs_computation_group` | RWCD | xb_stock_costprice |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `xb_stock_costprice.cogs_computation_group` | COGS Computation | account.group_account_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hotfix_xb_stock_costprice2/wizard/compute_cost_price_wizard.py:19 _get_product_domain | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_stock_costprice2/wizard/compute_cost_price_wizard.py:29 _get_compute_cost_price_product | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_stock_costprice2/wizard/compute_cost_price_wizard.py:32 _get_list_product | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_stock_costprice/wizard/compute_cost_price_wizard.py:15 _action_compute_update | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| env_ref | Trung bình | xb_stock_costprice/wizard/compute_cost_price_wizard.py:222 _check_diff_price_allocation | Tham chiếu cứng: xb_stock_costprice.price_difference_allocation_action |
| env_ref | Trung bình | xb_stock_costprice/wizard/compute_cost_price_wizard.py:328 action_compute_all_and_update | Tham chiếu cứng: account.action_move_line_form |
| field_not_on_view | Thấp | xb_stock_costprice/wizard/compute_cost_price_wizard.py:37 | Trường currency_id không có trên view nào đã quét |
