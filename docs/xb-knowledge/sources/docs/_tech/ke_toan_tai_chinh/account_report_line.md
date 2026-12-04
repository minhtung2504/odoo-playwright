# Hồ sơ kỹ thuật: `account.report.line`

Mô tả: Accounting Report Line  
Loại: model  
Thuộc tính: _description=Accounting Report Line, _order=sequence, id

## Số liệu

- Trường: 28 (Xboss 9, chuẩn bị sửa 0)
- Hàm: 20 (ghi đè hàm chuẩn 0, ghi đè không gọi super 1)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 3, 'Trung bình': 0, 'Thấp': 1, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/account_report.py:294 |
| xb_account_reports | Tùy chỉnh Xboss | extend | models/account_report_line.py:10 |
| hotfix_xb_account_reports | Tùy chỉnh Xboss | extend | models/account_report_line.py:4 |
| l10n_vn_xb_account_reports_tt200 | Tùy chỉnh Xboss | extend | models/account_report_lines.py:4 |
| l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/account_report_profit_loss_cc1.py:21 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Name | `name` | Char | Chuẩn Odoo | True | - | - | - | - | account:299 | - |
| Expressions | `expression_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.report.expression | account:300 | - |
| Parent Report | `report_id` | Many2one | Chuẩn Odoo | True | False | - | compute `_compute_report_id` (lưu) | account.report | account:301 | - |
| Level | `hierarchy_level` | Integer | Chuẩn Odoo | True | False | - | compute `_compute_hierarchy_level` (lưu) | - | account:312 | - |
| Parent Line | `parent_id` | Many2one | Chuẩn Odoo | - | - | - | - | account.report.line | account:321 | - |
| Child Lines | `children_ids` | One2many | Chuẩn Odoo | - | - | - | - | account.report.line | account:322 | - |
| Group By | `groupby` | Char | Chuẩn Odoo | - | - | - | - | - | account:323 | - |
| User Group By | `user_groupby` | Char | Chuẩn Odoo | - | False | - | compute `_compute_user_groupby` (lưu) | - | account:324 | - |
| Sequence | `sequence` | Integer | Chuẩn Odoo | - | - | - | - | - | account:329 | - |
| Code | `code` | Char | Chuẩn Odoo | - | - | - | - | - | account:330 | - |
| Foldable | `foldable` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:331 | - |
| Print On New Page | `print_on_new_page` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:332 | - |
| Action | `action_id` | Many2one | Chuẩn Odoo | - | - | - | - | ir.actions.actions | account:333 | - |
| Hide if Zero | `hide_if_zero` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:334 | - |
| Domain Formula Shortcut | `domain_formula` | Char | Chuẩn Odoo | - | - | - | - | - | account:335 | - |
| Account Codes Formula Shortcut | `account_codes_formula` | Char | Chuẩn Odoo | - | - | - | - | - | account:336 | - |
| Aggregation Formula Shortcut | `aggregation_formula` | Char | Chuẩn Odoo | - | - | - | - | - | account:337 | - |
| External Formula Shortcut | `external_formula` | Char | Chuẩn Odoo | - | - | - | - | - | account:338 | - |
| Tax Tags Formula Shortcut | `tax_tags_formula` | Char | Chuẩn Odoo | - | - | - | - | - | account:339 | - |
| Display Code | `display_code` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports:13 | - |
| Include Empty Row? | `has_empty_row` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports:17 | - |
| Show On Print Document | `show_on_print_document` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_account_reports:19 | - |
| Duration Term | `duration_term` | Selection | Tùy chỉnh Xboss | True | - | none | - | `none` = N/A; `duration_3mo_orless` = 3 Months or less; `duration_4mo_to_12mo` = more than 3 month & less than 12 months; `duration_more_3mo` = more than 3 months; `duration_3mo_orless_matured` = Orig | xb_account_reports:21 | - |
| Duration Term Date Field | `duration_term_date_field` | Char | Tùy chỉnh Xboss | True | - | date_maturity | - | - | xb_account_reports:29 | - |
| Duration Term Direction | `duration_term_direction` | Selection | Tùy chỉnh Xboss | - | - | - | - | `past` = To the Past; `future` = To the Future | xb_account_reports:31 | - |
| Duration Term Base On | `duration_term_account_type` | Selection | Tùy chỉnh Xboss | - | - | all | - | `all` = All; `not_asset_cash` = Not Bank and Cash; `asset_cash` = Bank and Cash | xb_account_reports:37 | - |
| Visible | `visible` | Boolean | Tùy chỉnh Xboss | - | - | True | - | - | xb_account_reports:43 | hotfix_xb_account_reports |
| Duration Term Reference | `duration_term_reference` | Selection | Tùy chỉnh Xboss | True | - | report_date | - | `report_date` = Reporting Date; `move_line_date` = Journal Item Date | xb_account_reports:44 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `duration_term` | field_default | none | xb_account_reports |
| `duration_term_account_type` | field_default | all | xb_account_reports |
| `duration_term_date_field` | field_default | date_maturity | xb_account_reports |
| `duration_term_reference` | field_default | report_date | xb_account_reports |
| `hierarchy_level` | compute | ['parent_id.hierarchy_level'] | account |
| `report_id` | compute | ['parent_id.report_id'] | account |
| `show_on_print_document` | field_default | True | xb_account_reports |
| `user_groupby` | compute | ['groupby', 'expression_ids.engine'] | account |
| `visible` | field_default | True | hotfix_xb_account_reports |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `report_id` | `_compute_report_id` | Có | parent_id.report_id | account/models/account_report.py:355 |
| `hierarchy_level` | `_compute_hierarchy_level` | Có | parent_id.hierarchy_level | account/models/account_report.py:346 |
| `user_groupby` | `_compute_user_groupby` | Có | groupby, expression_ids.engine | account/models/account_report.py:361 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_validate_groupby_no_child` | parent_id | A line cannot have both children and a groupby value (line '%s'). | account/models/account_report.py:371 |
| `_validate_groupby` | groupby, user_groupby | - | account/models/account_report.py:377 |
| `_check_parent_line` | parent_id | Line "%s" defines itself as its parent. | account/models/account_report.py:381 |
| `_unlink_child_expressions` | - | - | account/models/account_report.py:505 |
| SQL `code_uniq` | unique (report_id, code) | A report line with the same code already exists. | account/models/account_report.py:294 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_report_line_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_line.py:55 | Không | - | - | - | - | - | - | gọi _build_line_columns |
| 2 | hotfix_xb_account_reports | Tùy chỉnh Xboss | models/account_report_line.py:10 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _build_line_columns |
| 3 | l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | models/account_report_profit_loss_cc1.py:24 | Có | 0/13 | - | - | - | - | - | - |

### `_build_line_columns`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_line.py:118 | Không | - | - | - | - | - | - | - |

### `_check_parent_line`
Decorator: `api.constrains('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:381 | Không | - | - | - | - | - | Line "%s" defines itself as its parent. | - |

### `_compute_hierarchy_level`
Decorator: `api.depends('parent_id.hierarchy_level')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:346 | Không | - | hierarchy_level | - | - | - | - | - |

### `_compute_report_id`
Decorator: `api.depends('parent_id.report_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:355 | Không | - | report_id | - | - | - | - | - |

### `_compute_user_groupby`
Decorator: `api.depends('groupby', 'expression_ids.engine')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:361 | Không | - | user_groupby | - | - | - | - | - |

### `_copy_hierarchy`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:385 | Không | - | - | - | - | - | - | gọi _get_copied_code |

### `_create_report_expression`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:444 | Không | - | figure_type | tạo account.report.expression | - | - | - | ref m['xmlid'] |

### `_get_copied_code`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:416 | Không | - | - | - | - | - | - | - |

### `_inverse_account_codes_formula`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:438 | Không | - | - | - | - | - | - | gọi _create_report_expression |

### `_inverse_aggregation_formula`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:432 | Không | - | - | - | - | - | - | gọi _create_report_expression |

### `_inverse_aggregation_tax_formula`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:435 | Không | - | - | - | - | - | - | gọi _create_report_expression |

### `_inverse_domain_formula`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:429 | Không | - | - | - | - | - | - | gọi _create_report_expression |

### `_inverse_external_formula`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:441 | Không | - | - | - | - | - | - | gọi _create_report_expression |

### `_prepare_duration_term_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_line.py:353 | Không | - | - | - | - | - | - | gọi _prepare_move_line_date_duration_term_domain |

### `_prepare_move_line_date_duration_term_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_line.py:492 | Không | - | - | - | 1 | - | - | - |

### `_unlink_child_expressions`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:505 | Không | - | - | - | - | - | - | - |

### `_validate_groupby`
Decorator: `api.constrains('groupby', 'user_groupby')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:377 | Không | - | - | - | - | - | - | - |

### `_validate_groupby_no_child`
Decorator: `api.constrains('parent_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:371 | Không | - | - | - | - | - | A line cannot have both children and a groupby value (line '%s'). | - |

### `get_expanded_lines`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_line.py:163 | Không | - | key | - | 2 | - | - | - |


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

không có

## Quyền truy cập

| Nhóm | Quyền (Đọc, Ghi, Tạo, Xóa) | Module |
|---|---|---|
| `account.group_account_readonly` | R--- | account |
| `account.group_account_manager` | RWCD | account |

| Nhóm | Tên | Bao gồm nhóm |
|---|---|---|
| `account.group_account_readonly` | Show Accounting Features - Readonly | base.group_user |
| `account.group_account_manager` | Billing Administrator | group_account_invoice |
| `xb_account_accountant.account.group_account_readonly` | Auditor - Readonly | - |
| `xb_account_accountant.account.group_account_manager` | Administrator | account.group_account_invoice, account.group_account_user |
| `xb_account_asset.account.group_account_manager` | - | group_asset_manager |

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| override_without_super | Cao | hotfix_xb_account_reports/models/account_report_line.py:10 _prepare_report_line_vals | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | xb_account_reports/models/account_report_line.py:163 get_expanded_lines | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports/models/account_report_line.py:492 _prepare_move_line_date_duration_term_domain | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| todo_debug | Thấp | xb_account_reports/models/account_report_line.py:163 get_expanded_lines | Có TODO/FIXME hoặc lệnh print |
