# Hồ sơ kỹ thuật: `hr.welfare.insurance`

Mô tả: Welfare Insurance  
Loại: model  
Thuộc tính: _description=Welfare Insurance

## Số liệu

- Trường: 11 (Xboss 11, chuẩn bị sửa 0)
- Hàm: 3 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 2, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_welfare_insurance | Tùy chỉnh Xboss | define | models/hr_welfare_insurance.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Welfare No | `welfare_no` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_welfare_insurance:10 | - |
| Welfare Vendor | `welfare_vendor_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | res.partner | xb_hr_welfare_insurance:11 | - |
| Amount | `amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_welfare_insurance:13 | - |
| Effective Date | `effective_date` | Date | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_welfare_insurance:14 | - |
| Expired Date | `expired_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_welfare_insurance:15 | - |
| Beneficiary | `beneficiary` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_hr_welfare_insurance:16 | - |
| - | `status` | Selection | Tùy chỉnh Xboss | - | - | new | - | `new` = New; `running` = Running; `exprired` = Exprired | xb_hr_welfare_insurance:17 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | lambda self: self.env.company.currency_id | - | res.currency | xb_hr_welfare_insurance:22 | - |
| User | `user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `employee_id.user_id` | res.users | xb_hr_welfare_insurance:24 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.employee | xb_hr_welfare_insurance:25 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | - | compute `_compute_company_id` (lưu) | res.company | xb_hr_welfare_insurance:26 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | compute | ['employee_id', 'user_id', 'employee_id.company_id', 'user_id.company_id'] | xb_hr_welfare_insurance |
| `currency_id` | field_default | lambda self: self.env.company.currency_id | xb_hr_welfare_insurance |
| `status` | field_default | new | xb_hr_welfare_insurance |
| `user_id` | related | employee_id.user_id | - |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `company_id` | `_compute_company_id` | Có | employee_id, user_id, employee_id.company_id, user_id.company_id | xb_hr_welfare_insurance/models/hr_welfare_insurance.py:39 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_amount` | amount | Amount must be greater than 0 ! | xb_hr_welfare_insurance/models/hr_welfare_insurance.py:29 |
| `_check_dates` | effective_date, expired_date | The Expired Date cannot be earlier than the Effective Date. | xb_hr_welfare_insurance/models/hr_welfare_insurance.py:34 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_amount`
Decorator: `api.constrains('amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_welfare_insurance | Tùy chỉnh Xboss | models/hr_welfare_insurance.py:29 | Không | - | - | - | - | - | Amount must be greater than 0 ! | - |

### `_check_dates`
Decorator: `api.constrains('effective_date', 'expired_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_welfare_insurance | Tùy chỉnh Xboss | models/hr_welfare_insurance.py:34 | Không | - | - | - | - | - | The Expired Date cannot be earlier than the Effective Date. | - |

### `_compute_company_id`
Decorator: `api.depends('employee_id', 'user_id', 'employee_id.company_id', 'user_id.company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_welfare_insurance | Tùy chỉnh Xboss | models/hr_welfare_insurance.py:39 | Không | - | company_id | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| hr_welfare_insurance_action | Welfare Insurance | tree,form | - | - | xb_hr_welfare_insurance |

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

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_welfare_insurance_rule_company | HR Welfare Insurance: Multi Company | [('company_id', 'in', company_ids + [False])] | - | - | xb_hr_welfare_insurance |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | xb_hr_welfare_insurance |
| `hr.group_hr_user` | RWCD | xb_hr_welfare_insurance |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `hr.group_hr_user` | Officer: Manage all employees | base.group_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_hr_welfare_insurance/models/hr_welfare_insurance.py:24 | Trường user_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_welfare_insurance/models/hr_welfare_insurance.py:25 | Trường employee_id không có trên view nào đã quét |
