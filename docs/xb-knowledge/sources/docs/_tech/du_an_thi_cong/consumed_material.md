# Hồ sơ kỹ thuật: `consumed.material`

Mô tả: Consumed Material  
Loại: model  
Thuộc tính: _description=Consumed Material

## Số liệu

- Trường: 6 (Xboss 6, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 6, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| odoo_job_costing_management | Tùy chỉnh Xboss | define | models/task.py:45 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Product | `product_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | product.product | odoo_job_costing_management:57 | - |
| Description | `description` | Char | Tùy chỉnh Xboss | - | - | - | - | - | odoo_job_costing_management:61 | - |
| Quantity | `product_uom_qty` | Integer | Tùy chỉnh Xboss | - | - | 1.0 | - | - | odoo_job_costing_management:64 | - |
| Unit of Measure | `product_uom` | Many2one | Tùy chỉnh Xboss | - | - | - | - | uom.uom | odoo_job_costing_management:68 | - |
| Consumed Material Plan Task | `consumed_task_material_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | project.task | odoo_job_costing_management:72 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `consumed_task_material_id.company_id` | res.company | odoo_job_costing_management:76 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | consumed_task_material_id.company_id | - |
| `description` | onchange | ['product_id'] | odoo_job_costing_management onchange_product_id |
| `product_uom` | onchange | ['product_id'] | odoo_job_costing_management onchange_product_id |
| `product_uom_qty` | field_default | 1.0 | odoo_job_costing_management |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_product_id` | product_id | description, product_uom | odoo_job_costing_management/models/task.py:50 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `onchange_product_id`
Decorator: `api.onchange('product_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | models/task.py:50 | Không | - | description, product_uom | - | - | - | - | - |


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
| custom_consumed_material_comp_rule | Consumed Material multi-company | ['\|', ('company_id', '=', False), ('company_id', 'in', company_ids)] | - | - | odoo_job_costing_management |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `project.group_project_user` | RWCD | odoo_job_costing_management |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `project.group_project_user` | User | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | odoo_job_costing_management/models/task.py:57 | Trường product_id không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_management/models/task.py:61 | Trường description không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_management/models/task.py:64 | Trường product_uom_qty không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_management/models/task.py:68 | Trường product_uom không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_management/models/task.py:72 | Trường consumed_task_material_id không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_job_costing_management/models/task.py:76 | Trường company_id không có trên view nào đã quét |
