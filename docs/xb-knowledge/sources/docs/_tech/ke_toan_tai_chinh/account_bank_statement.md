# Hồ sơ kỹ thuật: `account.bank.statement`

Mô tả: Bank Statement  
Loại: model  
Thuộc tính: _description=Bank Statement, _order=first_line_index desc, _check_company_auto=True

## Số liệu

- Trường: 22 (Xboss 7, chuẩn bị sửa 2)
- Hàm: 20 (ghi đè hàm chuẩn 2, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 1; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 4, 'Thông tin': 2}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/account_bank_statement.py:9 |
| account | Chuẩn Odoo | extend | populate/account_bank_statement.py:14 |
| d_bank_connector | Tùy chỉnh Xboss | extend | models/account_bank_statement.py:4 |
| xb_account_reconciliation | Tùy chỉnh Xboss | extend | models/account_bank_statement.py:5 |
| xb_account_reconciliation_extract | Tùy chỉnh Xboss | extend | models/account_bank_statement.py:5 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Reference | `name` | Char | Chuẩn Odoo | - | False | - | compute `_compute_name` (lưu) | - | account:15 | - |
| External Reference | `reference` | Char | Chuẩn Odoo | - | - | - | - | - | account:23 | - |
| - | `date` | Date | Chuẩn Odoo | - | - | - | compute `_compute_date_index` (lưu) | - | account:28 | - |
| - | `first_line_index` | Char | Chuẩn Odoo | - | - | - | compute `_compute_date_index` (lưu) | account.bank.statement.line | account:36 | - |
| Starting Balance | `balance_start` | Monetary | Chuẩn bị ghi đè | - | False | - | compute `_compute_balance_start` (lưu) | - | account:41 | xb_account_reconciliation |
| Computed Balance | `balance_end` | Monetary | Chuẩn Odoo | - | - | - | compute `_compute_balance_end` (lưu) | - | account:47 | - |
| Ending Balance | `balance_end_real` | Monetary | Chuẩn bị ghi đè | - | False | - | compute `_compute_balance_end_real` (lưu) | - | account:52 | xb_account_reconciliation |
| - | `company_id` | Many2one | Chuẩn Odoo | - | - | - | related `journal_id.company_id` | res.company | account:57 | - |
| - | `currency_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_currency_id` | res.currency | account:62 | - |
| - | `journal_id` | Many2one | Chuẩn Odoo | - | - | - | compute `_compute_journal_id` (lưu) | account.journal | account:67 | - |
| Statement lines | `line_ids` | One2many | Chuẩn Odoo | True | - | - | - | account.bank.statement.line | account:73 | - |
| - | `is_complete` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_complete` (lưu) | - | account:82 | - |
| - | `is_valid` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_is_valid` | - | account:92 | - |
| - | `problem_description` | Text | Chuẩn Odoo | - | - | - | compute `_compute_problem_description` | - | account:97 | - |
| Attachments | `attachment_ids` | Many2many | Chuẩn Odoo | - | - | - | - | ir.attachment | account:101 | - |
| Bank Connector Account | `d_bank_connector_account_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | d.bank.connector.account | d_bank_connector:7 | - |
| Bank Connector Checkpoint Date | `d_bank_connector_checkpoint_date` | Date | Tùy chỉnh Xboss | - | True | - | - | - | d_bank_connector:14 | - |
| - | `d_bank_connector_connection_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `d_bank_connector_account_id.connection_id` | - | d_bank_connector:20 | - |
| - | `d_bank_connector_provider_id` | Many2one | Tùy chỉnh Xboss | - | True | - | related `d_bank_connector_connection_id.provider_id` | - | d_bank_connector:26 | - |
| Waiting for AI | `ai_waiting_lines` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_ai_progress` | - | xb_account_reconciliation_extract:8 | - |
| AI Progress (%) | `ai_progress` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_ai_progress` | - | xb_account_reconciliation_extract:13 | - |
| AI Progress Status | `ai_progress_status` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_ai_progress` | - | xb_account_reconciliation_extract:18 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `ai_progress` | compute | ['line_ids.extract_state', 'line_ids.ai_import_ref'] | xb_account_reconciliation_extract |
| `ai_progress_status` | compute | ['line_ids.extract_state', 'line_ids.ai_import_ref'] | xb_account_reconciliation_extract |
| `ai_waiting_lines` | compute | ['line_ids.extract_state', 'line_ids.ai_import_ref'] | xb_account_reconciliation_extract |
| `balance_end` | compute | ['balance_start', 'line_ids.amount', 'line_ids.state'] | account |
| `balance_end_real` | compute | ['balance_start'] | account |
| `balance_start` | compute | ['create_date'] | xb_account_reconciliation |
| `company_id` | related | journal_id.company_id | - |
| `currency_id` | compute | ['journal_id'] | account |
| `d_bank_connector_connection_id` | related | d_bank_connector_account_id.connection_id | - |
| `d_bank_connector_provider_id` | related | d_bank_connector_connection_id.provider_id | - |
| `date` | compute | ['line_ids.internal_index', 'line_ids.state'] | account |
| `first_line_index` | compute | ['line_ids.internal_index', 'line_ids.state'] | account |
| `is_complete` | compute | ['balance_end', 'balance_end_real', 'line_ids.amount', 'line_ids.state'] | account |
| `is_valid` | compute | ['balance_end', 'balance_end_real'] | account |
| `journal_id` | compute | ['line_ids.journal_id'] | account |
| `line_ids` | default_get | - | account |
| `name` | compute | ['create_date'] | account |
| `problem_description` | compute | ['is_valid', 'is_complete', 'is_valid', 'is_complete'] | xb_account_reconciliation |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | create_date | account/models/account_bank_statement.py:118 |
| `date` | `_compute_date_index` | Có | line_ids.internal_index, line_ids.state | account/models/account_bank_statement.py:123 |
| `first_line_index` | `_compute_date_index` | Có | line_ids.internal_index, line_ids.state | account/models/account_bank_statement.py:123 |
| `balance_start` | `_compute_balance_start` | Có | create_date | xb_account_reconciliation/models/account_bank_statement.py:12 |
| `balance_end` | `_compute_balance_end` | Có | balance_start, line_ids.amount, line_ids.state | account/models/account_bank_statement.py:160 |
| `balance_end_real` | `_compute_balance_end_real` | Có | balance_start | account/models/account_bank_statement.py:166 |
| `currency_id` | `_compute_currency_id` | Không | journal_id | account/models/account_bank_statement.py:171 |
| `journal_id` | `_compute_journal_id` | Có | line_ids.journal_id | account/models/account_bank_statement.py:176 |
| `is_complete` | `_compute_is_complete` | Có | balance_end, balance_end_real, line_ids.amount, line_ids.state | account/models/account_bank_statement.py:181 |
| `is_valid` | `_compute_is_valid` | Không | balance_end, balance_end_real | account/models/account_bank_statement.py:187 |
| `problem_description` | `_compute_problem_description` | Không | is_valid, is_complete, is_valid, is_complete | xb_account_reconciliation/models/account_bank_statement.py:33 |
| `ai_waiting_lines` | `_compute_ai_progress` | Không | line_ids.extract_state, line_ids.ai_import_ref | xb_account_reconciliation_extract/models/account_bank_statement.py:25 |
| `ai_progress` | `_compute_ai_progress` | Không | line_ids.extract_state, line_ids.ai_import_ref | xb_account_reconciliation_extract/models/account_bank_statement.py:25 |
| `ai_progress_status` | `_compute_ai_progress` | Không | line_ids.extract_state, line_ids.ai_import_ref | xb_account_reconciliation_extract/models/account_bank_statement.py:25 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| SQL `d_bank_connector_account_date_unique` | unique(d_bank_connector_account_id, d_bank_connector_checkpoint_date) | A connector account can only have one statement checkpoint per date. | d_bank_connector/models/account_bank_statement.py:4 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_balance_start`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:131 | Không | - | balance_start | - | - | - | - | - |
| 2 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement.py:12 | Có | 2/1 | balance_start | - | - | - | - | ghi đè chuẩn |

### `_compute_problem_description`
Decorator: `api.depends('is_valid', 'is_complete')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:200 | Không | - | problem_description | - | - | - | - | - |
| 2 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_bank_statement.py:33 | Có | 0/1 | problem_description | - | - | - | - | ghi đè chuẩn |

### `_check_attachments`
Decorator: `contextmanager`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:331 | Không | - | res_id, res_model | - | - | - | - | - |

### `_compute_ai_progress`
Decorator: `api.depends('line_ids.extract_state', 'line_ids.ai_import_ref')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_bank_statement.py:25 | Không | - | ai_progress, ai_progress_status, ai_waiting_lines | - | - | - | - | - |

### `_compute_balance_end`
Decorator: `api.depends('balance_start', 'line_ids.amount', 'line_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:160 | Không | - | balance_end | - | - | - | - | - |

### `_compute_balance_end_real`
Decorator: `api.depends('balance_start')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:166 | Không | - | balance_end_real | - | - | - | - | - |

### `_compute_currency_id`
Decorator: `api.depends('journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:171 | Không | - | currency_id | - | - | - | - | - |

### `_compute_date_index`
Decorator: `api.depends('line_ids.internal_index', 'line_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:123 | Không | - | date, first_line_index | - | - | - | - | - |

### `_compute_is_complete`
Decorator: `api.depends('balance_end', 'balance_end_real', 'line_ids.amount', 'line_ids.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:181 | Không | - | is_complete | - | - | - | - | - |

### `_compute_is_valid`
Decorator: `api.depends('balance_end', 'balance_end_real')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:187 | Không | - | is_valid | - | - | - | - | gọi _get_invalid_statement_ids,_get_statement_validity |

### `_compute_journal_id`
Decorator: `api.depends('line_ids.journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:176 | Không | - | journal_id | - | - | - | - | - |

### `_compute_name`
Decorator: `api.depends('create_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:118 | Không | - | name | - | - | - | - | - |

### `_get_invalid_statement_ids`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:233 | Không | - | - | - | 1 | - | - | - |

### `_get_statement_validity`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:220 | Không | - | - | - | - | - | - | - |

### `_populate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | populate/account_bank_statement.py:20 | Không | - | - | tạo account.bank.statement | - | - | - | - |

### `_search_is_valid`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:209 | Không | - | - | - | - | - | Operation not supported | gọi _get_invalid_statement_ids |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:351 | Có | 1/1 | - | tạo ? | - | - | - | gọi _check_attachments |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:273 | Có | 0/8 | line_ids | - | - | - | A statement should only contain lines from the same journal.; Unable to create a statement due to missing transactions. You may want to reorder the transactions before proceeding. | - |

### `init`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:106 | Có | 0/1 | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_bank_statement.py:357 | Có | 2/1 | - | - | - | - | - | gọi _check_attachments |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_bank_statement_tree | Bank Statements | tree,pivot,graph | ['\|', ('journal_id', '=', False), ('journal_id.type', '=', 'bank')] | {'journal_type':'bank'} | account |
| action_view_bank_statement_tree | Cash Registers | tree,pivot,graph | ['\|', ('journal_id', '=', False), ('journal_id.type', '=', 'cash')] | {'journal_type':'cash'} | account |

## Menu

không có

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_account_statement | Statement | qweb-pdf | account.report_statement | account.paperformat_euro_bank_statement | account |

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
| account_bank_statement_comp_rule | Account bank statement company rule | [('company_id', 'in', company_ids + [False])] | - | - | account |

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
| field_not_on_view | Thấp | d_bank_connector/models/account_bank_statement.py:7 | Trường d_bank_connector_account_id không có trên view nào đã quét |
| field_not_on_view | Thấp | d_bank_connector/models/account_bank_statement.py:14 | Trường d_bank_connector_checkpoint_date không có trên view nào đã quét |
| field_not_on_view | Thấp | d_bank_connector/models/account_bank_statement.py:20 | Trường d_bank_connector_connection_id không có trên view nào đã quét |
| field_not_on_view | Thấp | d_bank_connector/models/account_bank_statement.py:26 | Trường d_bank_connector_provider_id không có trên view nào đã quét |
| overrides_core | Thông tin | xb_account_reconciliation/models/account_bank_statement.py:12 _compute_balance_start | Ghi đè hàm chuẩn Odoo |
| overrides_core | Thông tin | xb_account_reconciliation/models/account_bank_statement.py:33 _compute_problem_description | Ghi đè hàm chuẩn Odoo |
