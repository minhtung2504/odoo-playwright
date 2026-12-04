# Hồ sơ kỹ thuật: `account.business.offset`

Mô tả: Business Offset  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`  
Thuộc tính: _description=Business Offset, _order=accounting_date desc, id desc, _check_company_auto=True

## Số liệu

- Trường: 35 (Xboss 35, chuẩn bị sửa 0)
- Hàm: 55 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 7 (Xboss 7); báo cáo 1; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 5, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_business_offset | Tùy chỉnh Xboss | define | models/account_business_offset.py:8 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Number | `name` | Char | Tùy chỉnh Xboss | True | True | / | - | - | xb_account_business_offset:15 | - |
| Priority | `priority` | Selection | Tùy chỉnh Xboss | - | - | 0 | - | `0` = Low; `1` = Medium; `2` = High; `3` = Very High | xb_account_business_offset:16 | - |
| Type | `offset_type_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self._default_offset_type_id() | - | account.business.offset.type | xb_account_business_offset:20 | - |
| Offset Accounting Type | `offset_type` | Selection | Tùy chỉnh Xboss | - | True | - | related `offset_type_id.offset_type` | - | xb_account_business_offset:25 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | - | - | draft | - | `draft` = Draft; `submit` = Submit; `posted` = Posted; `cancel` = Cancel | xb_account_business_offset:26 | - |
| Journal | `journal_id` | Many2one | Tùy chỉnh Xboss | True | False | - | compute `_compute_offset_type_settings` (lưu) | account.journal | xb_account_business_offset:33 | - |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | True | False | - | compute `_compute_partner_id` (lưu) | res.partner | xb_account_business_offset:36 | - |
| Credit Partner | `credit_partner_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_credit_partner_id` (lưu) | res.partner | xb_account_business_offset:38 | - |
| Debit Account | `debit_account_id` | Many2one | Tùy chỉnh Xboss | True | False | - | compute `_compute_offset_type_settings` (lưu) | account.account | xb_account_business_offset:41 | - |
| Credit Account | `credit_account_id` | Many2one | Tùy chỉnh Xboss | True | False | - | compute `_compute_offset_type_settings` (lưu) | account.account | xb_account_business_offset:44 | - |
| Offset Amount | `amount` | Monetary | Tùy chỉnh Xboss | True | - | - | - | - | xb_account_business_offset:47 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company.currency_id | - | res.currency | xb_account_business_offset:48 | - |
| Date | `accounting_date` | Date | Tùy chỉnh Xboss | True | - | fields.Date.context_today | - | - | xb_account_business_offset:49 | - |
| Description | `description` | Text | Tùy chỉnh Xboss | - | False | - | - | - | xb_account_business_offset:50 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | - | lambda self: self.env.company | - | res.company | xb_account_business_offset:51 | - |
| Journal Entries | `move_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.move | xb_account_business_offset:52 | - |
| - | `move_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_move_stats` | - | xb_account_business_offset:53 | - |
| - | `debit_entry_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_move_stats` | - | xb_account_business_offset:54 | - |
| - | `credit_entry_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_move_stats` | - | xb_account_business_offset:55 | - |
| Is Submitted | `is_submitted` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_business_offset:57 | - |
| Debit Reconciliation | `debit_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.business.offset.line | xb_account_business_offset:59 | - |
| Employee | `employee_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | hr.employee | xb_account_business_offset:61 | - |
| Credit Reconciliation | `credit_line_ids` | One2many | Tùy chỉnh Xboss | - | - | - | - | account.business.offset.line | xb_account_business_offset:62 | - |
| Debit Allocated | `debit_allocated_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_allocated_totals` | - | xb_account_business_offset:64 | - |
| Credit Allocated | `credit_allocated_total` | Monetary | Tùy chỉnh Xboss | - | - | - | compute `_compute_allocated_totals` | - | xb_account_business_offset:65 | - |
| - | `debit_outstanding_widget` | Binary | Tùy chỉnh Xboss | - | - | - | compute `_compute_debit_outstanding_widget` | - | xb_account_business_offset:68 | - |
| - | `credit_outstanding_widget` | Binary | Tùy chỉnh Xboss | - | - | - | compute `_compute_credit_outstanding_widget` | - | xb_account_business_offset:69 | - |
| - | `debit_payments_widget` | Binary | Tùy chỉnh Xboss | - | - | - | compute `_compute_debit_payments_widget` | - | xb_account_business_offset:70 | - |
| - | `credit_payments_widget` | Binary | Tùy chỉnh Xboss | - | - | - | compute `_compute_credit_payments_widget` | - | xb_account_business_offset:71 | - |
| - | `has_debit_outstanding` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_debit_outstanding_widget` | - | xb_account_business_offset:72 | - |
| - | `has_credit_outstanding` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_credit_outstanding_widget` | - | xb_account_business_offset:73 | - |
| - | `debit_reconcile_label` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_reconcile_label` | - | xb_account_business_offset:74 | - |
| - | `credit_reconcile_label` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_reconcile_label` | - | xb_account_business_offset:75 | - |
| Amount To Reconcile | `debit_amount_to_reconcile` | Monetary | Tùy chỉnh Xboss | - | True | - | related `amount` | - | xb_account_business_offset:76 | - |
| Amount To Reconcile | `credit_amount_to_reconcile` | Monetary | Tùy chỉnh Xboss | - | True | - | related `amount` | - | xb_account_business_offset:77 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `accounting_date` | field_default | fields.Date.context_today | xb_account_business_offset |
| `company_id` | field_default | lambda self: self.env.company | xb_account_business_offset |
| `credit_account_id` | compute | ['offset_type_id', 'offset_type_id.journal_id', 'offset_type_id.debit_account_id', 'offset_type_id.credit_account_id'] | xb_account_business_offset |
| `credit_allocated_total` | compute | ['debit_line_ids.amount_to_reconcile', 'credit_line_ids.amount_to_reconcile'] | xb_account_business_offset |
| `credit_amount_to_reconcile` | related | amount | - |
| `credit_entry_count` | compute | ['move_ids', 'debit_line_ids.move_id', 'credit_line_ids.move_id'] | xb_account_business_offset |
| `credit_outstanding_widget` | compute | ['state', 'offset_type', 'credit_partner_id', 'partner_id', 'credit_account_id', 'amount', 'currency_id', 'credit_line_ids.move_line_id', 'credit_line_ids.amount_to_reconcile', 'move_ids.line_ids'] | xb_account_business_offset |
| `credit_partner_id` | compute | ['offset_type_id', 'partner_id'] | xb_account_business_offset |
| `credit_payments_widget` | compute | ['credit_line_ids.amount_to_reconcile', 'credit_line_ids.move_line_id', 'credit_line_ids.move_line_id.analytic_distribution', 'credit_line_ids.move_line_id.move_id.line_ids.analytic_distribution'] | xb_account_business_offset |
| `credit_reconcile_label` | compute | ['partner_id', 'debit_account_id', 'credit_partner_id', 'credit_account_id', 'offset_type'] | xb_account_business_offset |
| `currency_id` | field_default | lambda self: self.env.company.currency_id | xb_account_business_offset |
| `debit_account_id` | compute | ['offset_type_id', 'offset_type_id.journal_id', 'offset_type_id.debit_account_id', 'offset_type_id.credit_account_id'] | xb_account_business_offset |
| `debit_allocated_total` | compute | ['debit_line_ids.amount_to_reconcile', 'credit_line_ids.amount_to_reconcile'] | xb_account_business_offset |
| `debit_amount_to_reconcile` | related | amount | - |
| `debit_entry_count` | compute | ['move_ids', 'debit_line_ids.move_id', 'credit_line_ids.move_id'] | xb_account_business_offset |
| `debit_outstanding_widget` | compute | ['state', 'partner_id', 'debit_account_id', 'amount', 'currency_id', 'debit_line_ids.move_line_id', 'debit_line_ids.amount_to_reconcile', 'move_ids.line_ids'] | xb_account_business_offset |
| `debit_payments_widget` | compute | ['debit_line_ids.amount_to_reconcile', 'debit_line_ids.move_line_id', 'debit_line_ids.move_line_id.analytic_distribution', 'debit_line_ids.move_line_id.move_id.line_ids.analytic_distribution'] | xb_account_business_offset |
| `debit_reconcile_label` | compute | ['partner_id', 'debit_account_id', 'credit_partner_id', 'credit_account_id', 'offset_type'] | xb_account_business_offset |
| `has_credit_outstanding` | compute | ['state', 'offset_type', 'credit_partner_id', 'partner_id', 'credit_account_id', 'amount', 'currency_id', 'credit_line_ids.move_line_id', 'credit_line_ids.amount_to_reconcile', 'move_ids.line_ids'] | xb_account_business_offset |
| `has_debit_outstanding` | compute | ['state', 'partner_id', 'debit_account_id', 'amount', 'currency_id', 'debit_line_ids.move_line_id', 'debit_line_ids.amount_to_reconcile', 'move_ids.line_ids'] | xb_account_business_offset |
| `journal_id` | compute | ['offset_type_id', 'offset_type_id.journal_id', 'offset_type_id.debit_account_id', 'offset_type_id.credit_account_id'] | xb_account_business_offset |
| `move_count` | compute | ['move_ids', 'debit_line_ids.move_id', 'credit_line_ids.move_id'] | xb_account_business_offset |
| `name` | field_default | / | xb_account_business_offset |
| `name` | create_override | - | xb_account_business_offset |
| `offset_type` | related | offset_type_id.offset_type | - |
| `offset_type_id` | field_default | lambda self: self._default_offset_type_id() | xb_account_business_offset |
| `partner_id` | compute | ['offset_type_id', 'employee_id'] | xb_account_business_offset |
| `priority` | field_default | 0 | xb_account_business_offset |
| `state` | field_default | draft | xb_account_business_offset |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `journal_id` | `_compute_offset_type_settings` | Có | offset_type_id, offset_type_id.journal_id, offset_type_id.debit_account_id, offset_type_id.credit_account_id | xb_account_business_offset/models/account_business_offset.py:88 |
| `partner_id` | `_compute_partner_id` | Có | offset_type_id, employee_id | xb_account_business_offset/models/account_business_offset.py:103 |
| `credit_partner_id` | `_compute_credit_partner_id` | Có | offset_type_id, partner_id | xb_account_business_offset/models/account_business_offset.py:109 |
| `debit_account_id` | `_compute_offset_type_settings` | Có | offset_type_id, offset_type_id.journal_id, offset_type_id.debit_account_id, offset_type_id.credit_account_id | xb_account_business_offset/models/account_business_offset.py:88 |
| `credit_account_id` | `_compute_offset_type_settings` | Có | offset_type_id, offset_type_id.journal_id, offset_type_id.debit_account_id, offset_type_id.credit_account_id | xb_account_business_offset/models/account_business_offset.py:88 |
| `move_count` | `_compute_move_stats` | Không | move_ids, debit_line_ids.move_id, credit_line_ids.move_id | xb_account_business_offset/models/account_business_offset.py:80 |
| `debit_entry_count` | `_compute_move_stats` | Không | move_ids, debit_line_ids.move_id, credit_line_ids.move_id | xb_account_business_offset/models/account_business_offset.py:80 |
| `credit_entry_count` | `_compute_move_stats` | Không | move_ids, debit_line_ids.move_id, credit_line_ids.move_id | xb_account_business_offset/models/account_business_offset.py:80 |
| `debit_allocated_total` | `_compute_allocated_totals` | Không | debit_line_ids.amount_to_reconcile, credit_line_ids.amount_to_reconcile | xb_account_business_offset/models/account_business_offset.py:180 |
| `credit_allocated_total` | `_compute_allocated_totals` | Không | debit_line_ids.amount_to_reconcile, credit_line_ids.amount_to_reconcile | xb_account_business_offset/models/account_business_offset.py:180 |
| `debit_outstanding_widget` | `_compute_debit_outstanding_widget` | Không | state, partner_id, debit_account_id, amount, currency_id, debit_line_ids.move_line_id, debit_line_ids.amount_to_reconcile, move_ids.line_ids | xb_account_business_offset/models/account_business_offset.py:190 |
| `credit_outstanding_widget` | `_compute_credit_outstanding_widget` | Không | state, offset_type, credit_partner_id, partner_id, credit_account_id, amount, currency_id, credit_line_ids.move_line_id, credit_line_ids.amount_to_reconcile, move_ids.line_ids | xb_account_business_offset/models/account_business_offset.py:205 |
| `debit_payments_widget` | `_compute_debit_payments_widget` | Không | debit_line_ids.amount_to_reconcile, debit_line_ids.move_line_id, debit_line_ids.move_line_id.analytic_distribution, debit_line_ids.move_line_id.move_id.line_ids.analytic_distribution | xb_account_business_offset/models/account_business_offset.py:219 |
| `credit_payments_widget` | `_compute_credit_payments_widget` | Không | credit_line_ids.amount_to_reconcile, credit_line_ids.move_line_id, credit_line_ids.move_line_id.analytic_distribution, credit_line_ids.move_line_id.move_id.line_ids.analytic_distribution | xb_account_business_offset/models/account_business_offset.py:228 |
| `has_debit_outstanding` | `_compute_debit_outstanding_widget` | Không | state, partner_id, debit_account_id, amount, currency_id, debit_line_ids.move_line_id, debit_line_ids.amount_to_reconcile, move_ids.line_ids | xb_account_business_offset/models/account_business_offset.py:190 |
| `has_credit_outstanding` | `_compute_credit_outstanding_widget` | Không | state, offset_type, credit_partner_id, partner_id, credit_account_id, amount, currency_id, credit_line_ids.move_line_id, credit_line_ids.amount_to_reconcile, move_ids.line_ids | xb_account_business_offset/models/account_business_offset.py:205 |
| `debit_reconcile_label` | `_compute_reconcile_label` | Không | partner_id, debit_account_id, credit_partner_id, credit_account_id, offset_type | xb_account_business_offset/models/account_business_offset.py:163 |
| `credit_reconcile_label` | `_compute_reconcile_label` | Không | partner_id, debit_account_id, credit_partner_id, credit_account_id, offset_type | xb_account_business_offset/models/account_business_offset.py:163 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_amount_positive` | amount | Clearing amount must be greater than zero. | xb_account_business_offset/models/account_business_offset.py:253 |
| `_check_partners` | offset_type_id, partner_id, credit_partner_id | Please select a Clearing Partner (partner B).; Partner and Credit Partner must be different partners.; Same-partner clearing requires Partner and Clearing Partner to be identical. | xb_account_business_offset/models/account_business_offset.py:259 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Submit | `action_submit` | object | state != 'draft' | - | - | xb_account_business_offset |
| Post | `action_post` | object | state != 'submit' | - | - | xb_account_business_offset |
| Reset to Draft | `action_draft` | object | state not in ('submit','cancel') | - | - | xb_account_business_offset |
| Cancel | `action_cancel` | object | state in ('draft','cancel') | - | - | xb_account_business_offset |
| - | `action_view_move` | object | not move_count | - | - | xb_account_business_offset |
| - | `action_view_debit_entries` | object | not debit_entry_count | - | - | xb_account_business_offset |
| - | `action_view_credit_entries` | object | not credit_entry_count | - | - | xb_account_business_offset |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_analytic_line_group_key`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:611 | Không | - | - | - | - | - | - | - |

### `_assign_move_line_groups`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:614 | Không | - | line_group | - | - | - | - | gọi _analytic_line_group_key |

### `_build_move_line_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:560 | Không | - | analytic_distribution | - | - | - | - | - |

### `_check_amount_positive`
Decorator: `api.constrains('amount')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:253 | Không | - | - | - | - | - | Clearing amount must be greater than zero. | - |

### `_check_assignable_move_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:493 | Không | - | - | - | - | - | Journal item must belong to the same company.; Cancelled journal entries cannot be used for offset.; Reconciled journal items cannot be used for offset.; Journal item does not match the selected accou | gọi _get_side_partner_account,_is_multi_credit_partner |

### `_check_partners`
Decorator: `api.constrains('offset_type_id', 'partner_id', 'credit_partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:259 | Không | - | - | - | - | - | Please select a Clearing Partner (partner B).; Partner and Credit Partner must be different partners.; Same-partner clearing requires Partner and Clearing Partner to be identical. | gọi _is_same_partner_clearing,_requires_clearing_partner |

### `_compute_allocated_totals`
Decorator: `api.depends('debit_line_ids.amount_to_reconcile', 'credit_line_ids.amount_to_reconcile')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:180 | Không | - | credit_allocated_total, debit_allocated_total | - | - | - | - | - |

### `_compute_credit_outstanding_widget`
Decorator: `api.depends('state', 'offset_type', 'credit_partner_id', 'partner_id', 'credit_account_id', 'amount', 'currency_id', 'credit_line_ids.move_line_id', 'credit_line_ids.amount_to_reconcile', 'move_ids.line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:205 | Không | - | credit_outstanding_widget, has_credit_outstanding | - | - | - | - | gọi _get_outstanding_widget_vals |

### `_compute_credit_partner_id`
Decorator: `api.depends('offset_type_id', 'partner_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:109 | Không | - | credit_partner_id | - | - | - | - | - |

### `_compute_credit_payments_widget`
Decorator: `api.depends('credit_line_ids.amount_to_reconcile', 'credit_line_ids.move_line_id', 'credit_line_ids.move_line_id.analytic_distribution', 'credit_line_ids.move_line_id.move_id.line_ids.analytic_distribution')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:228 | Không | - | credit_payments_widget | - | - | - | - | gọi _get_payments_widget_vals |

### `_compute_debit_outstanding_widget`
Decorator: `api.depends('state', 'partner_id', 'debit_account_id', 'amount', 'currency_id', 'debit_line_ids.move_line_id', 'debit_line_ids.amount_to_reconcile', 'move_ids.line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:190 | Không | - | debit_outstanding_widget, has_debit_outstanding | - | - | - | - | gọi _get_outstanding_widget_vals |

### `_compute_debit_payments_widget`
Decorator: `api.depends('debit_line_ids.amount_to_reconcile', 'debit_line_ids.move_line_id', 'debit_line_ids.move_line_id.analytic_distribution', 'debit_line_ids.move_line_id.move_id.line_ids.analytic_distribution')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:219 | Không | - | debit_payments_widget | - | - | - | - | gọi _get_payments_widget_vals |

### `_compute_display_name`
Decorator: `api.depends('description', 'partner_id', 'credit_partner_id', 'offset_type_id', 'offset_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:136 | Không | - | - | - | - | - | - | gọi _is_multi_credit_partner |

### `_compute_move_stats`
Decorator: `api.depends('move_ids', 'debit_line_ids.move_id', 'credit_line_ids.move_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:80 | Không | - | credit_entry_count, debit_entry_count, move_count | - | - | - | - | - |

### `_compute_offset_type_settings`
Decorator: `api.depends('offset_type_id', 'offset_type_id.journal_id', 'offset_type_id.debit_account_id', 'offset_type_id.credit_account_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:88 | Không | - | credit_account_id, debit_account_id, journal_id | - | - | - | - | gọi _default_transfer_journal |

### `_compute_partner_id`
Decorator: `api.depends('offset_type_id', 'employee_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:103 | Không | - | partner_id | - | - | 1 | - | - |

### `_compute_reconcile_label`
Decorator: `api.depends('partner_id', 'debit_account_id', 'credit_partner_id', 'credit_account_id', 'offset_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:163 | Không | - | credit_reconcile_label, debit_reconcile_label | - | - | - | - | - |

### `_create_journal_entry`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:636 | Không | - | - | tạo account.move | - | - | - | gọi _assign_move_line_groups,_prepare_move_line_vals_list,_prepare_move_vals |

### `_default_offset_type_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:118 | Không | - | - | - | - | - | - | - |

### `_default_transfer_journal`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:126 | Không | - | - | - | - | - | - | - |

### `_do_reconcile`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:806 | Không | - | - | - | - | - | - | gọi _reconcile_offset_side |

### `_find_matching_je_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:597 | Không | - | - | - | - | - | - | - |

### `_get_business_plan_id`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:647 | Không | - | - | - | - | 1 | - | - |

### `_get_move_line_business_unit_name`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:650 | Không | - | - | - | - | - | - | gọi _get_business_plan_id |

### `_get_move_line_document_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:663 | Không | - | - | - | - | - | - | - |

### `_get_move_line_label`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:511 | Không | - | - | - | - | - | - | - |

### `_get_move_line_widget_display`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:666 | Không | - | - | - | - | - | - | gọi _get_move_line_business_unit_name,_get_move_line_document_code |

### `_get_outstanding_widget_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:709 | Không | - | - | - | - | - | - | gọi _get_side_partner_account,_is_multi_credit_partner,_outstanding_domain,_prepare_move_line_widget_vals |

### `_get_payments_widget_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:744 | Không | - | - | - | - | - | - | gọi _is_multi_credit_partner,_prepare_move_line_widget_vals |

### `_get_side_partner_account`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:703 | Không | - | - | - | - | - | - | gọi _is_multi_credit_partner |

### `_group_offset_lines_by_analytic`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:534 | Không | - | - | - | - | - | - | gọi _analytic_line_group_key |

### `_is_multi_credit_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:244 | Không | - | - | - | - | - | - | - |

### `_is_same_partner_clearing`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:232 | Không | - | - | - | - | - | - | - |

### `_is_vendor_vendor_clearing`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:236 | Không | - | - | - | - | - | - | - |

### `_outstanding_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:684 | Không | - | - | - | - | - | - | - |

### `_prepare_move_action`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:336 | Không | - | - | - | - | - | - | - |

### `_prepare_move_line_vals_list`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:573 | Không | - | - | - | - | - | - | gọi _build_move_line_vals,_get_move_line_label,_get_side_partner_account,_group_offset_lines_by_analytic,_is_multi_credit_partner |

### `_prepare_move_line_widget_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:673 | Không | - | - | - | - | - | - | gọi _get_move_line_business_unit_name,_get_move_line_document_code,_get_move_line_widget_display |

### `_prepare_move_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:515 | Không | - | description, tax_description | - | - | - | - | gọi _get_move_line_label |

### `_reconcile_offset_side`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:775 | Không | - | - | - | - | - | - | gọi _find_matching_je_line,_get_side_partner_account,_group_offset_lines_by_analytic,_is_multi_credit_partner |

### `_requires_clearing_partner`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:240 | Không | - | - | - | - | - | - | - |

### `_revert_posted_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:292 | Không | - | - | - | - | - | Cannot cancel with posted moves. Cancel the posted moves first. | - |

### `_validate_before_post`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:410 | Không | - | - | - | - | - | Partner is required to submit the business offset.; Credit Partner is required to submit the business offset.; Partner and Credit Partner must be different partners.; Debit and credit accounts must al | gọi _is_multi_credit_partner |

### `_validate_offset_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:439 | Không | - | - | - | - | - | Document %(name)s must belong to company %(company)s.; Cancelled document %(name)s cannot be used for offset.; Document %(name)s must be posted before the business offset can be submitted.; Journal it | gọi _get_side_partner_account,_is_multi_credit_partner |

### `action_cancel`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:331 | Không | - | state | - | - | - | - | gọi _revert_posted_moves |

### `action_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:326 | Không | - | state | - | - | - | - | gọi _revert_posted_moves |

### `action_post`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:313 | Không | - | state | - | - | - | - | gọi _create_journal_entry,_do_reconcile,_validate_before_post |

### `action_submit`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:305 | Không | - | is_submitted, state | - | - | - | - | gọi _validate_before_post,_validate_offset_lines |

### `action_view_credit_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:360 | Không | - | - | - | - | - | - | gọi _prepare_move_action |

### `action_view_debit_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:356 | Không | - | - | - | - | - | - | gọi _prepare_move_action |

### `action_view_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:352 | Không | - | - | - | - | - | - | gọi _prepare_move_action |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:275 | Có | 1/0 | name | tạo ? | - | - | - | số CT account.business.offset |

### `js_assign_outstanding_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:367 | Không | - | - | tạo account.business.offset.line | - | - | Reconciliation lines can only be added in Draft state.; Missing reconciliation side.; Allocated amount cannot be negative.; The full clearing amount has already been allocated. | gọi _check_assignable_move_line |

### `js_remove_outstanding_partial`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:397 | Không | - | - | - | - | - | Reconciliation lines can only be removed in Draft state. | - |

### `unlink`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_business_offset | Tùy chỉnh Xboss | models/account_business_offset.py:283 | Có | 1/0 | - | - | - | - | Cannot delete a record with a name.; Cannot delete a posted record. Cancel it first. | gọi _revert_posted_moves |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_account_business_offset | Business Offset | tree,form | - | {} | xb_account_business_offset |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_account_business_offset_jcs | Business Offset | menu_account_business_offset_root | group_account_business_offset_user,group_account_business_offset_admin | xb_account_business_offset |
| menu_account_business_offset | Business Offset | account.menu_finance_entries_management | group_account_business_offset_user,group_account_business_offset_admin | xb_account_business_offset |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| action_report_account_business_offset | Business Offset | qweb-pdf | xb_account_business_offset.report_account_business_offset | - | xb_account_business_offset |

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
| account_business_offset_company_rule | Business Offset Multi-company | ['\|', ('company_id', '=', False), ('company_id', 'in', company_ids)] | - | - | xb_account_business_offset |

## Số chứng từ

| Mã | Tên | Tiền tố | Số chữ số | Theo kỳ | Module |
|---|---|---|---|---|---|
| account.business.offset | Business Offset | BTRG/%(range_year)s/ | 4 | True | xb_account_business_offset |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `group_account_business_offset_user` | RWC- | xb_account_business_offset |
| `group_account_business_offset_admin` | RWCD | xb_account_business_offset |
| `base.group_user` | R--- | xb_account_business_offset |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `base.group_user` | - | group_no_one |
| `mail.base.group_user` | - | mail.group_mail_template_editor |
| `product.base.group_user` | - | product.group_product_variant |
| `project.base.group_user` | - | group_project_milestone |
| `stock.base.group_user` | - | stock.group_production_lot |
| `purchase.base.group_user` | - | purchase.group_send_reminder |
| `xb_account_business_offset.group_account_business_offset_user` | User | account.group_account_invoice |
| `xb_account_business_offset.group_account_business_offset_admin` | Admin | group_account_business_offset_user, account.group_account_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| sudo | Trung bình | xb_account_business_offset/models/account_business_offset.py:103 _compute_partner_id | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_business_offset/models/account_business_offset.py:647 _get_business_plan_id | Chạy quyền hệ thống (1 chỗ) |
| sensitive_button_no_group | Trung bình | xb_account_business_offset/views/account_business_offset_views.xml view_account_business_offset_form | Nút Post (action_post) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_account_business_offset/views/account_business_offset_views.xml view_account_business_offset_form | Nút Reset to Draft (action_draft) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_account_business_offset/views/account_business_offset_views.xml view_account_business_offset_form | Nút Cancel (action_cancel) không giới hạn nhóm trên view |
