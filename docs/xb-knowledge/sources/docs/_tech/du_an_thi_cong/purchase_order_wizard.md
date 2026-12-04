# Hồ sơ kỹ thuật: `purchase.order.wizard`

Loại: transient  

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| odoo_job_costing_management | Tùy chỉnh Xboss | define | wizard/purchase_order.py:10 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Suppliers | `supplier_ids` | Many2many | Tùy chỉnh Xboss | True | - | - | - | res.partner | odoo_job_costing_management:13 | - |
| Product Lines | `product_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | product.lines | odoo_job_costing_management:18 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `product_line_ids` | default_get | - | odoo_job_costing_management |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Create | `create_purchase_requistion` | object | - | - | - | odoo_job_costing_management |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_purchase_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | wizard/purchase_order.py:42 | Không | - | - | - | - | - | - | - |

### `create_purchase_requistion`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | wizard/purchase_order.py:63 | Không | - | - | tạo ?; tạo ? | - | 2 | - | gọi _prepare_purchase_order |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_job_costing_management | Tùy chỉnh Xboss | wizard/purchase_order.py:25 | Có | 0/8 | product_line_ids | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_purchase_requistion | Purchase Order Wizard | form | - | - | odoo_job_costing_management |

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

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | odoo_job_costing_management/wizard/purchase_order.py:63 create_purchase_requistion | Chạy quyền hệ thống (2 chỗ) |
