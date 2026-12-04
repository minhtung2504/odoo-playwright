# Hồ sơ kỹ thuật: `hr.overtime.rule.code`

Mô tả: Overtime Rule Code  
Loại: model  
Thuộc tính: _description=Overtime Rule Code

## Số liệu

- Trường: 4 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_overtime | Tùy chỉnh Xboss | define | models/hr_overtime_rule_code.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Code | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_overtime:8 | - |
| Pay Rate | `pay_rate` | Float | Tùy chỉnh Xboss | True | - | 100.0 | - | - | xb_hr_overtime:9 | - |
| Holiday | `holiday` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_overtime:10 | - |
| Work Entry Type | `work_entry_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.work.entry.type | xb_hr_overtime:11 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `holiday` | field_default | - | xb_hr_overtime |
| `pay_rate` | field_default | 100.0 | xb_hr_overtime |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `name_unique` | UNIQUE(name) | The code must be unique | xb_hr_overtime/models/hr_overtime_rule_code.py:4 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_hr_overtime_rule_codes | Overtime Codes | tree,form | - | - | xb_hr_overtime |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_overtime_rule_code_menu | Overtime Codes | hr_overtime_config_menu | xb_hr_overtime.group_overtime_officer | xb_hr_overtime |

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
| `base.group_user` | R--- | xb_hr_overtime |
| `xb_hr_overtime.group_overtime_admin` | RWCD | xb_hr_overtime |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `xb_hr_overtime.group_overtime_admin` | Administrator | xb_hr_overtime.group_overtime_officer |
