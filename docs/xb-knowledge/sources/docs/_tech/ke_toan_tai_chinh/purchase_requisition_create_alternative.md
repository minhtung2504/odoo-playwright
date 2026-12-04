# Hồ sơ kỹ thuật: `purchase.requisition.create.alternative`

Mô tả: Wizard to preset values for alternative PO  
Loại: transient  
Thuộc tính: _description=Wizard to preset values for alternative PO

## Số liệu

- Trường: 5 (Xboss 0, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 1, ghi đè không gọi super 0)
- Nút: 1 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| purchase_requisition | Chuẩn Odoo | define | wizard/purchase_requisition_create_alternative.py:8 |
| xb_purchase_requisition | Tùy chỉnh Xboss | extend | wizard/purchase_requisition_create_alternative.py:8 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `origin_po_id` | Many2one | Chuẩn Odoo | - | - | - | - | purchase.order | purchase_requisition:12 | - |
| Vendor | `partner_id` | Many2one | Chuẩn Odoo | True | - | - | - | res.partner | purchase_requisition:15 | - |
| - | `creation_blocked` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_purchase_warn` | - | purchase_requisition:18 | - |
| Warning Messages | `purchase_warn_msg` | Text | Chuẩn Odoo | - | - | - | compute `_compute_purchase_warn` | - | purchase_requisition:23 | - |
| Copy Products | `copy_products` | Boolean | Chuẩn Odoo | - | - | True | - | - | purchase_requisition:27 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `copy_products` | field_default | True | purchase_requisition |
| `creation_blocked` | compute | ['partner_id', 'copy_products'] | purchase_requisition |
| `purchase_warn_msg` | compute | ['partner_id', 'copy_products'] | purchase_requisition |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `creation_blocked` | `_compute_purchase_warn` | Không | partner_id, copy_products | purchase_requisition/wizard/purchase_requisition_create_alternative.py:32 |
| `purchase_warn_msg` | `_compute_purchase_warn` | Không | partner_id, copy_products | purchase_requisition/wizard/purchase_requisition_create_alternative.py:32 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Create Alternative | `action_create_alternative` | object | - | - | - | purchase_requisition |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_alternative_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | wizard/purchase_requisition_create_alternative.py:74 | Không | - | order_line | tạo ? | - | - | - | gọi _get_alternative_line_value |
| 2 | xb_purchase_requisition | Tùy chỉnh Xboss | wizard/purchase_requisition_create_alternative.py:12 | Có | 0/2 | journal_id | - | - | - | - | ghi đè chuẩn |

### `_compute_purchase_warn`
Decorator: `api.depends('partner_id', 'copy_products')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | wizard/purchase_requisition_create_alternative.py:32 | Không | - | creation_blocked, purchase_warn_msg | - | - | - | - | - |

### `_get_alternative_line_value`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | wizard/purchase_requisition_create_alternative.py:87 | Không | - | - | - | - | - | - | - |

### `action_create_alternative`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | purchase_requisition | Chuẩn Odoo | wizard/purchase_requisition_create_alternative.py:55 | Không | - | - | tạo purchase.order | - | - | The vendor you have selected or at least one of the products you are copying from the original order has a blocking warning on it and cannot be selected to create an alternative. | mở purchase.order; gọi _get_alternative_values |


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

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `purchase.group_purchase_user` | RWCD | purchase_requisition |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `purchase.group_purchase_user` | User | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| overrides_core | Thông tin | xb_purchase_requisition/wizard/purchase_requisition_create_alternative.py:12 _get_alternative_values | Ghi đè hàm chuẩn Odoo |
