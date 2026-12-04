# Hồ sơ kỹ thuật: `account.asset.depreciation.line`

Mô tả: Asset Depreciation Line  
Loại: model  
Kế thừa: `analytic.mixin`  
Thuộc tính: _description=Asset Depreciation Line, _order=depreciation_date, sequence

## Số liệu

- Trường: 22 (Xboss 22, chuẩn bị sửa 0)
- Hàm: 9 (ghi đè hàm chuẩn 0, ghi đè không gọi super 0)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 1
- Phát hiện: {'Cao': 0, 'Trung bình': 2, 'Thấp': 7, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_account_asset | Tùy chỉnh Xboss | define | models/account_asset_depreciation_line.py:8 |
| analytic_distribution_extended | Tùy chỉnh Xboss | extend | models/account_asset_depreciation_line.py:5 |
| l10n_vn_xb_account_asset | Tùy chỉnh Xboss | extend | models/account_asset_depreciation_line.py:4 |
| xb_account_analytic_enforce | Tùy chỉnh Xboss | extend | models/account_asset.py:18 |
| xb_account_asset_depreciation_milestone | Tùy chỉnh Xboss | extend | models/account_asset_depreciation_line.py:6 |
| xb_stock_asset | Tùy chỉnh Xboss | extend | models/account_asset_depreciation_line.py:4 |
| hrr4_pms | Tùy chỉnh Xboss | extend | models/account_asset.py:36 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|
| Depreciation Name | `name` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_name` (lưu) | - | xb_account_asset:13 | - |
| - | `sequence` | Integer | Tùy chỉnh Xboss | True | - | - | - | - | xb_account_asset:14 | - |
| Asset | `asset_id` | Many2one | Tùy chỉnh Xboss | True | - | - | - | account.asset.asset | xb_account_asset:15 | - |
| Company | `company_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `asset_id.company_id` | res.company | xb_account_asset:16 | - |
| State of Asset | `parent_state` | Selection | Tùy chỉnh Xboss | - | False | - | related `asset_id.state` | - | xb_account_asset:17 | - |
| Currency | `currency_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `asset_id.currency_id` | res.currency | xb_account_asset:18 | - |
| Current Depreciation | `amount` | Monetary | Tùy chỉnh Xboss | True | - | - | - | - | xb_account_asset:19 | - |
| Next Period Depreciation | `remaining_value` | Monetary | Tùy chỉnh Xboss | True | - | - | - | - | xb_account_asset:20 | - |
| Cumulative Depreciation | `depreciated_value` | Monetary | Tùy chỉnh Xboss | True | - | - | - | - | xb_account_asset:21 | - |
| Accounting Date | `depreciation_date` | Date | Tùy chỉnh Xboss | - | - | - | - | - | xb_account_asset:22 | - |
| Depreciation Entry | `move_id` | Many2one | Tùy chỉnh Xboss | - | - | - | - | account.move | xb_account_asset:23 | - |
| Depreciation Entry Status | `move_check` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_move_check` (lưu) | - | xb_account_asset:24 | - |
| Posted | `move_posted_check` | Boolean | Tùy chỉnh Xboss | - | - | - | compute `_compute_move_posted_check` (lưu) | - | xb_account_asset:31 | - |
| Asset Stopped Depreciating | `disposal` | Boolean | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_asset:32 | - |
| Number of Months in a Period | `method_period` | Integer | Tùy chỉnh Xboss | - | True | - | - | - | xb_account_asset:35 | - |
| Asset Original Currency | `asset_value_currency` | Monetary | Tùy chỉnh Xboss | - | - | - | related `asset_id.value` | - | xb_account_asset:38 | - |
| Type | `type` | Selection | Tùy chỉnh Xboss | - | - | - | related `asset_id.type` | - | xb_account_asset:42 | - |
| - | `category_id` | Many2one | Tùy chỉnh Xboss | - | - | - | related `asset_id.category_id` | - | xb_account_asset:43 | - |
| Analytic Distribution Add | `custom_analytic_distribution` | Json | Tùy chỉnh Xboss | - | - | - | - | - | analytic_distribution_extended:9 | - |
| Day | `day` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_date` | - | l10n_vn_xb_account_asset:7 | - |
| Month | `month` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_date` | - | l10n_vn_xb_account_asset:8 | - |
| Year | `year` | Char | Tùy chỉnh Xboss | - | - | - | compute `_compute_date` | - | l10n_vn_xb_account_asset:9 | - |

## Giá trị mặc định và tự động điền

| Trường | Nguồn | Giá trị / điều kiện | Ở đâu |
|---|---|---|---|
| `asset_value_currency` | related | asset_id.value | - |
| `category_id` | related | asset_id.category_id | - |
| `company_id` | related | asset_id.company_id | - |
| `currency_id` | related | asset_id.currency_id | - |
| `day` | compute | ['depreciation_date'] | l10n_vn_xb_account_asset |
| `month` | compute | ['depreciation_date'] | l10n_vn_xb_account_asset |
| `move_check` | compute | ['move_id.asset_depreciation_ids'] | xb_account_asset |
| `move_posted_check` | compute | ['move_id.state'] | xb_account_asset |
| `name` | compute | ['asset_id'] | xb_account_asset |
| `parent_state` | related | asset_id.state | - |
| `type` | related | asset_id.type | - |
| `year` | compute | ['depreciation_date'] | l10n_vn_xb_account_asset |

## Trường tính toán

| Trường | Hàm | Lưu | Phụ thuộc | Ở đâu |
|---|---|---|---|---|
| `name` | `_compute_name` | Có | asset_id | xb_account_asset/models/account_asset_depreciation_line.py:167 |
| `move_check` | `_compute_move_check` | Có | move_id.asset_depreciation_ids | xb_account_asset/models/account_asset_depreciation_line.py:46 |
| `move_posted_check` | `_compute_move_posted_check` | Có | move_id.state | xb_account_asset/models/account_asset_depreciation_line.py:51 |
| `day` | `_compute_date` | Không | depreciation_date | l10n_vn_xb_account_asset/models/account_asset_depreciation_line.py:12 |
| `month` | `_compute_date` | Không | depreciation_date | l10n_vn_xb_account_asset/models/account_asset_depreciation_line.py:12 |
| `year` | `_compute_date` | Không | depreciation_date | l10n_vn_xb_account_asset/models/account_asset_depreciation_line.py:12 |

## Ràng buộc

| Hàm / ràng buộc | Trường | Thông báo lỗi | Ở đâu |
|---|---|---|---|
| `_unlink_except_move_check_and_posted_or_force_delete` | - | - | xb_account_asset/models/account_asset_depreciation_line.py:157 |

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_prepare_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset_depreciation_line.py:73 | Không | - | - | - | - | 1 | - | - |
| 2 | xb_account_analytic_enforce | Tùy chỉnh Xboss | models/account_asset.py:21 | Có | 0/1 | - | - | - | - | - | - |
| 3 | xb_stock_asset | Tùy chỉnh Xboss | models/account_asset_depreciation_line.py:7 | Có | 1/3 | product_id | - | - | - | - | - |
| 4 | hrr4_pms | Tùy chỉnh Xboss | models/account_asset.py:39 | Có | 0/3 | - | - | - | - | - | - |

### `create_move`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset_depreciation_line.py:55 | Không | - | move_check, move_id | tạo account.move | - | - | This depreciation is already linked to a journal entry. Please post or delete it. | gọi _prepare_move |
| 2 | xb_account_asset_depreciation_milestone | Tùy chỉnh Xboss | models/account_asset_depreciation_line.py:9 | Có | 2/0 | - | - | - | - | - | - |

### `_compute_date`
Decorator: `api.depends('depreciation_date')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | l10n_vn_xb_account_asset | Tùy chỉnh Xboss | models/account_asset_depreciation_line.py:12 | Không | - | day, month, year | - | - | - | - | - |

### `_compute_move_check`
Decorator: `api.depends('move_id.asset_depreciation_ids')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset_depreciation_line.py:46 | Không | - | move_check | - | - | - | - | - |

### `_compute_move_posted_check`
Decorator: `api.depends('move_id.state')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset_depreciation_line.py:51 | Không | - | move_posted_check | - | - | - | - | - |

### `_compute_name`
Decorator: `api.depends('asset_id')`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset_depreciation_line.py:167 | Không | - | name | - | - | - | - | - |

### `_unlink_except_move_check_and_posted_or_force_delete`
Decorator: `api.ondelete(at_uninstall=False)`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset_depreciation_line.py:157 | Không | - | - | - | - | - | - | - |

### `log_message_when_posted`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset_depreciation_line.py:137 | Không | - | - | - | - | - | - | message_post |

### `post_lines_and_close_asset`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_account_asset | Tùy chỉnh Xboss | models/account_asset_depreciation_line.py:129 | Không | - | state | - | - | - | - | message_post; gọi log_message_when_posted |


## Action mở màn hình

| id | name | view_mode | domain | context | module |
|---|---|---|---|---|---|
| action_account_asset_depreciation_report | Asset Depreciation Analysis | pivot | - | {'search_default_ftr_current': 1,} | xb_account_asset |
| action_account_asset_depreciation_line | Asset Depreciation | tree,form,kanban,pivot | - | - | xb_account_asset |

## Menu

| id | name | parent | groups | module |
|---|---|---|---|---|
| menu_account_asset_depreciation_report | Asset Depreciation | account.account_reports_management_menu | - | xb_account_asset |
| menu_account_asset_depreciation_line | - | xb_account_asset.menu_finance_assets_depreciation | xb_account_asset.group_asset_manager | xb_account_asset |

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
| account_asset_depreciation_line_multi_company_rule | Asset Depreciation Line multi-company | [('company_id', 'in', company_ids + [False])] | - | - | xb_account_asset |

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
| sudo | Trung bình | xb_account_asset/models/account_asset_depreciation_line.py:73 _prepare_move | Chạy quyền hệ thống (1 chỗ) |
| stacked_overrides | Trung bình | _prepare_move | 4 module Xboss lần lượt ghi đè hàm này (xb_account_asset, xb_account_analytic_enforce, xb_stock_asset, hrr4_pms); chỉ bản cuối và các tầng nó gọi super mới có hiệu lực |
| field_not_on_view | Thấp | xb_account_asset/models/account_asset_depreciation_line.py:14 | Trường sequence không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/models/account_asset_depreciation_line.py:16 | Trường company_id không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/models/account_asset_depreciation_line.py:35 | Trường method_period không có trên view nào đã quét |
| field_not_on_view | Thấp | xb_account_asset/models/account_asset_depreciation_line.py:42 | Trường type không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_account_asset/models/account_asset_depreciation_line.py:7 | Trường day không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_account_asset/models/account_asset_depreciation_line.py:8 | Trường month không có trên view nào đã quét |
| field_not_on_view | Thấp | l10n_vn_xb_account_asset/models/account_asset_depreciation_line.py:9 | Trường year không có trên view nào đã quét |
