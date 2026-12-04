# Hồ sơ kỹ thuật: `hr.skill`

Mô tả: Skill  
Loại: model  
Thuộc tính: _description=Skill, _order=sequence, name

## Số liệu

- Trường: 10 (Xboss 7, chuẩn bị sửa 1)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_skills | Chuẩn Odoo | define | models/hr_skill.py:7 |
| xb_hr_skill_framework | Tùy chỉnh Xboss | extend | models/hr_skill.py:4 |
| cc1_pa | Tùy chỉnh Xboss | extend | models/hr_skill.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Chuẩn bị ghi đè | True | - | - | - | - | hr_skills:12 | xb_hr_skill_framework |
| - | `sequence` | Integer | Chuẩn Odoo | - | - | 10 | - | - | hr_skills:13 | - |
| - | `skill_type_id` | Many2one | Chuẩn Odoo | True | - | - | - | hr.skill.type | hr_skills:14 | - |
| Code | `code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_skill_framework:10 | - |
| Description | `description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_skill_framework:11 | - |
| Skill Levels | `skill_level_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_skill_level_ids` (lưu) | hr.skill.level | xb_hr_skill_framework:13 | - |
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_skill_framework:17 | - |
| Grades | `grade_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee.grade | cc1_pa:7 | - |
| - | `skill_type_group` | Selection | Tùy chỉnh Xboss | - | - | - | related `skill_type_id.skill_type_group` | - | cc1_pa:8 | - |
| Jobs | `job_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.job | cc1_pa:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_hr_skill_framework |
| `sequence` | field_default | 10 | hr_skills |
| `skill_level_ids` | compute | ['skill_type_id.skill_level_ids'] | xb_hr_skill_framework |
| `skill_type_group` | related | skill_type_id.skill_type_group | - |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `skill_level_ids` | `_compute_skill_level_ids` | Có | skill_type_id.skill_level_ids | xb_hr_skill_framework/models/hr_skill.py:24 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `code_unique` | UNIQUE(code) | The Code must be unique for each skill! | xb_hr_skill_framework/models/hr_skill.py:4 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_display_name`
Decorator: `api.depends('skill_type_id')`, `api.depends_context('from_skill_dropdown')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_skills | Chuẩn Odoo | models/hr_skill.py:18 | Có | 0/1 | - | - | - | - | - | - |

### `_compute_skill_level_ids`
Decorator: `api.depends('skill_type_id.skill_level_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_skill.py:24 | Không | - | skill_level_ids | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_hr_skills | Skills | tree,form | - | - | xb_hr_skill_framework |
| hr_skill_type_action | Skill | list,form | - | - | cc1_pa |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_skill_type_menu | Skill Types | hr.menu_config_employee | hr.group_hr_user | hr_skills |
| menu_skills | Skills | xb_hr_skill_framework.menu_skills | base.group_user | cc1_pa |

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
| `base.group_user` | R-C- | hr_skills |
| `xb_hr_skill_framework.group_skill_officer` | RWCD | xb_hr_skill_framework |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `hr_attendance.base.group_user` | - | hr_attendance.group_hr_attendance_own_reader |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
| `xb_hr_recruitment_request.xb_hr_recruitment_request.group_user` | Recruitment Request Users | base.group_user |
| `xb_hr_skill_framework.group_skill_officer` | Officer Settings Skill Framework | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | cc1_pa/models/hr_skill.py:8 | Trường skill_type_group không có trên view nào đã quét |
