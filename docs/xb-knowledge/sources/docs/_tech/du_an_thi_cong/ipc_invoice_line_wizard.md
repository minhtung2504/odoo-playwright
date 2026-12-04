# Hồ sơ kỹ thuật: `ipc.invoice.line.wizard`

Mô tả: Invoice Line Group for IPC  
Loại: transient  
Thuộc tính: _description=Invoice Line Group for IPC

## Số liệu

- Trường: 4 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 4, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| odoo_customer_vendor_ipc | Tùy chỉnh Xboss | define | wizard/create_invoice_wizard.py:232 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `wizard_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | ipc.invoice.create.wizard | odoo_customer_vendor_ipc:236 | - |
| IPC Lines to Group | `boq_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | construction.ipc.line | odoo_customer_vendor_ipc:237 | - |
| Custom Description | `description` | Char | Tùy chỉnh Xboss | - | - | - | - | - | odoo_customer_vendor_ipc:238 | - |
| Subtotal | `subtotal` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_subtotal` (lưu) | - | odoo_customer_vendor_ipc:239 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `subtotal` | compute | ['boq_line_ids'] | odoo_customer_vendor_ipc |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `subtotal` | `_compute_subtotal` | Có | boq_line_ids | odoo_customer_vendor_ipc/wizard/create_invoice_wizard.py:242 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_subtotal`
Decorator: `api.depends('boq_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_customer_vendor_ipc | Tùy chỉnh Xboss | wizard/create_invoice_wizard.py:242 | Không | - | subtotal | - | - | - | - | - |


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
| `project.group_project_manager` | RWCD | odoo_customer_vendor_ipc |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `project.group_project_manager` | Administrator | group_project_user, mail.group_mail_template_editor |
| `hr_timesheet.project.group_project_manager` | - | hr_timesheet.group_hr_timesheet_approver |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | odoo_customer_vendor_ipc/wizard/create_invoice_wizard.py:236 | Trường wizard_id không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_customer_vendor_ipc/wizard/create_invoice_wizard.py:237 | Trường boq_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_customer_vendor_ipc/wizard/create_invoice_wizard.py:238 | Trường description không có trên view nào đã quét |
| field_not_on_view | Thấp | odoo_customer_vendor_ipc/wizard/create_invoice_wizard.py:239 | Trường subtotal không có trên view nào đã quét |
