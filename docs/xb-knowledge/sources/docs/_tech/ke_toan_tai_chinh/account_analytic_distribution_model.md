# Hồ sơ kỹ thuật: `account.analytic.distribution.model`

Mô tả: Analytic Distribution Model  
Loại: model  
Kế thừa: `analytic.mixin`  
Thuộc tính: _description=Analytic Distribution Model, _rec_name=create_date, _order=id desc, _check_company_auto=True

## Số liệu

- Trường: 12 (Xboss 6, chuẩn bị sửa 0)
- Hàm: 11 (ghi đè hàm chuẩn 3, ghi đè không gọi super 0)
- Nút: 1 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 4, 'Thấp': 0, 'Thông tin': 6}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| analytic | Chuẩn Odoo | define | models/analytic_distribution_model.py:13 |
| account | Chuẩn Odoo | extend | models/account_analytic_distribution_model.py:6 |
| xb_hr_account | Tùy chỉnh Xboss | extend | models/account_analytic_distribution_model.py:4 |
| xb_hr_expense_analytic | Tùy chỉnh Xboss | extend | models/account_analytic_distribution_model.py:5 |
| xb_stock_account | Tùy chỉnh Xboss | extend | models/account_analytic_distribution_model.py:4 |
| xb_hr_stock_account | Tùy chỉnh Xboss | extend | models/account_analytic_distribution_model.py:4 |
| hotfix_xb_hr_stock_account | Tùy chỉnh Xboss | extend | models/account_analytic_distribution_model.py:5 |
| hotfix_xb_hr_stock_account_2 | Tùy chỉnh Xboss | extend | models/account_analytic_distribution_model.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Partner | `partner_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.partner | analytic:22 | - |
| Partner Category | `partner_category_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.partner.category | analytic:28 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | - | lambda self: self.env.company | - | res.company | analytic:34 | - |
| Accounts Prefix | `account_prefix` | Char | Chuẩn Odoo | - | - | - | - | - | account:9 | - |
| Product | `product_id` | Many2one | Chuẩn Odoo | - | - | - | - | product.product | account:13 | - |
| Product Category | `product_categ_id` | Many2one | Chuẩn Odoo | - | - | - | - | product.category | account:20 | - |
| Departments | `department_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | hr.department | xb_hr_account:7 | - |
| Expense Account | `expense_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_hr_expense_analytic:8 | - |
| Analytic Departments | `analytic_department_ids` | Many2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_analytic_department_ids` (lưu) | account.analytic.account | xb_hr_expense_analytic:9 | - |
| Analytic Plan Department | `analytic_plan_department_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_analytic_plan_department_id` | account.analytic.plan | xb_hr_expense_analytic:12 | - |
| Stock Location | `stock_location_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | stock.location | xb_stock_account:7 | - |
| Stock Valuation Account (Incoming) | `stock_valuation_in_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_stock_account:17 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `analytic_department_ids` | compute | ['department_ids'] | xb_hr_expense_analytic |
| `analytic_plan_department_id` | compute | - | xb_hr_expense_analytic |
| `company_id` | field_default | lambda self: self.env.company | analytic |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `analytic_department_ids` | `_compute_analytic_department_ids` | Có | department_ids | xb_hr_expense_analytic/models/account_analytic_distribution_model.py:20 |
| `analytic_plan_department_id` | `_compute_analytic_plan_department_id` | Không | - | xb_hr_expense_analytic/models/account_analytic_distribution_model.py:14 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_company_accounts` | company_id | You defined a distribution with analytic account(s) belonging to a specific company but a model shared between companies or with a different company | analytic/models/analytic_distribution_model.py:43 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| View | `action_read_distribution_model` | object | - | - | - | analytic |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_score`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_distribution_model.py:90 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_expense_analytic | Tùy chỉnh Xboss | models/account_analytic_distribution_model.py:70 | Có | 3/0 | - | - | - | - | - | ghi đè chuẩn |
| 3 | xb_hr_stock_account | Tùy chỉnh Xboss | models/account_analytic_distribution_model.py:10 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |
| 4 | hotfix_xb_hr_stock_account | Tùy chỉnh Xboss | models/account_analytic_distribution_model.py:8 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |
| 5 | hotfix_xb_hr_stock_account_2 | Tùy chỉnh Xboss | models/account_analytic_distribution_model.py:7 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_create_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_distribution_model.py:105 | Không | - | - | - | - | - | - | - |
| 2 | account | Chuẩn Odoo | models/account_analytic_distribution_model.py:27 | Có | 0/0 | - | - | - | - | - | - |
| 3 | xb_hr_expense_analytic | Tùy chỉnh Xboss | models/account_analytic_distribution_model.py:27 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `_get_fields_to_check`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_distribution_model.py:83 | Không | - | - | - | - | - | - | - |
| 2 | xb_hr_stock_account | Tùy chỉnh Xboss | models/account_analytic_distribution_model.py:7 | Có | 0/0 | - | - | - | - | - | ghi đè chuẩn |

### `_check_company_accounts`
Decorator: `api.constrains('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_distribution_model.py:43 | Không | - | - | - | 1 | - | You defined a distribution with analytic account(s) belonging to a specific company but a model shared between companies or with a different company | - |

### `_compute_analytic_department_ids`
Decorator: `api.depends('department_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_analytic | Tùy chỉnh Xboss | models/account_analytic_distribution_model.py:20 | Không | - | analytic_department_ids | - | - | - | - | - |

### `_compute_analytic_distribution`
Decorator: `api.depends('department_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_account | Tùy chỉnh Xboss | models/account_analytic_distribution_model.py:15 | Có | 0/2 | - | - | - | 1 | - | - |

### `_compute_analytic_plan_department_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_analytic | Tùy chỉnh Xboss | models/account_analytic_distribution_model.py:14 | Không | - | analytic_plan_department_id | - | - | 1 | - | - |

### `_get_distribution`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_distribution_model.py:64 | Không | - | - | - | - | - | - | nuốt lỗi; gọi _check_score,_create_domain,_get_fields_to_check |

### `_get_expense_account`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_analytic | Tùy chỉnh Xboss | models/account_analytic_distribution_model.py:34 | Không | - | - | - | - | - | - | gọi _get_expense_account_analytic_distribution_model |

### `_get_expense_account_analytic_distribution_model`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_hr_expense_analytic | Tùy chỉnh Xboss | models/account_analytic_distribution_model.py:40 | Không | - | - | - | - | - | - | nuốt lỗi; gọi _check_score,_get_fields_to_check |

### `action_read_distribution_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | analytic | Chuẩn Odoo | models/analytic_distribution_model.py:114 | Không | - | - | - | - | - | - | mở account.analytic.distribution.model |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_analytic_distribution_model | Analytic Distribution Models | tree,form | - | - | analytic |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_analytic__distribution_model | Analytic Distribution Models | - | analytic.group_analytic_accounting | account |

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
| analytic_distribution_model_comp_rule | Analytic distribution model multi company rule | ['\|',('company_id','=',False),('company_id', 'parent_of', company_ids)] | - | - | analytic |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_analytic_accounting` | RWCD | analytic |
| `account.group_account_readonly` | R--- | account |
| `account.group_account_invoice` | RWCD | account |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `analytic.group_analytic_accounting` | Analytic Accounting | - |
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_invoice` | Billing | base.group_user |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_invoice` | - | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_hr_account/models/account_analytic_distribution_model.py:15 _compute_analytic_distribution | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_hr_expense_analytic/models/account_analytic_distribution_model.py:14 _compute_analytic_plan_department_id | Chạy quyền hệ thống (1 chỗ) |
| silent_except | Trung bình | xb_hr_expense_analytic/models/account_analytic_distribution_model.py:40 _get_expense_account_analytic_distribution_model | Bắt lỗi rồi bỏ qua im lặng |
| stacked_overrides | Trung bình | _check_score | 4 module Xboss lần lượt ghi đè hàm này (xb_hr_expense_analytic, xb_hr_stock_account, hotfix_xb_hr_stock_account, hotfix_xb_hr_stock_account_2); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| overrides_core | Thông tin | xb_hr_stock_account/models/account_analytic_distribution_model.py:7 _get_fields_to_check | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_analytic/models/account_analytic_distribution_model.py:70 _check_score | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_stock_account/models/account_analytic_distribution_model.py:10 _check_score | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_hr_stock_account/models/account_analytic_distribution_model.py:8 _check_score | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | hotfix_xb_hr_stock_account_2/models/account_analytic_distribution_model.py:7 _check_score | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_hr_expense_analytic/models/account_analytic_distribution_model.py:27 _create_domain | Ghi đè hàm chuẩn Odoo |
