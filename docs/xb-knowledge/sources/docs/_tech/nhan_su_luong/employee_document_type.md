# Hồ sơ kỹ thuật: `employee.document.type`

Mô tả: Employee Document Type  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Employee Document Type

## Số liệu

- Trường: 6 (Xboss 6, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_employee_documents | Tùy chỉnh Xboss | define | models/employee_document_type.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_employee_documents:10 | - |
| Type | `type` | Selection | Tùy chỉnh Xboss | True | - | national_id | - | `national_id` = National ID; `passport` = Passport; `hr_contract` = Labor Contract; `social` = Social Related Docs; `others` = Others | xb_employee_documents:11 | - |
| Description | `description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_employee_documents:19 | - |
| Days to Notify | `days_to_notify` | Integer | Tùy chỉnh Xboss | True | - | 7 | - | - | xb_employee_documents:20 | - |
| Being kept by | `kept_by` | Selection | Tùy chỉnh Xboss | True | - | employee | - | `employee` = Employee; `company` = The Company | xb_employee_documents:23 | - |
| Return Upon Termination | `return_upon_termination` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_employee_documents:29 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `days_to_notify` | field_default | 7 | xb_employee_documents |
| `kept_by` | field_default | employee | xb_employee_documents |
| `return_upon_termination` | onchange | ['kept_by'] | xb_employee_documents _onchange_kept_by |
| `type` | field_default | national_id | xb_employee_documents |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_kept_by` | kept_by | return_upon_termination | xb_employee_documents/models/employee_document_type.py:34 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_owner_cannot_return_to_himself` | kept_by, return_upon_termination | Invalid configuration! This type of document cannot be set returned to the owner while it is already being kept by the owner. | xb_employee_documents/models/employee_document_type.py:39 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_owner_cannot_return_to_himself`
Decorator: `api.constrains('kept_by', 'return_upon_termination')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_employee_documents | Tùy chỉnh Xboss | models/employee_document_type.py:39 | Không | - | - | - | - | - | Invalid configuration! This type of document cannot be set returned to the owner while it is already being kept by the owner. | - |

### `_onchange_kept_by`
Decorator: `api.onchange('kept_by')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_employee_documents | Tùy chỉnh Xboss | models/employee_document_type.py:34 | Không | - | return_upon_termination | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_employee_document_type | Document Type | tree,form | - | - | xb_employee_documents |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| employee_document_type_menu | Document Type | hr.menu_human_resources_configuration | - | xb_employee_documents |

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
| `base.group_user` | R--- | xb_employee_documents |
| `hr.group_hr_user` | RWC- | xb_employee_documents |
| `hr.group_hr_manager` | RWCD | xb_employee_documents |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `hr.group_hr_manager` | Administrator | group_hr_user |
