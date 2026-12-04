# Hồ sơ kỹ thuật: `hr.payslip.contribution.line`

Mô tả: Payslip Contribution Line  
Loại: model  
Thuộc tính: _description=Payslip Contribution Line, _order=date_from asc

## Số liệu

- Trường: 20 (Xboss 20, chuẩn bị sửa 0)
- Hàm: 15 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 20, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_hr_payroll | Tùy chỉnh Xboss | define | models/hr_payslip_contribution_line.py:9 |
| xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | extend | models/hr_payslip_contribution_line.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Payroll Contribution History | `payroll_contrib_history_id` | Many2one | Tùy chỉnh Xboss | True | True | - | - | hr.payroll.contribution.history | xb_hr_payroll:18 | - |
| - | `type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `payroll_contrib_history_id.type_id` | - | xb_hr_payroll:20 | - |
| - | `code` | Char | Tùy chỉnh Xboss | - | - | - | related `type_id.code` | - | xb_hr_payroll:21 | - |
| Payslip | `payslip_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | hr.payslip | xb_hr_payroll:22 | - |
| Date From | `date_from` | Date | Tùy chỉnh Xboss | True | True | - | - | - | xb_hr_payroll:23 | - |
| Date To | `date_to` | Date | Tùy chỉnh Xboss | True | True | - | - | - | xb_hr_payroll:24 | - |
| Month | `month` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_month_year` (lưu) | - | xb_hr_payroll:26 | - |
| Year | `year` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_month_year` (lưu) | - | xb_hr_payroll:27 | - |
| Month/Year | `month_year_text` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_month_year_text` | - | xb_hr_payroll:28 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `payslip_id.currency_id` | - | xb_hr_payroll:29 | - |
| - | `contribution_base` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_contribution_base` (lưu) | - | xb_hr_payroll:30 | - |
| - | `employee_contrib_rate` | Float | Tùy chỉnh Xboss | - | - | - | related `payroll_contrib_history_id.employee_contrib_rate` | - | xb_hr_payroll:31 | - |
| - | `employee_contribution` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_employee_contribution` (lưu) | - | xb_hr_payroll:32 | - |
| - | `company_contrib_rate` | Float | Tùy chỉnh Xboss | - | - | - | related `payroll_contrib_history_id.company_contrib_rate` | - | xb_hr_payroll:33 | - |
| - | `company_contribution` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_company_contribution` (lưu) | - | xb_hr_payroll:34 | - |
| - | `state` | Selection | Tùy chỉnh Xboss | - | - | - | related `payroll_contrib_history_id.state` | - | xb_hr_payroll:35 | - |
| Computation Block | `computation_block` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_computation_block` (lưu) | `day` = Day; `week` = Week; `month` = Month | xb_hr_payroll:36 | - |
| Days in Month | `days_in_months` | Selection | Tùy chỉnh Xboss | - | - | fixed | compute `_compute_days_in_months` (lưu) | `fixed` = Fixed as 28 days; `flexible` = Flexible | xb_hr_payroll:41 | - |
| Total Unpaid Days | `unpaid_days` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_unpaid_days` (lưu) | - | xb_hr_payroll:46 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `payslip_id.company_id` | res.company | xb_hr_payroll:49 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `code` | related | type_id.code | - |
| `company_contrib_rate` | related | payroll_contrib_history_id.company_contrib_rate | - |
| `company_contribution` | compute | ['date_to', 'date_from', 'contribution_base', 'company_contrib_rate', 'payroll_contrib_history_id'] | xb_hr_payroll |
| `company_id` | related | payslip_id.company_id | - |
| `computation_block` | compute | ['payroll_contrib_history_id.payroll_contribution_reg_id'] | xb_hr_payroll |
| `contribution_base` | compute | ['currency_id', 'date_to', 'payslip_id.company_id', 'payroll_contrib_history_id.currency_id', 'payroll_contrib_history_id.contribution_base'] | xb_hr_payroll |
| `currency_id` | related | payslip_id.currency_id | - |
| `days_in_months` | field_default | fixed | xb_hr_payroll |
| `days_in_months` | compute | ['payroll_contrib_history_id.payroll_contribution_reg_id'] | xb_hr_payroll |
| `employee_contrib_rate` | related | payroll_contrib_history_id.employee_contrib_rate | - |
| `employee_contribution` | compute | ['date_to', 'date_from', 'contribution_base', 'employee_contrib_rate', 'payroll_contrib_history_id'] | xb_hr_payroll |
| `month` | compute | ['date_from'] | xb_hr_payroll |
| `month_year_text` | compute | - | xb_hr_payroll |
| `state` | related | payroll_contrib_history_id.state | - |
| `type_id` | related | payroll_contrib_history_id.type_id | - |
| `unpaid_days` | compute | ['date_from', 'date_to', 'payslip_id'] | xb_hr_payroll |
| `year` | compute | ['date_from'] | xb_hr_payroll |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `month` | `_compute_month_year` | Có | date_from | xb_hr_payroll/models/hr_payslip_contribution_line.py:52 |
| `year` | `_compute_month_year` | Có | date_from | xb_hr_payroll/models/hr_payslip_contribution_line.py:52 |
| `month_year_text` | `_compute_month_year_text` | Không | - | xb_hr_payroll/models/hr_payslip_contribution_line.py:57 |
| `contribution_base` | `_compute_contribution_base` | Có | currency_id, date_to, payslip_id.company_id, payroll_contrib_history_id.currency_id, payroll_contrib_history_id.contribution_base | xb_hr_payroll/models/hr_payslip_contribution_line.py:78 |
| `employee_contribution` | `_compute_employee_contribution` | Có | date_to, date_from, contribution_base, employee_contrib_rate, payroll_contrib_history_id | xb_hr_payroll/models/hr_payslip_contribution_line.py:182 |
| `company_contribution` | `_compute_company_contribution` | Có | date_to, date_from, contribution_base, company_contrib_rate, payroll_contrib_history_id | xb_hr_payroll/models/hr_payslip_contribution_line.py:187 |
| `computation_block` | `_compute_computation_block` | Có | payroll_contrib_history_id.payroll_contribution_reg_id | xb_hr_payroll/models/hr_payslip_contribution_line.py:65 |
| `days_in_months` | `_compute_days_in_months` | Có | payroll_contrib_history_id.payroll_contribution_reg_id | xb_hr_payroll/models/hr_payslip_contribution_line.py:70 |
| `unpaid_days` | `_compute_unpaid_days` | Có | date_from, date_to, payslip_id | xb_hr_payroll/models/hr_payslip_contribution_line.py:114 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_calculate_company_contribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:173 | Không | - | - | - | - | - | - | gọi _calculate_contribution |
| 2 | xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:7 | Có | 1/3 | - | - | - | - | - | - |

### `_calculate_employe_contribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:177 | Không | - | - | - | - | - | - | gọi _calculate_contribution |
| 2 | xb_hr_payroll_administrative_region | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:16 | Có | 1/3 | - | - | - | - | - | - |

### `_calculate_contribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:153 | Không | - | - | - | - | - | - | gọi _get_days_in_month,_get_duration |

### `_compute_company_contribution`
Decorator: `api.depends('date_to', 'date_from', 'contribution_base', 'company_contrib_rate', 'payroll_contrib_history_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:187 | Không | - | company_contribution | - | - | - | - | gọi _calculate_company_contribution |

### `_compute_computation_block`
Decorator: `api.depends('payroll_contrib_history_id.payroll_contribution_reg_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:65 | Không | - | computation_block | - | - | - | - | - |

### `_compute_contribution_base`
Decorator: `api.depends('currency_id', 'date_to', 'payslip_id.company_id', 'payroll_contrib_history_id.currency_id', 'payroll_contrib_history_id.contribution_base')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:78 | Không | - | contribution_base | - | - | - | - | - |

### `_compute_days_in_months`
Decorator: `api.depends('payroll_contrib_history_id.payroll_contribution_reg_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:70 | Không | - | days_in_months | - | - | - | - | - |

### `_compute_employee_contribution`
Decorator: `api.depends('date_to', 'date_from', 'contribution_base', 'employee_contrib_rate', 'payroll_contrib_history_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:182 | Không | - | employee_contribution | - | - | - | - | gọi _calculate_employe_contribution |

### `_compute_month_year`
Decorator: `api.depends('date_from')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:52 | Không | - | month, year | - | - | - | - | - |

### `_compute_month_year_text`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:57 | Không | - | month_year_text | - | - | - | - | - |

### `_compute_unpaid_days`
Decorator: `api.depends('date_from', 'date_to', 'payslip_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:114 | Không | - | unpaid_days | - | - | - | - | gọi _get_total_unpaid_days |

### `_get_days_in_month`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:143 | Không | - | - | - | - | - | - | - |

### `_get_duration`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:130 | Không | - | - | - | - | - | - | - |

### `_get_total_unpaid_days`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:91 | Không | - | - | - | - | - | - | - |

### `get_contributionline_obj`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_payroll | Tùy chỉnh Xboss | models/hr_payslip_contribution_line.py:191 | Không | - | - | - | - | - | - | - |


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

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| hr_payslip_contribution_line_comp_rule | Payslip Contribution Line Multi Company | [('company_id', 'in', company_ids + [False])] | - | - | xb_hr_payroll |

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
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:18 | Trường payroll_contrib_history_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:20 | Trường type_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:21 | Trường code không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:22 | Trường payslip_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:23 | Trường date_from không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:24 | Trường date_to không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:26 | Trường month không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:27 | Trường year không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:28 | Trường month_year_text không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:29 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:30 | Trường contribution_base không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:31 | Trường employee_contrib_rate không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:32 | Trường employee_contribution không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:33 | Trường company_contrib_rate không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:34 | Trường company_contribution không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:35 | Trường state không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:36 | Trường computation_block không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:41 | Trường days_in_months không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:46 | Trường unpaid_days không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_hr_payroll/models/hr_payslip_contribution_line.py:49 | Trường company_id không có trên view nào đã quét |
