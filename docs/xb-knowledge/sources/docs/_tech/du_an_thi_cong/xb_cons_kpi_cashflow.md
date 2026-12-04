# Hồ sơ kỹ thuật: `xb.cons.kpi.cashflow`

Mô tả: Project Cash-In / Cash-Out Report  
Loại: abstract  
Thuộc tính: _description=Project Cash-In / Cash-Out Report

## Số liệu

- Trường: 0 (Xboss 0, chuẩn bị sửa 0)
- Hàm: 38 (ghi đè hàm chuẩn 0, ghi đè không gọi super 27)
- Nút: 0 (Xboss 0); báo cáo 0; cron 0; record rule 0
- Phát hiện: {'Cao': 31, 'Trung bình': 10, 'Thấp': 0, 'Thông tin': 0}

## Module đóng góp (theo thứ tự nạp)

| Module | Nguồn | Kiểu | File:dòng |
|---|---|---|---|
| xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | define | models/kpi_cashflow.py:356 |
| xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | extend | models/kpi_cashflow_view.py:272 |
| hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | extend | models/kpi_cashflow.py:115 |
| hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | extend | models/kpi_cashflow_view.py:278 |
| hotfix_xb_website_cons_kpi_dashboard_1 | Tùy chỉnh Xboss | extend | models/kpi_cashflow.py:10 |
| hotfix_xb_website_cons_kpi_dashboard_2 | Tùy chỉnh Xboss | extend | models/kpi_cashflow.py:10 |
| hotfix_xb_website_cons_kpi_dashboard_05 | Tùy chỉnh Xboss | extend | models/kpi_cashflow.py:6 |
| hotfix_xb_website_cons_kpi_dashboard_3 | Tùy chỉnh Xboss | extend | models/kpi_cashflow.py:44 |
| hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | extend | models/kpi_cashflow.py:15 |
| hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | extend | models/kpi_cashflow_view.py:19 |
| hotfix_xb_website_cons_kpi_dashboard_07 | Tùy chỉnh Xboss | extend | models/kpi_cashflow.py:7 |

## Trường

| Nhãn | Tên kỹ thuật | Kiểu | Nguồn | Bắt buộc | Chỉ đọc | Mặc định | Tính / liên kết | Giá trị chọn / model | Định nghĩa | Sửa bởi |
|---|---|---|---|---|---|---|---|---|---|---|

## Nút trên view

| Nhãn | Hàm / action | Kiểu | Hiện khi (invisible/attrs/states) | Nhóm | Xác nhận | Module |
|---|---|---|---|---|---|---|

## Chuỗi hàm và ghi đè

Thứ tự theo module nạp trước đến nạp sau; khi chạy, bản nạp sau gọi vào trước rồi đi xuống qua super().

### `_section`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:817 | Không | - | rows | - | - | - | - | gọi _aggregate,_group_header,_group_key,_row,_sort_key |
| 2 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/kpi_cashflow.py:195 | Không | - | rows | - | - | - | - | **ghi đè không super**; gọi _aggregate,_group_header,_group_key,_row |
| 3 | hotfix_xb_website_cons_kpi_dashboard_2 | Tùy chỉnh Xboss | models/kpi_cashflow.py:62 | Có | 0/2 | - | - | - | - | - | - |
| 4 | hotfix_xb_website_cons_kpi_dashboard_05 | Tùy chỉnh Xboss | models/kpi_cashflow.py:10 | Có | 0/2 | - | - | - | - | - | - |
| 5 | hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | models/kpi_cashflow.py:179 | Có | 0/2 | - | - | - | - | - | - |

### `_cf_export_url`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:423 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:440 | Không | - | - | - | - | - | - | **ghi đè không super** |
| 3 | hotfix_xb_website_cons_kpi_dashboard_3 | Tùy chỉnh Xboss | models/kpi_cashflow.py:87 | Không | - | - | - | - | - | - | **ghi đè không super** |
| 4 | hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:23 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_cf_row`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:429 | Không | - | - | - | - | - | - | gọi _cf_paces |
| 2 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:446 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _cf_paces |
| 3 | hotfix_xb_website_cons_kpi_dashboard_2 | Tùy chỉnh Xboss | models/kpi_cashflow.py:85 | Có | 0/5 | race_sub, sub | - | - | - | - | gọi _cf_paces |
| 4 | hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:34 | Có | 0/2 | manager_name | - | - | - | - | - |

### `_get_cashflow_board_xlsx_report`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:526 | Không | - | - | - | - | - | - | gọi _get_cashflow_view |
| 2 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:542 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _get_cashflow_view |
| 3 | hotfix_xb_website_cons_kpi_dashboard_3 | Tùy chỉnh Xboss | models/kpi_cashflow.py:99 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _get_cashflow_view |
| 4 | hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:39 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _get_cashflow_view |

### `_build_project_rows`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:728 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/kpi_cashflow.py:119 | Không | - | - | - | - | - | - | **ghi đè không super** |
| 3 | hotfix_xb_website_cons_kpi_dashboard_2 | Tùy chỉnh Xboss | models/kpi_cashflow.py:28 | Có | 0/3 | - | - | - | - | - | gọi _hotfix_opening_project_ids |

### `_cf_global_filter`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:401 | Không | - | - | - | - | - | - | gọi _cf_option_key |
| 2 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:417 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _cf_option_key |
| 3 | hotfix_xb_website_cons_kpi_dashboard_2 | Tùy chỉnh Xboss | models/kpi_cashflow.py:102 | Có | 0/2 | - | - | - | - | - | - |

### `_cf_paces`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:476 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:494 | Không | - | - | - | - | - | - | **ghi đè không super** |
| 3 | hotfix_xb_website_cons_kpi_dashboard_2 | Tùy chỉnh Xboss | models/kpi_cashflow.py:72 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_collect_project_meta`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:684 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_2 | Tùy chỉnh Xboss | models/kpi_cashflow.py:43 | Có | 0/5 | - | - | - | 1 | - | - |
| 3 | hotfix_xb_website_cons_kpi_dashboard_3 | Tùy chỉnh Xboss | models/kpi_cashflow.py:48 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_dimension_options`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:932 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_05 | Tùy chỉnh Xboss | models/kpi_cashflow.py:18 | Có | 0/2 | - | - | - | - | - | - |
| 3 | hotfix_xb_website_cons_kpi_dashboard_3 | Tùy chỉnh Xboss | models/kpi_cashflow.py:78 | Có | 0/2 | - | - | - | - | - | - |

### `_get_opening_balances`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:631 | Không | - | - | - | - | - | - | gọi _query_actual,_query_plan |
| 2 | hotfix_xb_website_cons_kpi_dashboard_1 | Tùy chỉnh Xboss | models/kpi_cashflow.py:13 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _query_actual,_query_plan |
| 3 | hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | models/kpi_cashflow.py:158 | Có | 0/4 | - | - | - | - | - | - |

### `_aggregate`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:778 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/kpi_cashflow.py:170 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_apply_dimension_filters`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:917 | Không | - | - | - | - | - | - | gọi _dimension_options |
| 2 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/kpi_cashflow.py:238 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _dimension_options |

### `_cf_card`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:513 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:529 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_cf_filter_id`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:398 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:414 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_cf_option_key`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:394 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:410 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_cf_section`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:489 | Không | - | pager, race, race_start | - | - | - | - | gọi _cf_row,_cf_url |
| 2 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:507 | Không | - | pager, race, race_start | - | - | - | - | **ghi đè không super**; gọi _cf_row,_cf_url |

### `_cf_url`
Decorator: `staticmethod`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:411 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:428 | Không | - | - | - | - | - | - | **ghi đè không super** |

### `_clamp_to_opening_anchor`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:612 | Không | - | - | - | - | 1 | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | models/kpi_cashflow.py:141 | Không | - | - | - | - | 1 | - | **ghi đè không super** |

### `_completeness`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:884 | Không | - | - | - | - | - | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_2 | Tùy chỉnh Xboss | models/kpi_cashflow.py:36 | Có | 1/0 | - | - | - | - | - | gọi _hotfix_opening_project_ids |

### `_get_cashflow_view`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:275 | Không | - | from_month, from_year, to_month, to_year | - | - | - | - | gọi _cf_card,_cf_export_url,_cf_filter_id,_cf_global_filter,_cf_option_key,_cf_row |
| 2 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/kpi_cashflow_view.py:283 | Không | - | from_month, from_year, to_month, to_year | - | - | - | - | **ghi đè không super**; gọi _cf_card,_cf_export_url,_cf_filter_id,_cf_global_filter,_cf_option_key,_cf_row |

### `_get_cashflow_xlsx_report`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_website_cons_kpi_dashboard_2 | Tùy chỉnh Xboss | models/kpi_cashflow.py:111 | Có | 0/1 | - | - | - | - | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_3 | Tùy chỉnh Xboss | models/kpi_cashflow.py:93 | Không | - | - | - | - | - | - | **ghi đè không super**; gọi _get_cashflow_board_xlsx_report |

### `_monthly_cumulative`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:952 | Không | - | kind | - | - | - | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_04 | Tùy chỉnh Xboss | models/kpi_cashflow.py:255 | Không | - | kind | - | - | - | - | **ghi đè không super** |

### `_opening_project_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:606 | Không | - | - | - | - | 1 | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | models/kpi_cashflow.py:135 | Không | - | - | - | - | 1 | - | **ghi đè không super** |

### `_query_actual`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:506 | Không | - | - | - | 1 | - | - | gọi _opening_project_ids |
| 2 | hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | models/kpi_cashflow.py:21 | Có | 0/3 | - | - | - | - | - | gọi _cashflow_analytic_projects,_query_loan_cash_out |

### `_query_loan_cash_out`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | models/kpi_cashflow.py:54 | Không | - | - | - | 1 | - | - | - |
| 2 | hotfix_xb_website_cons_kpi_dashboard_07 | Tùy chỉnh Xboss | models/kpi_cashflow.py:10 | Không | - | - | - | 1 | - | - | **ghi đè không super** |

### `get_cashflow_data`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:365 | Không | - | - | - | - | - | You do not have access to the KPI Board. | gọi _apply_dimension_filters,_build_project_rows,_business_units,_clamp_to_opening_anchor,_collect_project_meta,_completeness |
| 2 | hotfix_xb_website_cons_kpi_dashboard_2 | Tùy chỉnh Xboss | models/kpi_cashflow.py:14 | Có | 0/0 | - | - | - | - | - | - |

### `_business_units`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:901 | Không | - | - | - | - | - | - | - |

### `_cashflow_analytic_projects`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_website_cons_kpi_dashboard_06 | Tùy chỉnh Xboss | models/kpi_cashflow.py:40 | Không | - | - | - | - | - | - | gọi _opening_project_ids |

### `_empty_flows`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:795 | Không | - | - | - | - | - | - | - |

### `_get_thresholds`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:435 | Không | - | - | - | - | - | - | - |

### `_group_header`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:872 | Không | - | - | - | - | - | - | - |

### `_group_key`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:866 | Không | - | - | - | - | - | - | - |

### `_hotfix_opening_project_ids`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_website_cons_kpi_dashboard_2 | Tùy chỉnh Xboss | models/kpi_cashflow.py:23 | Không | - | - | - | - | 1 | - | - |

### `_query_plan`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:448 | Không | - | (row['project_id'], _month_key(row['year'], row['month'])) | - | 2 | - | - | - |

### `_query_reference_month`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:715 | Không | - | - | - | - | - | - | gọi _query_actual,_query_plan |

### `_row`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:802 | Không | - | - | - | - | - | - | gọi _empty_flows |

### `_sort_key`
Decorator: `api.model`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | xb_website_cons_kpi_dashboard | Tùy chỉnh Xboss | models/kpi_cashflow.py:862 | Không | - | - | - | - | - | - | gọi _aggregate |

### `_xlsx_write_cashflow_sheet`

| # | Module | Nguồn | File:dòng | super() | Trước/sau super | Ghi trường | Sinh / ghi model khác | SQL | sudo | Lỗi báo | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | hotfix_xb_website_cons_kpi_dashboard_2 | Tùy chỉnh Xboss | models/kpi_cashflow.py:115 | Có | 0/0 | - | - | - | - | - | - |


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

## Ứng viên phát hiện hiện trạng (máy sinh, cần người xác nhận)

| Loại | Mức gợi ý | Vị trí | Chi tiết |
|---|---|---|---|
| raw_sql | Cao | xb_website_cons_kpi_dashboard/models/kpi_cashflow.py:448 _query_plan | 2 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| raw_sql | Cao | xb_website_cons_kpi_dashboard/models/kpi_cashflow.py:506 _query_actual | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_06/models/kpi_cashflow.py:135 _opening_project_ids | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_06/models/kpi_cashflow.py:141 _clamp_to_opening_anchor | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_1/models/kpi_cashflow.py:13 _get_opening_balances | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_3/models/kpi_cashflow.py:48 _collect_project_meta | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/kpi_cashflow.py:119 _build_project_rows | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/kpi_cashflow.py:170 _aggregate | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/kpi_cashflow.py:195 _section | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/kpi_cashflow.py:238 _apply_dimension_filters | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/kpi_cashflow.py:255 _monthly_cumulative | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/kpi_cashflow_view.py:283 _get_cashflow_view | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/kpi_cashflow_view.py:410 _cf_option_key | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/kpi_cashflow_view.py:414 _cf_filter_id | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/kpi_cashflow_view.py:417 _cf_global_filter | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/kpi_cashflow_view.py:428 _cf_url | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/kpi_cashflow_view.py:440 _cf_export_url | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_3/models/kpi_cashflow.py:87 _cf_export_url | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_06/models/kpi_cashflow_view.py:23 _cf_export_url | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/kpi_cashflow_view.py:446 _cf_row | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/kpi_cashflow_view.py:494 _cf_paces | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_2/models/kpi_cashflow.py:72 _cf_paces | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/kpi_cashflow_view.py:507 _cf_section | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/kpi_cashflow_view.py:529 _cf_card | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_04/models/kpi_cashflow_view.py:542 _get_cashflow_board_xlsx_report | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_3/models/kpi_cashflow.py:99 _get_cashflow_board_xlsx_report | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_06/models/kpi_cashflow_view.py:39 _get_cashflow_board_xlsx_report | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_3/models/kpi_cashflow.py:93 _get_cashflow_xlsx_report | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | hotfix_xb_website_cons_kpi_dashboard_06/models/kpi_cashflow.py:54 _query_loan_cash_out | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| override_without_super | Cao | hotfix_xb_website_cons_kpi_dashboard_07/models/kpi_cashflow.py:10 _query_loan_cash_out | Ghi đè không gọi super(): logic của các tầng trước bị bỏ qua |
| raw_sql | Cao | hotfix_xb_website_cons_kpi_dashboard_07/models/kpi_cashflow.py:10 _query_loan_cash_out | 1 truy vấn SQL trực tiếp, bỏ qua phân quyền và record rule |
| sudo | Trung bình | xb_website_cons_kpi_dashboard/models/kpi_cashflow.py:606 _opening_project_ids | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_website_cons_kpi_dashboard_06/models/kpi_cashflow.py:135 _opening_project_ids | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | xb_website_cons_kpi_dashboard/models/kpi_cashflow.py:612 _clamp_to_opening_anchor | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_website_cons_kpi_dashboard_06/models/kpi_cashflow.py:141 _clamp_to_opening_anchor | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_website_cons_kpi_dashboard_2/models/kpi_cashflow.py:43 _collect_project_meta | Chạy quyền hệ thống (1 chỗ) |
| sudo | Trung bình | hotfix_xb_website_cons_kpi_dashboard_2/models/kpi_cashflow.py:23 _hotfix_opening_project_ids | Chạy quyền hệ thống (1 chỗ) |
| stacked_overrides | Trung bình | _section | 5 module Xboss lần lượt ghi đè hàm này (xb_website_cons_kpi_dashboard, hotfix_xb_website_cons_kpi_dashboard_04, hotfix_xb_website_cons_kpi_dashboard_2, hotfix_xb_website_cons_kpi_dashboard_05, hotfix_ |
| stacked_overrides | Trung bình | _cf_export_url | 4 module Xboss lần lượt ghi đè hàm này (xb_website_cons_kpi_dashboard, hotfix_xb_website_cons_kpi_dashboard_04, hotfix_xb_website_cons_kpi_dashboard_3, hotfix_xb_website_cons_kpi_dashboard_06); chỉ bả |
| stacked_overrides | Trung bình | _cf_row | 4 module Xboss lần lượt ghi đè hàm này (xb_website_cons_kpi_dashboard, hotfix_xb_website_cons_kpi_dashboard_04, hotfix_xb_website_cons_kpi_dashboard_2, hotfix_xb_website_cons_kpi_dashboard_06); chỉ bả |
| stacked_overrides | Trung bình | _get_cashflow_board_xlsx_report | 4 module Xboss lần lượt ghi đè hàm này (xb_website_cons_kpi_dashboard, hotfix_xb_website_cons_kpi_dashboard_04, hotfix_xb_website_cons_kpi_dashboard_3, hotfix_xb_website_cons_kpi_dashboard_06); chỉ bả |
