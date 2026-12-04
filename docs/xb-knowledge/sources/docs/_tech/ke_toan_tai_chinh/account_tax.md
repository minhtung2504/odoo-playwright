# Hồ sơ kỹ thuật: `account.tax`

Mô tả: Tax  
Loại: model  
Kế thừa: `mail.thread`  
Thuộc tính: _description=Tax, _order=sequence,id, _check_company_auto=True, _rec_names_search=['name', 'description', 'invoice_label']

## Số liệu

- Trường: 35 (Xboss 4, chuẩn bị sửa 0)
- Hàm: 52 (ghi đè hàm chuẩn 6, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 1, 'Trung bình': 1, 'Thấp': 2, 'Thông tin': 6}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/account_tax.py:84 |
| hr_expense | Chuẩn Odoo | extend | models/account_tax.py:4 |
| purchase | Chuẩn Odoo | extend | models/account_tax.py:4 |
| xb_account_base | Tùy chỉnh Xboss | extend | models/account_tax.py:4 |
| xb_account | Tùy chỉnh Xboss | extend | models/account_tax.py:21 |
| xb_vat_counterpart | Tùy chỉnh Xboss | extend | models/account_tax.py:4 |
| xb_account_analytic_enforce | Tùy chỉnh Xboss | extend | models/account_tax.py:4 |
| xb_foreign_trade_import | Tùy chỉnh Xboss | extend | models/account_tax.py:4 |
| xb_account_adjust | Tùy chỉnh Xboss | extend | models/account_tax.py:5 |
| l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | extend | models/account_tax.py:4 |
| xb_account_aggregated_tax | Tùy chỉnh Xboss | extend | models/account_tax.py:4 |
| cc1_account_tax_report | Tùy chỉnh Xboss | extend | models/account_tax.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Tax Name | `name` | Char | Chuẩn Odoo | True | - | - | - | - | account:93 | - |
| - | `name_searchable` | Char | Chuẩn Odoo | - | - | - | - | - | account:94 | - |
| Tax Type | `type_tax_use` | Selection | Chuẩn Odoo | True | - | sale | - | `TYPE_TAX_USE` | account:98 | - |
| Tax Scope | `tax_scope` | Selection | Chuẩn Odoo | - | - | - | - | `service` = Services; `consu` = Goods | account:100 | - |
| Tax Computation | `amount_type` | Selection | Chuẩn Odoo | True | - | percent | - | `group` = Group of Taxes; `fixed` = Fixed; `percent` = Percentage of Price; `division` = Percentage of Price Tax Included | account:101 | - |
| - | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | account:113 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | True | True | lambda self: self.env.company | - | res.company | account:114 | - |
| Children Taxes | `children_tax_ids` | Many2many | Chuẩn Odoo | - | - | - | - | account.tax | account:115 | - |
| - | `sequence` | Integer | Chuẩn Odoo | True | - | 1 | - | - | account:119 | - |
| - | `amount` | Float | Chuẩn Odoo | True | - | 0.0 | - | - | account:121 | - |
| Description | `description` | Char | Chuẩn Odoo | - | - | - | - | - | account:122 | - |
| Label on Invoices | `invoice_label` | Char | Chuẩn Odoo | - | - | - | - | - | account:123 | - |
| Included in Price | `price_include` | Boolean | Chuẩn Odoo | - | - | False | - | - | account:124 | - |
| Affect Base of Subsequent Taxes | `include_base_amount` | Boolean | Chuẩn Odoo | - | - | False | - | - | account:126 | - |
| Base Affected by Previous Taxes | `is_base_affected` | Boolean | Chuẩn Odoo | - | - | True | - | - | account:128 | - |
| Include in Analytic Cost | `analytic` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:133 | - |
| Tax Group | `tax_group_id` | Many2one | Chuẩn Odoo | True | False | - | compute `_compute_tax_group_id` (lưu) | account.tax.group | account:134 | - |
| Hide Use Cash Basis Option | `hide_tax_exigibility` | Boolean | Chuẩn Odoo | - | True | - | related `company_id.tax_exigibility` | - | account:143 | - |
| Tax Exigibility | `tax_exigibility` | Selection | Chuẩn Odoo | - | - | on_invoice | - | `on_invoice` = Based on Invoice; `on_payment` = Based on Payment | account:144 | - |
| Cash Basis Transition Account | `cash_basis_transition_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:150 | - |
| Distribution for Invoices | `invoice_repartition_line_ids` | One2many | Chuẩn Odoo | - | False | - | compute `_compute_invoice_repartition_line_ids` (lưu) | account.tax.repartition.line | account:160 | - |
| Distribution for Refund Invoices | `refund_repartition_line_ids` | One2many | Chuẩn Odoo | - | False | - | compute `_compute_refund_repartition_line_ids` (lưu) | account.tax.repartition.line | account:168 | - |
| Distribution | `repartition_line_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.tax.repartition.line | account:176 | - |
| Country | `country_id` | Many2one | Chuẩn Odoo | True | False | - | compute `_compute_country_id` (lưu) | res.country | account:182 | - |
| - | `country_code` | Char | Chuẩn Odoo | - | True | - | related `country_id.code` | - | account:189 | - |
| Tax used | `is_used` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_used` | - | account:190 | - |
| Repartition Lines | `repartition_lines_str` | Char | Chuẩn Odoo | - | - | - | compute `_compute_repartition_lines_str` | - | account:191 | - |
| - | `account_move_line_ids` | Many2many | Chuẩn Odoo | - | True | - | - | account.move.line | account:192 | - |
| - | `account_reconcile_model_line_ids` | Many2many | Chuẩn Odoo | - | True | - | - | account.reconcile.model.line | account:200 | - |
| - | `hr_expense_ids` | Many2many | Chuẩn Odoo | - | True | - | - | hr.expense | hr_expense:7 | - |
| - | `purchase_order_line_ids` | Many2many | Chuẩn Odoo | - | True | - | - | purchase.order.line | purchase:7 | - |
| Is VAT | `is_vat` | Boolean | Tùy chỉnh Xboss | - | - | - | related `tax_group_id.is_vat` | - | xb_account_base:7 | xb_account |
| Import Tax Cost Product | `import_tax_cost_product_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_import_tax_cost_product_id` | product.product | xb_foreign_trade_import:7 | - |
| - | `is_tax_exemption` | Boolean | Tùy chỉnh Xboss | - | True | - | related `tax_group_id.is_tax_exemption` | - | cc1_account_tax_report:8 | - |
| - | `is_non_taxable` | Boolean | Tùy chỉnh Xboss | - | True | - | related `tax_group_id.is_non_taxable` | - | cc1_account_tax_report:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | account |
| `amount` | field_default | - | account |
| `amount_type` | field_default | percent | account |
| `children_tax_ids` | onchange | ['amount_type'] | account onchange_amount_type |
| `company_id` | field_default | lambda self: self.env.company | account |
| `country_code` | related | country_id.code | - |
| `country_id` | compute | ['company_id'] | account |
| `hide_tax_exigibility` | related | company_id.tax_exigibility | - |
| `import_tax_cost_product_id` | compute | ['type_tax_use'] | xb_foreign_trade_import |
| `include_base_amount` | field_default | - | account |
| `include_base_amount` | onchange | ['price_include'] | account onchange_price_include |
| `invoice_label` | onchange | ['amount'] | account onchange_amount |
| `invoice_label` | onchange | ['amount_type'] | account onchange_amount_type |
| `invoice_repartition_line_ids` | compute | ['company_id'] | account |
| `is_base_affected` | field_default | True | account |
| `is_non_taxable` | related | tax_group_id.is_non_taxable | - |
| `is_tax_exemption` | related | tax_group_id.is_tax_exemption | - |
| `is_used` | compute | ['account_move_line_ids', 'account_reconcile_model_line_ids', 'hr_expense_ids', 'purchase_order_line_ids'] | purchase |
| `is_vat` | related | tax_group_id.is_vat | - |
| `mail_auto_subscribe_no_notify` | create_override | - | account |
| `mail_create_nolog` | create_override | - | account |
| `mail_create_nosubscribe` | create_override | - | account |
| `price_include` | field_default | - | account |
| `refund_repartition_line_ids` | compute | ['company_id'] | account |
| `repartition_lines_str` | compute | ['is_used', 'repartition_line_ids.account_id', 'repartition_line_ids.sequence', 'repartition_line_ids.factor_percent', 'repartition_line_ids.use_in_tax_closing', 'repartition_line_ids.tag_ids'] | account |
| `sequence` | field_default | 1 | account |
| `tax_exigibility` | field_default | on_invoice | account |
| `tax_group_id` | compute | ['company_id', 'country_id'] | account |
| `type_tax_use` | field_default | sale | account |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_amount` | amount | invoice_label | account/models/account_tax.py:576 |
| `onchange_amount_type` | amount_type | children_tax_ids, invoice_label | account/models/account_tax.py:581 |
| `onchange_price_include` | price_include | include_base_amount | account/models/account_tax.py:588 |
| `_onchange_tax_group_id` | tax_group_id | - | xb_vat_counterpart/models/account_tax.py:8 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `tax_group_id` | `_compute_tax_group_id` | Có | company_id, country_id | account/models/account_tax.py:245 |
| `invoice_repartition_line_ids` | `_compute_invoice_repartition_line_ids` | Có | company_id | account/models/account_tax.py:397 |
| `refund_repartition_line_ids` | `_compute_refund_repartition_line_ids` | Có | company_id | account/models/account_tax.py:406 |
| `country_id` | `_compute_country_id` | Có | company_id | account/models/account_tax.py:240 |
| `is_used` | `_compute_is_used` | Không | account_move_line_ids, account_reconcile_model_line_ids, hr_expense_ids, purchase_order_line_ids | purchase/models/account_tax.py:17 |
| `repartition_lines_str` | `_compute_repartition_lines_str` | Không | is_used, repartition_line_ids.account_id, repartition_line_ids.sequence, repartition_line_ids.factor_percent, repartition_line_ids.use_in_tax_closing, repartition_line_ids.tag_ids | account/models/account_tax.py:296 |
| `import_tax_cost_product_id` | `_compute_import_tax_cost_product_id` | Không | type_tax_use | xb_foreign_trade_import/models/account_tax.py:15 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_constrains_name` | company_id, name, type_tax_use, tax_scope, country_id | Tax names must be unique! | account/models/account_tax.py:210 |
| `validate_tax_group_id` | tax_group_id | The tax group must have the same country_id as the tax using it. | account/models/account_tax.py:234 |
| `_validate_repartition_lines` | invoice_repartition_line_ids, refund_repartition_line_ids, repartition_line_ids | Invoice and credit note distribution should have the same number of lines.; Invoice and credit note repartition should have at least one tax repartition line.; Invoice and credit note distribution should match (same percentages, in the same order). | account/models/account_tax.py:457 |
| `_check_children_scope` | children_tax_ids, type_tax_use | Recursion found for tax %r.; The application scope of taxes in a group must be either the same as the group or left empty.; Nested group of taxes are not allowed. | account/models/account_tax.py:486 |
| `_check_company_consistency` | company_id | You can't change the company of your tax since there are some journal items linked to it. | account/models/account_tax.py:503 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_is_used`
Decorator: `api.depends('purchase_order_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:280 | Không | - | is_used | - | - | 1 | - | gọi _hook_compute_is_used |
| 2 | hr_expense | Chuẩn Odoo | models/account_tax.py:17 | Có | 0/1 | - | - | - | 1 | - | - |
| 3 | purchase | Chuẩn Odoo | models/account_tax.py:17 | Có | 0/1 | - | - | - | 1 | - | - |

### `_compute_taxes_for_single_line`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1123 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_adjust | Tùy chỉnh Xboss | models/account_tax.py:9 | Có | 0/4 | base_amount_currency, price_subtotal, tax_amount_currency | - | - | - | - | ghi đè chuẩn |

### `_get_generation_dict_from_base_line`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1077 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_tax.py:16 | Có | 0/3 | analytic_distribution | - | - | - | - | ghi đè chuẩn; gọi _normalize_analytic_distribution |

### `_get_generation_dict_from_tax_line`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1101 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_tax.py:30 | Có | 0/3 | analytic_distribution | - | - | - | - | ghi đè chuẩn; gọi _normalize_analytic_distribution |

### `_prepare_tax_totals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1437 | Không | - | amount_total_company_currency | - | - | - | - | gọi _aggregate_taxes,_compute_taxes_for_single_line |
| 2 | xb_account_adjust | Tùy chỉnh Xboss | models/account_tax.py:37 | Có | 2/2 | amount_total, force_adjust_price, formatted_amount_total | - | - | - | - | ghi đè chuẩn |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:538 | Có | 2/1 | mail_auto_subscribe_no_notify, mail_create_nolog, mail_create_nosubscribe | tạo ? | - | - | - | gọi _sanitize_vals |
| 2 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/account_tax.py:8 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:548 | Có | 0/0 | - | - | - | - | - | gọi _sanitize_vals |
| 2 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/account_tax.py:13 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn |

### `_aggregate_taxes`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1195 | Không | - | tax_amount_currency_rounded, tax_amount_rounded | - | - | - | - | gọi _get_generation_dict_from_base_line |

### `_check_account_tax_repartition_line_is_origin`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_vat_counterpart | Tùy chỉnh Xboss | models/account_tax.py:34 | Không | - | - | - | - | - | - | - |

### `_check_children_scope`
Decorator: `api.constrains('children_tax_ids', 'type_tax_use')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:486 | Không | - | - | - | - | - | Recursion found for tax %r.; The application scope of taxes in a group must be either the same as the group or left empty.; Nested group of taxes are not allowed. | - |

### `_check_company_consistency`
Decorator: `api.constrains('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:503 | Không | - | - | - | - | - | You can't change the company of your tax since there are some journal items linked to it. | - |

### `_check_repartition_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:449 | Không | - | - | - | - | - | Invoice and credit note distribution should each contain exactly one line for the base. | - |

### `_compute_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:592 | Không | - | - | - | - | - | - | - |

### `_compute_country_id`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:240 | Không | - | country_id | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('type_tax_use', 'tax_scope')`, `api.depends_context('append_type_to_tax_name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:560 | Không | - | - | - | - | - | - | - |

### `_compute_import_tax_cost_product_id`
Decorator: `api.depends('type_tax_use')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_foreign_trade_import | Tùy chỉnh Xboss | models/account_tax.py:15 | Không | - | import_tax_cost_product_id | - | - | - | - | ref xb_foreign_trade_import.to_product_product_import_tax_cost |

### `_compute_invoice_repartition_line_ids`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:397 | Không | - | invoice_repartition_line_ids | tạo ?; tạo ? | - | - | - | - |

### `_compute_refund_repartition_line_ids`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:406 | Không | - | refund_repartition_line_ids | tạo ?; tạo ? | - | - | - | - |

### `_compute_repartition_lines_str`
Decorator: `api.depends('is_used', 'repartition_line_ids.account_id', 'repartition_line_ids.sequence', 'repartition_line_ids.factor_percent', 'repartition_line_ids.use_in_tax_closing', 'repartition_line_ids.tag_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:296 | Không | - | repartition_lines_str | - | - | - | - | - |

### `_compute_tax_group_id`
Decorator: `api.depends('company_id', 'country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:245 | Không | - | tax_group_id | - | - | - | - | - |

### `_compute_taxes`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1336 | Không | - | - | - | - | - | - | gọi _aggregate_taxes,_compute_taxes_for_single_line,_get_generation_dict_from_base_line,_get_generation_dict_from_tax_line |

### `_constrains_name`
Decorator: `api.constrains('company_id', 'name', 'type_tax_use', 'tax_scope', 'country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:210 | Không | - | - | - | - | - | Tax names must be unique! | - |

### `_convert_to_tax_base_line_dict`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1031 | Không | - | - | - | - | - | - | - |

### `_convert_to_tax_line_dict`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1058 | Không | - | - | - | - | - | - | - |

### `_dispatch_negative_lines`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1621 | Không | - | - | - | - | - | - | gọi _get_negative_lines_sorting_candidate_criteria |

### `_filter_taxes_by_company`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1018 | Không | - | - | - | - | - | - | - |

### `_fix_tax_included_price`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1602 | Không | - | - | - | - | - | - | - |

### `_fix_tax_included_price_company`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1613 | Không | - | - | - | - | - | - | gọi _fix_tax_included_price |

### `_get_negative_lines_sorting_candidate_criteria`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:1697 | Không | - | - | - | - | - | - | - |

### `_hook_compute_is_used`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:269 | Không | - | - | - | - | - | - | - |

### `_inverse_tax_group_id`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:264 | Không | - | country_id | - | - | - | - | - |

### `_message_log`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:377 | Có | 1/0 | - | - | - | - | - | _message_log; gọi _message_log_repartition_lines |

### `_message_log_repartition_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:319 | Có | 6/2 | - | - | - | - | - | _message_log |

### `_name_search`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:439 | Có | 1/0 | - | - | - | - | - | - |

### `_normalize_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_tax.py:7 | Không | - | - | - | - | - | - | - |

### `_onchange_tax_group_id`
Decorator: `api.onchange('tax_group_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_vat_counterpart | Tùy chỉnh Xboss | models/account_tax.py:8 | Không | - | - | - | - | - | - | gọi _check_account_tax_repartition_line_is_origin,_set_vat_ctp_account |

### `_parse_name_search`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:415 | Không | - | - | - | - | - | - | - |

### `_sanitize_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:513 | Không | - | - | tạo ? | - | - | - | - |

### `_search_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:444 | Không | - | - | - | - | - | - | - |

### `_set_vat_ctp_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_vat_counterpart | Tùy chỉnh Xboss | models/account_tax.py:30 | Không | - | - | - | - | - | - | - |

### `_validate_repartition_lines`
Decorator: `api.constrains('invoice_repartition_line_ids', 'refund_repartition_line_ids', 'repartition_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:457 | Không | - | - | - | - | - | Invoice and credit note distribution should have the same number of lines.; Invoice and credit note repartition should have at least one tax repartition line.; Invoice and credit note distribution sho | gọi _check_repartition_lines |

### `compute_all`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:677 | Không | - | division_taxes, fixed_amount, percent_taxes | - | - | 1 | - | gọi flatten_taxes_hierarchy |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:552 | Có | 2/0 | - | - | - | - | - | - |

### `flatten_taxes_hierarchy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:648 | Không | - | - | - | - | - | - | - |

### `get_grouping_key`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_aggregated_tax | Tùy chỉnh Xboss | models/account_tax.py:7 | Không | - | - | - | - | - | - | - |

### `get_tax_tags`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:671 | Không | - | - | - | - | - | - | - |

### `json_friendly_compute_all`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:629 | Không | - | - | - | - | - | - | - |

### `onchange_amount`
Decorator: `api.onchange('amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:576 | Không | - | invoice_label | - | - | - | - | - |

### `onchange_amount_type`
Decorator: `api.onchange('amount_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:581 | Không | - | children_tax_ids, invoice_label | - | - | - | - | - |

### `onchange_price_include`
Decorator: `api.onchange('price_include')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:588 | Không | - | include_base_amount | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_einvoice_sync_base | Tùy chỉnh Xboss | models/account_tax.py:18 | Có | 1/0 | - | - | - | - | - | - |

### `validate_tax_group_id`
Decorator: `api.constrains('tax_group_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_tax.py:234 | Không | - | - | - | - | - | The tax group must have the same country_id as the tax using it. | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_account | models/account_tax.py:19 | `BaseAccountTax` | `_filter_taxes_by_company` | `_filter_taxes_by_company` | account.tax |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_tax_form | Taxes | tree,kanban,form | False | {'search_default_sale': True, 'search_default_purchase': True, 'active_test': False} | account |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_tax_form | - | - | - | account |
| menu_foreign_trade_tax | - | menu_foreign_trade_config_root | xb_foreign_trade.group_foreign_trade_user | xb_foreign_trade |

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
| tax_comp_rule | Tax multi-company | [('company_id', 'parent_of', company_ids)] | - | - | account |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `base.group_user` | R--- | account |
| `account.group_account_readonly` | R--- | account |
| `account.group_account_invoice` | R--- | account |
| `account.group_account_manager` | RWCD | account |
| `group_purchase_user` | R--- | purchase |
| `group_purchase_manager` | R--- | purchase |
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
| `purchase.group_purchase_user` | User | base.group_user |
| `purchase.group_purchase_manager` | Administrator | group_purchase_user |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |
| `xb_account_accountant.account.group_account_invoice` | - | - |
| `sale_management.base.group_user` | - | sale_management.group_sale_order_template |
| `xb_account_asset.account.group_account_manager` | - | group_asset_manager |
| `sale_timesheet.base.group_user` | - | uom.group_uom |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| monkey_patch | Cao | xb_account/models/account_tax.py:19 | Gán thay hàm BaseAccountTax._filter_taxes_by_company = _filter_taxes_by_company: thay toàn bộ hàm, không theo thứ tự kế thừa |
| env_ref | Trung bình | xb_foreign_trade_import/models/account_tax.py:15 _compute_import_tax_cost_product_id | Tham chiếu cứng: xb_foreign_trade_import.to_product_product_import_tax_cost |
| field_not_on_view | Thấp | cc1_account_tax_report/models/account_tax.py:8 | Trường is_tax_exemption không có trên view nào đã quét |
| field_not_on_view | Thấp | cc1_account_tax_report/models/account_tax.py:9 | Trường is_non_taxable không có trên view nào đã quét |
| overrides_core | Thông tin | l10n_vn_xb_einvoice_sync_base/models/account_tax.py:8 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_einvoice_sync_base/models/account_tax.py:13 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_analytic_enforce/models/account_tax.py:16 _get_generation_dict_from_base_line | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_analytic_enforce/models/account_tax.py:30 _get_generation_dict_from_tax_line | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_adjust/models/account_tax.py:9 _compute_taxes_for_single_line | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_adjust/models/account_tax.py:37 _prepare_tax_totals | Ghi đè hàm chuẩn Odoo |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account (models/account_tax.py:538), Chuẩn Odoo, gọi super
  2. l10n_vn_xb_einvoice_sync_base (models/account_tax.py:8), Tùy chỉnh Xboss, gọi super
- Hàm phụ được gọi: _sanitize_vals
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
