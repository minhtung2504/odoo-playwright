# Hồ sơ kỹ thuật: `hr.skill.description.abstract`

Mô tả: Skill Description Abstract  
Loại: abstract  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Skill Description Abstract

## Số liệu

- Trường: 6 (Xboss 6, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_skill_framework | Tùy chỉnh Xboss | define | models/hr_skill_description_abstract.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Title | `name` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_name` | - | xb_hr_skill_framework:9 | - |
| Skill Type | `skill_type_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.skill.type | xb_hr_skill_framework:10 | - |
| Skill | `skill_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.skill | xb_hr_skill_framework:11 | - |
| Skill Level | `skill_level_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.skill.level | xb_hr_skill_framework:13 | - |
| - | `level_progress` | Integer | Tùy chỉnh Xboss | - | - | - | related `skill_level_id.level_progress` | - | xb_hr_skill_framework:15 | - |
| Descriptions | `description` | Html | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_skill_framework:16 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `level_progress` | related | skill_level_id.level_progress | - |
| `name` | compute | ['skill_type_id.name', 'skill_id.name', 'skill_level_id.name'] | xb_hr_skill_framework |
| `skill_id` | onchange | ['skill_type_id'] | xb_hr_skill_framework _onchange_skill |
| `skill_level_id` | onchange | ['skill_type_id'] | xb_hr_skill_framework _onchange_skill |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_skill` | skill_type_id | skill_id, skill_level_id | xb_hr_skill_framework/models/hr_skill_description_abstract.py:24 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Không | skill_type_id.name, skill_id.name, skill_level_id.name | xb_hr_skill_framework/models/hr_skill_description_abstract.py:19 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_name`
Decorator: `api.depends('skill_type_id.name', 'skill_id.name', 'skill_level_id.name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_skill_description_abstract.py:19 | Không | - | name | - | - | - | - | - |

### `_onchange_skill`
Decorator: `api.onchange('skill_type_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_skill_framework | Tùy chỉnh Xboss | models/hr_skill_description_abstract.py:24 | Không | - | skill_id, skill_level_id | - | - | - | - | - |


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

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_hr_skill_framework/models/hr_skill_description_abstract.py:9 | Trường name không có trên view nào đã quét |
