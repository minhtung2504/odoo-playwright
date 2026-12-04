# Hồ sơ kỹ thuật: `hr.resume.line.type`

Mô tả: Type of a resume line  
Loại: model  
Thuộc tính: _description=Type of a resume line, _order=sequence

## Số liệu

- Trường: 4 (Xboss 2, chuẩn bị sửa 1)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_skills | Chuẩn Odoo | define | models/hr_resume_line_type.py:7 |
| xb_hr_employee_history | Tùy chỉnh Xboss | extend | models/hr_resume_line_type.py:5 |
| cc1_hcm_recruitment | Tùy chỉnh Xboss | extend | models/hr_resume_line_type.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Chuẩn bị ghi đè | True | - | - | - | - | hr_skills:12 | cc1_hcm_recruitment |
| Sequence | `sequence` | Integer | Chuẩn Odoo | - | - | 10 | - | - | hr_skills:13 | - |
| Model | `model_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.model | xb_hr_employee_history:15 | - |
| Group | `line_type_group` | Selection | Tùy chỉnh Xboss | True | - | other | - | `project` = Project; `experience` = Experience; `education` = Education; `certificate` = Certificate; `other` = Other | cc1_hcm_recruitment:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `line_type_group` | field_default | other | cc1_hcm_recruitment |
| `sequence` | field_default | 10 | hr_skills |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_model_id` | model_id | The resume line type for %s model already exists. | xb_hr_employee_history/models/hr_resume_line_type.py:18 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_model_id`
Decorator: `api.constrains('model_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_history | Tùy chỉnh Xboss | models/hr_resume_line_type.py:18 | Không | - | - | - | - | - | The resume line type for %s model already exists. | - |

### `_model_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_employee_history | Tùy chỉnh Xboss | models/hr_resume_line_type.py:8 | Không | - | - | - | - | 1 | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_resume_type_action | Resume Line Types | tree,form | - | - | hr_skills |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_resume_line_type_menu | Line Types | hr_skills.menu_human_resources_configuration_resume | base.group_no_one | hr_skills |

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
| `hr.group_hr_user` | RWCD | hr_skills |
| `base.group_user` | R--- | hr_skills |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_hr_employee_history/models/hr_resume_line_type.py:8 _model_domain | Chạy quyền hệ thống (1 chỗ) |
