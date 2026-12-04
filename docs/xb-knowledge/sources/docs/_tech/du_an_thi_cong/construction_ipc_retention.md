# Hồ sơ kỹ thuật: `construction.ipc.retention`

Mô tả: Construction IPC Retention  
Loại: model  
Kế thừa: `retention.mixin`  
Thuộc tính: _description=Construction IPC Retention

## Số liệu

- Trường: 9 (Xboss 9, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_ipc | Tùy chỉnh Xboss | define | models/construction_ipc_retention.py:6 |
| hotfix_xb_account_ipc | Tùy chỉnh Xboss | extend | models/construction_ipc_retention.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Construction IPC | `ipc_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | construction.ipc | xb_account_ipc:11 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `ipc_id.currency_id` | - | xb_account_ipc:12 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `ipc_id.company_id` | - | xb_account_ipc:13 | - |
| Journal Entry | `move_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.move | xb_account_ipc:14 | - |
| Sale Retention | `sale_retention_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | sale.order.retention | xb_account_ipc:15 | - |
| Purchase Retention | `purchase_retention_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | purchase.order.retention | xb_account_ipc:16 | - |
| - | `previous_retention_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:18 | - |
| - | `cumulative_retention_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_cumulative_retention_amount` | - | xb_account_ipc:19 | - |
| Is Customer IPC | `is_customer_ipc` | Boolean | Tùy chỉnh Xboss | - | - | - | related `ipc_id.is_customer_ipc` | - | xb_account_ipc:20 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | ipc_id.company_id | - |
| `cumulative_retention_amount` | compute | ['previous_retention_amount', 'planned_amount'] | xb_account_ipc |
| `currency_id` | related | ipc_id.currency_id | - |
| `is_customer_ipc` | related | ipc_id.is_customer_ipc | - |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `cumulative_retention_amount` | `_compute_cumulative_retention_amount` | Không | previous_retention_amount, planned_amount | xb_account_ipc/models/construction_ipc_retention.py:27 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `product_id_retention_uniq` | unique(product_id, ipc_id) | Product must be unique per retention | xb_account_ipc/models/construction_ipc_retention.py:6 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_move_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc_retention.py:38 | Không | - | - | - | - | - | Default account is not set for journal %s; Account is not set for partner %s | - |
| 2 | hotfix_xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc_retention.py:9 | Không | - | - | - | - | - | Default account is not set for journal %s | **ghi đè không super** |

### `_compute_cumulative_retention_amount`
Decorator: `api.depends('previous_retention_amount', 'planned_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc_retention.py:27 | Không | - | cumulative_retention_amount | - | - | - | - | - |

### `create_retention_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc_retention.py:31 | Không | - | move_id | tạo ? | - | - | - | gọi _prepare_move_vals |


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
| override_without_super | Cao | hotfix_xb_account_ipc/models/construction_ipc_retention.py:9 _prepare_move_vals | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc_retention.py:12 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc_retention.py:13 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc_retention.py:20 | Trường is_customer_ipc không có trên view nào đã quét |
