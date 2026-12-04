# Hồ sơ kỹ thuật: `hr.corrective.action`

Mô tả: Corrective Action  
Loại: model  
Thuộc tính: _description=Corrective Action

## Số liệu

- Trường: 9 (Xboss 9, chuẩn bị sửa 0)
- Hàm: 0 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_discipline | Tùy chỉnh Xboss | define | models/hr_corrective_action.py:14 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_discipline:18 | - |
| Description | `description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_discipline:19 | - |
| Active | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_hr_discipline:20 | - |
| Salary Adjustment | `salary_adjustment` | Selection | Tùy chỉnh Xboss | True | - | none | - | `ADJIUST_OPTION` | xb_hr_discipline:21 | - |
| Option | `salary_adjustment_option` | Selection | Tùy chỉnh Xboss | True | - | fix_amount | - | `DEDUCTION_OPTION` | xb_hr_discipline:22 | - |
| Days | `salary_adjustment_days` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_discipline:23 | - |
| Amount | `salary_adjustment_amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_discipline:24 | - |
| Based On | `salary_adjustment_based_on` | Selection | Tùy chỉnh Xboss | - | - | - | - | `basic` = Basic ; `gross` = Gross  | xb_hr_discipline:25 | - |
| Action | `server_action_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.actions.server | xb_hr_discipline:26 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | xb_hr_discipline |
| `salary_adjustment` | field_default | none | xb_hr_discipline |
| `salary_adjustment_option` | field_default | fix_amount | xb_hr_discipline |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_corrective_action_action_open_view | Corrective Action | tree,form | - | - | xb_hr_discipline |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| hr_corrective_action_menu_view | Corrective Action | menu_hr_discipline_configuration | - | xb_hr_discipline |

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
| `base.group_user` | R--- | xb_hr_discipline |
| `xb_hr_discipline.group_hr_discipline_user` | RWC- | xb_hr_discipline |
| `xb_hr_discipline.group_hr_discipline_manager` | RWCD | xb_hr_discipline |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `xb_hr_discipline.group_hr_discipline_user` | Hr Discipline User | base.group_user |
| `xb_hr_discipline.group_hr_discipline_manager` | Hr Discipline Manager | xb_hr_discipline.group_hr_discipline_user |
