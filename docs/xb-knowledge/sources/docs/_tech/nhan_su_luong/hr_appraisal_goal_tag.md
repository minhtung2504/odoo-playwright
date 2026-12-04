# Hồ sơ kỹ thuật: `hr.appraisal.goal.tag`

Mô tả: Appraisal Goal Tags  
Loại: model  
Thuộc tính: _description=Appraisal Goal Tags, _order=name

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_appraisal | Tùy chỉnh Xboss | define | models/hr_appraisal_goal_tag.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_appraisal:13 | - |
| Color | `color` | Integer | Tùy chỉnh Xboss | - | - | _get_default_color | - | - | xb_hr_appraisal:14 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `color` | field_default | _get_default_color | xb_hr_appraisal |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `name_uniq` | unique (name) | A tag with the same name already exists. | xb_hr_appraisal/models/hr_appraisal_goal_tag.py:5 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_default_color`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal_goal_tag.py:10 | Không | - | - | - | - | - | - | - |

### `name_create`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_appraisal | Tùy chỉnh Xboss | models/hr_appraisal_goal_tag.py:21 | Có | 2/0 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_appraisal_goal_tag_action | Goal Tags | tree,form | - | - | xb_hr_appraisal |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_config_goal_tags | Tags | xb_hr_appraisal.menu_hr_appraisal_configuration | base.group_no_one | xb_hr_appraisal |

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
| `base.group_user` | R--- | xb_hr_appraisal |
| `xb_hr_appraisal.group_hr_appraisal_manager` | RWCD | xb_hr_appraisal |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `xb_hr_appraisal.xb_hr_appraisal.group_hr_appraisal_manager` | Administrator | xb_hr_appraisal.group_hr_appraisal_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_hr_appraisal/models/hr_appraisal_goal_tag.py:14 | Trường color không có trên view nào đã quét |
