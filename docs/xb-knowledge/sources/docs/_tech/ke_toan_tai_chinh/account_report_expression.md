# Hồ sơ kỹ thuật: `account.report.expression`

Mô tả: Accounting Report Expression  
Loại: model  
Thuộc tính: _description=Accounting Report Expression, _rec_name=report_line_name

## Số liệu

- Trường: 16 (Xboss 4, chuẩn bị sửa 1)
- Hàm: 28 (ghi đè hàm chuẩn 1, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 3, 'Trung bình': 1, 'Thấp': 1, 'Thông tin': 1}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| account | Chuẩn Odoo | define | models/account_report.py:515 |
| xb_account | Tùy chỉnh Xboss | extend | models/account_report.py:9 |
| xb_account_reports | Tùy chỉnh Xboss | extend | models/account_report_expression.py:13 |
| l10n_vn_cc1_account_reports | Tùy chỉnh Xboss | extend | models/account_report_profit_loss_cc1.py:49 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Report Line | `report_line_id` | Many2one | Chuẩn Odoo | True | - | - | - | account.report.line | account:520 | - |
| Report Line Name | `report_line_name` | Char | Chuẩn Odoo | - | - | - | related `report_line_id.name` | - | account:521 | - |
| Label | `label` | Char | Chuẩn Odoo | True | - | - | - | - | account:522 | - |
| Computation Engine | `engine` | Selection | Chuẩn Odoo | True | - | - | - | `domain` = Odoo Domain; `tax_tags` = Tax Tags; `aggregation` = Aggregate Other Formulas; `account_codes` = Prefix of Account Codes; `external` = External Value; `custom` = Custom Python Function | account:523 | - |
| Formula | `formula` | Char | Chuẩn Odoo | True | - | - | - | - | account:535 | - |
| Subformula | `subformula` | Char | Chuẩn Odoo | - | - | - | - | - | account:536 | - |
| Date Scope | `date_scope` | Selection | Chuẩn bị ghi đè | True | - | strict_range | - | `from_beginning` = From the very start; `from_fiscalyear` = From the start of the fiscal year; `to_beginning_of_fiscalyear` = At the beginning of the fiscal year; `to_beginning_of_period` = At the beg | account:537 | l10n_vn_cc1_account_reports |
| Figure Type | `figure_type` | Selection | Chuẩn Odoo | - | - | - | - | `FIGURE_TYPE_SELECTION_VALUES` | account:551 | - |
| Is Growth Good when Positive | `green_on_positive` | Boolean | Chuẩn Odoo | - | - | True | - | - | account:552 | - |
| Blank if Zero | `blank_if_zero` | Boolean | Chuẩn Odoo | - | - | - | - | - | account:553 | - |
| Auditable | `auditable` | Boolean | Chuẩn Odoo | - | False | - | compute `_compute_auditable` (lưu) | - | account:554 | - |
| Carry Over To | `carryover_target` | Char | Chuẩn Odoo | - | - | - | - | - | account:557 | - |
| Use Amount Residual | `use_amount_residual` | Boolean | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports:16 | - |
| Use Reconcile | `use_reconcile` | Boolean | Tùy chỉnh Xboss | - | - | False | - | - | xb_account_reports:20 | - |
| Reconcile Domain | `reconcile_domain` | Char | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports:24 | - |
| Description | `description` | Text | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_reports:26 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `auditable` | compute | ['engine'] | account |
| `date_scope` | field_default | strict_range | l10n_vn_cc1_account_reports |
| `green_on_positive` | field_default | True | account |
| `report_line_name` | related | report_line_id.name | - |
| `use_reconcile` | field_default | - | xb_account_reports |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `auditable` | `_compute_auditable` | Có | engine | account/models/account_report.py:595 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_check_carryover_target` | carryover_target, label | You cannot use the field carryover_target in an expression that does not have the label starting with _carryover_; When targeting an expression for carryover, the label of that expression must start with _applied_carryover_ | account/models/account_report.py:577 |
| `_check_domain_formula` | formula | Invalid domain for expression '%s' of line '%s': %s | xb_account/models/account_report.py:19 |
| `_validate_engine` | engine, report_line_id | Groupby feature isn't supported by '%(engine)s' engine. Please remove the groupby value on '%(report_line)s' | account/models/account_report.py:601 |
| `_unlink_archive_used_tags` | - | - | account/models/account_report.py:697 |
| SQL `domain_engine_subformula_required` | CHECK(engine != 'domain' OR subformula IS NOT NULL) | Expressions using 'domain' engine should all have a subformula. | account/models/account_report.py:515 |
| SQL `line_label_uniq` | UNIQUE(report_line_id,label) | The expression label must be unique per report line. | account/models/account_report.py:515 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_check_domain_formula`
Decorator: `api.constrains('formula')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:585 | Không | - | - | - | - | - | Invalid domain for expression '%s' of line '%s': %s | - |
| 2 | xb_account | Tùy chỉnh Xboss | models/account_report.py:19 | Không | - | - | - | - | - | Invalid domain for expression '%s' of line '%s': %s | ghi đè chuẩn |

### `_build_domain_from_options`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_expression.py:395 | Không | - | - | - | - | - | - | - |

### `_cal_expression_engine_aggregation`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_expression.py:224 | Không | - | formula_item | - | - | - | Cannot find expression for '%s'; Cannot find report line has code '%s' | nuốt lỗi |

### `_cal_expression_engine_custom`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_expression.py:349 | Không | - | - | - | - | - | The custom python function %s must be start with '_report_custom' | - |

### `_cal_expression_engine_domain`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_expression.py:92 | Không | - | - | - | 2 | - | - | gọi _get_partial_reconcile_value |

### `_cal_expression_engine_tax_tags`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_expression.py:178 | Không | - | - | - | 1 | - | - | gọi _get_matching_tags |

### `_cal_expression_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_expression.py:29 | Không | - | - | - | - | - | - | gọi _cal_expression_engine_aggregation,_prepare_expression_vals |

### `_check_carryover_target`
Decorator: `api.constrains('carryover_target', 'label')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:577 | Không | - | - | - | - | - | You cannot use the field carryover_target in an expression that does not have the label starting with _carryover_; When targeting an expression for carryover, the label of that expression must start w | - |

### `_compute_auditable`
Decorator: `api.depends('engine')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:595 | Không | - | auditable | - | - | - | - | gọi _get_auditable_engines |

### `_compute_display_name`
Decorator: `api.depends('report_line_name', 'label')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:726 | Không | - | - | - | - | - | - | - |

### `_create_tax_tags`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:618 | Không | - | - | tạo account.account.tag | - | - | - | gọi _get_tags_create_vals |

### `_expand_aggregations`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:731 | Không | - | - | - | - | - | - | - |

### `_format_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_expression.py:374 | Không | - | - | - | - | - | - | - |

### `_get_aggregation_terms_details`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:762 | Không | - | - | - | - | - | Cannot get aggregation details from a line not using 'aggregation' engine | - |

### `_get_auditable_engines`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:611 | Không | - | - | - | - | - | - | - |

### `_get_carryover_target_expression`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:827 | Không | - | - | - | - | - | Could not determine carryover target automatically for expression %s. | - |

### `_get_formula_to_check`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account | Tùy chỉnh Xboss | models/account_report.py:12 | Không | - | - | - | - | - | - | - |

### `_get_matching_tags`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:787 | Không | - | - | - | - | - | - | - |

### `_get_partial_reconcile_value`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_expression.py:499 | Không | - | - | - | - | - | - | gọi _get_partial_values |

### `_get_partial_values`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_expression.py:434 | Không | - | - | - | 1 | - | - | gọi _build_domain_from_options |

### `_get_tags_create_vals`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:802 | Không | - | - | - | - | - | - | - |

### `_handle_subformula`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_expression.py:364 | Không | - | - | - | - | - | - | - |

### `_prepare_expression_vals`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_reports | Tùy chỉnh Xboss | models/account_report_expression.py:51 | Không | - | - | - | - | - | - | gọi _format_value,_handle_subformula |

### `_strip_formula`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:614 | Không | - | formula | - | - | - | - | - |

### `_unlink_archive_used_tags`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:697 | Không | - | tag_ids | - | - | 3 | - | gọi _get_matching_tags |

### `_validate_engine`
Decorator: `api.constrains('engine', 'report_line_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:601 | Không | - | - | - | - | - | Groupby feature isn't supported by '%(engine)s' engine. Please remove the groupby value on '%(report_line)s' | - |

### `create`
Decorator: `api.model_create_multi`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:626 | Có | 1/2 | - | tạo ? | - | - | - | gọi _create_tax_tags,_strip_formula |

### `write`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | account | Chuẩn Odoo | models/account_report.py:642 | Có | 3/5 | - | tạo account.account.tag; tạo account.account.tag | - | - | - | gọi _strip_formula |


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
| raw_sql | Cao | xb_account_reports/models/account_report_expression.py:92 _cal_expression_engine_domain | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports/models/account_report_expression.py:178 _cal_expression_engine_tax_tags | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_account_reports/models/account_report_expression.py:434 _get_partial_values | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| silent_except | Trung bình | xb_account_reports/models/account_report_expression.py:224 _cal_expression_engine_aggregation | Bắt lỗi rồi bỏ qua im lặng |
| todo_debug | Thấp | xb_account_reports/models/account_report_expression.py:51 _prepare_expression_vals | Có TODO/FIXME hoặc lệnh print |
| overrides_core | Thông tin | xb_account/models/account_report.py:19 _check_domain_formula | Ghi đè hàm chuẩn Odoo |
