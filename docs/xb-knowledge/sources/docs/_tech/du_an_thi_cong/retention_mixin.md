# Hồ sơ kỹ thuật: `retention.mixin`

Mô tả: Retention Mixin  
Loại: abstract  
Kế thừa: `analytic.mixin`  
Thuộc tính: _description=Retention Mixin, _order=sequence, id

## Số liệu

- Trường: 13 (Xboss 13, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 4, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_ipc | Tùy chỉnh Xboss | define | models/retention_mixin.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Product | `product_id` | Many2one | Tùy chỉnh Xboss | False | - | - | - | product.product | xb_account_ipc:13 | - |
| Percentage | `percentage` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:14 | - |
| Type | `option` | Selection | Tùy chỉnh Xboss | - | - | percentage | - | `percentage` = Percentage; `fixed` = Fixed Amount | xb_account_ipc:15 | - |
| - | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | xb_account_ipc:17 | - |
| Description | `name` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_name` (lưu) | - | xb_account_ipc:18 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.currency | xb_account_ipc:19 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.company | xb_account_ipc:20 | - |
| - | `journal_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.journal | xb_account_ipc:21 | - |
| - | `planned_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:22 | - |
| - | `amount_total` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:23 | - |
| - | `actual_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:24 | - |
| - | `amount_paid` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:25 | - |
| - | `can_delete` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_account_ipc:26 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `can_delete` | field_default | True | xb_account_ipc |
| `name` | compute | ['journal_id'] | xb_account_ipc |
| `option` | field_default | percentage | xb_account_ipc |
| `sequence` | field_default | 10 | xb_account_ipc |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | journal_id | xb_account_ipc/models/retention_mixin.py:29 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_ondelete_retention` | - | You cannot delete this retention because it has been inherited by another record. | xb_account_ipc/models/retention_mixin.py:34 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_name`
Decorator: `api.depends('journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/retention_mixin.py:29 | Không | - | name | - | - | - | - | - |

### `_ondelete_retention`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/retention_mixin.py:34 | Không | - | - | - | - | - | You cannot delete this retention because it has been inherited by another record. | - |

### `_validate_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/retention_mixin.py:39 | Không | - | - | - | - | - | - | - |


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

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_account_ipc/models/retention_mixin.py:13 | Trường product_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/retention_mixin.py:14 | Trường percentage không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/retention_mixin.py:15 | Trường option không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/retention_mixin.py:26 | Trường can_delete không có trên view nào đã quét |
