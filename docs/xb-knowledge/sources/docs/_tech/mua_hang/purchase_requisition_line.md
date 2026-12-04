# Hồ sơ kỹ thuật: `purchase.requisition.line`

Mô tả: Purchase Requisition Line  
Loại: model  
Kế thừa: `analytic.mixin`  
Thuộc tính: _description=Purchase Requisition Line, _rec_name=product_id

## Số liệu

- Trường: 16 (Xboss 5, chuẩn bị sửa 1)
- Hàm: 11 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| purchase_requisition | Chuẩn Odoo | define | models/purchase_requisition.py:165 |
| xb_purchase_requisition | Tùy chỉnh Xboss | extend | models/purchase_requisition_line.py:4 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/purchase_requisition_line.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Product | `product_id` | Many2one | Chuẩn Odoo | True | - | - | - | product.product | purchase_requisition:171 | - |
| Product Unit of Measure | `product_uom_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_product_uom_id` (lưu) | uom.uom | purchase_requisition:172 | - |
| - | `product_uom_category_id` | Many2one | Chuẩn Odoo | - | - | - | related `product_id.uom_id.category_id` | - | purchase_requisition:176 | - |
| Quantity | `product_qty` | Float | Chuẩn Odoo | - | - | - | - | - | purchase_requisition:177 | - |
| Custom Description | `product_description_variants` | Char | Chuẩn Odoo | - | - | - | - | - | purchase_requisition:178 | - |
| Unit Price | `price_unit` | Float | Chuẩn Odoo | - | - | - | - | - | purchase_requisition:179 | - |
| Ordered Quantities | `qty_ordered` | Float | Chuẩn bị ghi đè | - | - | - | compute `_compute_ordered_qty` | - | purchase_requisition:180 | xb_purchase_requisition |
| Purchase Agreement | `requisition_id` | Many2one | Chuẩn Odoo | True | - | - | - | purchase.requisition | purchase_requisition:181 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | True | - | related `requisition_id.company_id` | res.company | purchase_requisition:182 | - |
| Scheduled Date | `schedule_date` | Date | Chuẩn Odoo | - | - | - | - | - | purchase_requisition:183 | - |
| - | `supplier_info_ids` | One2many | Chuẩn Odoo | - | - | - | - | product.supplierinfo | purchase_requisition:184 | - |
| Journal Items | `move_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.move.line | xb_purchase_requisition:7 | - |
| Subtotal | `price_subtotal` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount` (lưu) | - | xb_purchase_requisition:8 | - |
| Total | `price_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount` (lưu) | - | xb_purchase_requisition:9 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `requisition_id.currency_id` | res.currency | xb_purchase_requisition:10 | - |
| Material Plan | `material_plan_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | material.plan | xb_job_costing_management:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | requisition_id.company_id | - |
| `currency_id` | related | requisition_id.currency_id | - |
| `price_subtotal` | compute | ['product_qty', 'price_unit'] | xb_purchase_requisition |
| `price_total` | compute | ['product_qty', 'price_unit'] | xb_purchase_requisition |
| `product_qty` | onchange | ['product_id'] | purchase_requisition _onchange_product_id |
| `product_uom_category_id` | related | product_id.uom_id.category_id | - |
| `product_uom_id` | onchange | ['product_id'] | purchase_requisition _onchange_product_id |
| `product_uom_id` | compute | ['product_id'] | purchase_requisition |
| `qty_ordered` | compute | ['requisition_id.purchase_ids.state'] | purchase_requisition |
| `schedule_date` | onchange | ['product_id'] | purchase_requisition _onchange_product_id |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_product_id` | product_id | product_qty, product_uom_id, schedule_date | purchase_requisition/models/purchase_requisition.py:253 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `product_uom_id` | `_compute_product_uom_id` | Có | product_id | purchase_requisition/models/purchase_requisition.py:248 |
| `qty_ordered` | `_compute_ordered_qty` | Không | requisition_id.purchase_ids.state | purchase_requisition/models/purchase_requisition.py:231 |
| `price_subtotal` | `_compute_amount` | Có | product_qty, price_unit | xb_purchase_requisition/models/purchase_requisition_line.py:15 |
| `price_total` | `_compute_amount` | Có | product_qty, price_unit | xb_purchase_requisition/models/purchase_requisition_line.py:15 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_amount`
Decorator: `api.depends('product_qty', 'price_unit')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | models/purchase_requisition_line.py:15 | Không | - | price_subtotal, price_total | - | - | - | - | gọi _convert_to_tax_base_line_dict |

### `_compute_ordered_qty`
Decorator: `api.depends('requisition_id.purchase_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:231 | Không | - | qty_ordered | - | - | - | - | - |

### `_compute_product_uom_id`
Decorator: `api.depends('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:248 | Không | - | product_uom_id | - | - | - | - | - |

### `_convert_to_tax_base_line_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | models/purchase_requisition_line.py:25 | Không | - | - | - | - | - | - | - |

### `_onchange_product_id`
Decorator: `api.onchange('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:253 | Không | - | product_qty, product_uom_id, schedule_date | - | - | - | - | - |

### `_prepare_invoice_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_purchase_requisition | Tùy chỉnh Xboss | models/purchase_requisition_line.py:41 | Không | - | - | - | - | - | - | - |

### `_prepare_purchase_order_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:260 | Không | - | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:187 | Có | 0/2 | - | tạo ? | - | - | You cannot confirm the blanket order without price. | gọi create_supplier_info |

### `create_supplier_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:217 | Không | - | - | tạo product.supplierinfo | - | 1 | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:212 | Có | 2/0 | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | models/purchase_requisition.py:201 | Có | 0/2 | price | - | - | - | You cannot confirm the blanket order without price. | - |


## Action mở màn hình

không có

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
| purchase_requisition_line_comp_rule | Purchase requisition Line multi-company | [('company_id', 'in', company_ids)] | - | - | purchase_requisition |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `purchase.group_purchase_user` | RWCD | purchase_requisition |
| `purchase.group_purchase_manager` | R--- | purchase_requisition |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `purchase.group_purchase_user` | User | base.group_user |
| `purchase.group_purchase_manager` | Administrator | group_purchase_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_purchase_requisition/models/purchase_requisition_line.py:7 | Trường move_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition/models/purchase_requisition_line.py:8 | Trường price_subtotal không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition/models/purchase_requisition_line.py:9 | Trường price_total không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_purchase_requisition/models/purchase_requisition_line.py:10 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_job_costing_management/models/purchase_requisition_line.py:9 | Trường material_plan_id không có trên view nào đã quét |
