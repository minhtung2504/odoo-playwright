# Hồ sơ kỹ thuật: `account.analytic.applicability`

Mô tả: Analytic Plan's Applicabilities  
Loại: model  
Thuộc tính: _description=Analytic Plan's Applicabilities, _check_company_auto=True

## Số liệu

- Trường: 7 (Xboss 0, chuẩn bị sửa 1)
- Hàm: 2 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| analytic | Chuẩn Odoo | define | models/analytic_plan.py:318 |
| account | Chuẩn Odoo | extend | models/account_analytic_plan.py:6 |
| hr_expense | Chuẩn Odoo | extend | models/analytic.py:9 |
| purchase | Chuẩn Odoo | extend | models/analytic_applicability.py:6 |
| sale | Chuẩn Odoo | extend | models/analytic.py:25 |
| stock_analytic | Tùy chỉnh Xboss | extend | models/analytic_applicability.py:7 |
| xb_account_payment | Tùy chỉnh Xboss | extend | models/analytic_applicability.py:4 |
| xb_loan_management | Tùy chỉnh Xboss | extend | models/account_analytic_applicability.py:4 |
| xb_account_asset | Tùy chỉnh Xboss | extend | models/account_analytic_applicability.py:4 |
| xb_hr_employee_advance | Tùy chỉnh Xboss | extend | models/account_analytic_applicability.py:4 |
| xb_hr_payroll_account | Tùy chỉnh Xboss | extend | models/account_analytic_applicability.py:4 |
| xb_account_ipc | Tùy chỉnh Xboss | extend | models/analytic_applicability.py:4 |
| xb_hr_expense_employee_advance_request | Tùy chỉnh Xboss | extend | models/analytic_applicability.py:4 |
| xb_job_costing_management | Tùy chỉnh Xboss | extend | models/analytic_applicability.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `analytic_plan_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.analytic.plan | analytic:324 | - |
| Domain | `business_domain` | Selection | Chuẩn bị ghi đè | True | - | - | - | `general` = Miscellaneous | analytic:325 | account, hr_expense, purchase, sale, stock_analytic, xb_account_payment, xb_loan_management, xb_account_asset, xb_hr_employee_advance, xb_hr_payroll_account, xb_account_ipc, xb_hr_expense_employee_adv |
| Applicability | `applicability` | Selection | Chuẩn Odoo | True | - | - | - | `optional` = Optional; `mandatory` = Mandatory; `unavailable` = Unavailable | analytic:332 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.company | - | res.company | analytic:340 | - |
| Financial Accounts Prefix | `account_prefix` | Char | Chuẩn Odoo | - | - | - | - | - | account:20 | - |
| Product Category | `product_categ_id` | Many2one | Chuẩn Odoo | - | - | - | - | product.category | account:24 | - |
| - | `display_account_prefix` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_display_account_prefix` | - | account:28 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | analytic |
| `display_account_prefix` | compute | ['business_domain', 'business_domain'] | hr_expense |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `display_account_prefix` | `_compute_display_account_prefix` | Không | business_domain, business_domain | hr_expense/models/analytic.py:21 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_display_account_prefix`
Decorator: `api.depends('business_domain')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_analytic_plan.py:52 | Không | - | display_account_prefix | - | - | - | - | - |
| 2 | hr_expense | Chuẩn Odoo | models/analytic.py:21 | Có | 0/1 | display_account_prefix | - | - | - | - | - |

### `_get_score`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_plan.py:346 | Không | - | - | - | - | - | - | - |
| 2 | account | Chuẩn Odoo | models/account_analytic_plan.py:33 | Có | 0/6 | - | - | - | - | - | - |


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
| analytic_applicability_comp_rule | Analytic applicability multi company rule | ['\|',('company_id','=',False),('company_id', 'parent_of', company_ids)] | - | - | analytic |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_analytic_accounting` | RWCD | analytic |
| `account.group_account_user` | RWCD | account |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `analytic.group_analytic_accounting` | Analytic Accounting | - |
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
