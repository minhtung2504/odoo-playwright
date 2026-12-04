# Hồ sơ kỹ thuật: `payslip.personal.income.tax`

Mô tả: Payslip Personnal Income Tax  
Loại: model  
Thuộc tính: _rec_name=personal_tax_rule_escalation_id, _description=Payslip Personnal Income Tax

## Số liệu

- Trường: 9 (Xboss 9, chuẩn bị sửa 0)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 9, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | models/payslip_personal_income_tax.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Payslip | `slip_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | hr.payslip | xb_hr_payroll:12 | - |
| Personal Tax Rule | `personal_tax_rule_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | personal.tax.rule | xb_hr_payroll:13 | - |
| Tax Policy | `personal_tax_policy` | Selection | Tùy chỉnh Xboss | True | True | - | - | `TAX_POLICY` | xb_hr_payroll:14 | - |
| Tax Escalation | `personal_tax_rule_escalation_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | personal.tax.rule.escalation | xb_hr_payroll:15 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | res.currency | xb_hr_payroll:16 | - |
| Tax Computation Base | `base` | Monetary | Tùy chỉnh Xboss | True | True | - | - | - | xb_hr_payroll:17 | - |
| Taxed Income | `upper_base` | Monetary | Tùy chỉnh Xboss | True | True | - | - | - | xb_hr_payroll:18 | - |
| Tax Rate | `rate` | Float | Tùy chỉnh Xboss | True | True | - | - | - | xb_hr_payroll:19 | - |
| Tax Amount | `tax_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_tax_amount` (lưu) | - | xb_hr_payroll:20 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `tax_amount` | compute | ['base', 'rate'] | xb_hr_payroll |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `tax_amount` | `_compute_tax_amount` | Có | base, rate | xb_hr_payroll/models/payslip_personal_income_tax.py:30 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_currency` | slip_id, currency_id | Currency Discrepancy on payslip personal income tax. It should be in the same currency as the payslip's. | xb_hr_payroll/models/payslip_personal_income_tax.py:23 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_currency`
Decorator: `api.constrains('slip_id', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/payslip_personal_income_tax.py:23 | Không | - | - | - | - | - | Currency Discrepancy on payslip personal income tax. It should be in the same currency as the payslip's. | - |

### `_compute_tax_amount`
Decorator: `api.depends('base', 'rate')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/payslip_personal_income_tax.py:30 | Không | - | tax_amount | - | - | - | - | - |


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
| `xb_hr_payroll.group_hr_payroll_user` | RWCD | xb_hr_payroll |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `xb_hr_payroll.group_hr_payroll_user` | Officer | xb_hr_payroll.group_hr_payroll_team_leader, hr.group_hr_user, hr_contract.group_hr_contract_employee_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_hr_payroll/models/payslip_personal_income_tax.py:12 | Trường slip_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/payslip_personal_income_tax.py:13 | Trường personal_tax_rule_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/payslip_personal_income_tax.py:14 | Trường personal_tax_policy không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/payslip_personal_income_tax.py:15 | Trường personal_tax_rule_escalation_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/payslip_personal_income_tax.py:16 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/payslip_personal_income_tax.py:17 | Trường base không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/payslip_personal_income_tax.py:18 | Trường upper_base không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/payslip_personal_income_tax.py:19 | Trường rate không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/payslip_personal_income_tax.py:20 | Trường tax_amount không có trên view nào đã quét |
