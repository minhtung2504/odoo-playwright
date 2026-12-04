# Hồ sơ kỹ thuật: `account.journal`

Mô tả: Journal  
Loại: model  
Kế thừa: `portal.mixin`, `mail.alias.mixin.optional`, `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Journal, _order=sequence, type, code, _check_company_auto=True, _rec_names_search=['name', 'code']

## Số liệu

- Trường: 81 (Xboss 32, chuẩn bị sửa 2)
- Hàm: 125 (ghi đè hàm chuẩn 8, ghi đè không gọi super 1)
- Nút: 8 (Xboss 1); báo cáo 0; cron 0; record rule 2
- Phát hiện: {'Cao': 10, 'Trung bình': 12, 'Thấp': 3, 'Thông tin': 9}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/account_journal.py:30 |
| account | Chuẩn Odoo | extend | models/account_journal_dashboard.py:23 |
| account | Chuẩn Odoo | extend | populate/account_journal.py:10 |
| account_edi | Chuẩn Odoo | extend | models/account_journal.py:10 |
| account_move_name_sequence | Tùy chỉnh Xboss | extend | models/account_journal.py:16 |
| account_payment | Chuẩn Odoo | extend | models/account_journal.py:8 |
| hr_expense | Chuẩn Odoo | extend | models/account_journal_dashboard.py:7 |
| xb_account_accountant | Tùy chỉnh Xboss | extend | models/account_journal_dashboard.py:4 |
| xb_account_reconciliation | Tùy chỉnh Xboss | extend | models/account_journal.py:4 |
| hotfix_account_move_name_sequence | Tùy chỉnh Xboss | extend | models/account_journal.py:5 |
| xb_account | Tùy chỉnh Xboss | extend | models/account_journal.py:29 |
| xb_account | Tùy chỉnh Xboss | extend | models/account_journal_dashboard.py:298 |
| xb_account_bank_statement_import | Tùy chỉnh Xboss | extend | models/account_journal.py:4 |
| hotfix_account_9 | Tùy chỉnh Xboss | extend | models/account_journal.py:4 |
| l10n_vn_xb | Tùy chỉnh Xboss | extend | models/account_journal.py:4 |
| xb_account_bank_statement_import_rje | Tùy chỉnh Xboss | extend | models/account_journal.py:4 |
| xb_loan_management | Tùy chỉnh Xboss | extend | models/account_journal.py:4 |
| xb_hr_employee_advance | Tùy chỉnh Xboss | extend | models/account_journal.py:4 |
| cc1_frm | Tùy chỉnh Xboss | extend | models/account_journal.py:4 |
| hotfix_xb_account_reports_2 | Tùy chỉnh Xboss | extend | models/account_journal.py:4 |
| xb_account_analytic_enforce | Tùy chỉnh Xboss | extend | models/account_journal.py:4 |
| xb_account_ipc | Tùy chỉnh Xboss | extend | models/account_journal.py:4 |
| xb_account_approval_loan | Tùy chỉnh Xboss | extend | models/account_journal.py:5 |
| l10n_vn_xb_edi | Tùy chỉnh Xboss | extend | models/account_journal.py:7 |
| l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | extend | models/account_journal.py:4 |
| hotfix_sinvoice_exchange_user | Tùy chỉnh Xboss | extend | models/account_journal.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Journal Name | `name` | Char | Chuẩn Odoo | True | - | - | - | - | account:79 | - |
| Short Code | `code` | Char | Chuẩn Odoo | True | False | - | compute `_compute_code` (lưu) | - | account:80 | - |
| - | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | account:88 | - |
| - | `type` | Selection | Chuẩn Odoo | True | - | - | - | `sale` = Sales; `purchase` = Purchase; `cash` = Cash; `bank` = Bank; `general` = Miscellaneous | account:89 | - |
| Allowed accounts | `account_control_ids` | Many2many | Chuẩn Odoo | - | - | - | - | account.account | account:100 | - |
| Default Account Type | `default_account_type` | Char | Chuẩn Odoo | - | - | - | compute `_compute_default_account_type` | - | account:103 | - |
| Default Account | `default_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:104 | - |
| Suspense Account | `suspense_account_id` | Many2one | Chuẩn Odoo | - | False | - | compute `_compute_suspense_account_id` (lưu) | account.account | account:108 | - |
| Lock Posted Entries with Hash | `restrict_mode_hash_table` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:115 | - |
| - | `sequence` | Integer | Chuẩn Odoo | - | - | 10 | - | - | account:117 | - |
| Communication Type | `invoice_reference_type` | Selection | Chuẩn Odoo | True | - | invoice | - | `none` = Open; `partner` = Based on Customer; `invoice` = Based on Invoice | account:119 | - |
| Communication Standard | `invoice_reference_model` | Selection | Chuẩn Odoo | True | - | _default_invoice_reference_model | - | `odoo` = Odoo; `euro` = European | account:120 | - |
| Currency | `currency_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.currency | account:123 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | True | True | lambda self: self.env.company | - | res.company | account:124 | - |
| - | `country_code` | Char | Chuẩn Odoo | - | True | - | related `company_id.account_fiscal_country_id.code` | - | account:126 | - |
| Dedicated Credit Note Sequence | `refund_sequence` | Boolean | Chuẩn bị ghi đè | - | - | True | - | - | account:128 | account_move_name_sequence |
| Dedicated Payment Sequence | `payment_sequence` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_payment_sequence` (lưu) | - | account:129 | - |
| - | `sequence_override_regex` | Text | Chuẩn Odoo | - | - | - | - | - | account:134 | - |
| Inbound Payment Methods | `inbound_payment_method_line_ids` | One2many | Chuẩn Odoo | - | False | - | compute `_compute_inbound_payment_method_line_ids` (lưu) | account.payment.method.line | account:140 | - |
| Outbound Payment Methods | `outbound_payment_method_line_ids` | One2many | Chuẩn Odoo | - | False | - | compute `_compute_outbound_payment_method_line_ids` (lưu) | account.payment.method.line | account:155 | - |
| Profit Account | `profit_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:169 | - |
| Loss Account | `loss_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.account | account:175 | - |
| Account Holder | `company_partner_id` | Many2one | Chuẩn Odoo | - | True | - | related `company_id.partner_id` | res.partner | account:183 | - |
| Bank Account | `bank_account_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.partner.bank | account:184 | - |
| Bank Feeds | `bank_statements_source` | Selection | Chuẩn Odoo | - | - | undefined | - | `_get_bank_statements_available_sources` | account:189 | - |
| - | `bank_acc_number` | Char | Chuẩn Odoo | - | False | - | related `bank_account_id.acc_number` | - | account:190 | - |
| - | `bank_id` | Many2one | Chuẩn Odoo | - | False | - | related `bank_account_id.bank_id` | res.bank | account:191 | - |
| Schedule Activity | `sale_activity_type_id` | Many2one | Chuẩn Odoo | - | - | False | - | mail.activity.type | account:194 | - |
| Activity User | `sale_activity_user_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.users | account:195 | - |
| Activity Summary | `sale_activity_note` | Text | Chuẩn Odoo | - | - | - | - | - | account:196 | - |
| - | `alias_id` | Many2one | Chuẩn Odoo | - | - | - | - | - | account:199 | - |
| Journal Groups | `journal_group_ids` | Many2many | Chuẩn Odoo | - | - | - | - | account.journal.group | account:203 | - |
| - | `secure_sequence_id` | Many2one | Chuẩn Odoo | - | True | - | - | ir.sequence | account:207 | - |
| - | `available_payment_method_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_available_payment_method_ids` | account.payment.method | account:212 | - |
| - | `selected_payment_method_codes` | Char | Chuẩn Odoo | - | - | - | compute `_compute_selected_payment_method_codes` | - | account:218 | - |
| - | `accounting_date` | Date | Chuẩn Odoo | - | - | - | compute `_compute_accounting_date` | - | account:221 | - |
| - | `display_alias_fields` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_display_alias_fields` | - | account:223 | - |
| - | `kanban_dashboard` | Text | Chuẩn Odoo | - | - | - | compute `_kanban_dashboard` | - | account:26 | - |
| - | `kanban_dashboard_graph` | Text | Chuẩn Odoo | - | - | - | compute `_kanban_dashboard_graph` | - | account:27 | - |
| - | `json_activity_data` | Text | Chuẩn Odoo | - | - | - | compute `_get_json_activity_data` | - | account:28 | - |
| Show journal on dashboard | `show_on_dashboard` | Boolean | Chuẩn Odoo | - | - | True | - | - | account:29 | - |
| Color Index | `color` | Integer | Chuẩn Odoo | - | - | 0 | - | - | account:30 | - |
| - | `current_statement_balance` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_current_statement_balance` | - | account:31 | - |
| - | `has_statement_lines` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_current_statement_balance` | - | account:32 | - |
| - | `entries_count` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_entries_count` | - | account:33 | - |
| - | `has_sequence_holes` | Boolean | Chuẩn bị ghi đè | - | - | - | - | - | account:34 | account_move_name_sequence |
| - | `last_statement_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_last_bank_statement` | account.bank.statement | account:35 | - |
| Electronic invoicing | `edi_format_ids` | Many2many | Chuẩn Odoo | - | False | - | compute `_compute_edi_format_ids` (lưu) | account.edi.format | account_edi:13 | - |
| - | `compatible_edi_ids` | Many2many | Chuẩn Odoo | - | - | - | compute `_compute_compatible_edi_ids` | account.edi.format | account_edi:20 | - |
| Entry Sequence | `sequence_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_sequence_id` (lưu) | ir.sequence | account_move_name_sequence:19 | hotfix_account_move_name_sequence |
| Credit Note Entry Sequence | `refund_sequence_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | ir.sequence | account_move_name_sequence:28 | - |
| BIC/Swift Code | `swift_bic_bank_code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:32 | - |
| No Need To Specify Counterpart Accounts | `is_opening` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_account:35 | - |
| Inbound Payment Types | `inbound_payment_type_line_ids` | One2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_inbound_payment_type_line_ids` (lưu) | account.payment.type.line | xb_account:38 | - |
| Outbound Payment Types | `outbound_payment_type_line_ids` | One2many | Tùy chỉnh Xboss | - | False | - | compute `_compute_outbound_payment_type_line_ids` (lưu) | account.payment.type.line | xb_account:40 | - |
| Field Readonly | `field_readonly` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_field_readonly` | - | xb_account:43 | - |
| Account Holder | `bank_account_partner_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_bank_account_partner_id` (lưu) | res.partner | xb_account:45 | hotfix_xb_account_reports_2 |
| Bank Branch | `custom_bank_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_custom_bank_id` (lưu) | res.bank | xb_account:46 | hotfix_xb_account_reports_2 |
| Default Payable/Receivable Account | `property_default_pr_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.account | hotfix_account_9:7 | cc1_frm |
| Loan Journal | `is_loan_journal` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_loan_management:7 | xb_account_approval_loan |
| Employee Advance Journal? | `is_advance_journal` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_hr_employee_advance:7 | - |
| Allow Enforce Analytic | `allow_enforce_analytic` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_analytic_enforce:7 | - |
| Model Control | `model_control_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | ir.model | xb_account_ipc:7 | - |
| Allow create journal entry for IPC | `property_allow_ipc_create_entry` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_ipc:9 | - |
| IPC Type | `ipc_type` | Selection | Tùy chỉnh Xboss | - | - | - | - | `recovery` = Recoveries; `deduction` = Deductions; `retention_warranty` = Retentions (Warranty); `retention_settlement` = Retentions (Settlement) | xb_account_ipc:10 | - |
| E-Invoice Item | `einvoice_item_name` | Selection | Tùy chỉnh Xboss | - | - | invoice_line_name | - | `invoice_line_name` = Invoice Line Description; `invoice_line_product` = Product Name | l10n_vn_xb_edi:10 | - |
| Disable Send E-Invoice PDF by email | `send_mail_einvoice_disabled` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_xb_edi:17 | - |
| E-invoice item name new line replacement  | `einvoice_item_name_new_line_replacement` | Char | Tùy chỉnh Xboss | - | - | ;  | - | - | l10n_vn_xb_edi:21 | - |
| E-Invoice Send Mail/Portal option | `einvoice_send_mail_option` | Selection | Tùy chỉnh Xboss | - | - | display | - | `display` = Display Version; `converted` = Converted Version | l10n_vn_xb_edi:23 | - |
| E-Invoice Credit Note option | `einvoice_credit_note_option` | Selection | Tùy chỉnh Xboss | - | - | price_unit | - | `price_unit` = Price Unit; `quantity` = Quantity | l10n_vn_xb_edi:29 | - |
| E-Invoice price unit discount computation | `einvoice_price_unit_discount_computation` | Selection | Tùy chỉnh Xboss | True | - | exclude_discount | - | `exclude_discount` = Exclude Discount; `include_discount` = Include Discount | l10n_vn_xb_edi:37 | - |
| E-invoice Bank Info. | `einvoice_display_bank_account` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | l10n_vn_xb_edi:46 | - |
| E-Invoice Serial | `account_einvoice_serial_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.einvoice.serial | l10n_vn_xb_edi:48 | - |
| - | `einvoice_service_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `account_einvoice_serial_id.einvoice_service_id` | - | l10n_vn_xb_edi:54 | - |
| E-Invoice Template | `account_einvoice_template_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_account_einvoice_template_id` (lưu) | account.einvoice.template | l10n_vn_xb_edi:55 | - |
| E-Invoice Type | `account_einvoice_type_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_account_einvoice_type_id` (lưu) | account.einvoice.type | l10n_vn_xb_edi:59 | - |
| E-Invoice Required Date Invoice | `einvoice_required_date_invoice` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | l10n_vn_xb_edi:64 | - |
| S-Invoice Push Seller Info | `sinvoice_sellerinfo` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | l10n_vn_xb_accounting_sinvoice:7 | - |
| S-Invoice Exchange User | `sinvoice_exchange_user_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | res.users | l10n_vn_xb_accounting_sinvoice:8 | hotfix_sinvoice_exchange_user |
| S-Invoice Exclude Quantity and Unit Price on All Lines | `sinvoice_exclude_qty_unit_price` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_sinvoice_exclude_qty_unit_price` (lưu) | - | l10n_vn_xb_accounting_sinvoice:9 | - |
| S-Invoice Discount Only Display Total | `sinvoice_discount_only_display_total` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | l10n_vn_xb_accounting_sinvoice:14 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_einvoice_template_id` | compute | ['account_einvoice_serial_id'] | l10n_vn_xb_edi |
| `account_einvoice_type_id` | compute | ['account_einvoice_template_id'] | l10n_vn_xb_edi |
| `accounting_date` | compute | ['company_id', 'move_date', 'has_tax'] | account |
| `active` | field_default | True | account |
| `available_payment_method_ids` | compute | ['outbound_payment_method_line_ids', 'inbound_payment_method_line_ids'] | account |
| `bank_acc_number` | related | bank_account_id.acc_number | - |
| `bank_account_partner_id` | compute | ['bank_account_id', 'bank_account_id.partner_id', 'bank_account_id', 'bank_account_id.partner_id'] | hotfix_xb_account_reports_2 |
| `bank_id` | related | bank_account_id.bank_id | - |
| `bank_statements_source` | field_default | undefined | account |
| `code` | compute | ['type', 'company_id'] | account |
| `color` | field_default | - | account |
| `company_id` | field_default | lambda self: self.env.company | account |
| `company_partner_id` | related | company_id.partner_id | - |
| `compatible_edi_ids` | compute | ['type', 'company_id', 'company_id.account_fiscal_country_id'] | account_edi |
| `country_code` | related | company_id.account_fiscal_country_id.code | - |
| `current_statement_balance` | compute | - | account |
| `custom_bank_id` | compute | ['bank_account_id', 'bank_account_id'] | hotfix_xb_account_reports_2 |
| `default_account_type` | compute | ['type', 'type'] | xb_account |
| `display_alias_fields` | compute | - | account |
| `edi_format_ids` | compute | ['type', 'company_id', 'company_id.account_fiscal_country_id'] | account_edi |
| `einvoice_credit_note_option` | field_default | price_unit | l10n_vn_xb_edi |
| `einvoice_item_name` | field_default | invoice_line_name | l10n_vn_xb_edi |
| `einvoice_item_name_new_line_replacement` | field_default | ;  | l10n_vn_xb_edi |
| `einvoice_price_unit_discount_computation` | field_default | exclude_discount | l10n_vn_xb_edi |
| `einvoice_required_date_invoice` | field_default | True | l10n_vn_xb_edi |
| `einvoice_send_mail_option` | field_default | display | l10n_vn_xb_edi |
| `einvoice_service_id` | related | account_einvoice_serial_id.einvoice_service_id | - |
| `entries_count` | compute | - | account |
| `field_readonly` | compute | - | xb_account |
| `has_statement_lines` | compute | - | account |
| `inbound_payment_method_line_ids` | compute | ['type', 'currency_id'] | account |
| `inbound_payment_type_line_ids` | compute | ['type'] | xb_account |
| `invoice_reference_model` | field_default | _default_invoice_reference_model | account |
| `invoice_reference_type` | field_default | invoice | account |
| `is_opening` | field_default | True | xb_account |
| `json_activity_data` | compute | - | account |
| `kanban_dashboard` | compute | - | account |
| `kanban_dashboard_graph` | compute | ['current_statement_balance'] | account |
| `last_statement_id` | compute | - | account |
| `outbound_payment_method_line_ids` | compute | ['type', 'currency_id'] | account |
| `outbound_payment_type_line_ids` | compute | ['type'] | xb_account |
| `payment_sequence` | compute | ['type'] | account |
| `refund_sequence` | field_default | True | account_move_name_sequence |
| `refund_sequence` | onchange | ['type'] | account _onchange_type |
| `refund_sequence_id` | create_override | - | account_move_name_sequence |
| `sale_activity_type_id` | field_default | - | account |
| `selected_payment_method_codes` | compute | ['outbound_payment_method_line_ids', 'inbound_payment_method_line_ids'] | account |
| `sequence` | field_default | 10 | account |
| `sequence_id` | create_override | - | account_move_name_sequence |
| `sequence_id` | compute | ['company_id', 'type', 'company_id', 'type'] | hotfix_account_move_name_sequence |
| `show_on_dashboard` | field_default | True | account |
| `sinvoice_discount_only_display_total` | field_default | True | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_exclude_qty_unit_price` | compute | ['type'] | l10n_vn_xb_accounting_sinvoice |
| `sinvoice_sellerinfo` | field_default | True | l10n_vn_xb_accounting_sinvoice |
| `suspense_account_id` | compute | ['company_id', 'type'] | account |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_type_for_alias` | type | - | account/models/account_journal.py:436 |
| `_onchange_type` | type | refund_sequence | account/models/account_journal.py:567 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `code` | `_compute_code` | Có | type, company_id | account/models/account_journal.py:233 |
| `default_account_type` | `_compute_default_account_type` | Không | type, type | xb_account/models/account_journal.py:112 |
| `suspense_account_id` | `_compute_suspense_account_id` | Có | company_id, type | account/models/account_journal.py:414 |
| `payment_sequence` | `_compute_payment_sequence` | Có | type | account/models/account_journal.py:571 |
| `inbound_payment_method_line_ids` | `_compute_inbound_payment_method_line_ids` | Có | type, currency_id | account/models/account_journal.py:380 |
| `outbound_payment_method_line_ids` | `_compute_outbound_payment_method_line_ids` | Có | type, currency_id | account/models/account_journal.py:392 |
| `available_payment_method_ids` | `_compute_available_payment_method_ids` | Không | outbound_payment_method_line_ids, inbound_payment_method_line_ids | account/models/account_journal.py:313 |
| `selected_payment_method_codes` | `_compute_selected_payment_method_codes` | Không | outbound_payment_method_line_ids, inbound_payment_method_line_ids | account/models/account_journal.py:404 |
| `accounting_date` | `_compute_accounting_date` | Không | company_id, move_date, has_tax | account/models/account_journal.py:427 |
| `display_alias_fields` | `_compute_display_alias_fields` | Không | - | account/models/account_journal.py:229 |
| `kanban_dashboard` | `_kanban_dashboard` | Không | - | account/models/account_journal_dashboard.py:60 |
| `kanban_dashboard_graph` | `_kanban_dashboard_graph` | Không | current_statement_balance | account/models/account_journal_dashboard.py:66 |
| `json_activity_data` | `_get_json_activity_data` | Không | - | account/models/account_journal_dashboard.py:94 |
| `current_statement_balance` | `_compute_current_statement_balance` | Không | - | account/models/account_journal_dashboard.py:37 |
| `has_statement_lines` | `_compute_current_statement_balance` | Không | - | account/models/account_journal_dashboard.py:37 |
| `entries_count` | `_compute_entries_count` | Không | - | account/models/account_journal_dashboard.py:168 |
| `last_statement_id` | `_compute_last_bank_statement` | Không | - | account/models/account_journal_dashboard.py:42 |
| `edi_format_ids` | `_compute_edi_format_ids` | Có | type, company_id, company_id.account_fiscal_country_id | account_edi/models/account_journal.py:55 |
| `compatible_edi_ids` | `_compute_compatible_edi_ids` | Không | type, company_id, company_id.account_fiscal_country_id | account_edi/models/account_journal.py:47 |
| `sequence_id` | `_compute_sequence_id` | Có | company_id, type, company_id, type | hotfix_account_move_name_sequence/models/account_journal.py:21 |
| `inbound_payment_type_line_ids` | `_compute_inbound_payment_type_line_ids` | Có | type | xb_account/models/account_journal.py:77 |
| `outbound_payment_type_line_ids` | `_compute_outbound_payment_type_line_ids` | Có | type | xb_account/models/account_journal.py:89 |
| `field_readonly` | `_compute_field_readonly` | Không | - | xb_account/models/account_journal.py:58 |
| `bank_account_partner_id` | `_compute_bank_account_partner_id` | Có | bank_account_id, bank_account_id.partner_id, bank_account_id, bank_account_id.partner_id | hotfix_xb_account_reports_2/models/account_journal.py:11 |
| `custom_bank_id` | `_compute_custom_bank_id` | Có | bank_account_id, bank_account_id | hotfix_xb_account_reports_2/models/account_journal.py:16 |
| `account_einvoice_template_id` | `_compute_account_einvoice_template_id` | Có | account_einvoice_serial_id | l10n_vn_xb_edi/models/account_journal.py:82 |
| `account_einvoice_type_id` | `_compute_account_einvoice_type_id` | Có | account_einvoice_template_id | l10n_vn_xb_edi/models/account_journal.py:87 |
| `sinvoice_exclude_qty_unit_price` | `_compute_sinvoice_exclude_qty_unit_price` | Có | type | l10n_vn_xb_accounting_sinvoice/models/account_journal.py:20 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_constrains_account_control_ids` | account_control_ids | Some journal items already exist in this journal but with other accounts than the allowed ones. | account/models/account_journal.py:445 |
| `_check_bank_account` | type, bank_account_id | The bank account of a bank journal must belong to the same company (%s).; The holder of a journal's bank account must be the company (%s). | account/models/account_journal.py:460 |
| `_check_company_consistency` | company_id | You can't change the company of your journal since there are some journal entries linked to it. | account/models/account_journal.py:471 |
| `_check_type_default_account_id_type` | type, default_account_id | The type of the journal's default credit/debit account shouldn't be 'receivable' or 'payable'. | account/models/account_journal.py:480 |
| `_check_payment_method_line_ids_multiplicity` | inbound_payment_method_line_ids, outbound_payment_method_line_ids | Some payment methods supposed to be unique already exists somewhere else. (%s); You can't have two payment method lines of the same payment type (%s) and with the same name (%s) on a single journal. | account/models/account_journal.py:486 |
| `_check_auto_post_draft_entries` | active | You can not archive a journal containing draft journal entries.  To proceed: 1/ click on the top-right button 'Journal Entries' from this journal form 2/ then filter on 'Draft' entries 3/ select them  | account/models/account_journal.py:551 |
| `_check_sequence_id` | sequence_id | Entry Sequence is not allowed for %(company_name)s. | hotfix_account_move_name_sequence/models/account_journal.py:29 |
| `_check_journal_sequence` | refund_sequence_id, sequence_id, company_id | On journal '%s', the same sequence is used as Entry Sequence and Credit Note Entry Sequence. | account_move_name_sequence/models/account_journal.py:60 |
| `_unlink_except_linked_to_payment_provider` | - | You must first deactivate a payment provider before deleting its journal. Linked providers: %s | account_payment/models/account_journal.py:17 |
| `_check_required_fields` | type, einvoice_item_name, einvoice_send_mail_option | E-Invoice Item must be required for journal %s. Please input E-Invoice Item for journal %s. or Disable E-Invoice; E-Invoice Send Mail/Portal option must be required for journal %s. Please input E-Invoice Send Mail/Portal option for journal %s. or Disable E-Invoice | l10n_vn_xb_edi/models/account_journal.py:67 |
| SQL `code_company_uniq` | unique (company_id, code) | Journal codes must be unique per company. | account/models/account_journal.py:30 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `action_create_new` | object | - | account.group_account_invoice | - | account |
| - | `action_configure_bank_journal` | object | - | account.group_account_invoice | - | account |
| - | `action_new_transaction` | object | - | account.group_account_invoice | - | account |
| - | `action_create_new` | object | - | account.group_account_invoice | - | account |
| - | `action_create_vendor_bill` | object | - | account.group_account_invoice | - | account |
| - | `%(action_account_moves_all_a)d` | action | - | - | - | account |
| SETUP | `action_open_provider_form` | object | not payment_provider_id | base.group_system | - | account_payment |
| - | `action_open_reconcile` | object | - | account.group_account_user | - | xb_account_reconciliation |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_fill_sale_purchase_dashboard_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:468 | Không | - | entries_count, has_sequence_holes, is_sample_data, number_draft, number_late, number_to_check, number_waiting, sum_draft, sum_late, sum_waiting, title, to_check_balance | - | 7 | 1 | - | gọi _count_results_and_sum_amounts |
| 2 | hr_expense | Chuẩn Odoo | models/account_journal_dashboard.py:23 | Có | 0/7 | number_expenses_to_pay, sum_expenses_to_pay | - | 1 | - | - | gọi _count_results_and_sum_amounts |
| 3 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_journal.py:118 | Có | 0/7 | number_einvoice_to_issue, sum_einvoice_to_issue | - | 1 | - | - | ghi đè chuẩn; gọi _count_results_and_sum_amounts |

### `_prepare_liquidity_account_vals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:745 | Không | - | - | - | - | - | - | - |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_journal.py:101 | Có | 0/2 | account_type | - | - | - | - | ghi đè chuẩn |
| 3 | l10n_vn_xb | Tùy chỉnh Xboss | models/account_journal.py:8 | Có | 0/2 | - | - | - | - | - | ghi đè chuẩn; ref l10n_vn_xb.account_account_tag_111,l10n_vn_xb.account_account_tag_112 |

### `__get_bank_statements_available_sources`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:49 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_bank_statement_import | Tùy chỉnh Xboss | models/account_journal.py:12 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn; gọi _get_bank_statements_available_import_formats |

### `_check_sequence_id`
Decorator: `api.constrains('sequence_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_move_name_sequence | Tùy chỉnh Xboss | models/account_journal.py:45 | Không | - | - | - | - | 1 | Entry Sequence is not allowed for %(company_name)s. | - |
| 2 | hotfix_account_move_name_sequence | Tùy chỉnh Xboss | models/account_journal.py:29 | Không | - | - | - | - | 1 | Entry Sequence is not allowed for %(company_name)s. | - |

### `_compute_bank_account_partner_id`
Decorator: `api.depends('bank_account_id', 'bank_account_id.partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_journal.py:49 | Không | - | bank_account_partner_id | - | - | - | - | - |
| 2 | hotfix_xb_account_reports_2 | Tùy chỉnh Xboss | models/account_journal.py:11 | Không | - | bank_account_partner_id | - | - | - | - | - |

### `_compute_custom_bank_id`
Decorator: `api.depends('bank_account_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_journal.py:54 | Không | - | custom_bank_id | - | - | - | - | - |
| 2 | hotfix_xb_account_reports_2 | Tùy chỉnh Xboss | models/account_journal.py:16 | Không | - | custom_bank_id | - | - | - | - | - |

### `_compute_default_account_type`
Decorator: `api.depends('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:368 | Không | - | default_account_type | - | - | - | - | - |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_journal.py:112 | Không | - | default_account_type | - | - | - | - | ghi đè chuẩn |

### `_compute_sequence_id`
Decorator: `api.depends('company_id', 'type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_move_name_sequence | Tùy chỉnh Xboss | models/account_journal.py:37 | Không | - | sequence_id | - | - | - | - | - |
| 2 | hotfix_account_move_name_sequence | Tùy chỉnh Xboss | models/account_journal.py:21 | Không | - | sequence_id | - | - | - | - | - |

### `_get_available_payment_method_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:1047 | Không | - | - | - | - | - | - | - |
| 2 | account_payment | Chuẩn Odoo | models/account_journal.py:11 | Có | 0/1 | - | - | - | - | - | - |

### `_get_bank_statements_available_import_formats`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_bank_statement_import | Tùy chỉnh Xboss | models/account_journal.py:7 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_bank_statement_import_rje | Tùy chỉnh Xboss | models/account_journal.py:7 | Có | 0/2 | - | - | - | - | - | - |

### `_get_direct_bank_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:721 | Không | - | journal.id | - | 1 | 1 | - | gọi _count_results_and_sum_amounts |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_journal_dashboard.py:301 | Không | - | journal.id | - | 1 | 1 | - | **ghi đè không super**; ghi đè chuẩn; gọi _count_results_and_sum_amounts |

### `action_new_transaction`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:884 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_journal.py:83 | Có | 1/0 | - | - | - | - | - | ghi đè chuẩn |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:833 | Có | 1/2 | - | tạo ? | - | - | - | gọi _fill_missing_values |
| 2 | account_move_name_sequence | Tùy chỉnh Xboss | models/account_journal.py:88 | Có | 1/0 | refund_sequence_id, sequence_id | tạo ? | - | - | - | ghi đè chuẩn; gọi _create_sequence |

### `open_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:840 | Không | - | default_journal_id | - | - | - | - | gọi _select_action_to_open |
| 2 | xb_account_accountant | Tùy chỉnh Xboss | models/account_journal_dashboard.py:7 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:616 | Có | 2/6 | alias_name, company_id, partner_id | - | - | 1 | You cannot modify the field %s of a journal that already has accounting entries.; The partners of the journal's company and the related bank account mismatch. | gọi _alias_prepare_alias_name,_create_secure_sequence |
| 2 | account_edi | Chuẩn Odoo | models/account_journal.py:24 | Có | 0/0 | - | - | - | - | Cannot deactivate (%s) on this journal because not all documents are synchronized | - |

### `_alias_get_creation_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:678 | Có | 0/3 | alias_defaults, alias_model_id, alias_name, company_id, journal_id, move_type | - | - | - | - | gọi _alias_prepare_alias_name |

### `_alias_prepare_alias_name`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:690 | Không | - | - | - | - | - | - | ref base.main_company |

### `_check_auto_post_draft_entries`
Decorator: `api.constrains('active')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:551 | Không | - | - | - | - | - | You can not archive a journal containing draft journal entries.  To proceed: 1/ click on the top-right button 'Journal Entries' from this journal form 2/ then filter on 'Draft' entries 3/ select them  | - |

### `_check_bank_account`
Decorator: `api.constrains('type', 'bank_account_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:460 | Không | - | - | - | - | - | The bank account of a bank journal must belong to the same company (%s).; The holder of a journal's bank account must be the company (%s). | - |

### `_check_company_consistency`
Decorator: `api.constrains('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:471 | Không | - | - | - | - | - | You can't change the company of your journal since there are some journal entries linked to it. | - |

### `_check_journal_sequence`
Decorator: `api.constrains('refund_sequence_id', 'sequence_id', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_move_name_sequence | Tùy chỉnh Xboss | models/account_journal.py:60 | Không | - | - | - | - | - | On journal '%s', the same sequence is used as Entry Sequence and Credit Note Entry Sequence. | gọi _check_journal_sequence_prefix_unique |

### `_check_journal_sequence_prefix_unique`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_move_name_sequence | Tùy chỉnh Xboss | models/account_journal.py:66 | Không | - | - | - | - | - | - | - |

### `_check_payment_method_line_ids_multiplicity`
Decorator: `api.constrains('inbound_payment_method_line_ids', 'outbound_payment_method_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:486 | Không | - | - | - | - | - | Some payment methods supposed to be unique already exists somewhere else. (%s); You can't have two payment method lines of the same payment type (%s) and with the same name (%s) on a single journal. | gọi _get_journals_payment_method_information |

### `_check_required_fields`
Decorator: `api.constrains('type', 'einvoice_item_name', 'einvoice_send_mail_option')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_journal.py:67 | Không | - | - | - | - | - | E-Invoice Item must be required for journal %s. Please input E-Invoice Item for journal %s. or Disable E-Invoice; E-Invoice Send Mail/Portal option must be required for journal %s. Please input E-Invo | - |

### `_check_type_default_account_id_type`
Decorator: `api.constrains('type', 'default_account_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:480 | Không | - | - | - | - | - | The type of the journal's default credit/debit account shouldn't be 'receivable' or 'payable'. | - |

### `_compute_account_einvoice_template_id`
Decorator: `api.depends('account_einvoice_serial_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_journal.py:82 | Không | - | account_einvoice_template_id | - | - | - | - | - |

### `_compute_account_einvoice_type_id`
Decorator: `api.depends('account_einvoice_template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_journal.py:87 | Không | - | account_einvoice_type_id | - | - | - | - | - |

### `_compute_accounting_date`
Decorator: `api.depends('company_id')`, `api.depends_context('move_date', 'has_tax')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:427 | Không | - | accounting_date | - | - | - | - | - |

### `_compute_available_payment_method_ids`
Decorator: `api.depends('outbound_payment_method_line_ids', 'inbound_payment_method_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:313 | Không | - | available_payment_method_ids | - | - | - | - | gọi _get_journals_payment_method_information |

### `_compute_code`
Decorator: `api.depends('type', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:233 | Không | - | code | - | - | - | - | gọi get_next_bank_cash_default_code |

### `_compute_compatible_edi_ids`
Decorator: `api.depends('type', 'company_id', 'company_id.account_fiscal_country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_journal.py:47 | Không | - | compatible_edi_ids | - | - | - | - | - |

### `_compute_current_statement_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:37 | Không | - | current_statement_balance, has_statement_lines | - | - | - | - | gọi _get_journal_dashboard_bank_running_balance |

### `_compute_display_alias_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:229 | Không | - | display_alias_fields | - | - | - | - | - |

### `_compute_display_name`
Decorator: `api.depends('currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:870 | Không | - | - | - | - | - | - | - |

### `_compute_edi_format_ids`
Decorator: `api.depends('type', 'company_id', 'company_id.account_fiscal_country_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_edi | Chuẩn Odoo | models/account_journal.py:55 | Không | - | edi_format_ids | - | 1 | - | - | - |

### `_compute_entries_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:168 | Không | - | entries_count | - | - | - | - | - |

### `_compute_field_readonly`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_journal.py:58 | Không | - | field_readonly | - | - | 1 | - | gọi _get_field_readonly |

### `_compute_has_sequence_holes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:163 | Không | - | has_sequence_holes | - | - | - | - | gọi _query_has_sequence_holes |

### `_compute_inbound_payment_method_line_ids`
Decorator: `api.depends('type', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:380 | Không | - | inbound_payment_method_line_ids | tạo ? | - | - | - | - |

### `_compute_inbound_payment_type_line_ids`
Decorator: `api.depends('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_journal.py:77 | Không | - | inbound_payment_type_line_ids | tạo ? | - | - | - | - |

### `_compute_last_bank_statement`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:42 | Không | - | last_statement_id | - | 1 | - | - | - |

### `_compute_outbound_payment_method_line_ids`
Decorator: `api.depends('type', 'currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:392 | Không | - | outbound_payment_method_line_ids | tạo ? | - | - | - | - |

### `_compute_outbound_payment_type_line_ids`
Decorator: `api.depends('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_journal.py:89 | Không | - | outbound_payment_type_line_ids | tạo ? | - | - | - | - |

### `_compute_payment_sequence`
Decorator: `api.depends('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:571 | Không | - | payment_sequence | - | - | - | - | - |

### `_compute_selected_payment_method_codes`
Decorator: `api.depends('outbound_payment_method_line_ids', 'inbound_payment_method_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:404 | Không | - | selected_payment_method_codes | - | - | - | - | - |

### `_compute_sinvoice_exclude_qty_unit_price`
Decorator: `api.depends('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_accounting_sinvoice | Tùy chỉnh Xboss | models/account_journal.py:20 | Không | - | sinvoice_exclude_qty_unit_price | - | - | - | - | - |

### `_compute_suspense_account_id`
Decorator: `api.depends('company_id', 'type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:414 | Không | - | suspense_account_id | - | - | - | - | - |

### `_constrains_account_control_ids`
Decorator: `api.constrains('account_control_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:445 | Không | - | - | - | 1 | - | Some journal items already exist in this journal but with other accounts than the allowed ones. | - |

### `_count_results_and_sum_amounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:654 | Không | - | - | - | - | - | - | - |

### `_create_document_from_attachment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:889 | Không | - | res_id, res_model | tạo account.move | - | - | No attachment was provided; No journal found; The journal in which to upload the invoice is not specified.  | message_post |

### `_create_secure_sequence`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:960 | Không | - | - | tạo ir.sequence | - | - | - | - |

### `_create_sequence`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_move_name_sequence | Tùy chỉnh Xboss | models/account_journal.py:117 | Không | - | - | tạo ir.sequence | - | 1 | - | gọi _prepare_sequence |

### `_default_inbound_payment_methods`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:43 | Không | - | - | - | - | - | - | ref account.account_payment_method_manual_in |

### `_default_inbound_payment_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_journal.py:70 | Không | - | - | - | - | - | - | ref xb_account.apt_receivable |

### `_default_invoice_reference_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:55 | Không | - | - | - | - | - | - | - |

### `_default_outbound_payment_methods`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:46 | Không | - | - | - | - | - | - | ref account.account_payment_method_manual_out |

### `_default_outbound_payment_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_journal.py:73 | Không | - | - | - | - | - | - | ref xb_account.apt_payable |

### `_ensure_unique_alias`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:710 | Không | - | - | - | - | - | - | - |

### `_fill_bank_cash_dashboard_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:369 | Không | - | account_balance, bank_statements_source, has_at_least_one_statement, is_sample_data, last_balance, last_statement_id, misc_class, misc_operations_balance, nb_lines_bank_account_balance, nb_lines_outst | - | 1 | 1 | - | - |

### `_fill_dashboard_data_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:342 | Không | - | - | - | - | - | - | - |

### `_fill_general_dashboard_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:571 | Không | - | number_to_check, to_check_balance | - | - | 1 | - | - |

### `_fill_missing_values`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:755 | Không | - | alias_name, code, company_id, default_account_id, loss_account_id, name, profit_account_id, refund_sequence, type | tạo account.account | - | - | Cannot generate an unused journal code. Please change the name for journal %s. | gọi _alias_prepare_alias_name,_ensure_unique_alias,_prepare_liquidity_account_vals,get_next_bank_cash_default_code |

### `_get_bank_cash_graph_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:191 | Không | - | :0, journal.id | - | 1 | 1 | - | - |

### `_get_bank_statements_available_sources`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:52 | Không | - | - | - | - | - | - | gọi __get_bank_statements_available_sources |

### `_get_default_account_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:65 | Không | - | - | - | - | - | - | - |

### `_get_draft_bills_query`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:605 | Không | - | - | - | - | - | - | - |

### `_get_einvoices_to_issue_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_journal.py:100 | Không | - | - | - | - | - | - | - |

### `_get_einvoices_to_issue_query`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_journal.py:115 | Không | - | - | - | - | - | - | gọi _get_einvoices_to_issue_domain |

### `_get_expense_to_pay_query`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/account_journal_dashboard.py:20 | Không | - | - | - | - | - | - | gọi _prepare_expense_sheet_data_domain |

### `_get_field_readonly`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_journal.py:62 | Không | - | - | - | - | - | - | - |

### `_get_journal_bank_account_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:987 | Không | - | - | - | 1 | - | - | - |

### `_get_journal_dashboard_bank_running_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:677 | Không | - | journal.id | - | 1 | - | - | - |

### `_get_journal_dashboard_data_batched`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:327 | Không | - | - | - | - | 1 | - | gọi _fill_bank_cash_dashboard_data,_fill_general_dashboard_data,_fill_sale_purchase_dashboard_data |

### `_get_journal_dashboard_outstanding_payments`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:749 | Không | - | journal.id | - | 1 | 1 | - | gọi _count_results_and_sum_amounts |

### `_get_journal_inbound_outstanding_payment_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:1027 | Không | - | - | - | - | - | - | - |

### `_get_journal_outbound_outstanding_payment_accounts`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:1037 | Không | - | - | - | - | - | - | - |

### `_get_journals_payment_method_information`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:244 | Không | - | - | - | 1 | 2 | - | - |

### `_get_json_activity_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:94 | Không | - | json_activity_data | - | 1 | - | - | gọi _transform_activity_dict |

### `_get_late_bills_query`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:614 | Không | - | - | - | - | - | - | - |

### `_get_late_payment_query`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:635 | Không | - | - | - | - | - | - | - |

### `_get_move_action_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:775 | Không | - | - | - | - | - | - | - |

### `_get_open_bills_to_pay_query`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:596 | Không | - | - | - | - | - | - | - |

### `_get_open_payments_query`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:624 | Không | - | - | - | - | - | - | - |

### `_get_sale_purchase_graph_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:255 | Không | - | journal.id | - | 1 | 1 | - | - |

### `_get_to_check_payment_query`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:646 | Không | - | - | - | - | - | - | - |

### `_graph_title_and_key`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:183 | Không | - | - | - | - | - | - | - |

### `_is_payment_method_available`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:1064 | Không | - | - | - | - | - | - | - |

### `_kanban_dashboard`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:60 | Không | - | kanban_dashboard | - | - | - | - | gọi _get_journal_dashboard_data_batched |

### `_kanban_dashboard_graph`
Decorator: `api.depends('current_statement_balance')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:66 | Không | - | kanban_dashboard_graph | - | - | - | - | - |

### `_onchange_type`
Decorator: `api.onchange('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:567 | Không | - | refund_sequence | - | - | - | - | - |

### `_onchange_type_for_alias`
Decorator: `api.onchange('type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:436 | Không | - | - | - | - | - | - | gọi _alias_prepare_alias_name |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | populate/account_journal.py:22 | Không | - | - | - | - | - | - | - |

### `_prepare_expense_sheet_data_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/account_journal_dashboard.py:10 | Không | - | - | - | - | - | - | - |

### `_prepare_sequence`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_move_name_sequence | Tùy chỉnh Xboss | models/account_journal.py:101 | Không | - | - | - | - | - | - | - |

### `_prepare_sequence_current_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_move_name_sequence | Tùy chỉnh Xboss | models/account_journal.py:125 | Không | - | number_next_actual, use_date_range | - | 1 | - | - | - |

### `_process_reference_for_sale_order`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:1069 | Không | - | - | - | - | - | - | - |

### `_query_has_sequence_holes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:130 | Không | - | - | - | 1 | 1 | - | - |

### `_select_action_to_open`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:825 | Không | - | - | - | - | - | - | - |

### `_transform_activity_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:79 | Không | - | - | - | - | - | - | - |

### `_unlink_except_linked_to_payment_provider`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_payment | Chuẩn Odoo | models/account_journal.py:17 | Không | - | - | - | - | 1 | You must first deactivate a payment provider before deleting its journal. Linked providers: %s | - |

### `action_configure_bank_journal`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:877 | Không | - | - | - | - | - | - | - |

### `action_create_new`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:787 | Không | - | - | - | - | - | - | ref account.view_move_form; mở account.move; gọi _get_move_action_context |

### `action_create_vendor_bill`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:797 | Không | - | - | tạo account.tour.upload.bill | - | 1 | - | ref account.account_tour_upload_bill; mở account.tour.upload.bill |

### `action_open_einvoice_to_issue_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_journal.py:140 | Không | - | context, domain, res_id, views | - | - | - | - | ref account.view_move_form; gọi _get_einvoices_to_issue_domain |

### `action_open_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_journal.py:7 | Không | - | - | - | - | - | - | ref xb_account_reconciliation.bank_statement_line_reconcile_view_kanban,xb_account_reconciliation.account_bank_statement_line_view_tree,xb_account_reconciliation.account_bank_statement_line_view_form_ |

### `action_open_reconcile_to_check`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_journal.py:46 | Không | - | - | - | - | - | - | ref xb_account_reconciliation.bank_statement_line_reconcile_view_kanban,xb_account_reconciliation.account_bank_statement_line_view_tree,xb_account_reconciliation.account_bank_statement_line_view_form_ |

### `action_open_transactions`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_journal.py:65 | Không | - | - | - | - | - | - | ref xb_account_reconciliation.account_bank_statement_line_view_tree,xb_account_reconciliation.account_bank_statement_line_view_form; mở account.bank.statement.line |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:586 | Có | 9/0 | - | - | - | - | Could not compute any code for the copy automatically. Please create it manually. | - |

### `create_bank_statement`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:955 | Không | - | context, views | - | - | - | - | - |

### `create_customer_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:964 | Không | - | - | - | - | - | - | gọi open_payments_action |

### `create_document_from_attachment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:935 | Không | - | res_id, view_mode, views | - | - | - | - | gọi _create_document_from_attachment |

### `create_supplier_payment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:968 | Không | - | - | - | - | - | - | gọi open_payments_action |

### `get_account_einvoice_serial`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_journal.py:91 | Không | - | - | - | - | - | - | - |

### `get_account_einvoice_type`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_journal.py:97 | Không | - | - | - | - | - | - | - |

### `get_einvoice_template`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_edi | Tùy chỉnh Xboss | models/account_journal.py:94 | Không | - | - | - | - | - | - | - |

### `get_next_bank_cash_default_code`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:730 | Không | - | - | - | - | - | - | - |

### `import_statement`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_bank_statement_import | Tùy chỉnh Xboss | models/account_journal.py:21 | Không | - | context | - | - | - | - | - |

### `open_action_with_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:895 | Không | - | - | - | - | - | - | - |

### `open_bank_difference_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:915 | Không | - | - | - | - | - | - | - |

### `open_expenses_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hr_expense | Chuẩn Odoo | models/account_journal_dashboard.py:45 | Không | - | - | - | - | - | - | gọi _prepare_expense_sheet_data_domain |

### `open_payments_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:875 | Không | - | default_is_internal_transfer, default_partner_id | - | - | - | - | - |

### `set_bank_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:855 | Không | - | bank_account_id | - | - | - | - | - |

### `show_sequence_holes`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:933 | Không | - | - | - | - | - | - | mở account.move; gọi _get_move_action_context,_query_has_sequence_holes |

### `to_check_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal_dashboard.py:816 | Không | - | - | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_journal.py:575 | Có | 2/2 | - | - | - | - | - | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| xb_account | models/account_journal.py:27 | `AccountJournalBase` | `_ensure_unique_alias` | `_ensure_unique_alias` | account.journal |
| xb_account | models/account_journal_dashboard.py:292 | `account_journal_dashboard_origin` | `_get_journal_dashboard_data_batched` | `_get_journal_dashboard_data_batched` | account.journal |
| xb_account | models/account_journal_dashboard.py:293 | `account_journal_dashboard_origin` | `_fill_bank_cash_dashboard_data` | `_fill_bank_cash_dashboard_data` | account.journal |
| xb_account | models/account_journal_dashboard.py:294 | `account_journal_dashboard_origin` | `_fill_sale_purchase_dashboard_data` | `_fill_sale_purchase_dashboard_data` | account.journal |
| xb_account | models/account_journal_dashboard.py:295 | `account_journal_dashboard_origin` | `_fill_general_dashboard_data` | `_fill_general_dashboard_data` | account.journal |
| xb_account | models/account_journal_dashboard.py:296 | `account_journal_dashboard_origin` | `_count_results_and_sum_amounts` | `_count_results_and_sum_amounts` | account.journal |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| open_account_journal_dashboard_kanban | Accounting Dashboard | kanban,form | [] | {'search_default_dashboard':1} | account |
| action_account_journal_form | Journals | tree,kanban,form | - | - | account |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_board_journal_1 | Dashboard | - | account.group_account_readonly | account |
| menu_action_account_journal_form | - | - | account.group_account_manager | account |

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
| journal_comp_rule | Journal multi-company | [('company_id', 'parent_of', company_ids)] | - | - | account |
| ir_rule_journal_bank_cash_security | Journal Bank and Cash Security | ['\|', '&', ('type', 'in', ['bank', 'cash']), ('company_id', 'in', company_ids), '&', ('type', 'not in', ['bank', 'cash']), ('company_id', 'parent_of', company_ids)] | - | - | xb_account |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_readonly` | R--- | account |
| `account.group_account_manager` | RWCD | account |
| `account.group_account_invoice` | R--- | account |
| `hr_expense.group_hr_expense_team_approver` | R--- | hr_expense |
| `base.group_user` | R--- | hr_expense |
| `group_purchase_user` | R--- | purchase |
| `group_purchase_manager` | R--- | purchase |
| `stock.group_stock_manager` | R--- | stock_account |
| `sales_team.group_sale_salesman` | R--- | sale |
| `base.group_user` | R--- | xb_account |
| `re_loan.group_loan_user` | R--- | xb_account_approval_loan |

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
| `stock.group_stock_manager` | Administrator | group_stock_user |
| `hr_expense.group_hr_expense_team_approver` | Team Approver | base.group_user |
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
| raw_sql | Cao | l10n_vn_xb_edi/models/account_journal.py:118 _fill_sale_purchase_dashboard_data | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | xb_account/models/account_journal_dashboard.py:301 _get_direct_bank_payments | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_account/models/account_journal_dashboard.py:301 _get_direct_bank_payments | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | account_move_name_sequence/models/account_journal.py:125 _prepare_sequence_current_moves | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| monkey_patch | Cao | xb_account/models/account_journal.py:27 | Gán thay hàm AccountJournalBase._ensure_unique_alias = _ensure_unique_alias: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_account/models/account_journal_dashboard.py:292 | Gán thay hàm account_journal_dashboard_origin._get_journal_dashboard_data_batched = _get_journal_dashboard_data_batched: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_account/models/account_journal_dashboard.py:293 | Gán thay hàm account_journal_dashboard_origin._fill_bank_cash_dashboard_data = _fill_bank_cash_dashboard_data: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_account/models/account_journal_dashboard.py:294 | Gán thay hàm account_journal_dashboard_origin._fill_sale_purchase_dashboard_data = _fill_sale_purchase_dashboard_data: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_account/models/account_journal_dashboard.py:295 | Gán thay hàm account_journal_dashboard_origin._fill_general_dashboard_data = _fill_general_dashboard_data: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_account/models/account_journal_dashboard.py:296 | Gán thay hàm account_journal_dashboard_origin._count_results_and_sum_amounts = _count_results_and_sum_amounts: thay toàn bộ hàm, không theo thứ tự kế thừa |
| env_ref | Trung bình | l10n_vn_xb/models/account_journal.py:8 _prepare_liquidity_account_vals | Tham chiếu cứng: l10n_vn_xb.account_account_tag_111, l10n_vn_xb.account_account_tag_112 |
| sudo | Trung bình | xb_account/models/account_journal_dashboard.py:301 _get_direct_bank_payments | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | account_move_name_sequence/models/account_journal.py:45 _check_sequence_id | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_account_move_name_sequence/models/account_journal.py:29 _check_sequence_id | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | account_move_name_sequence/models/account_journal.py:117 _create_sequence | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_account_reconciliation/models/account_journal.py:7 action_open_reconcile | Tham chiếu cứng: xb_account_reconciliation.bank_statement_line_reconcile_view_kanban, xb_account_reconciliation.account_bank_statement_line_view_tree, xb_account_reconciliation.account_bank_statement_ |
| env_ref | Trung bình | xb_account_reconciliation/models/account_journal.py:46 action_open_reconcile_to_check | Tham chiếu cứng: xb_account_reconciliation.bank_statement_line_reconcile_view_kanban, xb_account_reconciliation.account_bank_statement_line_view_tree, xb_account_reconciliation.account_bank_statement_ |
| env_ref | Trung bình | xb_account_reconciliation/models/account_journal.py:65 action_open_transactions | Tham chiếu cứng: xb_account_reconciliation.account_bank_statement_line_view_tree, xb_account_reconciliation.account_bank_statement_line_view_form |
| sudo | Trung bình | xb_account/models/account_journal.py:58 _compute_field_readonly | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_account/models/account_journal.py:70 _default_inbound_payment_type | Tham chiếu cứng: xb_account.apt_receivable |
| env_ref | Trung bình | xb_account/models/account_journal.py:73 _default_outbound_payment_type | Tham chiếu cứng: xb_account.apt_payable |
| env_ref | Trung bình | l10n_vn_xb_edi/models/account_journal.py:140 action_open_einvoice_to_issue_action | Tham chiếu cứng: account.view_move_form |
| field_not_on_view | Thấp | xb_account/models/account_journal.py:32 | Trường swift_bic_bank_code không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/account_journal.py:29 | Trường einvoice_credit_note_option không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_edi/models/account_journal.py:37 | Trường einvoice_price_unit_discount_computation không có trên view nào đã quét |
| overrides_core | Thông tin | xb_account_bank_statement_import/models/account_journal.py:12 __get_bank_statements_available_sources | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_journal.py:112 _compute_default_account_type | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_journal.py:101 _prepare_liquidity_account_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb/models/account_journal.py:8 _prepare_liquidity_account_vals | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | account_move_name_sequence/models/account_journal.py:88 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_reconciliation/models/account_journal.py:83 action_new_transaction | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | l10n_vn_xb_edi/models/account_journal.py:118 _fill_sale_purchase_dashboard_data | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_journal_dashboard.py:301 _get_direct_bank_payments | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_accountant/models/account_journal_dashboard.py:7 open_action | Ghi đè hàm chuẩn Odoo |

## Cần xác nhận kỹ thuật

- Module trong depends chưa có source (enterprise hoặc bên thứ ba), phần chuẩn của chúng mức [?]: re_loan, re_loan_account, re_loan_dossier
