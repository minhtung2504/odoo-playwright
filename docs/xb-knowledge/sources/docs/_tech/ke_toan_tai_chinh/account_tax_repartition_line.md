# Hồ sơ kỹ thuật: `account.tax.repartition.line`

Mô tả: Tax Repartition Line  
Loại: model  
Thuộc tính: _description=Tax Repartition Line, _order=document_type, repartition_type, sequence, id, _check_company_auto=True

## Số liệu

- Trường: 12 (Xboss 1, chuẩn bị sửa 0)
- Hàm: 5 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/account_tax.py:1718 |
| xb_vat_counterpart | Tùy chỉnh Xboss | extend | models/account_tax_repartition_line.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| % | `factor_percent` | Float | Chuẩn Odoo | True | - | 100 | - | - | account:1725 | - |
| Factor Ratio | `factor` | Float | Chuẩn Odoo | - | - | - | compute `_compute_factor` | - | account:1731 | - |
| Based On | `repartition_type` | Selection | Chuẩn Odoo | True | - | tax | - | `base` = Base; `tax` = of tax | account:1732 | - |
| Related to | `document_type` | Selection | Chuẩn Odoo | True | - | - | - | `invoice` = Invoice; `refund` = Refund | account:1733 | - |
| Account | `account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:1734 | - |
| Tax Grids | `tag_ids` | Many2many | Chuẩn Odoo | - | - | - | - | account.account.tag | account:1739 | - |
| - | `tax_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.tax | account:1740 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | - | - | - | related `tax_id.company_id` | res.company | account:1741 | - |
| Sequence | `sequence` | Integer | Chuẩn Odoo | - | - | 1 | - | - | account:1742 | - |
| Tax Closing Entry | `use_in_tax_closing` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_use_in_tax_closing` (lưu) | - | account:1744 | - |
| tag domain | `tag_ids_domain` | Binary | Chuẩn Odoo | - | - | - | compute `_compute_tag_ids_domain` | - | account:1749 | - |
| VAT Counterpart Account | `vat_ctp_account_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | account.account | xb_vat_counterpart:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_id` | onchange | ['repartition_type'] | account _onchange_repartition_type |
| `company_id` | related | tax_id.company_id | - |
| `factor` | compute | ['factor_percent'] | account |
| `factor_percent` | field_default | 100 | account |
| `repartition_type` | field_default | tax | account |
| `sequence` | field_default | 1 | account |
| `tag_ids_domain` | compute | ['company_id.multi_vat_foreign_country_ids', 'company_id.account_fiscal_country_id'] | account |
| `use_in_tax_closing` | compute | ['account_id', 'repartition_type'] | account |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_repartition_type` | repartition_type | account_id | account/models/account_tax.py:1772 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `factor` | `_compute_factor` | Không | factor_percent | account/models/account_tax.py:1767 |
| `use_in_tax_closing` | `_compute_use_in_tax_closing` | Có | account_id, repartition_type | account/models/account_tax.py:1758 |
| `tag_ids_domain` | `_compute_tag_ids_domain` | Không | company_id.multi_vat_foreign_country_ids, company_id.account_fiscal_country_id | account/models/account_tax.py:1752 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_factor`
Decorator: `api.depends('factor_percent')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1767 | Không | - | factor | - | - | - | - | - |

### `_compute_tag_ids_domain`
Decorator: `api.depends('company_id.multi_vat_foreign_country_ids', 'company_id.account_fiscal_country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1752 | Không | - | tag_ids_domain | - | - | - | - | - |

### `_compute_use_in_tax_closing`
Decorator: `api.depends('account_id', 'repartition_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1758 | Không | - | use_in_tax_closing | - | - | - | - | - |

### `_get_aml_target_tax_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1776 | Không | - | - | - | - | - | - | - |

### `_onchange_repartition_type`
Decorator: `api.onchange('repartition_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1772 | Không | - | account_id | - | - | - | - | - |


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
| tax_rep_comp_rule | Tax Repartition multi-company | ['\|',('company_id','=',False), ('company_id', 'parent_of', company_ids)] | - | - | account |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | account |
| `account.group_account_readonly` | R--- | account |
| `account.group_account_invoice` | R--- | account |
| `account.group_account_manager` | RWCD | account |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_invoice` | Billing | base.group_user |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
