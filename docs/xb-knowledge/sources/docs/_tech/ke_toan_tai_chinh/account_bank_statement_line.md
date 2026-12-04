# Hồ sơ kỹ thuật: `account.bank.statement.line`

Mô tả: Bank Statement Line  
Loại: model  
Kế thừa: `account.reconcile.abstract`  
Ủy quyền (_inherits): `account.move` qua `move_id`  
Thuộc tính: _description=Bank Statement Line, _order=internal_index desc, _check_company_auto=True

## Số liệu

- Trường: 51 (Xboss 28, chuẩn bị sửa 1)
- Hàm: 77 (ghi đè hàm chuẩn 6, ghi đè không gọi super 2)
- Nút: 10 (Xboss 10); báo cáo 0; cron 1; record rule 1
- Phát hiện: {'Cao': 5, 'Trung bình': 4, 'Thấp': 12, 'Thông tin': 9}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/account_bank_statement_line.py:13 |
| account | Chuẩn Odoo | extend | populate/account_bank_statement.py:55 |
| d_bank_connector | Tùy chỉnh Xboss | extend | models/account_bank_statement_line.py:4 |
| xb_account_reconciliation | Tùy chỉnh Xboss | extend | models/account_bank_statement_line.py:13 |
| xb_bank_currency_rate | Tùy chỉnh Xboss | extend | models/account_bank_statement.py:5 |
| hotfix_xb_account_reconciliation_1 | Tùy chỉnh Xboss | extend | models/account_bank_statement_line.py:5 |
| hotfix_xb_account_reconciliation_2 | Tùy chỉnh Xboss | extend | models/account_bank_statement_line.py:8 |
| xb_account | Tùy chỉnh Xboss | extend | models/account_bank_statement.py:78 |
| xb_account_bank_statement_import | Tùy chỉnh Xboss | extend | models/account_bank_statement_line.py:4 |
| xb_bank_statememnt_integration | Tùy chỉnh Xboss | extend | models/account_bank_statement_line.py:7 |
| xb_hr_employee_advance | Tùy chỉnh Xboss | extend | models/account_bank_statement_line.py:5 |
| xb_account_reconciliation_extract | Tùy chỉnh Xboss | extend | models/account_bank_statement_line.py:27 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Journal Entry | `move_id` | Many2one | Chuẩn Odoo | True | True | - | - | account.move | account:46 | - |
| Statement | `statement_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.bank.statement | account:52 | - |
| Auto-generated Payments | `payment_ids` | Many2many | Chuẩn Odoo | - | - | - | - | account.payment | account:58 | - |
| - | `sequence` | Integer | Chuẩn Odoo | - | - | 1 | - | - | account:65 | - |
| Partner | `partner_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.partner | account:66 | - |
| Bank Account Number | `account_number` | Char | Chuẩn Odoo | - | - | - | - | - | account:73 | - |
| - | `partner_name` | Char | Chuẩn Odoo | - | - | - | - | - | account:77 | - |
| - | `transaction_type` | Char | Chuẩn Odoo | - | - | - | - | - | account:80 | - |
| Label | `payment_ref` | Char | Chuẩn Odoo | - | - | - | - | - | account:81 | - |
| Journal Currency | `currency_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_currency_id` (lưu) | res.currency | account:82 | - |
| - | `amount` | Monetary | Chuẩn bị ghi đè | - | - | - | compute `_compute_amount` (lưu) | - | account:87 | xb_account |
| - | `running_balance` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_running_balance` | - | account:92 | - |
| Foreign Currency | `foreign_currency_id` | Many2one | Chuẩn Odoo | - | - | - | - | res.currency | account:95 | - |
| Amount in Currency | `amount_currency` | Monetary | Chuẩn Odoo | - | False | - | compute `_compute_amount_currency` (lưu) | - | account:100 | - |
| Residual Amount | `amount_residual` | Float | Chuẩn Odoo | - | - | - | compute `_compute_is_reconciled` (lưu) | - | account:110 | - |
| - | `country_code` | Char | Chuẩn Odoo | - | - | - | related `company_id.account_fiscal_country_id.code` | - | account:115 | - |
| Internal Reference | `internal_index` | Char | Chuẩn Odoo | - | - | - | compute `_compute_internal_index` (lưu) | - | account:130 | - |
| Is Reconciled | `is_reconciled` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_reconciled` (lưu) | - | account:137 | - |
| - | `statement_complete` | Boolean | Chuẩn Odoo | - | - | - | related `statement_id.is_complete` | - | account:141 | - |
| - | `statement_valid` | Boolean | Chuẩn Odoo | - | - | - | related `statement_id.is_valid` | - | account:144 | - |
| - | `statement_balance_end_real` | Monetary | Chuẩn Odoo | - | - | - | related `statement_id.balance_end_real` | - | account:147 | - |
| Statement Name | `statement_name` | Char | Chuẩn Odoo | - | - | - | related `statement_id.name` | - | account:150 | - |
| - | `transaction_details` | Json | Chuẩn Odoo | - | True | - | - | - | account:156 | - |
| Bank Connector Transaction | `d_bank_connector_transaction_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | d.bank.connector.transaction | d_bank_connector:7 | - |
| Bank Connector Account | `d_bank_connector_account_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | d.bank.connector.account | d_bank_connector:14 | - |
| - | `d_bank_connector_connection_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `d_bank_connector_account_id.connection_id` | - | d_bank_connector:22 | - |
| - | `d_bank_connector_provider_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `d_bank_connector_connection_id.provider_id` | - | d_bank_connector:28 | - |
| External Transaction ID | `d_bank_connector_external_transaction_id` | Char | Tùy chỉnh Xboss | - | True | - | - | - | d_bank_connector:34 | - |
| Is currency_id different from the currency_id | `same_currency` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_same_currency` | - | xb_account_reconciliation:17 | - |
| - | `analytic_precision` | Integer | Tùy chỉnh Xboss | - | - | lambda self: self.env['decimal.precision'].precision_get('Percentage Analytic') | - | - | xb_account_reconciliation:18 | - |
| - | `credit` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:82 | - |
| - | `debit` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account:83 | - |
| Import ID | `unique_import_id` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_bank_statement_import:8 | - |
| Khóa trùng import | `import_match_key` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_import_match_key` (lưu) | - | xb_bank_statememnt_integration:10 | - |
| Tiền ra (sao kê) | `import_debit` | Monetary | Tùy chỉnh Xboss | - | True | - | - | - | xb_bank_statememnt_integration:17 | - |
| Tiền vào (sao kê) | `import_credit` | Monetary | Tùy chỉnh Xboss | - | True | - | - | - | xb_bank_statememnt_integration:18 | - |
| Số dư dòng (sao kê) | `import_balance` | Monetary | Tùy chỉnh Xboss | - | True | - | - | - | xb_bank_statememnt_integration:19 | - |
| Extracted Invoice Number | `extract_invoice_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reconciliation_extract:30 | - |
| Extracted Contract Number | `extract_contract_number` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reconciliation_extract:31 | - |
| Extracted Payment Tranche | `extract_payment_tranche` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reconciliation_extract:32 | - |
| Extracted Project | `extract_project_name` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reconciliation_extract:33 | - |
| Extracted Amount Text | `extract_amount_text` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reconciliation_extract:34 | - |
| Best Match % | `extract_match_percent` | Float | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reconciliation_extract:35 | - |
| Extract Match Priority | `extract_priority` | Selection | Tùy chỉnh Xboss | - | - | none | - | `invoice` = Invoice Number; `full_combo` = Contract + Tranche + Project; `partial_combo` = Partial combo; `single` = Single condition; `none` = No match rule | xb_account_reconciliation_extract:36 | - |
| Extract Filter Keywords | `extract_filter_keywords` | Json | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reconciliation_extract:48 | - |
| Extract state | `extract_state` | Selection | Tùy chỉnh Xboss | - | - | no_extract_requested | - | `no_extract_requested` = No extract requested; `waiting_extraction` = Waiting extraction; `error_status` = An error occurred; `done` = Completed | xb_account_reconciliation_extract:53 | - |
| Extract status | `extract_status` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reconciliation_extract:64 | - |
| AI Import Reference | `ai_import_ref` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reconciliation_extract:65 | - |
| AI Matched | `ai_matched` | Boolean | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_reconciliation_extract:71 | - |
| AI Reconcile Model | `ai_model_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | account.reconcile.model | xb_account_reconciliation_extract:77 | - |
| AI Result | `ai_result` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_ai_result` | `processing` = AI processing; `matched` = AI matched; `below_threshold` = Below threshold; `error` = AI error | xb_account_reconciliation_extract:85 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `ai_result` | compute | ['extract_state', 'ai_model_id', 'ai_matched'] | xb_account_reconciliation_extract |
| `amount` | create_override | - | account |
| `amount` | onchange | ['amount_currency'] | xb_account_reconciliation _onchange_amount_currency |
| `amount` | compute | ['credit', 'debit'] | xb_account |
| `amount_currency` | create_override | - | account |
| `amount_currency` | compute | ['foreign_currency_id', 'date', 'amount', 'company_id'] | account |
| `amount_residual` | compute | ['journal_id', 'currency_id', 'amount', 'foreign_currency_id', 'amount_currency', 'move_id.to_check', 'move_id.line_ids.account_id', 'move_id.line_ids.amount_currency', 'move_id.line_ids.amount_residu | account |
| `analytic_precision` | field_default | lambda self: self.env['decimal.precision'].precision_get('Percentage Analytic') | xb_account_reconciliation |
| `country_code` | related | company_id.account_fiscal_country_id.code | - |
| `currency_id` | compute | ['journal_id.currency_id'] | account |
| `d_bank_connector_connection_id` | related | d_bank_connector_account_id.connection_id | - |
| `d_bank_connector_provider_id` | related | d_bank_connector_connection_id.provider_id | - |
| `date` | default_get | - | account |
| `extract_priority` | field_default | none | xb_account_reconciliation_extract |
| `extract_state` | field_default | no_extract_requested | xb_account_reconciliation_extract |
| `foreign_currency_id` | default_get | - | xb_account_reconciliation |
| `foreign_currency_id` | create_override | - | account |
| `import_match_key` | compute | ['ref'] | xb_bank_statememnt_integration |
| `internal_index` | compute | ['date', 'sequence'] | account |
| `is_reconciled` | compute | ['journal_id', 'currency_id', 'amount', 'foreign_currency_id', 'amount_currency', 'move_id.to_check', 'move_id.line_ids.account_id', 'move_id.line_ids.amount_currency', 'move_id.line_ids.amount_residu | account |
| `journal_id` | create_override | - | account |
| `journal_id` | action_context | active_id | xb_account_reconciliation account_bank_statement_line_quick_create_action |
| `journal_id` | action_context | False | xb_account action_account_bank_statement_line |
| `journal_id` | action_context | False | xb_bank_statememnt_integration action_bank_statement_line_reconcile |
| `move_type` | create_override | - | account |
| `partner_bank_id` | create_override | - | xb_account_bank_statement_import |
| `partner_id` | create_override | - | xb_account_bank_statement_import |
| `partner_id` | onchange | ['manual_account_id', 'manual_partner_id', 'manual_name', 'manual_amount', 'manual_analytic_distribution'] | xb_account_reconciliation _onchange_manual_reconcile_vals |
| `running_balance` | compute | - | account |
| `same_currency` | compute | ['currency_id', 'foreign_currency_id'] | xb_account_reconciliation |
| `sequence` | field_default | 1 | account |
| `statement_balance_end_real` | related | statement_id.balance_end_real | - |
| `statement_complete` | related | statement_id.is_complete | - |
| `statement_name` | related | statement_id.name | - |
| `statement_valid` | related | statement_id.is_valid | - |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `_onchange_amount_currency` | amount_currency | amount | xb_account_reconciliation/models/account_bank_statement_line.py:29 |
| `_onchange_manual_model_id` | manual_model_id | - | xb_account_reconciliation_extract/models/account_bank_statement_line.py:776 |
| `_onchange_add_account_move_line_id` | add_account_move_line_id | - | xb_account_reconciliation/models/account_bank_statement_line.py:62 |
| `_onchange_manual_reconcile_reference` | manual_reference, manual_delete | - | xb_account_reconciliation/models/account_bank_statement_line.py:93 |
| `_onchange_manual_reconcile_vals` | manual_account_id, manual_partner_id, manual_name, manual_amount, manual_analytic_distribution | partner_id | xb_account_reconciliation/models/account_bank_statement_line.py:144 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `currency_id` | `_compute_currency_id` | Có | journal_id.currency_id | account/models/account_bank_statement_line.py:185 |
| `amount` | `_compute_amount` | Có | credit, debit | xb_account/models/account_bank_statement.py:105 |
| `running_balance` | `_compute_running_balance` | Không | - | account/models/account_bank_statement_line.py:189 |
| `amount_currency` | `_compute_amount_currency` | Có | foreign_currency_id, date, amount, company_id | account/models/account_bank_statement_line.py:171 |
| `amount_residual` | `_compute_is_reconciled` | Có | journal_id, currency_id, amount, foreign_currency_id, amount_currency, move_id.to_check, move_id.line_ids.account_id, move_id.line_ids.amount_currency, move_id.line_ids.amount_residual_currency, move_ | account/models/account_bank_statement_line.py:291 |
| `internal_index` | `_compute_internal_index` | Có | date, sequence | account/models/account_bank_statement_line.py:263 |
| `is_reconciled` | `_compute_is_reconciled` | Có | journal_id, currency_id, amount, foreign_currency_id, amount_currency, move_id.to_check, move_id.line_ids.account_id, move_id.line_ids.amount_currency, move_id.line_ids.amount_residual_currency, move_ | account/models/account_bank_statement_line.py:291 |
| `same_currency` | `_compute_same_currency` | Không | currency_id, foreign_currency_id | xb_account_reconciliation/models/account_bank_statement_line.py:174 |
| `import_match_key` | `_compute_import_match_key` | Có | ref | xb_bank_statememnt_integration/models/account_bank_statement_line.py:27 |
| `ai_result` | `_compute_ai_result` | Không | extract_state, ai_model_id, ai_matched | xb_account_reconciliation_extract/models/account_bank_statement_line.py:97 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_amounts_currencies` | amount, amount_currency, currency_id, foreign_currency_id, journal_id | The foreign currency must be different than the journal one: %s; You can't provide an amount in foreign currency without specifying a foreign currency.; You can't provide a foreign currency without specifying an amount in 'Amount in Currency' field. | account/models/account_bank_statement_line.py:326 |
| `check_credit_debit_consistency` | credit, debit | You cannot import or input values for credit and debit amounts together.; You cannot import or input negative values for credit or debit. | xb_account/models/account_bank_statement.py:96 |
| SQL `d_bank_connector_transaction_unique` | unique(d_bank_connector_transaction_id) | A connector transaction can only create one statement line. | d_bank_connector/models/account_bank_statement_line.py:4 |
| SQL `unique_import_id` | unique (unique_import_id) | A bank account transactions can be imported only once ! | xb_account_bank_statement_import/models/account_bank_statement_line.py:4 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Revert reconciliation | `action_undo_reconciliation` | object | not is_reconciled | - | - | xb_account_reconciliation |
| Validate | `action_validate` | object | is_reconciled or not can_reconcile | - | - | xb_account_reconciliation |
| Validate | `action_validate` | object | is_reconciled or can_reconcile | - | - | xb_account_reconciliation |
| Revert reconciliation | `action_undo_reconciliation` | object | not is_reconciled | - | Are you sure that the move should be unreconciled? | xb_account_reconciliation |
| To Check | `action_to_check` | object | to_check | - | - | xb_account_reconciliation |
| Set as Checked | `action_set_as_checked` | object | not to_check | - | - | xb_account_reconciliation |
| - | `action_manual_reference_full_paid` | object | - | - | - | xb_account_reconciliation |
| Journal Entry | `action_open_account_move` | object | - | - | - | xb_account_reconciliation |
| Save | `save` | object | - | - | - | xb_account_reconciliation |
| Extract Labels | `action_send_ai_extract` | object | 1 | - | - | xb_account_reconciliation_extract |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:351 | Có | 2/3 | amount, amount_currency, foreign_currency_id, journal_id, move_type | tạo ? | - | - | - | - |
| 2 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:327 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 3 | xb_account | Tùy chỉnh Xboss | models/account_bank_statement.py:142 | Có | 0/2 | - | tạo ? | - | - | - | ghi đè chuẩn |
| 4 | xb_account_bank_statement_import | Tùy chỉnh Xboss | models/account_bank_statement_line.py:15 | Có | 0/2 | partner_bank_id, partner_id | tạo ? | - | - | - | ghi đè chuẩn |

### `_check_reconcile_lines_required_fields`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:374 | Không | - | - | - | - | - | Please fill in the required information before validating: %s | - |
| 2 | hotfix_xb_account_reconciliation_1 | Tùy chỉnh Xboss | models/account_bank_statement_line.py:8 | Không | - | - | - | - | - | Please fill in the required information before validating: %s | **ghi đè không super** |

### `_get_accounting_amounts_and_currencies`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:512 | Không | - | - | - | - | - | - | gọi _seek_for_lines |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_bank_statement.py:129 | Có | 0/3 | - | - | - | - | - | ghi đè chuẩn |

### `_is_line_changed`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:302 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_account_reconciliation_2 | Tùy chỉnh Xboss | models/account_bank_statement_line.py:11 | Có | 0/0 | - | - | - | - | - | - |

### `_onchange_manual_model_id`
Decorator: `api.onchange('manual_model_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:44 | Không | - | - | - | - | - | - | gọi _prepare_account_move_line_widget_data_by_model |
| 2 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:776 | Có | 1/0 | - | - | - | - | - | gọi _process_ai_reconciliation |

### `_prepare_move_line_vals_writeoff`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:603 | Không | - | - | - | - | - | - | gọi _get_accounting_rate |
| 2 | hotfix_xb_account_reconciliation_2 | Tùy chỉnh Xboss | models/account_bank_statement_line.py:17 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _get_accounting_rate,_get_analytic_distribution_vals |

### `action_undo_reconciliation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:437 | Không | - | line_ids, to_check | tạo ? | - | - | - | - |
| 2 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:491 | Có | 0/1 | reconcile_lines_widget_info | - | - | - | - | ghi đè chuẩn |

### `action_validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:391 | Không | - | - | - | - | - | - | gọi _check_reconcile_lines_required_fields,_reconcile_bank_statement_line |
| 2 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:455 | Có | 2/0 | - | tạo account.reconcile.extract.mismatch.wizard | - | - | - | mở account.reconcile.extract.mismatch.wizard; gọi _check_extract_mismatch |

### `default_get`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:27 | Có | 0/2 | date | - | - | - | - | - |
| 2 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:20 | Có | 0/2 | foreign_currency_id | - | - | - | - | ghi đè chuẩn |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:158 | Có | 0/1 | - | - | - | - | - | - |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_bank_statement.py:87 | Có | 0/1 | - | - | - | - | - | ghi đè chuẩn |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:402 | Có | 0/2 | - | - | - | - | - | gọi _synchronize_to_moves |
| 2 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:347 | Có | 1/2 | amount_currency, foreign_currency_id | - | - | - | - | ghi đè chuẩn |

### `_build_filter_keywords`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:226 | Không | - | - | - | - | - | - | - |

### `_build_match_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:255 | Không | - | - | - | - | - | - | - |

### `_check_amounts_currencies`
Decorator: `api.constrains('amount', 'amount_currency', 'currency_id', 'foreign_currency_id', 'journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:326 | Không | - | - | - | - | - | The foreign currency must be different than the journal one: %s; You can't provide an amount in foreign currency without specifying a foreign currency.; You can't provide a foreign currency without sp | - |

### `_check_extract_mismatch`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:435 | Không | - | - | - | - | - | - | gọi _get_selected_counterpart_labels |

### `_compute_ai_result`
Decorator: `api.depends('extract_state', 'ai_model_id', 'ai_matched')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:97 | Không | - | ai_result | - | - | - | - | - |

### `_compute_amount`
Decorator: `api.depends('credit', 'debit')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_bank_statement.py:105 | Không | - | amount | - | - | - | - | - |

### `_compute_amount_currency`
Decorator: `api.depends('foreign_currency_id', 'date', 'amount', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:171 | Không | - | amount_currency | - | - | - | - | - |

### `_compute_best_match_percent`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:282 | Không | - | - | - | - | - | - | gọi _build_match_domain |

### `_compute_currency_id`
Decorator: `api.depends('journal_id.currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:185 | Không | - | currency_id | - | - | - | - | - |

### `_compute_exchange_rate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:178 | Không | - | amount, credit, debit | - | - | - | - | - |

### `_compute_import_match_key`
Decorator: `api.depends('ref')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/account_bank_statement_line.py:27 | Không | - | import_match_key | - | - | - | - | - |

### `_compute_internal_index`
Decorator: `api.depends('date', 'sequence')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:263 | Không | - | internal_index | - | - | - | - | - |

### `_compute_is_reconciled`
Decorator: `api.depends('journal_id', 'currency_id', 'amount', 'foreign_currency_id', 'amount_currency', 'move_id.to_check', 'move_id.line_ids.account_id', 'move_id.line_ids.amount_currency', 'move_id.line_ids.amount_residual_currency', 'move_id.line_ids.currency_id', 'move_id.line_ids.matched_debit_ids', 'move_id.line_ids.matched_credit_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:291 | Không | - | amount_residual, is_reconciled | - | - | - | - | - |

### `_compute_move_exchange`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:823 | Không | - | - | tạo account.move; tạo ?; tạo ? | - | - | - | - |

### `_compute_running_balance`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:189 | Không | - | running_balance | - | 2 | - | - | - |

### `_compute_same_currency`
Decorator: `api.depends('currency_id', 'foreign_currency_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:174 | Không | - | same_currency | - | - | - | - | - |

### `_cron_auto_extract_pending`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:529 | Không | - | - | - | - | 1 | Auto extract bank statement AI is disabled manually. Please set ir.config_parameter '%s' to 1 to activate. | - |

### `_enqueue_ai_reconciliation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:495 | Không | - | ai_import_ref, ai_matched, ai_model_id, extract_state, extract_status | - | - | - | - | gọi _find_ai_model_for_line |

### `_extract_by_regex`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:124 | Không | - | contract_number, invoice_number, payment_tranche, project_name | - | - | - | - | gọi _match_invoice_number_from_text,_split_keywords |

### `_find_ai_model_for_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:474 | Không | - | - | - | - | - | - | - |

### `_find_or_create_bank_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:455 | Không | - | - | - | - | 1 | - | - |

### `_get_accounting_rate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:311 | Không | - | balance | - | - | - | - | - |

### `_get_analytic_distribution_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_account_reconciliation_2 | Tùy chỉnh Xboss | models/account_bank_statement_line.py:106 | Không | - | - | - | - | - | - | - |

### `_get_currency_context`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_currency_rate | Tùy chỉnh Xboss | models/account_bank_statement.py:8 | Không | - | - | - | - | - | - | - |

### `_get_default_amls_matching_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:469 | Không | - | - | - | - | - | - | - |

### `_get_default_journal`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:493 | Không | - | - | - | - | - | - | - |

### `_get_default_statement`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:501 | Không | - | - | - | - | - | - | gọi _get_default_journal |

### `_get_extract_source_text`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:114 | Không | - | - | - | - | - | - | - |

### `_get_move_lines_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:680 | Không | - | - | - | - | - | - | gọi _prepare_account_move_line_widget_data,_prepare_account_move_line_widget_data_by_model,_prepare_counterpart_amounts_using_st_line_rate,_retrieve_partner |

### `_get_reconcile_lines_widget_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:738 | Không | - | amount, credit, currency_id, debit | - | - | - | - | gọi _compute_exchange_rate,_seek_for_lines |

### `_get_selected_counterpart_labels`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:426 | Không | - | - | - | - | - | - | - |

### `_get_st_line_strings_for_matching`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:993 | Không | - | - | - | - | - | - | - |

### `_inverse_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_bank_statement.py:116 | Không | - | credit, debit | - | - | - | - | - |

### `_is_last_job_attempt`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:759 | Không | - | - | - | - | 1 | - | - |

### `_job_on_fail_ai_reconciliation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:766 | Không | - | extract_state, extract_status | - | - | - | - | - |

### `_job_process_ai_reconciliation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:697 | Không | - | extract_state, extract_status | - | - | - | - | gọi _is_last_job_attempt,_run_ai_reconciliation_job |

### `_match_invoice_number_from_text`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:203 | Không | - | - | - | - | - | - | - |

### `_onchange_add_account_move_line_id`
Decorator: `api.onchange('add_account_move_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:62 | Không | - | - | - | - | - | - | gọi _get_reconcile_lines_widget_data,_prepare_account_move_line_widget_data |

### `_onchange_amount_currency`
Decorator: `api.onchange('amount_currency')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:29 | Không | - | amount | - | - | - | - | - |

### `_onchange_manual_reconcile_reference`
Decorator: `api.onchange('manual_reference', 'manual_delete')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:93 | Không | - | manual_account_id, manual_amount, manual_analytic_distribution, manual_currency_id, manual_delete, manual_journal_id, manual_kind, manual_line_id, manual_move_id, manual_move_type, manual_name, manual | - | - | - | - | gọi _get_reconcile_lines_widget_data |

### `_onchange_manual_reconcile_vals`
Decorator: `api.onchange('manual_account_id', 'manual_partner_id', 'manual_name', 'manual_amount', 'manual_analytic_distribution')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:144 | Không | - | partner_id, account_id, amount, analytic_distribution, credit, debit, journal_id, kind, name | - | - | - | - | gọi _get_reconcile_lines_widget_data,_is_line_changed |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | populate/account_bank_statement.py:68 | Không | - | - | - | - | - | - | - |

### `_prepare_account_move_line_widget_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:539 | Không | - | original_amount, original_amount_unsigned | - | - | - | - | - |

### `_prepare_account_move_line_widget_data_by_model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:497 | Không | - | - | - | - | - | - | gọi _prepare_counterpart_amounts_using_st_line_rate,_retrieve_partner |

### `_prepare_counterpart_amounts_using_st_line_rate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:541 | Không | - | - | - | - | - | - | gọi _get_accounting_amounts_and_currencies |

### `_prepare_move_line_default_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:592 | Không | - | - | - | - | 2 | You can't create a new statement line without a suspense account set on the %s journal. | - |

### `_process_ai_reconciliation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:591 | Không | - | ai_matched, ai_model_id, extract_state, extract_status | - | - | - | - | gọi _get_move_lines_data,_get_reconcile_lines_widget_data,_prepare_account_move_line_widget_data,_retrieve_partner |

### `_reconcile_bank_statement_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:868 | Không | - | line_ids | tạo account.move.line; tạo account.move.line | - | - | - | gọi _compute_move_exchange,_prepare_move_line_vals_writeoff,_seek_for_lines |

### `_retrieve_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:950 | Không | - | - | - | - | - | - | - |

### `_run_ai_reconciliation_job`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:724 | Không | - | ai_model_id, extract_state, extract_status | - | - | - | - | gọi _find_ai_model_for_line,_process_ai_reconciliation |

### `_run_reconciliation_extract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:316 | Không | - | ai_matched, ai_model_id, extract_amount_text, extract_contract_number, extract_filter_keywords, extract_invoice_number, extract_match_percent, extract_payment_tranche, extract_priority, extract_projec | - | - | - | - | gọi _build_filter_keywords,_compute_best_match_percent,_extract_by_regex,_get_extract_source_text |

### `_seek_for_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:649 | Không | - | - | - | - | - | - | - |

### `_split_keywords`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:121 | Không | - | - | - | - | - | - | - |

### `_synchronize_from_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:675 | Không | - | amount, amount_currency, currency_id, foreign_currency_id, partner_id, payment_ref | - | - | - | The journal entry %s reached an invalid state regarding its related statement line. To be consistent, the journal entry must always have exactly one journal item involving the bank/cash account.; %s r | gọi write |

### `_synchronize_to_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:759 | Không | - | - | - | - | 1 | - | - |

### `action_manual_reference_full_paid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:409 | Không | - | - | - | - | - | - | gọi _get_reconcile_lines_widget_data,_prepare_account_move_line_widget_data |

### `action_new_account_bank_statement_line`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:486 | Không | - | - | - | - | - | - | - |

### `action_open_account_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:397 | Không | - | - | - | - | - | - | mở account.move |

### `action_send_ai_extract`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:311 | Không | - | - | - | - | - | - | gọi _run_reconciliation_extract |

### `action_set_as_checked`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:481 | Không | - | - | - | - | - | - | - |

### `action_to_check`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement_line.py:474 | Không | - | - | - | - | - | - | gọi action_validate |

### `check_credit_debit_consistency`
Decorator: `api.constrains('credit', 'debit')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_bank_statement.py:96 | Không | - | - | - | - | - | You cannot import or input values for credit and debit amounts together.; You cannot import or input negative values for credit or debit. | - |

### `get_extract_match_info`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement_line.py:387 | Không | - | - | - | - | - | - | gọi _build_match_domain |

### `new`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:344 | Có | 0/2 | - | - | - | - | - | - |

### `read_group`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:417 | Có | 0/4 | - | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement_line.py:409 | Có | 1/2 | - | - | - | - | - | - |


## Gán thay hàm ở cấp module (monkey patch)

| Module | File:dòng | Đích | Hàm bị thay | Hàm mới | Model xác định |
|---|---|---|---|---|---|
| hotfix_xb_account_reconciliation_1 | models/account_bank_statement_line.py:31 | `BaseAccountBankStatementLine` | `action_validate` | `action_validate` | account.bank.statement.line |
| xb_account | models/account_bank_statement.py:74 | `account_AccountBankStatementLine` | `_synchronize_to_moves` | `_synchronize_to_moves` | account.bank.statement.line |
| xb_account | models/account_bank_statement.py:75 | `account_AccountBankStatementLine` | `_seek_for_lines` | `_seek_for_lines` | account.bank.statement.line |

## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| account_bank_statement_line_quick_create_action | Add a Transaction | form | - | {'default_journal_id': active_id} | xb_account_reconciliation |
| action_account_bank_statement_line | Bank Reconciliation | kanban,tree | [('state', '!=', 'cancel')] | {'default_journal_id': False, 'search_default_not_matched': 1} | xb_account |
| action_bank_statement_line_reconcile | Đối soát sao kê ngân hàng | kanban,tree,form | [('state', '=', 'posted')] | {             'search_default_ftr_not_reconciled': True,             'default_journal_id': False,             'active_id': False,             'view_ref': 'xb_account_reconciliation.account_bank_statem | xb_bank_statememnt_integration |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_account_bank_statement_line | Đối soát sao kê ngân hàng | menu_xb_bank_statement_root | - | xb_bank_statememnt_integration |

## Báo cáo in

không có

## Cron

| id | name | interval | active | code | module |
|---|---|---|---|---|---|
| ir_cron_auto_extract_bank_statement_ai | Bank Statement: AI Extract Pending Lines (Daily 07:00 AM) | 1 days | False | model._cron_auto_extract_pending(job_count=20, domain=[], force_update=False, reconcile_model_id=False) | xb_account_reconciliation_extract |

## Hành động tự động

không có

## Server action

không có

## Mẫu email

không có

## Record rule

| id | name | domain | groups | perms | module |
|---|---|---|---|---|---|
| account_bank_statement_line_comp_rule | Account bank statement line company rule | [('company_id', 'in', company_ids)] | - | - | account |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_readonly` | R--- | account |
| `account.group_account_invoice` | R--- | account |
| `account.group_account_user` | RWCD | account |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_invoice` | Billing | base.group_user |
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `xb_account_accountant.account.group_account_invoice` | - | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hotfix_xb_account_reconciliation_1/models/account_bank_statement_line.py:8 _check_reconcile_lines_required_fields | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_account_reconciliation_2/models/account_bank_statement_line.py:17 _prepare_move_line_vals_writeoff | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| monkey_patch | Cao | hotfix_xb_account_reconciliation_1/models/account_bank_statement_line.py:31 | Gán thay hàm BaseAccountBankStatementLine.action_validate = action_validate: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_account/models/account_bank_statement.py:74 | Gán thay hàm account_AccountBankStatementLine._synchronize_to_moves = _synchronize_to_moves: thay toàn bộ hàm, không theo thứ tự kế thừa |
| monkey_patch | Cao | xb_account/models/account_bank_statement.py:75 | Gán thay hàm account_AccountBankStatementLine._seek_for_lines = _seek_for_lines: thay toàn bộ hàm, không theo thứ tự kế thừa |
| sudo | Trung bình | xb_account_reconciliation_extract/models/account_bank_statement_line.py:529 _cron_auto_extract_pending | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_reconciliation_extract/models/account_bank_statement_line.py:759 _is_last_job_attempt | Chạy quyền hệ thống (1 chỗ) |
| sensitive_button_no_group | Trung bình | xb_account_reconciliation/views/account_bank_statement_line_views.xml account_bank_statement_line_view_form_reconcile | Nút Validate (action_validate) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_account_reconciliation/views/account_bank_statement_line_views.xml account_bank_statement_line_view_form_reconcile | Nút Validate (action_validate) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_account_reconciliation/models/account_bank_statement_line.py:18 | Trường analytic_precision không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_bank_statement.py:82 | Trường credit không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account/models/account_bank_statement.py:83 | Trường debit không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_bank_statement_import/models/account_bank_statement_line.py:8 | Trường unique_import_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/account_bank_statement_line.py:10 | Trường import_match_key không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/account_bank_statement_line.py:17 | Trường import_debit không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/account_bank_statement_line.py:18 | Trường import_credit không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/account_bank_statement_line.py:19 | Trường import_balance không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation_extract/models/account_bank_statement_line.py:34 | Trường extract_amount_text không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation_extract/models/account_bank_statement_line.py:65 | Trường ai_import_ref không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation_extract/models/account_bank_statement_line.py:71 | Trường ai_matched không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_reconciliation_extract/models/account_bank_statement_line.py:77 | Trường ai_model_id không có trên view nào đã quét |
| overrides_core | Thông tin | xb_account_reconciliation/models/account_bank_statement_line.py:20 default_get | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_bank_statement.py:87 init | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_reconciliation/models/account_bank_statement_line.py:327 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_bank_statement.py:142 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_bank_statement_import/models/account_bank_statement_line.py:15 create | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_reconciliation/models/account_bank_statement_line.py:347 write | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_reconciliation/models/account_bank_statement_line.py:491 action_undo_reconciliation | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account/models/account_bank_statement.py:129 _get_accounting_amounts_and_currencies | Ghi đè hàm chuẩn Odoo |
| cron | Thông tin | xb_account_reconciliation_extract/data/ir_cron_data.xml | Cron Bank Statement: AI Extract Pending Lines (Daily 07:00 AM) (1 days) |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Validate

- Điểm vào: Validate (hàm action_validate)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_reconciliation (models/account_bank_statement_line.py:391), Tùy chỉnh Xboss, không gọi super
  2. xb_account_reconciliation_extract (models/account_bank_statement_line.py:455), Tùy chỉnh Xboss, gọi super
- Tạo bản ghi: account.reconcile.extract.mismatch.wizard
- Hàm phụ được gọi: _check_reconcile_lines_required_fields; _reconcile_bank_statement_line; _check_extract_mismatch
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Revert reconciliation

- Điểm vào: Revert reconciliation (hàm action_undo_reconciliation)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account (models/account_bank_statement_line.py:437), Chuẩn Odoo, không gọi super
  2. xb_account_reconciliation (models/account_bank_statement_line.py:491), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### To Check

- Điểm vào: To Check (hàm action_to_check)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_reconciliation (models/account_bank_statement_line.py:474), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: action_validate
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Set as Checked

- Điểm vào: Set as Checked (hàm action_set_as_checked)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_reconciliation (models/account_bank_statement_line.py:481), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Extract Labels

- Điểm vào: Extract Labels (hàm action_send_ai_extract)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_reconciliation_extract (models/account_bank_statement_line.py:311), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _run_reconciliation_extract
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Journal Entry

- Điểm vào: Journal Entry (hàm action_open_account_move)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_reconciliation (models/account_bank_statement_line.py:397), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### action_manual_reference_full_paid

- Điểm vào: action_manual_reference_full_paid (hàm action_manual_reference_full_paid)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. xb_account_reconciliation (models/account_bank_statement_line.py:409), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _get_reconcile_lines_widget_data; _prepare_account_move_line_widget_data
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account (models/account_bank_statement_line.py:351), Chuẩn Odoo, gọi super
  2. xb_account_reconciliation (models/account_bank_statement_line.py:327), Tùy chỉnh Xboss, gọi super
  3. xb_account (models/account_bank_statement.py:142), Tùy chỉnh Xboss, gọi super
  4. xb_account_bank_statement_import (models/account_bank_statement_line.py:15), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
