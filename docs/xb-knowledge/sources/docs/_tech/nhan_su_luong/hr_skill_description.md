# Hồ sơ kỹ thuật: `hr.skill.description`

Mô tả: Skill Description  
Loại: model  
Kế thừa: `hr.skill.description.abstract`  
Thuộc tính: _description=Skill Description

## Số liệu

- Trường: 7 (Xboss 7, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 3, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_skill_framework | Tùy chỉnh Xboss | define | models/hr_skill_description.py:4 |
| cc1_pa | Tùy chỉnh Xboss | extend | models/hr_skill_description.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `skill_type_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | - | xb_hr_skill_framework:9 | cc1_pa |
| - | `skill_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | - | xb_hr_skill_framework:10 | cc1_pa |
| - | `skill_level_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | - | xb_hr_skill_framework:11 | cc1_pa |
| Required by Ranks | `required_by_rank_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | hr.rank | xb_hr_skill_framework:12 | - |
| Preferred by Ranks | `preferred_by_rank_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | hr.rank | xb_hr_skill_framework:15 | - |
| - | `name` | Char | Tùy chỉnh Xboss | - | False | - | - | - | cc1_pa:8 | - |
| - | `skill_level` | Integer | Tùy chỉnh Xboss | - | - | - | related `skill_level_id.level` | - | cc1_pa:12 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `skill_level` | related | skill_level_id.level | - |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `combination_unique` | UNIQUE(skill_type_id, skill_id, skill_level_id) | There must not be more than one skill description record of the same Skill Type and Skill and Skill Level! | xb_hr_skill_framework/models/hr_skill_description.py:4 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_synthetic_description`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cc1_pa | Tùy chỉnh Xboss | models/hr_skill_description.py:14 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_skill_description | Skill Description | tree,form | - | - | xb_hr_skill_framework |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_skill_desc | Skill Description | menu_skills | - | xb_hr_skill_framework |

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
| field_not_on_view | Thấp | xb_hr_skill_framework/models/hr_skill_description.py:12 | Trường required_by_rank_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_skill_framework/models/hr_skill_description.py:15 | Trường preferred_by_rank_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_pa/models/hr_skill_description.py:12 | Trường skill_level không có trên view nào đã quét |
