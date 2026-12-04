# Hồ sơ kỹ thuật: `hr.employee.skill`

Mô tả: Skill level for an employee  
Loại: model  
Thuộc tính: _description=Skill level for an employee, _rec_name=skill_id, _order=skill_type_id, skill_level_id

## Số liệu

- Trường: 14 (Xboss 9, chuẩn bị sửa 0)
- Hàm: 8 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 4
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_skills | Chuẩn Odoo | define | models/hr_employee_skill.py:9 |
| xb_hr_skill_framework | Tùy chỉnh Xboss | extend | models/hr_employee_skill.py:4 |
| cc1_hcm | Tùy chỉnh Xboss | extend | models/hr_employee_skill.py:5 |
| cc1_hcm_recruitment | Tùy chỉnh Xboss | extend | models/hr_employee_skill.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `employee_id` | Many2one | Chuẩn Odoo | True | - | - | - | hr.employee | hr_skills:15 | - |
| - | `skill_id` | Many2one | Chuẩn Odoo | True | False | - | compute `_compute_skill_id` (lưu) | hr.skill | hr_skills:16 | - |
| - | `skill_level_id` | Many2one | Chuẩn Odoo | True | False | - | compute `_compute_skill_level_id` (lưu) | hr.skill.level | hr_skills:17 | - |
| - | `skill_type_id` | Many2one | Chuẩn Odoo | True | - | lambda self: self.env['hr.skill.type'].search([], limit=1) | - | hr.skill.type | hr_skills:18 | - |
| - | `level_progress` | Integer | Chuẩn Odoo | - | - | - | related `skill_level_id.level_progress` | - | hr_skills:21 | - |
| Skill Description | `skill_description` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_skill_description` | - | xb_hr_skill_framework:7 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `employee_id.company_id` | res.company | cc1_hcm:8 | - |
| - | `skill_type_group` | Selection | Tùy chỉnh Xboss | - | - | - | related `skill_type_id.skill_type_group` | - | cc1_hcm_recruitment:8 | - |
| Listen | `languages_listen` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:11 | - |
| Speak | `languages_speak` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:12 | - |
| Read | `languages_read` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:13 | - |
| Write | `languages_write` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:14 | - |
| Degree | `degree` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:16 | - |
| Notes | `notes` | Text | Tùy chỉnh Xboss | - | - | - | - | - | cc1_hcm_recruitment:18 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | related | employee_id.company_id | - |
| `level_progress` | related | skill_level_id.level_progress | - |
| `skill_description` | compute | ['skill_type_id', 'skill_id', 'skill_level_id'] | xb_hr_skill_framework |
| `skill_id` | compute | ['skill_type_id'] | hr_skills |
| `skill_level_id` | compute | ['skill_id'] | hr_skills |
| `skill_type_group` | related | skill_type_id.skill_type_group | - |
| `skill_type_id` | field_default | lambda self: self.env['hr.skill.type'].search([], limit=1) | hr_skills |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `skill_id` | `_compute_skill_id` | Có | skill_type_id | hr_skills/models/hr_employee_skill.py:40 |
| `skill_level_id` | `_compute_skill_level_id` | Có | skill_id | hr_skills/models/hr_employee_skill.py:48 |
| `skill_description` | `_compute_skill_description` | Không | skill_type_id, skill_id, skill_level_id | xb_hr_skill_framework/models/hr_employee_skill.py:11 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_skill_type` | skill_id, skill_type_id | The skill %(name)s and skill type %(type)s doesn't match | hr_skills/models/hr_employee_skill.py:28 |
| `_check_skill_level` | skill_type_id, skill_level_id | The skill level %(level)s is not valid for skill type: %(type)s | hr_skills/models/hr_employee_skill.py:34 |
| SQL `_unique_skill` | unique (employee_id, skill_id) | Two levels for the same skill is not allowed | hr_skills/models/hr_employee_skill.py:9 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_skill_level`
Decorator: `api.constrains('skill_type_id', 'skill_level_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_skills | Chuẩn Odoo | models/hr_employee_skill.py:34 | Không | - | - | - | - | - | The skill level %(level)s is not valid for skill type: %(type)s | - |

### `_check_skill_type`
Decorator: `api.constrains('skill_id', 'skill_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_skills | Chuẩn Odoo | models/hr_employee_skill.py:28 | Không | - | - | - | - | - | The skill %(name)s and skill type %(type)s doesn't match | - |

### `_compute_skill_description`
Decorator: `api.depends('skill_type_id', 'skill_id', 'skill_level_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_employee_skill.py:11 | Không | - | skill_description | - | - | - | - | - |

### `_compute_skill_id`
Decorator: `api.depends('skill_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_skills | Chuẩn Odoo | models/hr_employee_skill.py:40 | Không | - | skill_id | - | - | - | - | - |

### `_compute_skill_level_id`
Decorator: `api.depends('skill_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_skills | Chuẩn Odoo | models/hr_employee_skill.py:48 | Không | - | skill_level_id | - | - | - | - | - |

### `_create_logs`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_skills | Chuẩn Odoo | models/hr_employee_skill.py:56 | Không | - | skill_level_id | tạo hr.employee.skill.log | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_skills | Chuẩn Odoo | models/hr_employee_skill.py:93 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_skills | Chuẩn Odoo | models/hr_employee_skill.py:98 | Có | 0/2 | - | - | - | - | - | gọi _create_logs |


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

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_skill_rule_employee | Employee skill: employee: read all | [(1, '=', 1)] | ['base.group_user'] | {'write': 'False', 'create': 'False', 'unlink': 'False'} | hr_skills |
| hr_skill_rule_hr_user | Employee skill: HR user: read all | [(1, '=', 1)] | ['hr.group_hr_user'] | - | hr_skills |
| hr_skill_rule_employee_update | Employee skill: employee: create/write/unlink own | [('employee_id.user_id','=',user.id)] | ['base.group_user'] | {'read': 'False'} | hr_skills |
| hr_employee_skill_comp_rule | Employee Skill - Multi Company Rule | [('company_id', 'in', company_ids + [False])] | - | - | cc1_hcm |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `hr.group_hr_user` | RWCD | hr_skills |
| `base.group_user` | RWCD | hr_skills |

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
| field_not_on_view | Thấp | cc1_hcm/models/hr_employee_skill.py:8 | Trường company_id không có trên view nào đã quét |
