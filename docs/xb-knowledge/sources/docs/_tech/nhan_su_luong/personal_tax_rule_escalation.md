# Hồ sơ kỹ thuật: `personal.tax.rule.escalation`

Mô tả: Personal Tax Rule Escalation  
Loại: model  
Kế thừa: `mail.thread`  
Thuộc tính: _order=rate ASC, rule_id, _description=Personal Tax Rule Escalation

## Số liệu

- Trường: 5 (Xboss 5, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | models/personal_tax_rule_escalation.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Personal Tax Rule | `rule_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | personal.tax.rule | xb_hr_payroll:11 | - |
| - | `country_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `rule_id.country_id` | - | xb_hr_payroll:12 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `rule_id.currency_id` | - | xb_hr_payroll:13 | - |
| Tax Base | `base` | Monetary | Tùy chỉnh Xboss | True | - | 0.0 | - | - | xb_hr_payroll:14 | - |
| Tax Rate | `rate` | Float | Tùy chỉnh Xboss | True | - | 0.0 | - | - | xb_hr_payroll:15 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `base` | field_default | - | xb_hr_payroll |
| `country_id` | related | rule_id.country_id | - |
| `currency_id` | related | rule_id.currency_id | - |
| `rate` | field_default | - | xb_hr_payroll |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_display_name`
Decorator: `api.depends('base', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/personal_tax_rule_escalation.py:19 | Không | - | - | - | - | - | - | - |

### `_get_base`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/personal_tax_rule_escalation.py:26 | Không | - | - | - | - | - | - | - |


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
| `base.group_user` | R--- | xb_hr_payroll |
| `xb_hr_payroll.group_hr_payroll_manager` | RWCD | xb_hr_payroll |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `xb_hr_payroll.group_hr_payroll_manager` | Administrator | xb_hr_payroll.group_hr_payroll_user, hr_contract.group_hr_contract_manager |
