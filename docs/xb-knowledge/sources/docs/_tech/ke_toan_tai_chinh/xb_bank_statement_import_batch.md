# Hồ sơ kỹ thuật: `xb.bank.statement.import.batch`

Mô tả: Lô import sao kê ngân hàng  
Loại: model  
Thuộc tính: _description=Lô import sao kê ngân hàng, _order=create_date desc

## Số liệu

- Trường: 30 (Xboss 30, chuẩn bị sửa 0)
- Hàm: 15 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 5 (Xboss 5); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 0, 'Trung bình': 0, 'Thấp': 8, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_bank_statememnt_integration | Tùy chỉnh Xboss | define | models/bank_statement_import_batch.py:9 |
| xb_account_reconciliation_extract | Tùy chỉnh Xboss | extend | models/xb_bank_statement_import_batch.py:6 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | xb_bank_statememnt_integration:14 | - |
| - | `format_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | xb.bank.statement.format | xb_bank_statememnt_integration:15 | - |
| Bank Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.journal | xb_bank_statememnt_integration:16 | - |
| Account No | `account_number` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_account_number` | - | xb_bank_statememnt_integration:22 | - |
| Account No(s) | `account_numbers` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_account_numbers` | - | xb_bank_statememnt_integration:23 | - |
| Bank Journal(s) | `journal_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_journal_ids` | account.journal | xb_bank_statememnt_integration:24 | - |
| - | `journal_names` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_journal_names` | - | xb_bank_statememnt_integration:25 | - |
| - | `connector_id` | Many2one | Tùy chỉnh Xboss | - | True | - | - | xb.bank.gateway.connector | xb_bank_statememnt_integration:26 | - |
| - | `source_channel` | Selection | Tùy chỉnh Xboss | True | - | file | - | `file` = File Excel; `webhook` = Webhook; `api_pull` = API pull | xb_bank_statememnt_integration:27 | - |
| - | `filename` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:36 | - |
| - | `state` | Selection | Tùy chỉnh Xboss | True | - | draft | - | `draft` = Nháp; `preview` = Đã preview; `imported` = Đã import; `error` = Lỗi | xb_bank_statememnt_integration:37 | - |
| - | `opening_balance` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:47 | - |
| - | `closing_balance` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:48 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_currency_id` (lưu) | res.currency | xb_bank_statememnt_integration:49 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_company_id` (lưu) | res.company | xb_bank_statememnt_integration:54 | - |
| Line Count | `line_count` | Integer | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:59 | - |
| Import Mode | `account_mode` | Selection | Tùy chỉnh Xboss | True | - | single | - | `single` = Single Bank Account; `multi` = Multiple Bank Accounts | xb_bank_statememnt_integration:63 | - |
| Statement | `statement_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | account.bank.statement | xb_bank_statememnt_integration:69 | - |
| Statement Lines | `statement_line_ids` | Many2many | Tùy chỉnh Xboss | - | True | - | - | account.bank.statement.line | xb_bank_statememnt_integration:75 | - |
| - | `statement_id` | Many2one | Tùy chỉnh Xboss | - | True | - | compute `_compute_statement_id` | account.bank.statement | xb_bank_statememnt_integration:81 | - |
| - | `error_message` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:84 | - |
| - | `metadata_json` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:85 | - |
| File sao kê gốc | `source_file_data` | Binary | Tùy chỉnh Xboss | - | True | - | - | - | xb_bank_statememnt_integration:86 | - |
| - | `source_file_sha256` | Char | Tùy chỉnh Xboss | - | True | - | - | - | xb_bank_statememnt_integration:87 | - |
| Cảnh báo | `warning_message` | Text | Tùy chỉnh Xboss | - | - | - | compute `_compute_warning_message` | - | xb_bank_statememnt_integration:88 | - |
| From Date | `period_from` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:92 | - |
| To Date | `period_to` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_bank_statememnt_integration:93 | - |
| - | `line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | xb.bank.statement.import.line | xb_bank_statememnt_integration:94 | - |
| AI Reconciliation | `ai_state` | Selection | Tùy chỉnh Xboss | - | - | - | compute `_compute_ai_state` | `queued` = Sent to AI; `running` = AI reconciling; `done` = AI done; `done_error` = AI done (with errors) | xb_account_reconciliation_extract:10 | - |
| - | `ai_error_line_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_ai_state` | - | xb_account_reconciliation_extract:21 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `account_mode` | field_default | single | xb_bank_statememnt_integration |
| `account_number` | compute | ['line_ids.account_number', 'journal_id.bank_account_id.acc_number'] | xb_bank_statememnt_integration |
| `account_numbers` | compute | ['line_ids.account_number', 'journal_id.bank_account_id.acc_number'] | xb_bank_statememnt_integration |
| `ai_error_line_count` | compute | ['statement_line_ids.extract_state', 'statement_line_ids.ai_model_id', 'statement_line_ids.is_reconciled'] | xb_account_reconciliation_extract |
| `ai_state` | compute | ['statement_line_ids.extract_state', 'statement_line_ids.ai_model_id', 'statement_line_ids.is_reconciled'] | xb_account_reconciliation_extract |
| `company_id` | compute | ['journal_id', 'journal_id.company_id'] | xb_bank_statememnt_integration |
| `currency_id` | compute | ['journal_id', 'journal_id.currency_id', 'journal_id.company_id'] | xb_bank_statememnt_integration |
| `journal_ids` | compute | ['line_ids.account_number', 'journal_id'] | xb_bank_statememnt_integration |
| `journal_names` | compute | ['journal_ids.name'] | xb_bank_statememnt_integration |
| `source_channel` | field_default | file | xb_bank_statememnt_integration |
| `state` | field_default | draft | xb_bank_statememnt_integration |
| `statement_id` | compute | ['statement_ids'] | xb_bank_statememnt_integration |
| `warning_message` | compute | ['metadata_json'] | xb_bank_statememnt_integration |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `account_number` | `_compute_account_number` | Không | line_ids.account_number, journal_id.bank_account_id.acc_number | xb_bank_statememnt_integration/models/bank_statement_import_batch.py:112 |
| `account_numbers` | `_compute_account_numbers` | Không | line_ids.account_number, journal_id.bank_account_id.acc_number | xb_bank_statememnt_integration/models/bank_statement_import_batch.py:123 |
| `journal_ids` | `_compute_journal_ids` | Không | line_ids.account_number, journal_id | xb_bank_statememnt_integration/models/bank_statement_import_batch.py:130 |
| `journal_names` | `_compute_journal_names` | Không | journal_ids.name | xb_bank_statememnt_integration/models/bank_statement_import_batch.py:143 |
| `currency_id` | `_compute_currency_id` | Có | journal_id, journal_id.currency_id, journal_id.company_id | xb_bank_statememnt_integration/models/bank_statement_import_batch.py:182 |
| `company_id` | `_compute_company_id` | Có | journal_id, journal_id.company_id | xb_bank_statememnt_integration/models/bank_statement_import_batch.py:192 |
| `statement_id` | `_compute_statement_id` | Không | statement_ids | xb_bank_statememnt_integration/models/bank_statement_import_batch.py:107 |
| `warning_message` | `_compute_warning_message` | Không | metadata_json | xb_bank_statememnt_integration/models/bank_statement_import_batch.py:97 |
| `ai_state` | `_compute_ai_state` | Không | statement_line_ids.extract_state, statement_line_ids.ai_model_id, statement_line_ids.is_reconciled | xb_account_reconciliation_extract/models/xb_bank_statement_import_batch.py:28 |
| `ai_error_line_count` | `_compute_ai_state` | Không | statement_line_ids.extract_state, statement_line_ids.ai_model_id, statement_line_ids.is_reconciled | xb_account_reconciliation_extract/models/xb_bank_statement_import_batch.py:28 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Đối soát công nợ | `action_open_reconciliation` | object | state != 'imported' | - | - | xb_bank_statememnt_integration |
| - | `action_open_statement` | object | not statement_ids | - | - | xb_bank_statememnt_integration |
| - | `action_open_journals` | object | account_mode != 'multi' or not journal_ids | - | - | xb_bank_statememnt_integration |
| Re-run AI on errors | `action_ai_rerun_errors` | object | not ai_error_line_count or ai_state in ('queued', 'running') | xb_account_reconciliation_extract.group_re_reconcile_ai | - | xb_account_reconciliation_extract |
| Re-run AI on all | `action_ai_rerun_all` | object | state != 'imported' or ai_state in ('queued', 'running') | xb_account_reconciliation_extract.group_re_reconcile_ai | Re-run the AI on every unreconciled line of this import? The current AI suggestions will be replaced. | xb_account_reconciliation_extract |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_ai_rerun`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/xb_bank_statement_import_batch.py:54 | Không | - | - | - | - | - | You are not allowed to re-run the AI reconciliation.; The AI is still reconciling these imports, wait until it is done: %s; There is no unreconciled line to re-run the AI on.; No AI Reconcile Model ma | - |

### `_compute_account_number`
Decorator: `api.depends('line_ids.account_number', 'journal_id.bank_account_id.acc_number')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_statement_import_batch.py:112 | Không | - | account_number | - | - | - | - | - |

### `_compute_account_numbers`
Decorator: `api.depends('line_ids.account_number', 'journal_id.bank_account_id.acc_number')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_statement_import_batch.py:123 | Không | - | account_numbers | - | - | - | - | - |

### `_compute_ai_state`
Decorator: `api.depends('statement_line_ids.extract_state', 'statement_line_ids.ai_model_id', 'statement_line_ids.is_reconciled')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/xb_bank_statement_import_batch.py:28 | Không | - | ai_error_line_count, ai_state | - | - | - | - | - |

### `_compute_company_id`
Decorator: `api.depends('journal_id', 'journal_id.company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_statement_import_batch.py:192 | Không | - | company_id | - | - | - | - | - |

### `_compute_currency_id`
Decorator: `api.depends('journal_id', 'journal_id.currency_id', 'journal_id.company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_statement_import_batch.py:182 | Không | - | currency_id | - | - | - | - | - |

### `_compute_journal_ids`
Decorator: `api.depends('line_ids.account_number', 'journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_statement_import_batch.py:130 | Không | - | journal_ids | - | - | - | - | - |

### `_compute_journal_names`
Decorator: `api.depends('journal_ids.name')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_statement_import_batch.py:143 | Không | - | journal_names | - | - | - | - | - |

### `_compute_statement_id`
Decorator: `api.depends('statement_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_statement_import_batch.py:107 | Không | - | statement_id | - | - | - | - | - |

### `_compute_warning_message`
Decorator: `api.depends('metadata_json')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_statement_import_batch.py:97 | Không | - | warning_message | - | - | - | - | - |

### `action_ai_rerun_all`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/xb_bank_statement_import_batch.py:50 | Không | - | - | - | - | - | - | gọi _ai_rerun |

### `action_ai_rerun_errors`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/xb_bank_statement_import_batch.py:46 | Không | - | - | - | - | - | - | gọi _ai_rerun |

### `action_open_journals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_statement_import_batch.py:162 | Không | - | - | - | - | - | - | - |

### `action_open_reconciliation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_statement_import_batch.py:174 | Không | - | - | - | - | - | - | - |

### `action_open_statement`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_bank_statememnt_integration | Tùy chỉnh Xboss | models/bank_statement_import_batch.py:148 | Không | - | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_xb_bank_statement_import_batch | Lịch sử import sao kê | tree,form | - | - | xb_bank_statememnt_integration |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_xb_bank_statement_history | Lịch sử import | menu_xb_bank_statement_root | - | xb_bank_statememnt_integration |

## Báo cáo in

không có

## Cron

không có

## Hành động tự động

không có

## Server action

| id | name | state | binding | module |
|---|---|---|---|---|
| action_server_batch_ai_rerun_errors | Re-run AI on errors | code | xb_bank_statememnt_integration.model_xb_bank_statement_import_batch | xb_account_reconciliation_extract |
| action_server_batch_ai_rerun_all | Re-run AI on all | code | xb_bank_statememnt_integration.model_xb_bank_statement_import_batch | xb_account_reconciliation_extract |

## Mẫu email

không có

## Record rule

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_invoice` | RWC- | xb_bank_statememnt_integration |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_invoice` | Billing | base.group_user |
| `xb_account_accountant.account.group_account_invoice` | - | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_batch.py:25 | Trường journal_names không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_batch.py:26 | Trường connector_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_batch.py:27 | Trường source_channel không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_batch.py:49 | Trường currency_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_batch.py:54 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_batch.py:75 | Trường statement_line_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_batch.py:84 | Trường error_message không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_bank_statememnt_integration/models/bank_statement_import_batch.py:87 | Trường source_file_sha256 không có trên view nào đã quét |
