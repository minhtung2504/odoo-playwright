# Hồ sơ kỹ thuật: `hr.hospital`

Mô tả: Hospital  
Loại: model  
Thuộc tính: _description=Hospital

## Số liệu

- Trường: 6 (Xboss 6, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_hospital | Tùy chỉnh Xboss | define | models/hr_hospital.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_hospital:8 | - |
| - | `country_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country | xb_hr_hospital:9 | - |
| - | `state_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.state | xb_hr_hospital:10 | - |
| - | `district_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.district | xb_hr_hospital:12 | - |
| - | `ward_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.country.ward | xb_hr_hospital:14 | - |
| Street | `street` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_hospital:16 | - |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_hospital_action | Hospital | tree,form | - | - | xb_hr_hospital |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_hospital_menu | Hospitals | hr.menu_config_employee | hr.group_hr_user | xb_hr_hospital |
| hr_hospital_recruitment_menu | Hospitals | hr_recruitment.menu_hr_recruitment_config_employees | hr.group_hr_user | xb_hr_hospital |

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
| `base.group_user` | R--- | xb_hr_hospital |
| `hr.group_hr_user` | RWCD | xb_hr_hospital |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `hr_recruitment.base.group_user` | - | hr_recruitment.group_applicant_cv_display |
