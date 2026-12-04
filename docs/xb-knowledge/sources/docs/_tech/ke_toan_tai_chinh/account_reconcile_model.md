# Hồ sơ kỹ thuật: `account.reconcile.model`

Mô tả: Preset to create journal entries during a invoices and payments matching  
Loại: model  
Kế thừa: `mail.thread`  
Thuộc tính: _description=Preset to create journal entries during a invoices and payments matching, _order=sequence, id, _check_company_auto=True

## Số liệu

- Trường: 37 (Xboss 2, chuẩn bị sửa 0)
- Hàm: 27 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 1 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 1, 'Trung bình': 0, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/account_reconcile_model.py:130 |
| account | Chuẩn Odoo | extend | populate/account_reconcile_model.py:11 |
| xb_account_reconciliation | Tùy chỉnh Xboss | extend | models/account_reconcile_model.py:112 |
| xb_account_reconciliation_extract | Tùy chỉnh Xboss | extend | models/account_reconcile_model.py:27 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| - | `active` | Boolean | Chuẩn Odoo | - | - | True | - | - | account:140 | - |
| Name | `name` | Char | Chuẩn Odoo | True | - | - | - | - | account:141 | - |
| - | `sequence` | Integer | Chuẩn Odoo | True | - | 10 | - | - | account:142 | - |
| Company | `company_id` | Many2one | Chuẩn Odoo | True | True | lambda self: self.env.company | - | res.company | account:143 | - |
| Type | `rule_type` | Selection | Chuẩn Odoo | True | - | writeoff_button | - | `writeoff_button` = Button to generate counterpart entry; `writeoff_suggestion` = Rule to suggest counterpart entry; `invoice_matching` = Rule to match invoices/bills | account:147 | - |
| Auto-validate | `auto_reconcile` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:152 | - |
| To Check | `to_check` | Boolean | Chuẩn Odoo | - | - | False | - | - | account:154 | - |
| - | `matching_order` | Selection | Chuẩn Odoo | True | - | old_first | - | `old_first` = Oldest first; `new_first` = Newest first | account:155 | - |
| - | `match_text_location_label` | Boolean | Chuẩn Odoo | - | - | True | - | - | account:166 | - |
| - | `match_text_location_note` | Boolean | Chuẩn Odoo | - | - | False | - | - | account:171 | - |
| - | `match_text_location_reference` | Boolean | Chuẩn Odoo | - | - | False | - | - | account:176 | - |
| Journals Availability | `match_journal_ids` | Many2many | Chuẩn Odoo | - | - | - | - | account.journal | account:181 | - |
| Amount Type | `match_nature` | Selection | Chuẩn Odoo | True | - | both | - | `amount_received` = Received; `amount_paid` = Paid; `both` = Paid/Received | account:185 | - |
| Amount Condition | `match_amount` | Selection | Chuẩn Odoo | - | - | - | - | `lower` = Is Lower Than; `greater` = Is Greater Than; `between` = Is Between | account:194 | - |
| Amount Min Parameter | `match_amount_min` | Float | Chuẩn Odoo | - | - | - | - | - | account:200 | - |
| Amount Max Parameter | `match_amount_max` | Float | Chuẩn Odoo | - | - | - | - | - | account:201 | - |
| Label | `match_label` | Selection | Chuẩn Odoo | - | - | - | - | `contains` = Contains; `not_contains` = Not Contains; `match_regex` = Match Regex | account:202 | - |
| Label Parameter | `match_label_param` | Char | Chuẩn Odoo | - | - | - | - | - | account:210 | - |
| Note | `match_note` | Selection | Chuẩn Odoo | - | - | - | - | `contains` = Contains; `not_contains` = Not Contains; `match_regex` = Match Regex | account:211 | - |
| Note Parameter | `match_note_param` | Char | Chuẩn Odoo | - | - | - | - | - | account:219 | - |
| Transaction Type | `match_transaction_type` | Selection | Chuẩn Odoo | - | - | - | - | `contains` = Contains; `not_contains` = Not Contains; `match_regex` = Match Regex | account:220 | - |
| Transaction Type Parameter | `match_transaction_type_param` | Char | Chuẩn Odoo | - | - | - | - | - | account:228 | - |
| Same Currency | `match_same_currency` | Boolean | Chuẩn Odoo | - | - | True | - | - | account:229 | - |
| Payment Tolerance | `allow_payment_tolerance` | Boolean | Chuẩn Odoo | - | - | True | - | - | account:231 | - |
| Gap | `payment_tolerance_param` | Float | Chuẩn Odoo | - | False | - | compute `_compute_payment_tolerance_param` (lưu) | - | account:237 | - |
| - | `payment_tolerance_type` | Selection | Chuẩn Odoo | True | - | percentage | - | `percentage` = in percentage; `fixed_amount` = in amount | account:245 | - |
| Partner is Set | `match_partner` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:252 | - |
| Matching partners | `match_partner_ids` | Many2many | Chuẩn Odoo | - | - | - | - | res.partner | account:254 | - |
| Matching categories | `match_partner_category_ids` | Many2many | Chuẩn Odoo | - | - | - | - | res.partner.category | account:256 | - |
| - | `line_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.reconcile.model.line | account:259 | - |
| Partner Mapping Lines | `partner_mapping_line_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.reconcile.model.partner.mapping | account:260 | - |
| Search Months Limit | `past_months_limit` | Integer | Chuẩn Odoo | - | - | 18 | - | - | account:267 | - |
| - | `decimal_separator` | Char | Chuẩn Odoo | - | - | lambda self: self.env['res.lang']._lang_get(self.env.user.lang).decimal_point | - | - | account:273 | - |
| - | `show_decimal_separator` | Boolean | Chuẩn Odoo | - | - | - | compute `_compute_show_decimal_separator` | - | account:279 | - |
| Number of entries related to this model | `number_entries` | Integer | Chuẩn Odoo | - | - | - | compute `_compute_number_entries` | - | account:280 | - |
| Matching Mode | `matching_mode` | Selection | Tùy chỉnh Xboss | True | - | standard | - | `standard` = Standard (Manual); `ai` = Artificial Intelligence (AI) | xb_account_reconciliation_extract:30 | - |
| Business Matching Rules | `ai_prompt` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reconciliation_extract:41 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `active` | field_default | True | account |
| `allow_payment_tolerance` | field_default | True | account |
| `company_id` | field_default | lambda self: self.env.company | account |
| `decimal_separator` | field_default | lambda self: self.env['res.lang']._lang_get(self.env.user.lang).decimal_point | account |
| `match_nature` | field_default | both | account |
| `match_same_currency` | field_default | True | account |
| `match_text_location_label` | field_default | True | account |
| `match_text_location_note` | field_default | - | account |
| `match_text_location_reference` | field_default | - | account |
| `matching_mode` | field_default | standard | xb_account_reconciliation_extract |
| `matching_order` | field_default | old_first | account |
| `number_entries` | compute | - | account |
| `past_months_limit` | field_default | 18 | account |
| `payment_tolerance_param` | compute | ['payment_tolerance_param', 'payment_tolerance_type'] | account |
| `payment_tolerance_type` | field_default | percentage | account |
| `rule_type` | field_default | writeoff_button | account |
| `sequence` | field_default | 10 | account |
| `show_decimal_separator` | compute | ['line_ids.amount_type'] | account |
| `to_check` | field_default | - | account |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `payment_tolerance_param` | `_compute_payment_tolerance_param` | Có | payment_tolerance_param, payment_tolerance_type | account/models/account_reconcile_model.py:309 |
| `show_decimal_separator` | `_compute_show_decimal_separator` | Không | line_ids.amount_type | account/models/account_reconcile_model.py:304 |
| `number_entries` | `_compute_number_entries` | Không | - | account/models/account_reconcile_model.py:297 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_payment_tolerance_param` | allow_payment_tolerance, payment_tolerance_param, payment_tolerance_type | A payment tolerance defined as a percentage should always be between 0 and 100; A payment tolerance defined as an amount should always be higher than 0 | account/models/account_reconcile_model.py:317 |
| SQL `name_unique` | unique(name, company_id) | A reconciliation model already bears this name. | account/models/account_reconcile_model.py:130 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| - | `action_reconcile_stat` | object | - | - | - | account |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_apply_rules`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_model.py:256 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_reconcile_model.py:46 | Có | 1/0 | - | - | - | - | - | - |

### `_apply_ai_invoice_matching`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_reconcile_model.py:241 | Không | - | amls, auto_reconcile, model | - | - | - | The AI did not return a structured answer. | gọi _build_ai_reconcile_user_message,_execute_ai_tool_search_invoices,_get_ai_search_filter,_get_ai_tools,_get_partner_from_mapping |

### `_apply_lines_for_bank_widget`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_model.py:119 | Không | - | - | - | - | - | - | - |

### `_build_ai_reconcile_user_message`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_reconcile_model.py:409 | Không | - | - | - | - | - | - | - |

### `_check_payment_tolerance_param`
Decorator: `api.constrains('allow_payment_tolerance', 'payment_tolerance_param', 'payment_tolerance_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_reconcile_model.py:317 | Không | - | - | - | - | - | A payment tolerance defined as a percentage should always be between 0 and 100; A payment tolerance defined as an amount should always be higher than 0 | - |

### `_check_rule_propositions`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_model.py:686 | Không | - | - | - | - | - | - | - |

### `_compute_number_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_reconcile_model.py:297 | Không | - | number_entries | - | - | - | - | - |

### `_compute_payment_tolerance_param`
Decorator: `api.depends('payment_tolerance_param', 'payment_tolerance_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_reconcile_model.py:309 | Không | - | payment_tolerance_param | - | - | - | - | - |

### `_compute_show_decimal_separator`
Decorator: `api.depends('line_ids.amount_type')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_reconcile_model.py:304 | Không | - | show_decimal_separator | - | - | - | - | - |

### `_execute_ai_tool_search_invoices`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_reconcile_model.py:78 | Không | - | - | - | - | - | - | - |

### `_get_ai_models_domain`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_reconcile_model.py:52 | Không | - | - | - | - | - | - | - |

### `_get_ai_search_filter`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_reconcile_model.py:440 | Không | - | - | - | - | - | - | - |

### `_get_ai_tools`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_reconcile_model.py:66 | Không | - | - | - | - | - | - | - |

### `_get_invoice_matching_amls_candidates`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_model.py:419 | Không | - | - | - | 2 | - | - | gọi _get_invoice_matching_amls_domain,_get_invoice_matching_st_line_tokens |

### `_get_invoice_matching_amls_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_model.py:341 | Không | - | - | - | - | - | - | - |

### `_get_invoice_matching_amls_result`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_model.py:589 | Không | - | amls, auto_reconcile, status | - | - | - | - | gọi _check_rule_propositions |

### `_get_invoice_matching_rules_map`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_model.py:542 | Không | - | - | - | - | - | - | - |

### `_get_invoice_matching_st_line_tokens`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_model.py:378 | Không | - | - | - | - | - | - | gọi _get_st_line_text_values_for_matching |

### `_get_partner_from_mapping`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_model.py:554 | Không | - | - | - | - | - | - | - |

### `_get_st_line_text_values_for_matching`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_model.py:362 | Không | - | - | - | - | - | - | - |

### `_get_taxes_move_lines_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_model.py:147 | Không | - | balance, credit, debit | - | - | - | - | - |

### `_get_write_off_move_lines_dict`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_model.py:194 | Không | - | - | - | - | - | - | gọi _get_taxes_move_lines_dict |

### `_has_ai_model`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation_extract | Tùy chỉnh Xboss | models/account_reconcile_model.py:63 | Không | - | - | - | - | - | - | gọi _get_ai_models_domain |

### `_is_applicable_for`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reconciliation | Tùy chỉnh Xboss | models/account_reconcile_model.py:307 | Không | - | - | - | - | - | - | - |

### `_populate_factories`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | populate/account_reconcile_model.py:24 | Không | - | - | - | - | - | - | - |

### `action_reconcile_stat`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_reconcile_model.py:282 | Không | - | context, domain, help | - | 1 | - | - | - |

### `copy`
Decorator: `api.returns('self', lambda value: value.id)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_reconcile_model.py:326 | Có | 1/4 | - | - | - | - | - | - |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_account_reconcile_model | Reconciliation Models | tree,form | - | - | account |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| action_account_reconcile_model_menu | - | - | account.group_account_user | account |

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
| account_reconcile_model_template_comp_rule | Account reconcile model template company rule | [('company_id', 'parent_of', company_ids)] | - | - | account |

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
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `xb_account_accountant.account.group_account_invoice` | - | - |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_account_reconciliation/models/account_reconcile_model.py:419 _get_invoice_matching_amls_candidates | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
