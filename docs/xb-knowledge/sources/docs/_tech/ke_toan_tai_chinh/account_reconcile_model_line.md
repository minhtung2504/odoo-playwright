# Hồ sơ kỹ thuật: `account.reconcile.model.line`

Mô tả: Rules for the reconciliation model  
Loại: model  
Kế thừa: `analytic.mixin`  
Thuộc tính: _description=Rules for the reconciliation model, _order=sequence, id, _check_company_auto=True

## Số liệu

- Trường: 15 (Xboss 0, chuẩn bị sửa 0)
- Hàm: 9 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/account_reconcile_model.py:39 |
| account | Chuẩn Odoo | extend | populate/account_reconcile_model.py:42 |
| xb_account_reconciliation | Tùy chỉnh Xboss | extend | models/account_reconcile_model.py:10 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `model_id` | Many2one | Chuẩn Odoo | - | True | - | - | account.reconcile.model | account:46 | - |
| - | `allow_payment_tolerance` | Boolean | Chuẩn Odoo | - | - | - | related `model_id.allow_payment_tolerance` | - | account:47 | - |
| - | `payment_tolerance_param` | Float | Chuẩn Odoo | - | - | - | related `model_id.payment_tolerance_param` | - | account:48 | - |
| - | `rule_type` | Selection | Chuẩn Odoo | - | - | - | related `model_id.rule_type` | - | account:49 | - |
| - | `company_id` | Many2one | Chuẩn Odoo | - | - | - | related `model_id.company_id` | - | account:50 | - |
| - | `sequence` | Integer | Chuẩn Odoo | True | - | 10 | - | - | account:51 | - |
| Account | `account_id` | Many2one | Chuẩn Odoo | True | - | - | - | account.account | account:52 | - |
| Journal | `journal_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.journal | account:57 | - |
| Journal Item Label | `label` | Char | Chuẩn Odoo | - | - | - | - | - | account:59 | - |
| - | `amount_type` | Selection | Chuẩn Odoo | True | - | percentage | - | `fixed` = Fixed; `percentage` = Percentage of balance; `percentage_st_line` = Percentage of statement line; `regex` = From label | account:60 | - |
| - | `show_force_tax_included` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_force_tax_included` | - | account:68 | - |
| Tax Included in Price | `force_tax_included` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:69 | - |
| Float Amount | `amount` | Float | Chuẩn Odoo | - | - | - | compute `_compute_float_amount` (lưu) | - | account:71 | - |
| Amount | `amount_string` | Char | Chuẩn Odoo | True | - | 100 | - | - | account:72 | - |
| Taxes | `tax_ids` | Many2many | Chuẩn Odoo | - | - | - | - | account.tax | account:76 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `allow_payment_tolerance` | related | model_id.allow_payment_tolerance | - |
| `amount` | compute | ['amount_string'] | account |
| `amount_string` | field_default | 100 | account |
| `amount_string` | onchange | ['amount_type'] | account _onchange_amount_type |
| `amount_type` | field_default | percentage | account |
| `company_id` | related | model_id.company_id | - |
| `force_tax_included` | onchange | ['tax_ids'] | account _onchange_tax_ids |
| `payment_tolerance_param` | related | model_id.payment_tolerance_param | - |
| `rule_type` | related | model_id.rule_type | - |
| `sequence` | field_default | 10 | account |
| `show_force_tax_included` | compute | ['tax_ids'] | account |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_tax_ids` | tax_ids | force_tax_included | account/models/account_reconcile_model.py:87 |
| `_onchange_amount_type` | amount_type | amount_string | account/models/account_reconcile_model.py:99 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `show_force_tax_included` | `_compute_show_force_tax_included` | Không | tax_ids | account/models/account_reconcile_model.py:94 |
| `amount` | `_compute_float_amount` | Có | amount_string | account/models/account_reconcile_model.py:107 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_validate_amount` | amount_string | The amount is not a number; Statement line percentage can't be 0; Balance percentage can't be 0; The regex is not valid | account/models/account_reconcile_model.py:115 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_apply_in_bank_widget`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_model.py:68 | Không | - | - | - | - | - | - | gọi _apply_in_manual_widget,_prepare_aml_vals |

### `_apply_in_manual_widget`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_model.py:37 | Không | - | - | - | - | - | This reconciliation model can't be used in the manual reconciliation widget because its configuration is not adapted | gọi _prepare_aml_vals |

### `_compute_float_amount`
Decorator: `api.depends('amount_string')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_reconcile_model.py:107 | Không | - | amount | - | - | - | - | - |

### `_compute_show_force_tax_included`
Decorator: `api.depends('tax_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_reconcile_model.py:94 | Không | - | show_force_tax_included | - | - | - | - | - |

### `_onchange_amount_type`
Decorator: `api.onchange('amount_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_reconcile_model.py:99 | Không | - | amount_string | - | - | - | - | - |

### `_onchange_tax_ids`
Decorator: `api.onchange('tax_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_reconcile_model.py:87 | Không | - | force_tax_included | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | populate/account_reconcile_model.py:55 | Không | - | - | - | - | - | - | - |

### `_prepare_aml_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_model.py:13 | Không | - | - | - | - | - | - | - |

### `_validate_amount`
Decorator: `api.constrains('amount_string')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_reconcile_model.py:115 | Không | - | - | - | - | - | The amount is not a number; Statement line percentage can't be 0; Balance percentage can't be 0; The regex is not valid | - |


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
| account_reconcile_model_line_template_comp_rule | Account reconcile model_line template company rule | [('company_id', 'parent_of', company_ids)] | - | - | account |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_readonly` | R--- | account |
| `account.group_account_invoice` | R-C- | account |
| `account.group_account_user` | RWCD | account |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_invoice` | Billing | base.group_user |
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
