# Hồ sơ kỹ thuật: `purchase.order.retention`

Mô tả: Purchase Order Retention  
Loại: model  
Kế thừa: `retention.mixin`  
Thuộc tính: _description=Purchase Order Retention

## Số liệu

- Trường: 7 (Xboss 7, chuẩn bị sửa 0)
- Hàm: 4 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 5, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_ipc | Tùy chỉnh Xboss | define | models/purchase_order_retention.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Purchase Order | `order_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.order | xb_account_ipc:9 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.currency_id` | - | xb_account_ipc:10 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `order_id.company_id` | - | xb_account_ipc:11 | - |
| Journal Entries | `move_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_move_ids` (lưu) | account.move | xb_account_ipc:12 | - |
| - | `amount_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount_total` (lưu) | - | xb_account_ipc:15 | - |
| - | `actual_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_actual_amount` (lưu) | - | xb_account_ipc:16 | - |
| - | `amount_paid` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_amount_paid` (lưu) | - | xb_account_ipc:17 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `actual_amount` | compute | ['order_id.ipc_ids', 'order_id.ipc_ids.retention_ids.move_id', 'order_id.ipc_ids.retention_ids.purchase_retention_id'] | xb_account_ipc |
| `amount_paid` | compute | ['order_id.ipc_ids', 'order_id.ipc_ids.retention_ids.move_id', 'order_id.ipc_ids.retention_ids.move_id.line_ids.amount_residual'] | xb_account_ipc |
| `amount_total` | compute | ['order_id', 'order_id.amount_total'] | xb_account_ipc |
| `company_id` | related | order_id.company_id | - |
| `currency_id` | related | order_id.currency_id | - |
| `move_ids` | compute | ['order_id.ipc_ids', 'order_id.ipc_ids.retention_ids.move_id', 'order_id.ipc_ids.retention_ids.purchase_retention_id'] | xb_account_ipc |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `move_ids` | `_compute_move_ids` | Có | order_id.ipc_ids, order_id.ipc_ids.retention_ids.move_id, order_id.ipc_ids.retention_ids.purchase_retention_id | xb_account_ipc/models/purchase_order_retention.py:25 |
| `amount_total` | `_compute_amount_total` | Có | order_id, order_id.amount_total | xb_account_ipc/models/purchase_order_retention.py:20 |
| `actual_amount` | `_compute_actual_amount` | Có | order_id.ipc_ids, order_id.ipc_ids.retention_ids.move_id, order_id.ipc_ids.retention_ids.purchase_retention_id | xb_account_ipc/models/purchase_order_retention.py:30 |
| `amount_paid` | `_compute_amount_paid` | Có | order_id.ipc_ids, order_id.ipc_ids.retention_ids.move_id, order_id.ipc_ids.retention_ids.move_id.line_ids.amount_residual | xb_account_ipc/models/purchase_order_retention.py:35 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_actual_amount`
Decorator: `api.depends('order_id.ipc_ids', 'order_id.ipc_ids.retention_ids.move_id', 'order_id.ipc_ids.retention_ids.purchase_retention_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/purchase_order_retention.py:30 | Không | - | actual_amount | - | - | - | - | - |

### `_compute_amount_paid`
Decorator: `api.depends('order_id.ipc_ids', 'order_id.ipc_ids.retention_ids.move_id', 'order_id.ipc_ids.retention_ids.move_id.line_ids.amount_residual')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/purchase_order_retention.py:35 | Không | - | amount_paid | - | - | - | - | - |

### `_compute_amount_total`
Decorator: `api.depends('order_id', 'order_id.amount_total')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/purchase_order_retention.py:20 | Không | - | amount_total | - | - | - | - | - |

### `_compute_move_ids`
Decorator: `api.depends('order_id.ipc_ids', 'order_id.ipc_ids.retention_ids.move_id', 'order_id.ipc_ids.retention_ids.purchase_retention_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/purchase_order_retention.py:25 | Không | - | move_ids | - | - | - | - | - |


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
| `base.group_user` | RWCD | xb_account_ipc |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `purchase.base.group_user` | - | purchase.group_send_reminder |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_account_ipc/models/purchase_order_retention.py:10 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/purchase_order_retention.py:11 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/purchase_order_retention.py:15 | Trường amount_total không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/purchase_order_retention.py:16 | Trường actual_amount không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/purchase_order_retention.py:17 | Trường amount_paid không có trên view nào đã quét |
