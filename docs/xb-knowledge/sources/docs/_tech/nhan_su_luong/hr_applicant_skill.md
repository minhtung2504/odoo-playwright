# Hồ sơ kỹ thuật: `hr.applicant.skill`

Mô tả: Skill level for an applicant  
Loại: model  
Thuộc tính: _description=Skill level for an applicant, _rec_name=skill_id, _order=skill_level_id

## Số liệu

- Trường: 13 (Xboss 8, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 2
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_recruitment_skills | Chuẩn Odoo | define | models/hr_applicant_skill.py:8 |
| xb_hr_skill_framework_recruitment | Tùy chỉnh Xboss | extend | models/hr_applicant_skill.py:4 |
| cc1_hcm_recruitment | Tùy chỉnh Xboss | extend | models/hr_applicant_skill.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `applicant_id` | Many2one | Chuẩn Odoo | True | - | - | - | hr.applicant | hr_recruitment_skills:14 | - |
| - | `skill_id` | Many2one | Chuẩn Odoo | True | False | - | compute `_compute_skill_id` (lưu) | hr.skill | hr_recruitment_skills:18 | - |
| - | `skill_level_id` | Many2one | Chuẩn Odoo | True | False | - | compute `_compute_skill_level_id` (lưu) | hr.skill.level | hr_recruitment_skills:25 | - |
| - | `skill_type_id` | Many2one | Chuẩn Odoo | True | - | - | - | hr.skill.type | hr_recruitment_skills:32 | - |
| - | `level_progress` | Integer | Chuẩn Odoo | - | - | - | related `skill_level_id.level_progress` | - | hr_recruitment_skills:35 | - |
| Skill Description | `skill_description` | Html | Tùy chỉnh Xboss | - | - | - | compute `_compute_skill_description_id` | - | xb_hr_skill_framework_recruitment:7 | - |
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
| `level_progress` | related | skill_level_id.level_progress | - |
| `skill_description` | compute | ['skill_type_id', 'skill_id', 'skill_level_id'] | xb_hr_skill_framework_recruitment |
| `skill_id` | compute | ['skill_type_id'] | hr_recruitment_skills |
| `skill_level_id` | compute | ['skill_id'] | hr_recruitment_skills |
| `skill_type_group` | related | skill_type_id.skill_type_group | - |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `skill_id` | `_compute_skill_id` | Có | skill_type_id | hr_recruitment_skills/models/hr_applicant_skill.py:55 |
| `skill_level_id` | `_compute_skill_level_id` | Có | skill_id | hr_recruitment_skills/models/hr_applicant_skill.py:61 |
| `skill_description` | `_compute_skill_description_id` | Không | skill_type_id, skill_id, skill_level_id | xb_hr_skill_framework_recruitment/models/hr_applicant_skill.py:11 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_skill_type` | skill_id, skill_type_id | The skill %(name)s and skill type %(type)s doesn't match | hr_recruitment_skills/models/hr_applicant_skill.py:43 |
| `_check_skill_level` | skill_type_id, skill_level_id | The skill level %(level)s is not valid for skill type: %(type)s | hr_recruitment_skills/models/hr_applicant_skill.py:49 |
| SQL `_unique_skill` | unique (applicant_id, skill_id) | Two levels for the same skill is not allowed | hr_recruitment_skills/models/hr_applicant_skill.py:8 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_skill_level`
Decorator: `api.constrains('skill_type_id', 'skill_level_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment_skills | Chuẩn Odoo | models/hr_applicant_skill.py:49 | Không | - | - | - | - | - | The skill level %(level)s is not valid for skill type: %(type)s | - |

### `_check_skill_type`
Decorator: `api.constrains('skill_id', 'skill_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment_skills | Chuẩn Odoo | models/hr_applicant_skill.py:43 | Không | - | - | - | - | - | The skill %(name)s and skill type %(type)s doesn't match | - |

### `_compute_skill_description_id`
Decorator: `api.depends('skill_type_id', 'skill_id', 'skill_level_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework_recruitment | Tùy chỉnh Xboss | models/hr_applicant_skill.py:11 | Không | - | skill_description | - | - | - | - | - |

### `_compute_skill_id`
Decorator: `api.depends('skill_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment_skills | Chuẩn Odoo | models/hr_applicant_skill.py:55 | Không | - | skill_id | - | - | - | - | - |

### `_compute_skill_level_id`
Decorator: `api.depends('skill_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_recruitment_skills | Chuẩn Odoo | models/hr_applicant_skill.py:61 | Không | - | skill_level_id | - | - | - | - | - |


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
| hr_applicant_skill_interviewer_rule | Applicant Skill: Interviewer | [             '\|',                 ('applicant_id.job_id.interviewer_ids', 'in', user.id),                 ('applicant_id.interviewer_ids', 'in', user.id),         ] | ['hr_recruitment.group_hr_recruitment_interviewer'] | - | hr_recruitment_skills |
| hr_applicant_skill_officer_rule | Applicant Skill: Officer | [(1, '=', 1)] | ['hr_recruitment.group_hr_recruitment_user'] | - | hr_recruitment_skills |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `hr_recruitment.group_hr_recruitment_interviewer` | RWCD | hr_recruitment_skills |
| `xb_hr_recruitment_request.group_user` | R--- | cc1_hcm_recruitment |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_recruitment.group_hr_recruitment_interviewer` | Interviewer | base.group_user |
| `hr_recruitment.group_hr_recruitment_user` | Officer: Manage all applicants | hr.group_hr_user, group_hr_recruitment_interviewer |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |
| `xb_hr_recruitment_request.hr_recruitment.group_hr_recruitment_user` | - | xb_hr_recruitment_request.group_user |
