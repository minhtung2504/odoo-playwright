# Hồ sơ kỹ thuật: `account.tax.group`

Mô tả: Tax Group  
Loại: model  
Thuộc tính: _description=Tax Group, _order=sequence asc, id, _check_company_auto=True

## Số liệu

- Trường: 13 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 6 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/account_tax.py:24 |
| xb_account_base | Tùy chỉnh Xboss | extend | models/account_tax_group.py:4 |
| xb_account | Tùy chỉnh Xboss | extend | models/account_tax_group.py:4 |
| xb_vat_counterpart | Tùy chỉnh Xboss | extend | models/account_tax_group.py:4 |
| l10n_vn_xb | Tùy chỉnh Xboss | extend | models/account_tax_group.py:4 |
| l10n_vn_xb_edi | Tùy chỉnh Xboss | extend | models/account_tax_group.py:4 |
| l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | extend | models/account_tax.py:23 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Chuẩn Odoo | True | - | - | - | - | account:31 | - |
| - | `sequence` | Integer | Chuẩn Odoo | - | - | 10 | - | - | account:32 | - |
| - | `company_id` | Many2one | Chuẩn Odoo | True | - | lambda self: self.env.company | - | res.company | account:33 | - |
| Tax Payable Account | `tax_payable_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:34 | - |
| Tax Receivable Account | `tax_receivable_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:39 | - |
| Tax Advance Account | `advance_tax_payment_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:44 | - |
| Country | `country_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_country_id` (lưu) | res.country | account:49 | - |
| - | `country_code` | Char | Chuẩn Odoo | - | - | - | related `country_id.code` | - | account:55 | - |
| Preceding Subtotal | `preceding_subtotal` | Char | Chuẩn Odoo | - | - | - | - | - | account:56 | - |
| Is VAT | `is_vat` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_base:7 | xb_account |
| VAT Counterpart Account | `vat_ctp_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | xb_vat_counterpart:7 | - |
| Is Tax Exemption | `is_tax_exemption` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | l10n_vn_xb_edi:7 | - |
| Is Non-Taxable | `is_non_taxable` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | l10n_vn_xb_edi:8 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `company_id` | field_default | lambda self: self.env.company | account |
| `country_code` | related | country_id.code | - |
| `country_id` | compute | ['company_id'] | account |
| `is_non_taxable` | field_default | - | l10n_vn_xb_edi |
| `is_tax_exemption` | field_default | - | l10n_vn_xb_edi |
| `sequence` | field_default | 10 | account |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `country_id` | `_compute_country_id` | Có | company_id | account/models/account_tax.py:63 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_misconfigured_tax_groups`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:68 | Không | - | - | - | - | - | - | - |

### `_compute_country_id`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:63 | Không | - | country_id | - | - | - | - | - |

### `_set_tax_group_is_vat_vietnam`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb | Tùy chỉnh Xboss | models/account_tax_group.py:7 | Không | - | is_vat | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/account_tax.py:27 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/account_tax.py:37 | Có | 1/0 | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/account_tax.py:32 | Có | 0/2 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_tax_group | Tax Groups | tree,form | - | - | account |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_tax_group | - | - | base.group_no_one | account |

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
| tax_group_comp_rule | Tax group multi-company | [('company_id', 'parent_of', company_ids)] | - | - | account |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | account |
| `account.group_account_readonly` | R--- | account |
| `account.group_account_invoice` | R--- | account |
| `account.group_account_manager` | RWCD | account |
| `sales_team.group_sale_salesman` | R--- | sale |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `sales_team.group_sale_salesman` | User: Own Documents Only | base.group_user |
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_invoice` | Billing | base.group_user |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |
| `xb_account_accountant.account.group_account_invoice` | - | - |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `xb_account_asset.account.group_account_manager` | - | group_asset_manager |
| `sale_timesheet.base.group_user` | - | uom.group_uom |
