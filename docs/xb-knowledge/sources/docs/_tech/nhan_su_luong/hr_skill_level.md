# Hồ sơ kỹ thuật: `hr.skill.level`

Mô tả: Skill Level  
Loại: model  
Thuộc tính: _description=Skill Level, _order=level_progress desc

## Số liệu

- Trường: 6 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_skills | Chuẩn Odoo | define | models/hr_skill_level.py:7 |
| xb_hr_skill_framework | Tùy chỉnh Xboss | extend | models/hr_skill_level.py:4 |
| cc1_pa | Tùy chỉnh Xboss | extend | models/hr_skill_level.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `skill_type_id` | Many2one | Chuẩn Odoo | - | - | - | - | hr.skill.type | hr_skills:12 | - |
| - | `name` | Char | Chuẩn Odoo | True | - | - | - | - | hr_skills:13 | - |
| Progress | `level_progress` | Integer | Chuẩn Odoo | - | - | - | - | - | hr_skills:14 | - |
| - | `default_level` | Boolean | Chuẩn Odoo | - | - | - | - | - | hr_skills:15 | - |
| Code | `code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:7 | - |
| Level | `level` | Integer | Tùy chỉnh Xboss | - | - | 1 | - | - | cc1_pa:8 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `level` | field_default | 1 | cc1_pa |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `check_level_progress` | CHECK(level_progress BETWEEN 0 AND 100) | Progress should be a number between 0 and 100. | hr_skills/models/hr_skill_level.py:7 |
| SQL `name_skill_type_id_unique` | UNIQUE(skill_type_id, name) | The level name must be unique for each skill type. | xb_hr_skill_framework/models/hr_skill_level.py:4 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_display_name`
Decorator: `api.depends('level_progress')`, `api.depends_context('from_skill_level_dropdown')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_skills | Chuẩn Odoo | models/hr_skill_level.py:23 | Có | 0/1 | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_skills | Chuẩn Odoo | models/hr_skill_level.py:30 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_skills | Chuẩn Odoo | models/hr_skill_level.py:37 | Có | 0/2 | - | - | - | - | - | - |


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
| `hr.group_hr_user` | RWCD | hr_skills |
| `base.group_user` | R--- | hr_skills |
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
