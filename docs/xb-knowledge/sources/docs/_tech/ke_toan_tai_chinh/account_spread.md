# Hồ sơ kỹ thuật: `account.spread`

Mô tả: Account Spread  
Loại: model  
Kế thừa: `mail.thread`, `analytic.mixin`  
Thuộc tính: _description=Account Spread, _check_company_auto=True

## Số liệu

- Trường: 33 (Xboss 33, chuẩn bị sửa 0)
- Hàm: 48 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 9 (Xboss 9); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 1, 'Thấp': 2, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account_spread_cost_revenue | Tùy chỉnh Xboss | define | models/account_spread.py:12 |
| xb_account_spread_cost_revenue | Tùy chỉnh Xboss | extend | models/account_spread.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `name` | Char | Tùy chỉnh Xboss | True | - | - | - | - | account_spread_cost_revenue:18 | - |
| Spread Template | `template_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.spread.template | account_spread_cost_revenue:19 | - |
| - | `invoice_type` | Selection | Tùy chỉnh Xboss | True | - | - | - | `out_invoice` = Customer Invoice; `in_invoice` = Vendor Bill; `out_refund` = Customer Credit Note; `in_refund` = Vendor Credit Note | account_spread_cost_revenue:20 | - |
| - | `spread_type` | Selection | Tùy chỉnh Xboss | True | - | - | compute `_compute_spread_type` | `sale` = Customer; `purchase` = Supplier | account_spread_cost_revenue:29 | - |
| Number of Repetitions | `period_number` | Integer | Tùy chỉnh Xboss | True | - | 12 | - | - | account_spread_cost_revenue:34 | - |
| - | `period_type` | Selection | Tùy chỉnh Xboss | True | - | month | - | `month` = Month; `quarter` = Quarter; `year` = Year | account_spread_cost_revenue:40 | - |
| Calculate by days | `days_calc` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | account_spread_cost_revenue:46 | - |
| - | `use_invoice_line_account` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | account_spread_cost_revenue:51 | - |
| - | `credit_account_id` | Many2one | Tùy chỉnh Xboss | True | False | - | compute `_compute_credit_account_id` (lưu) | account.account | account_spread_cost_revenue:52 | - |
| - | `debit_account_id` | Many2one | Tùy chỉnh Xboss | True | False | - | compute `_compute_debit_account_id` (lưu) | account.account | account_spread_cost_revenue:59 | - |
| - | `is_credit_account_deprecated` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_deprecated_accounts` | - | account_spread_cost_revenue:66 | - |
| - | `is_debit_account_deprecated` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_deprecated_accounts` | - | account_spread_cost_revenue:69 | - |
| - | `unspread_amount` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_amounts` | - | account_spread_cost_revenue:70 | - |
| - | `unposted_amount` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_amounts` | - | account_spread_cost_revenue:74 | - |
| - | `posted_amount` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_amounts` | - | account_spread_cost_revenue:78 | - |
| - | `total_amount` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_amounts` | - | account_spread_cost_revenue:82 | - |
| - | `all_posted` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_all_posted` (lưu) | - | account_spread_cost_revenue:86 | - |
| Spread Lines | `line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.spread.line | account_spread_cost_revenue:87 | - |
| Start Date | `spread_date` | Date | Tùy chỉnh Xboss | True | - | time.strftime('%Y-01-01') | - | - | account_spread_cost_revenue:90 | - |
| - | `journal_id` | Many2one | Tùy chỉnh Xboss | True | False | - | compute `_compute_journal_id` (lưu) | account.journal | account_spread_cost_revenue:93 | - |
| - | `suitable_journal_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | compute `_compute_suitable_journal_ids` | account.journal | account_spread_cost_revenue:103 | - |
| Invoice Lines | `invoice_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.move.line | account_spread_cost_revenue:107 | - |
| Invoice line | `invoice_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | compute `_compute_invoice_line` (lưu) | account.move.line | account_spread_cost_revenue:110 | - |
| - | `invoice_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `invoice_line_id.move_id` | - | account_spread_cost_revenue:117 | - |
| - | `estimated_amount` | Float | Tùy chỉnh Xboss | - | - | - | - | - | account_spread_cost_revenue:122 | - |
| - | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | account_spread_cost_revenue:123 | - |
| - | `currency_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company.currency_id.id | - | res.currency | account_spread_cost_revenue:126 | - |
| Auto-post lines | `move_line_auto_post` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | account_spread_cost_revenue:131 | - |
| - | `display_create_all_moves` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_create_all_moves` | - | account_spread_cost_revenue:132 | - |
| - | `display_recompute_buttons` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_recompute_buttons` | - | account_spread_cost_revenue:135 | - |
| Display Button Auto-post lines | `display_move_line_auto_post` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_display_move_line_auto_post` | - | account_spread_cost_revenue:138 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | account_spread_cost_revenue:142 | - |
| Keep Number of Lines | `keep_number_of_lines` | Boolean | Tùy chỉnh Xboss | - | False | - | compute `_compute_keep_number_of_lines` (lưu) | - | xb_account_spread_cost_revenue:7 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | account_spread_cost_revenue |
| `all_posted` | compute | ['unposted_amount'] | account_spread_cost_revenue |
| `company_id` | field_default | lambda self: self.env.company | account_spread_cost_revenue |
| `credit_account_id` | compute | ['invoice_type', 'company_id'] | account_spread_cost_revenue |
| `currency_id` | field_default | lambda self: self.env.company.currency_id.id | account_spread_cost_revenue |
| `days_calc` | field_default | - | account_spread_cost_revenue |
| `days_calc` | onchange | ['template_id'] | account_spread_cost_revenue onchange_template |
| `debit_account_id` | onchange | ['template_id'] | account_spread_cost_revenue onchange_template |
| `debit_account_id` | compute | ['invoice_type', 'company_id'] | account_spread_cost_revenue |
| `display_create_all_moves` | compute | - | account_spread_cost_revenue |
| `display_move_line_auto_post` | compute | ['company_id.force_move_auto_post'] | account_spread_cost_revenue |
| `display_recompute_buttons` | compute | - | account_spread_cost_revenue |
| `estimated_amount` | onchange | ['invoice_id'] | account_spread_cost_revenue onchange_invoice_id |
| `invoice_id` | related | invoice_line_id.move_id | - |
| `invoice_line_id` | compute | ['invoice_line_ids', 'invoice_line_ids.move_id'] | account_spread_cost_revenue |
| `invoice_type` | onchange | ['template_id'] | account_spread_cost_revenue onchange_template |
| `is_credit_account_deprecated` | compute | ['debit_account_id.deprecated', 'credit_account_id.deprecated'] | account_spread_cost_revenue |
| `is_debit_account_deprecated` | compute | ['debit_account_id.deprecated', 'credit_account_id.deprecated'] | account_spread_cost_revenue |
| `journal_id` | default_get | - | account_spread_cost_revenue |
| `journal_id` | compute | ['invoice_type', 'company_id'] | account_spread_cost_revenue |
| `keep_number_of_lines` | compute | ['template_id'] | xb_account_spread_cost_revenue |
| `move_line_auto_post` | field_default | - | account_spread_cost_revenue |
| `period_number` | field_default | 12 | account_spread_cost_revenue |
| `period_number` | onchange | ['template_id'] | account_spread_cost_revenue onchange_template |
| `period_type` | field_default | month | account_spread_cost_revenue |
| `period_type` | onchange | ['template_id'] | account_spread_cost_revenue onchange_template |
| `posted_amount` | compute | ['estimated_amount', 'currency_id', 'company_id', 'invoice_line_id.price_subtotal', 'invoice_line_id.currency_id', 'line_ids.amount', 'line_ids.move_id.state'] | account_spread_cost_revenue |
| `spread_date` | field_default | time.strftime('%Y-01-01') | account_spread_cost_revenue |
| `spread_date` | onchange | ['template_id'] | account_spread_cost_revenue onchange_template |
| `spread_type` | compute | ['invoice_type'] | account_spread_cost_revenue |
| `suitable_journal_ids` | compute | ['company_id'] | account_spread_cost_revenue |
| `total_amount` | compute | ['estimated_amount', 'currency_id', 'company_id', 'invoice_line_id.price_subtotal', 'invoice_line_id.currency_id', 'line_ids.amount', 'line_ids.move_id.state'] | account_spread_cost_revenue |
| `unposted_amount` | compute | ['estimated_amount', 'currency_id', 'company_id', 'invoice_line_id.price_subtotal', 'invoice_line_id.currency_id', 'line_ids.amount', 'line_ids.move_id.state'] | account_spread_cost_revenue |
| `unspread_amount` | compute | ['estimated_amount', 'currency_id', 'company_id', 'invoice_line_id.price_subtotal', 'invoice_line_id.currency_id', 'line_ids.amount', 'line_ids.move_id.state'] | account_spread_cost_revenue |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_invoice_id` | invoice_id | estimated_amount | account_spread_cost_revenue/models/account_spread.py:170 |
| `onchange_template` | template_id | days_calc, debit_account_id, invoice_type, period_number, period_type, spread_date | account_spread_cost_revenue/models/account_spread.py:269 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `spread_type` | `_compute_spread_type` | Không | invoice_type | account_spread_cost_revenue/models/account_spread.py:196 |
| `credit_account_id` | `_compute_credit_account_id` | Có | invoice_type, company_id | account_spread_cost_revenue/models/account_spread.py:309 |
| `debit_account_id` | `_compute_debit_account_id` | Có | invoice_type, company_id | account_spread_cost_revenue/models/account_spread.py:301 |
| `is_credit_account_deprecated` | `_compute_deprecated_accounts` | Không | debit_account_id.deprecated, credit_account_id.deprecated | account_spread_cost_revenue/models/account_spread.py:616 |
| `is_debit_account_deprecated` | `_compute_deprecated_accounts` | Không | debit_account_id.deprecated, credit_account_id.deprecated | account_spread_cost_revenue/models/account_spread.py:616 |
| `unspread_amount` | `_compute_amounts` | Không | estimated_amount, currency_id, company_id, invoice_line_id.price_subtotal, invoice_line_id.currency_id, line_ids.amount, line_ids.move_id.state | account_spread_cost_revenue/models/account_spread.py:223 |
| `unposted_amount` | `_compute_amounts` | Không | estimated_amount, currency_id, company_id, invoice_line_id.price_subtotal, invoice_line_id.currency_id, line_ids.amount, line_ids.move_id.state | account_spread_cost_revenue/models/account_spread.py:223 |
| `posted_amount` | `_compute_amounts` | Không | estimated_amount, currency_id, company_id, invoice_line_id.price_subtotal, invoice_line_id.currency_id, line_ids.amount, line_ids.move_id.state | account_spread_cost_revenue/models/account_spread.py:223 |
| `total_amount` | `_compute_amounts` | Không | estimated_amount, currency_id, company_id, invoice_line_id.price_subtotal, invoice_line_id.currency_id, line_ids.amount, line_ids.move_id.state | account_spread_cost_revenue/models/account_spread.py:223 |
| `all_posted` | `_compute_all_posted` | Có | unposted_amount | account_spread_cost_revenue/models/account_spread.py:244 |
| `journal_id` | `_compute_journal_id` | Có | invoice_type, company_id | account_spread_cost_revenue/models/account_spread.py:290 |
| `suitable_journal_ids` | `_compute_suitable_journal_ids` | Không | company_id | account_spread_cost_revenue/models/account_spread.py:190 |
| `invoice_line_id` | `_compute_invoice_line` | Có | invoice_line_ids, invoice_line_ids.move_id | account_spread_cost_revenue/models/account_spread.py:204 |
| `display_create_all_moves` | `_compute_display_create_all_moves` | Không | - | account_spread_cost_revenue/models/account_spread.py:250 |
| `display_recompute_buttons` | `_compute_display_recompute_buttons` | Không | - | account_spread_cost_revenue/models/account_spread.py:255 |
| `display_move_line_auto_post` | `_compute_display_move_line_auto_post` | Không | company_id.force_move_auto_post | account_spread_cost_revenue/models/account_spread.py:263 |
| `keep_number_of_lines` | `_compute_keep_number_of_lines` | Có | template_id | xb_account_spread_cost_revenue/models/account_spread.py:10 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_invoice_type` | invoice_id, invoice_type | The Invoice Type does not correspond to the Invoice | account_spread_cost_revenue/models/account_spread.py:317 |
| `_check_journal` | journal_id | - | account_spread_cost_revenue/models/account_spread.py:326 |
| `_check_template_invoice_type` | template_id, invoice_type | -; - | account_spread_cost_revenue/models/account_spread.py:334 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Recalculate unposted lines | `compute_spread_board` | object | not debit_account_id or not display_recompute_buttons | - | - | account_spread_cost_revenue |
| Recalculate entire spread | `action_recalculate_spread` | object | not debit_account_id or not display_recompute_buttons | account.group_account_manager | - | account_spread_cost_revenue |
| Undo spread | `action_undo_spread` | object | not line_ids | account.group_account_manager | - | account_spread_cost_revenue |
| Unlink Invoice Line | `action_unlink_invoice_line` | object | not invoice_line_id | account.group_account_manager | - | account_spread_cost_revenue |
| Posted entries | `open_posted_view` | object | - | - | - | account_spread_cost_revenue |
| Create Move | `create_move` | object | move_id | account.group_account_manager | - | account_spread_cost_revenue |
| View Move | `open_move` | object | not move_id | - | - | account_spread_cost_revenue |
| Delete Move | `unlink_move` | object | not move_id | account.group_account_manager | This will delete the move. Are you sure ? | account_spread_cost_revenue |
| Create All Moves | `create_all_moves` | object | not display_create_all_moves | - | - | account_spread_cost_revenue |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_get_number_of_periods`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:440 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:14 | Có | 2/0 | - | - | - | - | - | - |

### `_action_unlink_invoice_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:540 | Không | - | invoice_line_ids | - | - | - | - | gọi _message_post_unlink_invoice_line,write |

### `_check_invoice_type`
Decorator: `api.constrains('invoice_id', 'invoice_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:317 | Không | - | - | - | - | - | The Invoice Type does not correspond to the Invoice | - |

### `_check_journal`
Decorator: `api.constrains('journal_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:326 | Không | - | - | - | - | - | - | - |

### `_check_template_invoice_type`
Decorator: `api.constrains('template_id', 'invoice_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:334 | Không | - | - | - | - | - | -; - | - |

### `_compute_all_posted`
Decorator: `api.depends('unposted_amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:244 | Không | - | all_posted | - | - | - | - | - |

### `_compute_allocation_cutoff_day`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:144 | Không | - | spread_date | - | - | - | - | - |

### `_compute_amounts`
Decorator: `api.depends('estimated_amount', 'currency_id', 'company_id', 'invoice_line_id.price_subtotal', 'invoice_line_id.currency_id', 'line_ids.amount', 'line_ids.move_id.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:223 | Không | - | posted_amount, total_amount, unposted_amount, unspread_amount | - | - | - | - | - |

### `_compute_board_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:497 | Không | - | - | - | - | - | - | gọi _get_amount_per_day,_get_spread_start_date |

### `_compute_credit_account_id`
Decorator: `api.depends('invoice_type', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:309 | Không | - | credit_account_id | - | - | - | - | - |

### `_compute_debit_account_id`
Decorator: `api.depends('invoice_type', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:301 | Không | - | debit_account_id | - | - | - | - | - |

### `_compute_deprecated_accounts`
Decorator: `api.depends('debit_account_id.deprecated', 'credit_account_id.deprecated')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:616 | Không | - | is_credit_account_deprecated, is_debit_account_deprecated | - | - | - | - | - |

### `_compute_display_create_all_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:250 | Không | - | display_create_all_moves | - | - | - | - | - |

### `_compute_display_move_line_auto_post`
Decorator: `api.depends('company_id.force_move_auto_post')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:263 | Không | - | display_move_line_auto_post | - | - | - | - | - |

### `_compute_display_recompute_buttons`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:255 | Không | - | display_recompute_buttons | - | - | - | - | - |

### `_compute_invoice_line`
Decorator: `api.depends('invoice_line_ids', 'invoice_line_ids.move_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:204 | Không | - | invoice_line_id | - | - | - | - | - |

### `_compute_journal_id`
Decorator: `api.depends('invoice_type', 'company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:290 | Không | - | journal_id | - | - | - | - | gọi default_journal |

### `_compute_keep_number_of_lines`
Decorator: `api.depends('template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:10 | Không | - | keep_number_of_lines | - | - | - | - | - |

### `_compute_spread_board`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:387 | Không | - | line_ids | - | - | - | - | message_post; gọi _compute_board_amount,_get_last_day_of_month,_get_number_of_periods,_init_line_date,_next_line_date,write |

### `_compute_spread_type`
Decorator: `api.depends('invoice_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:196 | Không | - | spread_type | - | - | - | - | - |

### `_compute_suitable_journal_ids`
Decorator: `api.depends('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:190 | Không | - | suitable_journal_ids | - | - | - | - | - |

### `_get_amount_per_day`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:488 | Không | - | - | - | - | - | - | gọi _get_spread_end_date |

### `_get_first_day_of_month`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:446 | Không | - | - | - | - | - | - | - |

### `_get_last_day_of_month`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:450 | Không | - | - | - | - | - | - | - |

### `_get_spread_end_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:466 | Không | - | - | - | - | - | - | gọi _get_last_day_of_month |

### `_get_spread_period_duration`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:350 | Không | - | - | - | - | - | - | - |

### `_get_spread_start_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:453 | Không | - | - | - | - | - | - | gọi _get_first_day_of_month |

### `_init_line_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:359 | Không | - | - | - | - | - | - | gọi _get_spread_period_duration |

### `_inverse_invoice_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:209 | Không | - | invoice_line_ids | - | - | - | - | - |

### `_message_post_unlink_invoice_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:545 | Không | - | - | - | - | - | - | message_post |

### `_next_line_date`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:374 | Không | - | - | - | - | - | - | gọi _get_spread_period_duration |

### `_post_spread_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:606 | Không | - | - | - | - | - | - | - |

### `_reconcile_spread_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:581 | Không | - | - | - | - | - | - | - |

### `action_recalculate_spread`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:521 | Không | - | - | - | - | - | - | - |

### `action_undo_spread`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:526 | Không | - | - | - | - | - | - | - |

### `action_unlink_invoice_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:532 | Không | - | - | - | - | - | - | gọi _action_unlink_invoice_line |

### `compute_spread_board`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:514 | Không | - | - | - | - | - | - | - |

### `copy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:155 | Có | 2/1 | - | - | - | - | - | - |

### `create`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:149 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `create_all_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:602 | Không | - | - | - | - | - | - | - |

### `default_get`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:180 | Có | 0/2 | journal_id | - | - | - | - | gọi default_journal |

### `default_journal`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:175 | Không | - | - | - | - | - | - | - |

### `onchange_invoice_id`
Decorator: `api.onchange('invoice_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:170 | Không | - | estimated_amount | - | - | - | - | - |

### `onchange_template`
Decorator: `api.onchange('template_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:269 | Không | - | days_calc, debit_account_id, invoice_type, period_number, period_type, spread_date | - | - | - | - | - |

### `open_posted_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:621 | Không | - | - | - | - | - | - | - |

### `reconcile_spread_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:577 | Không | - | - | - | - | - | - | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:568 | Có | 1/0 | - | - | - | - | - | - |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account_spread_cost_revenue | Tùy chỉnh Xboss | models/account_spread.py:163 | Có | 0/2 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_account_spread_form | Spread Costs/Revenues | tree,form | - | - | account_spread_cost_revenue |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_account_spread_form | - | account.menu_finance_entries_accounting_miscellaneous | account.group_account_user,account.group_account_manager | account_spread_cost_revenue |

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
| account_spread_multi_company_rule | Account Spread multi-company | ['\|',('company_id','=',False),('company_id', 'in', company_ids)] | - | - | account_spread_cost_revenue |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_manager` | RWCD | account_spread_cost_revenue |
| `account.group_account_invoice` | R--- | account_spread_cost_revenue |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_invoice` | Billing | base.group_user |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sensitive_button_no_group | Trung bình | account_spread_cost_revenue/views/account_spread.xml view_account_spread | Nút Posted entries (open_posted_view) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | account_spread_cost_revenue/models/account_spread.py:29 | Trường spread_type không có trên view nào đã quét |
| field_not_on_view | Thấp | account_spread_cost_revenue/models/account_spread.py:107 | Trường invoice_line_ids không có trên view nào đã quét |

## Trace luồng chức năng

Do Ollama viết từ code, chưa dev duyệt. Điểm không chứng minh được mang mức [?].

### Unlink Invoice Line

- Điểm vào: Unlink Invoice Line (hàm action_unlink_invoice_line)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account_spread_cost_revenue (models/account_spread.py:532), Tùy chỉnh Xboss, không gọi super
- Hàm phụ được gọi: _action_unlink_invoice_line
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Posted entries

- Điểm vào: Posted entries (hàm open_posted_view)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account_spread_cost_revenue (models/account_spread.py:621), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Create All Moves

- Điểm vào: Create All Moves (hàm create_all_moves)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account_spread_cost_revenue (models/account_spread.py:602), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Recalculate unposted lines

- Điểm vào: Recalculate unposted lines (hàm compute_spread_board)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account_spread_cost_revenue (models/account_spread.py:514), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Undo spread

- Điểm vào: Undo spread (hàm action_undo_spread)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account_spread_cost_revenue (models/account_spread.py:526), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Recalculate entire spread

- Điểm vào: Recalculate entire spread (hàm action_recalculate_spread)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account_spread_cost_revenue (models/account_spread.py:521), Tùy chỉnh Xboss, không gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Xóa

- Điểm vào: Xóa (hàm unlink)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account_spread_cost_revenue (models/account_spread.py:568), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]

### Tạo mới

- Điểm vào: Tạo mới (hàm create)
- Chuỗi gọi theo thứ tự nạp (bản đánh số lớn chạy trước):
  1. account_spread_cost_revenue (models/account_spread.py:149), Tùy chỉnh Xboss, gọi super
- Điều kiện kích hoạt ngầm và điểm ra: chưa xác định bằng script [?]
