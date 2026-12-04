# Hồ sơ kỹ thuật: `hr.award.type`

Mô tả: Award Type  
Loại: model  
Thuộc tính: _description=Award Type

## Số liệu

- Trường: 3 (Xboss 3, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_award | Tùy chỉnh Xboss | define | models/hr_award_type.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_award:8 | - |
| Description | `description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_award:9 | - |
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_award:10 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_hr_award |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_award_type_action_open_view | Award Type | tree,form | - | - | xb_hr_award |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_award_type_menu_view | Award Type | menu_hr_award_configuration | - | xb_hr_award |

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
| `base.group_user` | R--- | xb_hr_award |
| `xb_hr_award.group_hr_award_user` | RWC- | xb_hr_award |
| `xb_hr_award.group_hr_award_manager` | RWCD | xb_hr_award |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `xb_hr_award.group_hr_award_user` | Hr Award User | base.group_user |
| `xb_hr_award.group_hr_award_manager` | Hr Award Manager | xb_hr_award.group_hr_award_user |
