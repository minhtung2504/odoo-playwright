# Hồ sơ kỹ thuật: `hr.recruitment.tag`

Mô tả: Recruitment Tag  
Loại: model  
Thuộc tính: _description=Recruitment Tag

## Số liệu

- Trường: 2 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_recruitment_request | Tùy chỉnh Xboss | define | models/recruitment_tag.py:4 |
| cc1_hr_site | Tùy chỉnh Xboss | extend | models/hr_recruitment_tag.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment_request:8 | cc1_hr_site |
| Color | `color` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_recruitment_request:9 | - |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `name_uniq` | unique (name) | Recruitment tag name must be unique | xb_hr_recruitment_request/models/recruitment_tag.py:4 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_recruitment_tag_action_view | Recruitment Tag | tree | - | - | xb_hr_recruitment_request |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_recruitment_tag_utm_config | Recruitment Tag | hr_recruitment.menu_hr_recruitment_utm | - | xb_hr_recruitment_request |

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
| `hr_recruitment.group_hr_recruitment_user` | RWCD | xb_hr_recruitment_request |
| `group_site_candidate` | R--- | cc1_hr_site |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `hr_recruitment.group_hr_recruitment_user` | Officer: Manage all applicants | hr.group_hr_user, group_hr_recruitment_interviewer |
| `xb_hr_recruitment_request.hr_recruitment.group_hr_recruitment_user` | - | xb_hr_recruitment_request.group_user |
| `cc1_hr_site.group_site_candidate` | Site candidate | - |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: cc1_website_recruitment
