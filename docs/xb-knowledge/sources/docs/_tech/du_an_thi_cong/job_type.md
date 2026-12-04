# Hồ sơ kỹ thuật: `job.type`

Mô tả: Job Type  
Loại: model  
Thuộc tính: _description=Job Type, _order=sequence, name

## Số liệu

- Trường: 4 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| odoo_job_costing_management | Tùy chỉnh Xboss | define | models/job_type.py:6 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/job_type.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | odoo_job_costing_management:10 | - |
| Code | `code` | Char | Tùy chỉnh Xboss | True | - | - | - | - | odoo_job_costing_management:14 | - |
| Type | `job_type` | Selection | Tùy chỉnh Xboss | True | - | - | - | `material` = Material; `labour` = Labour; `overhead` = Overhead | odoo_job_costing_management:18 | - |
| Sequence | `sequence` | Integer | Tùy chỉnh Xboss | - | - | 10 | - | - | xb_job_costing_management:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `sequence` | field_default | 10 | xb_job_costing_management |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_job_type | Job Type | tree,form | - | - | odoo_job_costing_management |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_job_type | Job Types | menu_job_cost_configuration | - | odoo_job_costing_management |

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
| `project.group_project_manager` | RWCD | odoo_job_costing_management |
| `base.group_user` | R--- | odoo_job_costing_management |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `project.base.group_user` | - | group_project_milestone |
| `project.group_project_manager` | Administrator | group_project_user, mail.group_mail_template_editor |
| `stock.base.group_user` | - | stock.group_production_lot |
| `hr_timesheet.project.group_project_manager` | - | hr_timesheet.group_hr_timesheet_approver |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `sale_timesheet.base.group_user` | - | uom.group_uom |
