# Hồ sơ kỹ thuật: `ipc.type`

Mô tả: Ipc Type  
Loại: model  
Thuộc tính: _description=Ipc Type, _order=sequence

## Số liệu

- Trường: 4 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| ipc_interim_payment_certificates_odoo | Tùy chỉnh Xboss | define | models/ipc_type.py:5 |
| xb_account_ipc | Tùy chỉnh Xboss | extend | models/ipc_type.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Sequence | `sequence` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | ipc_interim_payment_certificates_odoo:10 | - |
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | ipc_interim_payment_certificates_odoo:13 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | ipc_interim_payment_certificates_odoo:17 | - |
| IPC Type | `ipc_type` | Selection | Tùy chỉnh Xboss | - | - | - | - | `customer` = Customer IPC; `vendor` = Vendor IPC | xb_account_ipc:8 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | ipc_interim_payment_certificates_odoo |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| ipc_type_action | IPC Types | tree,form | - | - | ipc_interim_payment_certificates_odoo |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_construction_ipc_type | IPC Types  | menu_construction_ipc_configration | - | ipc_interim_payment_certificates_odoo |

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
| `account.group_account_invoice` | R--- | ipc_interim_payment_certificates_odoo |
| `project.group_project_user` | R--- | ipc_interim_payment_certificates_odoo |
| `account.group_account_manager` | RWCD | ipc_interim_payment_certificates_odoo |
| `project.group_project_manager` | RWCD | ipc_interim_payment_certificates_odoo |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_invoice` | Billing | base.group_user |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `project.group_project_user` | User | base.group_user |
| `project.group_project_manager` | Administrator | group_project_user, mail.group_mail_template_editor |
| `hr_timesheet.project.group_project_manager` | - | hr_timesheet.group_hr_timesheet_approver |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |
| `xb_account_accountant.account.group_account_invoice` | - | - |
