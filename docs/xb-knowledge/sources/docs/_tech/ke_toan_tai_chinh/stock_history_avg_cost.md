# Hồ sơ kỹ thuật: `stock.history.avg.cost`

Mô tả: Stock History Average Cost  
Loại: model  
Thuộc tính: _description=Stock History Average Cost, _order=create_date DESC, _rec_name=product_id

## Số liệu

- Trường: 10 (Xboss 10, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 2, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_stock_costprice | Tùy chỉnh Xboss | define | models/stock_history_avg_cost.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | - | related `product_id.active` | - | xb_stock_costprice:15 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | True | lambda self: self.env.user.company_id | - | res.company | xb_stock_costprice:16 | - |
| - | `date` | Date | Tùy chỉnh Xboss | True | True | - | - | - | xb_stock_costprice:17 | - |
| Product | `product_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | product.product | xb_stock_costprice:18 | - |
| Inventory Quantity | `quantity` | Float | Tùy chỉnh Xboss | - | True | - | - | - | xb_stock_costprice:19 | - |
| - | `uom_id` | Many2one | Tùy chỉnh Xboss | True | True | - | related `product_id.uom_id` | - | xb_stock_costprice:20 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | True | True | - | related `company_id.currency_id` | res.currency | xb_stock_costprice:21 | - |
| Cost Unit | `unit_cost` | Monetary | Tùy chỉnh Xboss | - | True | - | - | - | xb_stock_costprice:22 | - |
| Total Value | `total_value` | Monetary | Tùy chỉnh Xboss | - | True | - | - | - | xb_stock_costprice:23 | - |
| Warehouse | `warehouse_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | stock.warehouse | xb_stock_costprice:24 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | related | product_id.active | - |
| `company_id` | field_default | lambda self: self.env.user.company_id | xb_stock_costprice |
| `currency_id` | related | company_id.currency_id | - |
| `uom_id` | related | product_id.uom_id | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_stock_product_cost_avg | Product Cost | tree,form | - | - | xb_stock_costprice |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_stock_product_cost_avg | - | xb_stock_costprice.menu_stock_product_cost_avg | - | xb_stock_costprice |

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
| ir_rule_history_cost_multi_company | History Cost Multi Company | [('company_id', 'in', company_ids + [False])] | - | - | xb_stock_costprice |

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
| field_not_on_view | Thấp | xb_stock_costprice/models/stock_history_avg_cost.py:15 | Trường active không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_costprice/models/stock_history_avg_cost.py:21 | Trường currency_id không có trên view nào đã quét |
