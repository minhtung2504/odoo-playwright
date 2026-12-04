# Hồ sơ kỹ thuật: `construction.ipc.recovery`

Mô tả: Construction IPC Recovery  
Loại: model  
Kế thừa: `analytic.mixin`  
Thuộc tính: _description=Construction IPC Recovery

## Số liệu

- Trường: 12 (Xboss 12, chuẩn bị sửa 0)
- Hàm: 6 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_ipc | Tùy chỉnh Xboss | define | models/construction_ipc_recovery.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Sequence | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | xb_account_ipc:11 | - |
| Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_account_ipc:12 | - |
| Description | `name` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_name` (lưu) | - | xb_account_ipc:13 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `ipc_id.currency_id` | res.currency | xb_account_ipc:14 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `ipc_id.company_id` | res.company | xb_account_ipc:15 | - |
| - | `can_delete` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_account_ipc:16 | - |
| Construction IPC | `ipc_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | construction.ipc | xb_account_ipc:18 | - |
| Journal Entry | `move_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.move | xb_account_ipc:19 | - |
| - | `previous_recovery_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:20 | - |
| Current Recovery Amount | `amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:21 | - |
| - | `cumulative_recovery_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_cumulative_recovery_amount` | - | xb_account_ipc:22 | - |
| Is Customer IPC | `is_customer_ipc` | Boolean | Tùy chỉnh Xboss | - | - | - | related `ipc_id.is_customer_ipc` | - | xb_account_ipc:23 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `can_delete` | field_default | True | xb_account_ipc |
| `company_id` | related | ipc_id.company_id | - |
| `cumulative_recovery_amount` | compute | ['previous_recovery_amount', 'amount'] | xb_account_ipc |
| `currency_id` | related | ipc_id.currency_id | - |
| `is_customer_ipc` | related | ipc_id.is_customer_ipc | - |
| `name` | compute | ['journal_id'] | xb_account_ipc |
| `sequence` | field_default | 10 | xb_account_ipc |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | journal_id | xb_account_ipc/models/construction_ipc_recovery.py:30 |
| `cumulative_recovery_amount` | `_compute_cumulative_recovery_amount` | Không | previous_recovery_amount, amount | xb_account_ipc/models/construction_ipc_recovery.py:41 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_ondelete_retention` | - | You cannot delete this recovery because it has been inherited by another record. | xb_account_ipc/models/construction_ipc_recovery.py:35 |
| SQL `journal_id_recovery_uniq` | unique(journal_id, ipc_id) | Journal must be unique per recovery | xb_account_ipc/models/construction_ipc_recovery.py:6 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_cumulative_recovery_amount`
Decorator: `api.depends('previous_recovery_amount', 'amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc_recovery.py:41 | Không | - | cumulative_recovery_amount | - | - | - | - | - |

### `_compute_name`
Decorator: `api.depends('journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc_recovery.py:30 | Không | - | name | - | - | - | - | - |

### `_ondelete_retention`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc_recovery.py:35 | Không | - | - | - | - | - | You cannot delete this recovery because it has been inherited by another record. | - |

### `_prepare_move_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc_recovery.py:52 | Không | - | - | - | - | - | Default account is not set for journal %s; Account is not set for partner %s | - |

### `_validate_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc_recovery.py:81 | Không | - | - | - | - | - | - | - |

### `create_recovery_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/construction_ipc_recovery.py:45 | Không | - | move_id | tạo ? | - | - | - | gọi _prepare_move_vals |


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
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc_recovery.py:16 | Trường can_delete không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc_recovery.py:18 | Trường ipc_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/construction_ipc_recovery.py:23 | Trường is_customer_ipc không có trên view nào đã quét |
