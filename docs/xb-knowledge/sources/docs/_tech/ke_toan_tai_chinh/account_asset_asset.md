# Hồ sơ kỹ thuật: `account.asset.asset`

Mô tả: Asset  
Loại: model  
Kế thừa: `mail.thread`, `mail.activity.mixin`, `analytic.mixin`  
Thuộc tính: _description=Asset, _check_company_auto=True

## Số liệu

- Trường: 50 (Xboss 50, chuẩn bị sửa 0)
- Hàm: 56 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 13 (Xboss 13); báo cáo 1; cron 0; record rule 1
- Phát hiện: {'Cao': 1, 'Trung bình': 10, 'Thấp': 6, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_asset | Tùy chỉnh Xboss | define | models/account_asset.py:10 |
| l10n_vn_xb_account_asset | Tùy chỉnh Xboss | extend | models/account_asset.py:4 |
| xb_account_asset_depreciation_milestone | Tùy chỉnh Xboss | extend | models/account_asset.py:4 |
| xb_stock_asset | Tùy chỉnh Xboss | extend | models/account_asset_asset.py:7 |
| hotfix_xb_account_asset_force_linear_amount | Tùy chỉnh Xboss | extend | models/account_asset.py:4 |
| xb_stock_asset_equipment | Tùy chỉnh Xboss | extend | models/account_asset_asset.py:5 |
| hrr4_pms | Tùy chỉnh Xboss | extend | models/account_asset.py:4 |
| hotfix_asset_related_bill | Tùy chỉnh Xboss | extend | models/account_asset_asset.py:4 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| # Asset Entries | `entry_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_entry_count` | - | xb_account_asset:16 | - |
| - | `posted_entry_count` | Integer | Tùy chỉnh Xboss | - | - | - | compute `_compute_entry_count` | - | xb_account_asset:20 | - |
| Asset Name | `name` | Char | Tùy chỉnh Xboss | True | False | - | - | - | xb_account_asset:24 | - |
| Reference | `code` | Char | Tùy chỉnh Xboss | - | False | - | compute `_compute_code_by_sequence` (lưu) | - | xb_account_asset:28 | - |
| Original Value | `value` | Monetary | Tùy chỉnh Xboss | True | False | - | compute `_compute_value` (lưu) | - | xb_account_asset:35 | - |
| Related Purchase Journal Items | `original_move_line_ids` | Many2many | Tùy chỉnh Xboss | - | - | - | - | account.move.line | xb_account_asset:36 | hotfix_asset_related_bill |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | True | False | lambda self: self.env.company.currency_id.id | - | res.currency | xb_account_asset:41 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | True | False | lambda self: self.env.company | - | res.company | xb_account_asset:47 | - |
| - | `note` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_asset:52 | - |
| Category | `category_id` | Many2one | Tùy chỉnh Xboss | True | False | - | - | account.asset.category | xb_account_asset:53 | - |
| Date | `date` | Date | Tùy chỉnh Xboss | True | False | fields.Date.context_today | - | - | xb_account_asset:59 | - |
| Status | `state` | Selection | Tùy chỉnh Xboss | True | - | draft | - | `draft` = Draft; `open` = Running; `close` = Close; `stock_in` = Stock-In; `sold` = Sold; `disposed` = Disposed; `paused` = On Hold; `cancelled` = Cancelled | xb_account_asset:64 | - |
| Can Close Depreciation | `can_close_depreciation` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_can_close_depreciation` | - | xb_account_asset:75 | - |
| - | `active` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_account_asset:81 | - |
| Partner | `partner_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | res.partner | xb_account_asset:82 | - |
| Expense Account | `depreciation_expense_account_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_depreciation_expense_account_id` (lưu) | account.account | xb_account_asset:87 | - |
| Decrease Asset Account | `revaluation_decrease_account_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_revaluation_decrease_account_id` (lưu) | account.account | xb_account_asset:96 | - |
| Increase Asset Account | `revaluation_increase_account_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_revaluation_increase_account_id` (lưu) | account.account | xb_account_asset:105 | - |
| Computation Method | `method` | Selection | Tùy chỉnh Xboss | True | False | linear | - | `linear` = Linear; `degressive` = Degressive; `degressive_then_linear` = Accelerated Degressive | xb_account_asset:114 | - |
| Number of Depreciations | `method_number` | Integer | Tùy chỉnh Xboss | - | False | 5 | - | - | xb_account_asset:124 | - |
| Number of Months in a Period | `method_period` | Integer | Tùy chỉnh Xboss | True | False | 12 | - | - | xb_account_asset:129 | - |
| Ending Date | `method_end` | Date | Tùy chỉnh Xboss | - | False | - | - | - | xb_account_asset:134 | - |
| Degressive Factor | `method_progress_factor` | Float | Tùy chỉnh Xboss | - | False | 0.3 | - | - | xb_account_asset:137 | - |
| Residual Value | `value_residual` | Monetary | Tùy chỉnh Xboss | - | False | - | compute `_compute_amount_residual` (lưu) | - | xb_account_asset:141 | - |
| Time Method | `method_time` | Selection | Tùy chỉnh Xboss | True | False | number | - | `number` = Number of Entries; `end` = Ending Date | xb_account_asset:145 | - |
| Prorata Temporis | `prorata` | Boolean | Tùy chỉnh Xboss | - | False | - | - | - | xb_account_asset:153 | - |
| Depreciation Lines | `depreciation_line_ids` | One2many | Tùy chỉnh Xboss | - | False | - | - | account.asset.depreciation.line | xb_account_asset:159 | - |
| Revaluation Asset | `revaluation_line_ids` | One2many | Tùy chỉnh Xboss | - | False | - | - | account.asset.revaluation.line | xb_account_asset:164 | - |
| Depreciation Progress | `depreciation_progress` | Float | Tùy chỉnh Xboss | - | - | - | compute `_compute_depreciation_progress` (lưu) | - | xb_account_asset:169 | - |
| Non-Depreciated Value | `salvage_value` | Monetary | Tùy chỉnh Xboss | - | False | - | - | - | xb_account_asset:173 | - |
| Revaluation Value | `revaluation_value` | Monetary | Tùy chỉnh Xboss | - | False | - | compute `_compute_amount_residual` (lưu) | - | xb_account_asset:178 | - |
| Journal Entries | `move_ids` | One2many | Tùy chỉnh Xboss | - | False | - | - | account.move | xb_account_asset:184 | - |
| Type | `type` | Selection | Tùy chỉnh Xboss | - | - | - | related `category_id.type` | - | xb_account_asset:189 | - |
| Asset Product | `product_id` | Many2one | Tùy chỉnh Xboss | - | False | - | compute `_compute_product_id` (lưu) | product.product | xb_account_asset:190 | xb_stock_asset |
| Accounting Dates | `date_first_accounting` | Selection | Tùy chỉnh Xboss | True | False | manual | - | `last_day_period` = Based on Last Day of Month; `manual` = Manual | xb_account_asset:195 | - |
| First Accounting Date | `first_accounting_date` | Date | Tùy chỉnh Xboss | - | False | - | - | - | xb_account_asset:204 | - |
| - | `acquisition_date` | Date | Tùy chỉnh Xboss | - | False | - | compute `_compute_acquisition_date` (lưu) | - | xb_account_asset:211 | - |
| Asset Account | `asset_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `category_id.asset_account_id` | - | xb_account_asset:216 | - |
| Depreciation Account | `depreciation_account_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `category_id.depreciation_account_id` | - | xb_account_asset:217 | - |
| Day | `day` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_date` (lưu) | - | l10n_vn_xb_account_asset:7 | - |
| Month | `month` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_date` (lưu) | - | l10n_vn_xb_account_asset:8 | - |
| Year | `year` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_date` (lưu) | - | l10n_vn_xb_account_asset:9 | - |
| Depreciation Milestone Accounting Date | `depreciation_milestone_accounting_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_asset_depreciation_milestone:7 | - |
| Force Linear Depreciation Amount | `force_linear_depreciation_amount` | Monetary | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_asset_depreciation_milestone:8 | hotfix_xb_account_asset_force_linear_amount |
| Lot/Seria Number | `production_lot_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | stock.lot | xb_stock_asset:10 | - |
| Stock Move Lines | `stock_move_line_ids` | One2many | Tùy chỉnh Xboss | - | True | - | - | stock.move.line | xb_stock_asset:12 | - |
| Stock Input Account | `stock_input_account_id` | Many2one | Tùy chỉnh Xboss | - | False | - | - | account.account | xb_stock_asset:13 | - |
| Equipment | `equipment_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `production_lot_id.equipment_id` | maintenance.equipment | xb_stock_asset_equipment:8 | - |
| Job Cost Sheet | `job_cost_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | job.costing | hrr4_pms:7 | - |
| Job Cost Line | `job_cost_line_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | job.cost.line | hrr4_pms:8 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `acquisition_date` | compute | ['original_move_line_ids'] | xb_account_asset |
| `active` | field_default | True | xb_account_asset |
| `asset_account_id` | related | category_id.asset_account_id | - |
| `asset_id` | button_context | id | xb_account_asset %(action_asset_sell)d |
| `asset_id` | button_context | id | xb_account_asset %(action_asset_dispose)d |
| `asset_id` | button_context | id | xb_stock_asset %(asset_stock_in_action)d |
| `can_close_depreciation` | compute | ['state', 'value', 'salvage_value', 'revaluation_value', 'value_residual', 'currency_id', 'depreciation_line_ids.move_id.state', 'depreciation_line_ids.move_id.line_ids.amount_currency'] | xb_account_asset |
| `category_id` | onchange | ['production_lot_id'] | xb_stock_asset _onchange_production_lot_id |
| `code` | compute | ['state'] | xb_account_asset |
| `company_id` | field_default | lambda self: self.env.company | xb_account_asset |
| `currency_id` | field_default | lambda self: self.env.company.currency_id.id | xb_account_asset |
| `currency_id` | onchange | ['company_id'] | xb_account_asset onchange_company_id |
| `date` | field_default | fields.Date.context_today | xb_account_asset |
| `date_first_accounting` | field_default | manual | xb_account_asset |
| `day` | compute | ['date'] | l10n_vn_xb_account_asset |
| `depreciation_account_id` | related | category_id.depreciation_account_id | - |
| `depreciation_expense_account_id` | compute | ['category_id'] | xb_account_asset |
| `depreciation_progress` | compute | ['value', 'salvage_value', 'value_residual', 'revaluation_value'] | xb_account_asset |
| `entry_count` | compute | ['depreciation_line_ids.move_id', 'revaluation_line_ids.move_id'] | xb_account_asset |
| `equipment_id` | related | production_lot_id.equipment_id | - |
| `first_accounting_date` | onchange | ['date_first_accounting'] | xb_account_asset onchange_date_first_accounting |
| `method` | field_default | linear | xb_account_asset |
| `method_number` | field_default | 5 | xb_account_asset |
| `method_period` | field_default | 12 | xb_account_asset |
| `method_progress_factor` | field_default | 0.3 | xb_account_asset |
| `method_time` | field_default | number | xb_account_asset |
| `month` | compute | ['date'] | l10n_vn_xb_account_asset |
| `name` | onchange | ['production_lot_id'] | xb_stock_asset _onchange_production_lot_id |
| `posted_entry_count` | compute | ['depreciation_line_ids.move_id', 'revaluation_line_ids.move_id'] | xb_account_asset |
| `product_id` | onchange | ['production_lot_id'] | xb_stock_asset _onchange_production_lot_id |
| `product_id` | compute | ['production_lot_id'] | xb_stock_asset |
| `prorata` | onchange | ['method_time'] | xb_account_asset onchange_method_time |
| `revaluation_decrease_account_id` | compute | ['category_id'] | xb_account_asset |
| `revaluation_increase_account_id` | compute | ['category_id'] | xb_account_asset |
| `revaluation_value` | compute | ['value', 'salvage_value', 'revaluation_line_ids.move_check', 'revaluation_line_ids.value', 'revaluation_line_ids.move_id.state', 'depreciation_line_ids.move_check', 'depreciation_line_ids.move_id.sta | xb_account_asset_depreciation_milestone |
| `state` | field_default | draft | xb_account_asset |
| `type` | related | category_id.type | - |
| `type` | action_context | 'purchase' | xb_account_asset action_account_asset_asset |
| `type` | action_context | 'sale' | xb_account_asset action_account_asset_asset_sale |
| `type` | action_context | 'expense' | xb_account_asset action_account_asset_asset_expense |
| `value` | compute | ['original_move_line_ids.balance'] | xb_account_asset |
| `value_residual` | compute | ['value', 'salvage_value', 'revaluation_line_ids.move_check', 'revaluation_line_ids.value', 'revaluation_line_ids.move_id.state', 'depreciation_line_ids.move_check', 'depreciation_line_ids.move_id.sta | xb_account_asset_depreciation_milestone |
| `year` | compute | ['date'] | l10n_vn_xb_account_asset |

## Onchange

| Hàm | Khi đổi | Điền trường | Ở đâu |
|---|---|---|---|
| `onchange_company_id` | company_id | currency_id | xb_account_asset/models/account_asset.py:892 |
| `onchange_date_first_accounting` | date_first_accounting | first_accounting_date | xb_account_asset/models/account_asset.py:896 |
| `onchange_category_id` | category_id | - | xb_account_asset/models/account_asset.py:933 |
| `onchange_method_time` | method_time | prorata | xb_account_asset/models/account_asset.py:961 |
| `_onchange_production_lot_id` | production_lot_id | category_id, name, product_id | xb_stock_asset/models/account_asset_asset.py:85 |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `entry_count` | `_compute_entry_count` | Không | depreciation_line_ids.move_id, revaluation_line_ids.move_id | xb_account_asset/models/account_asset.py:903 |
| `posted_entry_count` | `_compute_entry_count` | Không | depreciation_line_ids.move_id, revaluation_line_ids.move_id | xb_account_asset/models/account_asset.py:903 |
| `code` | `_compute_code_by_sequence` | Có | state | xb_account_asset/models/account_asset.py:288 |
| `value` | `_compute_value` | Có | original_move_line_ids.balance | xb_account_asset/models/account_asset.py:271 |
| `can_close_depreciation` | `_compute_can_close_depreciation` | Không | state, value, salvage_value, revaluation_value, value_residual, currency_id, depreciation_line_ids.move_id.state, depreciation_line_ids.move_id.line_ids.amount_currency | xb_account_asset/models/account_asset.py:883 |
| `depreciation_expense_account_id` | `_compute_depreciation_expense_account_id` | Có | category_id | xb_account_asset/models/account_asset.py:220 |
| `revaluation_decrease_account_id` | `_compute_revaluation_decrease_account_id` | Có | category_id | xb_account_asset/models/account_asset.py:225 |
| `revaluation_increase_account_id` | `_compute_revaluation_increase_account_id` | Có | category_id | xb_account_asset/models/account_asset.py:230 |
| `value_residual` | `_compute_amount_residual` | Có | value, salvage_value, revaluation_line_ids.move_check, revaluation_line_ids.value, revaluation_line_ids.move_id.state, depreciation_line_ids.move_check, depreciation_line_ids.move_id.state, depreciati | xb_account_asset_depreciation_milestone/models/account_asset.py:12 |
| `depreciation_progress` | `_compute_depreciation_progress` | Có | value, salvage_value, value_residual, revaluation_value | xb_account_asset/models/account_asset.py:279 |
| `revaluation_value` | `_compute_amount_residual` | Có | value, salvage_value, revaluation_line_ids.move_check, revaluation_line_ids.value, revaluation_line_ids.move_id.state, depreciation_line_ids.move_check, depreciation_line_ids.move_id.state, depreciati | xb_account_asset_depreciation_milestone/models/account_asset.py:12 |
| `product_id` | `_compute_product_id` | Có | production_lot_id | xb_stock_asset/models/account_asset_asset.py:58 |
| `acquisition_date` | `_compute_acquisition_date` | Có | original_move_line_ids | xb_account_asset/models/account_asset.py:266 |
| `day` | `_compute_date` | Có | date | l10n_vn_xb_account_asset/models/account_asset.py:12 |
| `month` | `_compute_date` | Có | date | l10n_vn_xb_account_asset/models/account_asset.py:12 |
| `year` | `_compute_date` | Có | date | l10n_vn_xb_account_asset/models/account_asset.py:12 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_first_accounting_date` | date_first_accounting, first_accounting_date, date | The first depreciation date cannot be set before purchase date/stock input date! | xb_stock_asset/models/account_asset_asset.py:42 |
| `_unlink_if_draft` | - | You cannot delete a document that is in %s state. | xb_account_asset/models/account_asset.py:252 |
| `_unlink_except_depreciation_line_ids` | - | You cannot delete a document that contains posted entries. | xb_account_asset/models/account_asset.py:259 |
| `_check_code_unique` | code | The reference %s already exists. Please enter another one. | xb_account_asset/models/account_asset.py:301 |
| `_check_prorata` | prorata, method_time | Prorata temporis can be applied only for the "number of depreciations" time method. | xb_account_asset/models/account_asset.py:921 |
| `_check_method_period` | method_period | You cannot validate an Number of Months in a Period with a negative | xb_account_asset/models/account_asset.py:927 |
| `_check_same_production_lot_id` | state, production_lot_id | Lot/Seria Number '%s' for asset exists. | xb_stock_asset/models/account_asset_asset.py:34 |
| `_unlink_except_stock_move_line_ids` | - | You cannot delete asset that is already linked to a stock move line! | xb_stock_asset/models/account_asset_asset.py:202 |
| `_check_same_equipment_id` | state, equipment_id | Equipment "%s" for asset exists. | xb_stock_asset_equipment/models/account_asset_asset.py:11 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|
| Confirm | `validate` | object | state != 'draft' | - | - | xb_account_asset |
| Compute Depreciation | `action_compute_depreciation_board` | object | state != 'draft' | - | - | xb_account_asset |
| Sell | `%(action_asset_sell)d` | action | state not in ('open', 'close') | - | - | xb_account_asset |
| Dispose | `%(action_asset_dispose)d` | action | state not in ('open', 'close') | - | - | xb_account_asset |
| Close Depreciation | `button_close_depreciation` | object | not can_close_depreciation | account.group_account_manager | Depreciation is complete (residual value is zero, or the posted entries total Original Value - Non-Depreciated Value + Revaluation Value). Close it now? | xb_account_asset |
| Set to Draft | `set_to_draft` | object | posted_entry_count != 0 or state == 'draft' | - | - | xb_account_asset |
| Modify Depreciation | `%(action_asset_modify)d` | action | state != 'open' | - | - | xb_account_asset |
| Revalution of Asset | `%(action_asset_revaluation)d` | action | state != 'open' | - | - | xb_account_asset |
| View a Sales Invoice | `action_view_sales_invoice` | object | state != 'sold' | xb_account_asset.group_asset_manager | - | xb_account_asset |
| - | `open_entries` | object | - | - | - | xb_account_asset |
| Product Moves | `action_view_stock_move_lines` | object | - | stock.group_stock_user | - | xb_stock_asset |
| Stock In | `%(asset_stock_in_action)d` | action | state not in ('open', 'close') | - | - | xb_stock_asset |
| Update Job Cost | `action_update_job_cost_on_moves` | object | not job_cost_id and not job_cost_line_id | - | - | hrr4_pms |

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_compute_board_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:308 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_asset_depreciation_milestone | Tùy chỉnh Xboss | models/account_asset.py:19 | Có | 1/0 | - | - | - | - | - | - |
| 3 | hotfix_xb_account_asset_force_linear_amount | Tùy chỉnh Xboss | models/account_asset.py:9 | Có | 1/0 | - | - | - | - | - | - |

### `action_view_sales_invoice`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:965 | Không | - | account_id, default_account_asset_id, default_date, default_invoice_line_ids, default_journal_id, default_journal_type, default_move_type, default_partner_id, name, product_id | - | - | - | - | ref account.view_move_form,base.main_partner; mở account.move |
| 2 | l10n_vn_xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:22 | Có | 0/3 | account_id | - | - | - | - | mã cứng 711 |
| 3 | xb_stock_asset | Tùy chỉnh Xboss | models/account_asset_asset.py:179 | Có | 1/3 | name, price_unit, product_id, quantity | - | - | - | - | - |

### `_check_first_accounting_date`
Decorator: `api.constrains('date_first_accounting', 'first_accounting_date', 'date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:235 | Không | - | - | - | - | - | The first accounting date of asset '%s' cannot be set before the date! | - |
| 2 | xb_stock_asset | Tùy chỉnh Xboss | models/account_asset_asset.py:42 | Có | 0/4 | - | - | - | - | The first depreciation date cannot be set before purchase date/stock input date! | - |

### `_compute_amount_residual`
Decorator: `api.depends('depreciation_milestone_accounting_date', 'state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:861 | Không | - | revaluation_value, value_residual | - | - | - | - | gọi _get_posted_entries_depreciation_amount |
| 2 | xb_account_asset_depreciation_milestone | Tùy chỉnh Xboss | models/account_asset.py:12 | Có | 0/1 | value_residual | - | - | - | - | - |

### `_get_accounting_data_for_asset`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:684 | Không | - | - | - | - | - | - | - |
| 2 | xb_stock_asset | Tùy chỉnh Xboss | models/account_asset_asset.py:91 | Có | 1/2 | disposal_account_id | - | - | - | The following field on Asset Category or on Asset is invalid: Stock Input Account | - |

### `_get_depreciation_line_count`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:378 | Không | - | - | - | - | - | - | - |
| 2 | xb_account_asset_depreciation_milestone | Tùy chỉnh Xboss | models/account_asset.py:25 | Có | 1/0 | - | - | - | - | - | - |

### `_prepare_account_move_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:693 | Không | - | - | - | - | 1 | - | gọi _get_accounting_data_for_asset |
| 2 | xb_stock_asset | Tùy chỉnh Xboss | models/account_asset_asset.py:75 | Có | 1/2 | product_id | - | - | - | - | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:1013 | Có | 0/2 | - | tạo ? | - | 1 | - | - |
| 2 | xb_stock_asset_equipment | Tùy chỉnh Xboss | models/account_asset_asset.py:19 | Có | 0/2 | - | tạo ? | - | - | - | - |

### `create_account_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:765 | Không | - | disposal, state | tạo ? | - | - | This depreciation is already linked to a journal entry. Please post or delete it.; This revaluation is already linked to a journal entry. Please post or delete it. | message_post; gọi _prepare_account_move_vals,write |
| 2 | xb_stock_asset | Tùy chỉnh Xboss | models/account_asset_asset.py:133 | Có | 1/8 | line_ids, ref, stock_move_id | - | - | - | Emptying source location or destination location is not allowed when transfering! | ref xb_stock_asset.stock_location_asset,stock.stock_location_customers; gọi _get_locations,create_stock_move |

### `onchange_category_id_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:940 | Không | - | - | - | - | 1 | - | - |
| 2 | xb_stock_asset | Tùy chỉnh Xboss | models/account_asset_asset.py:65 | Có | 0/2 | stock_input_account_id | - | - | - | - | - |

### `_calculate_data_of_depreciation_line`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:634 | Không | - | - | - | - | 1 | - | - |

### `_check_code_unique`
Decorator: `api.constrains('code')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:301 | Không | - | - | - | - | - | The reference %s already exists. Please enter another one. | - |

### `_check_method_period`
Decorator: `api.constrains('method_period')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:927 | Không | - | - | - | - | - | You cannot validate an Number of Months in a Period with a negative | - |

### `_check_prorata`
Decorator: `api.constrains('prorata', 'method_time')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:921 | Không | - | - | - | - | - | Prorata temporis can be applied only for the "number of depreciations" time method. | - |

### `_check_same_equipment_id`
Decorator: `api.constrains('state', 'equipment_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_asset_equipment | Tùy chỉnh Xboss | models/account_asset_asset.py:11 | Không | - | - | - | - | - | Equipment "%s" for asset exists. | - |

### `_check_same_production_lot_id`
Decorator: `api.constrains('state', 'production_lot_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_asset | Tùy chỉnh Xboss | models/account_asset_asset.py:34 | Không | - | - | - | - | - | Lot/Seria Number '%s' for asset exists. | - |

### `_compute_acquisition_date`
Decorator: `api.depends('original_move_line_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:266 | Không | - | acquisition_date | - | - | - | - | - |

### `_compute_analytic_distribution`
Decorator: `api.depends('job_cost_id', 'job_cost_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_pms | Tùy chỉnh Xboss | models/account_asset.py:11 | Có | 1/1 | - | - | - | - | - | - |

### `_compute_board_undone_dotation_nb`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:366 | Không | - | - | - | - | - | - | - |

### `_compute_can_close_depreciation`
Decorator: `api.depends('state', 'value', 'salvage_value', 'revaluation_value', 'value_residual', 'currency_id', 'depreciation_line_ids.move_id.state', 'depreciation_line_ids.move_id.line_ids.amount_currency')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:883 | Không | - | can_close_depreciation | - | - | - | - | gọi _get_posted_entries_depreciation_amount |

### `_compute_code_by_sequence`
Decorator: `api.depends('state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:288 | Không | - | code | - | - | - | - | - |

### `_compute_date`
Decorator: `api.depends('date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:12 | Không | - | day, month, year | - | - | - | - | gọi write |

### `_compute_depreciation_board`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:381 | Không | - | depreciation_line_ids, move_id | - | - | - | Date of revaluation is not valid, because it is outside the depreciation period! | gọi _compute_board_amount,_compute_board_undone_dotation_nb,_get_depreciation_line_count,write |

### `_compute_depreciation_expense_account_id`
Decorator: `api.depends('category_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:220 | Không | - | depreciation_expense_account_id | - | - | - | - | - |

### `_compute_depreciation_progress`
Decorator: `api.depends('value', 'salvage_value', 'value_residual', 'revaluation_value')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:279 | Không | - | depreciation_progress | - | - | - | - | - |

### `_compute_entry_count`
Decorator: `api.depends('depreciation_line_ids.move_id', 'revaluation_line_ids.move_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:903 | Không | - | entry_count, posted_entry_count | - | - | - | - | - |

### `_compute_product_id`
Decorator: `api.depends('production_lot_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_asset | Tùy chỉnh Xboss | models/account_asset_asset.py:58 | Không | - | product_id | - | - | - | - | - |

### `_compute_revaluation_decrease_account_id`
Decorator: `api.depends('category_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:225 | Không | - | revaluation_decrease_account_id | - | - | - | - | - |

### `_compute_revaluation_increase_account_id`
Decorator: `api.depends('category_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:230 | Không | - | revaluation_increase_account_id | - | - | - | - | - |

### `_compute_value`
Decorator: `api.depends('original_move_line_ids.balance')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:271 | Không | - | value | - | - | - | - | - |

### `_get_locations`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_asset | Tùy chỉnh Xboss | models/account_asset_asset.py:21 | Không | - | - | - | - | - | - | - |

### `_get_posted_entries_depreciation_amount`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:870 | Không | - | - | - | - | - | - | - |

### `_onchange_production_lot_id`
Decorator: `api.onchange('production_lot_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_asset | Tùy chỉnh Xboss | models/account_asset_asset.py:85 | Không | - | category_id, name, product_id | - | - | - | - | - |

### `_return_disposal_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:525 | Không | - | - | - | - | - | - | mở account.move |

### `_unlink_all_unposted_depreciation_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:540 | Không | - | amount, depreciated_value, depreciation_date, depreciation_line_ids, method_end, method_number, move_id, remaining_value, sequence | - | - | - | You cannot perform this action on the asset '%(name)s' that contains posted depreciation lines before %(date)s date.; You have not posted all depreciation lines on the asset '%(name)s' before %(date)s | message_post; gọi _calculate_data_of_depreciation_line |

### `_unlink_except_depreciation_line_ids`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:259 | Không | - | - | - | - | - | You cannot delete a document that contains posted entries. | - |

### `_unlink_except_stock_move_line_ids`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_asset | Tùy chỉnh Xboss | models/account_asset_asset.py:202 | Không | - | - | - | - | - | You cannot delete asset that is already linked to a stock move line! | - |

### `_unlink_if_draft`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:252 | Không | - | - | - | - | - | You cannot delete a document that is in %s state. | - |

### `_update_asset_status_on_equipment`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_asset_equipment | Tùy chỉnh Xboss | models/account_asset_asset.py:30 | Không | - | asset_status | - | - | 1 | - | - |

### `_validate_analytic_distribution`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:484 | Không | - | - | - | - | - | - | - |

### `action_compute_depreciation_board`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:819 | Không | - | - | - | - | - | - | gọi _compute_depreciation_board |

### `action_update_job_cost_on_moves`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hrr4_pms | Tùy chỉnh Xboss | models/account_asset.py:17 | Không | - | analytic_distribution, job_cost_id, job_cost_line_id | - | - | - | - | - |

### `action_view_stock_move_lines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_asset | Tùy chỉnh Xboss | models/account_asset_asset.py:195 | Không | - | - | - | - | - | - | - |

### `button_close_depreciation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:836 | Không | - | state | - | - | - | Only an Accounting Administrator can close the depreciation of an asset.; You can only close the depreciation of "%(name)s" once it is Running and its remaining value is zero (currently %(residual)s). | message_post; gọi write |

### `button_dispose`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:827 | Không | - | - | - | - | - | - | gọi _unlink_all_unposted_depreciation_lines,create_account_move,open_entries |

### `button_sell`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:822 | Không | - | - | - | - | - | - | gọi action_view_sales_invoice |

### `copy_data`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:240 | Có | 2/0 | analytic_distribution, name, original_move_line_ids, value | - | - | 1 | - | - |

### `create_stock_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_asset | Tùy chỉnh Xboss | models/account_asset_asset.py:102 | Không | - | - | tạo ? | - | - | - | - |

### `onchange_category_id`
Decorator: `api.onchange('category_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:933 | Không | - | - | - | - | - | - | gọi onchange_category_id_values |

### `onchange_company_id`
Decorator: `api.onchange('company_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:892 | Không | - | currency_id | - | - | - | - | - |

### `onchange_date_first_accounting`
Decorator: `api.onchange('date_first_accounting')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:896 | Không | - | first_accounting_date | - | - | - | - | - |

### `onchange_method_time`
Decorator: `api.onchange('method_time')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:961 | Không | - | prorata | - | - | - | - | - |

### `open_entries`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:1019 | Không | - | - | - | - | - | - | mở account.move |

### `set_to_draft`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:833 | Không | - | state | - | - | - | - | gọi write |

### `validate`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset.py:493 | Không | - | state | - | - | - | - | message_post; gọi write |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_stock_asset_equipment | Tùy chỉnh Xboss | models/account_asset_asset.py:24 | Có | 0/2 | - | - | - | - | - | gọi _update_asset_status_on_equipment |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_account_asset_asset | Assets | tree,kanban,form | [('category_id.type', '=', 'purchase')] | {'default_type': 'purchase'} | xb_account_asset |
| action_account_asset_asset_sale | Revenue Recognition | tree,kanban,form | [('category_id.type', '=', 'sale')] | {'default_type': 'sale'} | xb_account_asset |
| action_account_asset_asset_expense | Deferred Expense | tree,kanban,form | [('category_id.type', '=', 'expense')] | {'default_type': 'expense'} | xb_account_asset |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_action_account_asset_asset | - | xb_account_asset.menu_finance_assets_depreciation | group_asset_manager | xb_account_asset |
| menu_action_account_asset_asset_sale | - | xb_account_asset.menu_finance_assets_depreciation | xb_account_asset.group_asset_manager | xb_account_asset |
| menu_action_account_asset_asset_expense | - | xb_account_asset.menu_finance_assets_depreciation | xb_account_asset.group_asset_manager | xb_account_asset |

## Báo cáo in

| id | name | report_type | report_name | paperformat | module |
|---|---|---|---|---|---|
| account_asset_card | Account Asset Card (S23-DN) | qweb-pdf | l10n_vn_xb_account_asset.account_asset_card_s23dn | base.paperformat_euro | l10n_vn_xb_account_asset |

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
| account_asset_asset_multi_company_rule | Account Asset multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_account_asset |

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_user` | R--- | xb_account_asset |
| `group_asset_manager` | RWCD | xb_account_asset |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_user` | Show Full Accounting Features | group_account_invoice, group_account_readonly |
| `xb_account_accountant.account.group_account_user` | Accountant | account.group_account_readonly |
| `xb_account_asset.group_asset_manager` | Accounting Assets Management | account.group_account_user |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| hardcoded_account_code | Cao | l10n_vn_xb_account_asset/models/account_asset.py:22 action_view_sales_invoice | Mã cứng: 711 |
| sudo | Trung bình | xb_account_asset/models/account_asset.py:240 copy_data | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_asset/models/account_asset.py:634 _calculate_data_of_depreciation_line | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_account_asset/models/account_asset.py:693 _prepare_account_move_vals | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_stock_asset/models/account_asset_asset.py:133 create_account_move | Tham chiếu cứng: xb_stock_asset.stock_location_asset, stock.stock_location_customers |
| sudo | Trung bình | xb_account_asset/models/account_asset.py:940 onchange_category_id_values | Chạy quyền hệ thống (1 chỗ) |
| env_ref | Trung bình | xb_account_asset/models/account_asset.py:965 action_view_sales_invoice | Tham chiếu cứng: account.view_move_form, base.main_partner |
| sudo | Trung bình | xb_account_asset/models/account_asset.py:1013 create | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_stock_asset_equipment/models/account_asset_asset.py:30 _update_asset_status_on_equipment | Chạy quyền hệ thống (1 chỗ) |
| sensitive_button_no_group | Trung bình | xb_account_asset/views/account_asset_views.xml view_account_asset_asset_form | Nút Confirm (validate) không giới hạn nhóm trên view |
| sensitive_button_no_group | Trung bình | xb_account_asset/views/account_asset_views.xml view_account_asset_asset_form | Nút Set to Draft (set_to_draft) không giới hạn nhóm trên view |
| field_not_on_view | Thấp | xb_account_asset/models/account_asset.py:52 | Trường note không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/models/account_asset.py:184 | Trường move_ids không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_account_asset/models/account_asset.py:7 | Trường day không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_account_asset/models/account_asset.py:8 | Trường month không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_account_asset/models/account_asset.py:9 | Trường year không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_stock_asset/models/account_asset_asset.py:12 | Trường stock_move_line_ids không có trên view nào đã quét |
