# Hồ sơ kỹ thuật: `hr.rank.skill.description`

Mô tả: Rank Skill Description Line  
Loại: model  
Kế thừa: `hr.skill.description.abstract`  
Thuộc tính: _description=Rank Skill Description Line

## Số liệu

- Trường: 10 (Xboss 10, chuẩn bị sửa 0)
- Hàm: 9 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_skill_framework | Tùy chỉnh Xboss | define | models/hr_rank_skill_description.py:5 |
| cc1_pa | Tùy chỉnh Xboss | extend | models/hr_rank_skill_description.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_name` | - | xb_hr_skill_framework:10 | - |
| Rank | `rank_id` | Many2one | Tùy chỉnh Xboss | False | - | - | - | hr.rank | xb_hr_skill_framework:11 | cc1_pa |
| Expectation | `expectation` | Selection | Tùy chỉnh Xboss | True | - | required | - | `required` = Required; `preferred` = Preferred | xb_hr_skill_framework:12 | - |
| - | `skill_description_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_skill_description_id` (lưu) | hr.skill.description | xb_hr_skill_framework:15 | - |
| - | `description` | Html | Tùy chỉnh Xboss | - | False | - | related `skill_description_id.description` | - | xb_hr_skill_framework:18 | - |
| - | `skill_level_id` | Many2one | Tùy chỉnh Xboss | False | - | - | - | - | cc1_pa:8 | - |
| - | `job_ids` | Many2many | Tùy chỉnh Xboss | False | - | - | - | hr.job | cc1_pa:10 | - |
| - | `grade_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.employee.grade | cc1_pa:11 | - |
| - | `date_from` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:12 | - |
| - | `date_to` | Date | Tùy chỉnh Xboss | - | - | - | - | - | cc1_pa:13 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `description` | related | skill_description_id.description | - |
| `expectation` | field_default | required | xb_hr_skill_framework |
| `skill_description_id` | compute | ['skill_type_id', 'skill_id', 'skill_level_id'] | xb_hr_skill_framework |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `skill_description_id` | `_compute_skill_description_id` | Có | skill_type_id, skill_id, skill_level_id | xb_hr_skill_framework/models/hr_rank_skill_description.py:30 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_level_expectation` | rank_id, skill_type_id, skill_id, expectation | Preferred skills should be at higher skill level than required skills; Required skills should be at lower skill level than preferred skills | xb_hr_skill_framework/models/hr_rank_skill_description.py:41 |
| SQL `combination_unique` | UNIQUE(skill_type_id, skill_id, skill_level_id, rank_id) | Overlapped skills of the same level is not allowed! | xb_hr_skill_framework/models/hr_rank_skill_description.py:5 |
| SQL `combination_expectation_unique` | UNIQUE(skill_type_id, skill_id, expectation, rank_id) | Overlapped skills of the same expectation is not allowed! | xb_hr_skill_framework/models/hr_rank_skill_description.py:5 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_level_expectation`
Decorator: `api.constrains('rank_id', 'skill_type_id', 'skill_id', 'expectation')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_rank_skill_description.py:41 | Không | - | - | - | - | - | Preferred skills should be at higher skill level than required skills; Required skills should be at lower skill level than preferred skills | - |

### `_compute_skill_description_id`
Decorator: `api.depends('skill_type_id', 'skill_id', 'skill_level_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_rank_skill_description.py:30 | Không | - | skill_description_id | - | - | - | - | gọi _lookup_skill_description |

### `_consolidate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_rank_skill_description.py:101 | Không | - | - | - | - | - | - | - |

### `_generate_description_record_if_not_exists`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_rank_skill_description.py:94 | Không | - | skill_description_id | tạo hr.skill.description | - | - | - | gọi _lookup_skill_description,_prepare_skill_desc_vals |

### `_lookup_skill_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_rank_skill_description.py:82 | Không | - | - | - | - | - | - | gọi _prepare_lookup_skill_description_domain |

### `_prepare_lookup_skill_description_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_rank_skill_description.py:75 | Không | - | - | - | - | - | - | - |

### `_prepare_skill_desc_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_rank_skill_description.py:85 | Không | - | - | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`, `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_rank_skill_description.py:65 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_rank_skill_description.py:70 | Có | 0/2 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_skill_requirement | Skill Requirement | tree,form | - | - | xb_hr_skill_framework |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_skill_requirement | Skill Requirements | menu_configuration | - | xb_hr_skill_framework |
| xb_hr_skill_framework.menu_skill_requirement | Skill Requirements | xb_hr_skill_framework.menu_skills | - | cc1_pa |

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
| `base.group_user` | R--- | xb_hr_skill_framework |
| `hr.group_hr_user` | RWCD | xb_hr_skill_framework |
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
| field_not_on_view | Thấp | xb_hr_skill_framework/models/hr_rank_skill_description.py:10 | Trường name không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_skill_framework/models/hr_rank_skill_description.py:12 | Trường expectation không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_skill_framework/models/hr_rank_skill_description.py:18 | Trường description không có trên view nào đã quét |
