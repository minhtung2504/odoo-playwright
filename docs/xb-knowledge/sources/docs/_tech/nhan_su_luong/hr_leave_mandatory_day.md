# Hồ sơ kỹ thuật: `hr.leave.mandatory.day`

Mô tả: Mandatory Day  
Loại: model  
Thuộc tính: _description=Mandatory Day, _order=start_date desc, end_date desc

## Số liệu

- Trường: 7 (Xboss 0, chuẩn bị sửa 1)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_holidays | Chuẩn Odoo | define | models/hr_leave_mandatory_day.py:7 |
| xb_hr_holidays | Tùy chỉnh Xboss | extend | models/hr_leave_mandatory_day.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Chuẩn bị ghi đè | True | - | - | - | - | hr_holidays:12 | xb_hr_holidays |
| - | `company_id` | Many2one | Chuẩn Odoo | True | - | lambda self: self.env.company | - | res.company | hr_holidays:13 | - |
| - | `start_date` | Date | Chuẩn Odoo | True | - | - | - | - | hr_holidays:14 | - |
| - | `end_date` | Date | Chuẩn Odoo | True | - | - | - | - | hr_holidays:15 | - |
| - | `color` | Integer | Chuẩn Odoo | - | - | lambda dummy: randint(1, 11) | - | - | hr_holidays:16 | - |
| Working Hours | `resource_calendar_id` | Many2one | Chuẩn Odoo | - | - | - | - | resource.calendar | hr_holidays:17 | - |
| Departments | `department_ids` | Many2many | Chuẩn Odoo | - | - | - | - | hr.department | hr_holidays:20 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `color` | field_default | lambda dummy: randint(1, 11) | hr_holidays |
| `company_id` | field_default | lambda self: self.env.company | hr_holidays |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `date_from_after_day_to` | CHECK(start_date <= end_date) | The start date must be anterior than the end date. | hr_holidays/models/hr_leave_mandatory_day.py:7 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_leave_mandatory_day_action | Mandatory Days | tree,form | - | {'search_default_filter_date': True} | hr_holidays |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_holidays_mandatory_day_menu_configuration | Mandatory Days | menu_hr_holidays_configuration | hr_holidays.group_hr_holidays_manager | hr_holidays |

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

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_leave_mandatory_day_rule_multi_company | Mandatory Day: multi company rule | [('company_id', 'in', company_ids + [False])] | - | - | hr_holidays |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | hr_holidays |
| `hr_holidays.group_hr_holidays_manager` | RWCD | hr_holidays |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `hr_holidays.group_hr_holidays_manager` | Administrator | hr_holidays.group_hr_holidays_user |
