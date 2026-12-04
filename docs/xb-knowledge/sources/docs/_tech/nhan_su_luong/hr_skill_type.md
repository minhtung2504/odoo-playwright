# Hồ sơ kỹ thuật: `hr.skill.type`

Mô tả: Skill Type  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Skill Type, _order=name

## Số liệu

- Trường: 8 (Xboss 5, chuẩn bị sửa 1)
- Hàm: 7 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 2 (Xboss 2); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_skills | Chuẩn Odoo | define | models/hr_skill_type.py:7 |
| xb_hr_skill_framework | Tùy chỉnh Xboss | extend | models/hr_skill_type.py:4 |
| cc1_hcm_recruitment | Tùy chỉnh Xboss | extend | models/hr_skill_type.py:4 |
| cc1_pa | Tùy chỉnh Xboss | extend | models/hr_skill_type.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Chuẩn bị ghi đè | True | - | - | - | - | hr_skills:12 | xb_hr_skill_framework |
| Skills | `skill_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.skill | hr_skills:13 | - |
| Levels | `skill_level_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.skill.level | hr_skills:14 | - |
| Description Entries | `hr_skill_description_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.skill.description | xb_hr_skill_framework:12 | - |
| Description Entries Count | `hr_skill_descriptions_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_hr_skill_descriptions_count` | - | xb_hr_skill_framework:13 | - |
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_skill_framework:14 | - |
| Archived Skill Count | `archived_skill_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_archived_skill_count` | - | xb_hr_skill_framework:15 | - |
| Group | `skill_type_group` | Selection | Tùy chỉnh Xboss | True | - | other | - | `computer` = Computer; `language` = Language; `other` = Other | cc1_hcm_recruitment:7 | cc1_pa |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_hr_skill_framework |
| `archived_skill_count` | compute | ['skill_ids'] | xb_hr_skill_framework |
| `hr_skill_descriptions_count` | compute | ['hr_skill_description_ids'] | xb_hr_skill_framework |
| `skill_type_group` | field_default | other | cc1_pa |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `hr_skill_descriptions_count` | `_compute_hr_skill_descriptions_count` | Không | hr_skill_description_ids | xb_hr_skill_framework/models/hr_skill_type.py:25 |
| `archived_skill_count` | `_compute_archived_skill_count` | Không | skill_ids | xb_hr_skill_framework/models/hr_skill_type.py:18 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `action_view_archive_skills` | object | - | - | - | xb_hr_skill_framework |
| - | `action_view_description_entries` | object | - | - | - | xb_hr_skill_framework |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_archived_skill_count`
Decorator: `api.depends('skill_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_skill_type.py:18 | Không | - | archived_skill_count | - | - | - | - | - |

### `_compute_hr_skill_descriptions_count`
Decorator: `api.depends('hr_skill_description_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_skill_type.py:25 | Không | - | hr_skill_descriptions_count | - | - | - | - | - |

### `_synch_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_skill_type.py:43 | Không | - | - | tạo hr.skill.description | - | - | - | - |

### `action_view_archive_skills`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_skill_type.py:75 | Không | - | domain | - | - | - | - | - |

### `action_view_description_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_skill_type.py:67 | Không | - | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`, `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_skill_type.py:33 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_skill_type.py:38 | Có | 0/2 | - | - | - | - | - | gọi _synch_description |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_skill_type_action | Skill Types | list,form | - | - | hr_skills |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_skill_type_menu | Skill Types | hr.menu_config_employee | hr.group_hr_user | hr_skills |
| hr_recruitment_skill_type_menu | Skill Types | hr_recruitment.menu_hr_recruitment_config_employees | - | hr_recruitment_skills |
| menu_skill_types | Skill Types | menu_skills | - | xb_hr_skill_framework |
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

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_hr_skill_framework/models/hr_skill_type.py:12 | Trường hr_skill_description_ids không có trên view nào đã quét |
