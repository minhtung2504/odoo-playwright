# Hồ sơ kỹ thuật: KPI Dòng tiền thu & chi (`/kpi-board/cashflow`, `/kpi-board/cashflow/export`)

Viết bởi Claude ngày 2026-11-30 từ source. Loại `web_page`. Không chép code. Bối cảnh module: xem `kpi_san_luong_doanh_thu_kpi_board.md` cùng thư mục.

## 1. Điểm vào
| Route | Hàm | Gọi |
|---|---|---|
| `/kpi-board/cashflow` | `controllers/main.py:53 portal_kpi_cashflow` | `xb.cons.kpi.cashflow._get_cashflow_view(kw)` → `portal_kpi_cashflow` |
| `/kpi-board/cashflow/export` | `controllers/main.py:67 cashflow_export` | `_get_cashflow_board_xlsx_report` (`kpi_cashflow_view.py:526`); nhận `PERIOD_KEYS` hoặc `period_start`/`period_end` cũ; tham số lọc cũ bị bỏ qua |

## 2. Chuỗi tính
1. `_get_cashflow_view` (`kpi_cashflow_view.py:275`): tối đa 4 lần gọi `get_cashflow_data`; `KpiCashflowError` → notice + quý mặc định; bỏ cat/mgr/prj không còn trong `dimensions`.
2. `get_cashflow_data` (`kpi_cashflow.py:365`): `has_group(GROUP_USER)`; `_resolve_period` (ngày 1 → cuối tháng, ≤ 12 tháng, cutoff = min(today, end)); `_clamp_to_opening_anchor` (sudo); `projects = search(company)` theo quyền user; `_query_plan`; `_query_actual` (bỏ qua nếu `before_period`); `_get_opening_balances`; `_collect_project_meta`; `forecast_enabled` khi kỳ chứa hôm nay; `_query_reference_month`; `_build_project_rows`; lọc `_opening_project_ids` (sudo) sau khi tính; `_apply_dimension_filters`; `_section` × 4 (chip `bu<n>` lọc theo `business_unit_id`); `reconciliation` chỉ cho GROUP_MANAGER.
3. `_query_plan` (`kpi_cashflow.py:448`): SQL thô, `plan_cash_in_amount`/`plan_cash_out_amount`, `state='confirm'`, cùng tiền tệ công ty, không lọc `type`; `*_cut` khi `from_date <= cutoff`; ngoại tệ → `fx_lines`.
4. `_query_actual` (`kpi_cashflow.py:506`): `account_move_line` posted, TK 111/112 loại `asset_cash`/`asset_bank` (113 chỉ để nhận diện chuyển tiền), `date` trong [start, cutoff], loại `currency_exchange_journal_id`; loại chuyển nội bộ qua `aml_counterpart_rel` hoặc `line_group` hai chiều; Nợ = thu, Có = chi; analytic → dự án (ưu tiên dự án có Opening, rồi id nhỏ); không map được → `unassigned`.
5. `_forecast` (`kpi_cashflow.py:244`), `_make_flow`, `_make_balance`, `_aggregate` (tổng forecast; `CF_PARTIAL_FORECAST=False`).
6. Hiển thị: `status_view`, `lane_view`, `gauge_svg` (vùng màu theo `gauge_zones`), `chart_svg` (chấm cuối dùng `flow['status']`), `_cf_row` (nhận xét 2 dòng, `worst` = trạng thái cân đối), `_cf_paces`, `_cf_card`. Template `views/kpi_cashflow_portal.xml` (`kpi_cf_flow_cells`, tái dùng `kpi_lane`, `kpi_race`, `kpi_pill` của bảng sản lượng).

## 3. Ngưỡng
`CF_IN_THRESHOLDS` over 1,05 / ok 0,95 / low 0,85 / under 0,70; `CF_OUT_THRESHOLDS` over > 1,05 / near ≥ 0,95; cân đối theo dấu. Nhãn tiếng Việt `STATUS_LABELS`, màu `STATUS_COLORS` (`kpi_cashflow_view.py:28-46`).

## 4. Phát hiện
| Mã | Khóa | Vị trí |
|---|---|---|
| HT-DA-079 | `xb.cons.kpi.cashflow\|forecast_point_status\|kpi_cashflow_view.py\|chart_svg` | `kpi_cashflow_view.py:192-196` |
| HT-DA-080 | `xb.cons.kpi.cashflow\|lk_header_meaning\|kpi_cashflow_portal.xml\|kpi_cf_flow_cells` | `kpi_cashflow_portal.xml:23` so với `kpi_board_portal.xml` `kpi_block_cells` |
| HT-DA-081 | `xb.cons.kpi.cashflow\|reconciliation_not_shown\|kpi_cashflow.py\|get_cashflow_data` | `kpi_cashflow.py:409-414`; template không dùng `reconciliation` |
| HT-DA-074, 075, 078 | dùng chung với bảng Sản lượng & Doanh thu | |

## 5. File nguồn
`controllers/main.py`, `models/kpi_cashflow.py`, `models/kpi_cashflow_view.py`, `models/kpi_xlsx.py`, `views/kpi_cashflow_portal.xml`; `xb_cons_kpi_data/models/kpi_opening.py`, `deliverable_payment_plan_line.py`.
