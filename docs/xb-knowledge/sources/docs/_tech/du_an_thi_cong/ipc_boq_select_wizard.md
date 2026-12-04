# Hồ sơ kỹ thuật: `ipc.boq.select.wizard`

Mô tả: Wizard to Select BOQ Lines  
Loại: transient  
Thuộc tính: _description=Wizard to Select BOQ Lines

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 1); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| odoo_customer_vendor_ipc | Tùy chỉnh Xboss | define | wizard/boq_selct_wizard.py:7 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | wizards/boq_select_wizard.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `wizard_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ipc.invoice.create.wizard | odoo_customer_vendor_ipc:11 | - |
| Select BOQ Lines | `boq_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | construction.ipc.line | odoo_customer_vendor_ipc:12 | - |
| Group Description | `description` | Char | Tùy chỉnh Xboss | - | - | - | - | - | odoo_customer_vendor_ipc:13 | - |
| IPC | `ipc_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.context.get('default_ipc_id') | - | construction.ipc | odoo_customer_vendor_ipc:14 | - |
| - | `available_boq_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_available_boq_lines` | construction.ipc.line | odoo_customer_vendor_ipc:15 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `available_boq_line_ids` | compute | ['wizard_id'] | xb_job_costing_management |
| `ipc_id` | field_default | lambda self: self.env.context.get('default_ipc_id') | odoo_customer_vendor_ipc |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `available_boq_line_ids` | `_compute_available_boq_lines` | Không | wizard_id | xb_job_costing_management/wizards/boq_select_wizard.py:11 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Add to Invoice | `action_add_group_to_invoice` | object | - | - | - | odoo_customer_vendor_ipc |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_available_boq_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_customer_vendor_ipc | Tùy chỉnh Xboss | wizard/boq_selct_wizard.py:18 | Không | - | available_boq_line_ids | - | - | - | - | - |
| 2 | xb_job_costing_management | Tùy chỉnh Xboss | wizards/boq_select_wizard.py:11 | Có | 0/1 | available_boq_line_ids | - | - | - | - | - |

### `action_add_group_to_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | odoo_customer_vendor_ipc | Tùy chỉnh Xboss | wizard/boq_selct_wizard.py:31 | Không | - | line_ids | - | - | - | - | mở ipc.invoice.create.wizard |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_select_boq_lines | Select BOQ Lines | form | - | - | odoo_customer_vendor_ipc |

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
