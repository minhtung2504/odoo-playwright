# Hồ sơ kỹ thuật: `executed.value.before.vat`

Mô tả: Executed Value (Before VAT)  
Loại: model  
Thuộc tính: _description=Executed Value (Before VAT)

## Số liệu

- Trường: 7 (Xboss 7, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 7, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_ipc | Tùy chỉnh Xboss | define | models/executed_value_before_vat.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Classification | `classification` | Selection | Tùy chỉnh Xboss | - | - | - | - | `in_plan` = In Plan; `unplanned` = Unplanned | xb_account_ipc:9 | - |
| IPC | `ipc_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | construction.ipc | xb_account_ipc:14 | - |
| Previous Executed Value | `previous_executed_value` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:15 | - |
| Current Executed Value | `current_executed_value` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:16 | - |
| Cumulative Executed Value | `cumulative_executed_value` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_cumulative_executed_value` | - | xb_account_ipc:17 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `ipc_id.currency_id` | res.currency | xb_account_ipc:18 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `ipc_id.company_id` | res.company | xb_account_ipc:19 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | ipc_id.company_id | - |
| `cumulative_executed_value` | compute | ['previous_executed_value', 'current_executed_value'] | xb_account_ipc |
| `currency_id` | related | ipc_id.currency_id | - |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `cumulative_executed_value` | `_compute_cumulative_executed_value` | Không | previous_executed_value, current_executed_value | xb_account_ipc/models/executed_value_before_vat.py:22 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_cumulative_executed_value`
Decorator: `api.depends('previous_executed_value', 'current_executed_value')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_ipc | Tùy chỉnh Xboss | models/executed_value_before_vat.py:22 | Không | - | cumulative_executed_value | - | - | - | - | - |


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
| field_not_on_view | Thấp | xb_account_ipc/models/executed_value_before_vat.py:9 | Trường classification không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/executed_value_before_vat.py:14 | Trường ipc_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/executed_value_before_vat.py:15 | Trường previous_executed_value không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/executed_value_before_vat.py:16 | Trường current_executed_value không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/executed_value_before_vat.py:17 | Trường cumulative_executed_value không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/executed_value_before_vat.py:18 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_ipc/models/executed_value_before_vat.py:19 | Trường company_id không có trên view nào đã quét |
