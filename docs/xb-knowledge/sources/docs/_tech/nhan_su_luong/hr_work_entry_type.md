# Hồ sơ kỹ thuật: `hr.work.entry.type`

Mô tả: HR Work Entry Type  
Loại: model  
Thuộc tính: _description=HR Work Entry Type

## Số liệu

- Trường: 13 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 1 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| hr_work_entry | Chuẩn Odoo | define | models/hr_work_entry.py:245 |
| hr_work_entry_contract | Chuẩn Odoo | extend | models/hr_work_entry.py:183 |
| xb_hr_work_entry | Tùy chỉnh Xboss | extend | models/hr_work_entry_type.py:4 |
| hr_work_entry_holidays | Chuẩn Odoo | extend | models/hr_work_entry.py:103 |
| xb_hr_overtime | Tùy chỉnh Xboss | extend | models/hr_work_entry_type.py:4 |
| xb_hr_work_entry_contract_planning | Tùy chỉnh Xboss | extend | models/hr_work_entry_type.py:4 |
| xb_hr_work_entry_holidays | Tùy chỉnh Xboss | extend | models/hr_work_entry_type.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Chuẩn Odoo | True | - | - | - | - | hr_work_entry:249 | - |
| Payroll Code | `code` | Char | Chuẩn Odoo | True | - | - | - | - | hr_work_entry:250 | - |
| - | `external_code` | Char | Chuẩn Odoo | - | - | - | - | - | hr_work_entry:251 | - |
| - | `color` | Integer | Chuẩn Odoo | - | - | 0 | - | - | hr_work_entry:252 | - |
| - | `sequence` | Integer | Chuẩn Odoo | - | - | 25 | - | - | hr_work_entry:253 | - |
| Active | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | hr_work_entry:254 | - |
| Time Off | `is_leave` | Boolean | Chuẩn Odoo | - | - | False | - | - | hr_work_entry_contract:187 | - |
| Payroll Rate | `rate` | Float | Tùy chỉnh Xboss | - | - | 1.0 | - | - | xb_hr_work_entry:7 | - |
| Time Off Type | `leave_type_ids` | One2many | Chuẩn Odoo | - | - | - | - | hr.leave.type | hr_work_entry_holidays:107 | - |
| Overtime | `is_overtime` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_overtime:7 | - |
| Overtime Rules | `overtime_rule_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | hr.overtime.rule | xb_hr_overtime:9 | - |
| Night Shift | `is_night_shift` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_hr_work_entry_contract_planning:7 | - |
| Is Unpaid | `is_unpaid` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_is_unpaid` (lưu) | - | xb_hr_work_entry_holidays:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | hr_work_entry |
| `color` | field_default | - | hr_work_entry |
| `is_leave` | field_default | - | hr_work_entry_contract |
| `is_night_shift` | field_default | - | xb_hr_work_entry_contract_planning |
| `is_overtime` | field_default | - | xb_hr_overtime |
| `is_unpaid` | compute | ['leave_type_ids'] | xb_hr_work_entry_holidays |
| `rate` | field_default | 1.0 | xb_hr_work_entry |
| `sequence` | field_default | 25 | hr_work_entry |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `is_unpaid` | `_compute_is_unpaid` | Có | leave_type_ids | xb_hr_work_entry_holidays/models/hr_work_entry_type.py:12 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `unique_work_entry_code` | UNIQUE(code) | The same code cannot be associated to multiple work entry types. | hr_work_entry/models/hr_work_entry.py:245 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_is_unpaid`
Decorator: `api.depends('leave_type_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_work_entry_holidays | Tùy chỉnh Xboss | models/hr_work_entry_type.py:12 | Không | - | is_unpaid | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_work_entry_type_action | Work Entry Types | tree,kanban,form | - | - | hr_work_entry |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_hr_work_entry_type_view | - | menu_hr_work_entry_configuration | - | xb_hr_work_entry_contract |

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
| `hr.group_hr_user` | R--- | hr_work_entry |
| `hr.group_hr_manager` | RWCD | hr_work_entry |
| `base.group_user` | R--- | xb_hr_work_entry |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |
| `hr.group_hr_manager` | Administrator | group_hr_user |
