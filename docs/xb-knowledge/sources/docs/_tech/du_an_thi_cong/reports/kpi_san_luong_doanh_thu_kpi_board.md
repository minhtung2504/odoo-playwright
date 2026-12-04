# Hồ sơ kỹ thuật: KPI Sản lượng & Doanh thu (`/kpi-board`, `/kpi-board/export`)

Viết bởi Claude ngày 2026-11-30 từ source. Loại `web_page`. Không chép code.

- report_id: `xb_website_cons_kpi_dashboard:route.kpi-board`; tài liệu người dùng: `du_an_thi_cong/reports/kpi_san_luong_doanh_thu_kpi_board.md`.
- Module: `pms-scm-frm/xb_website_cons_kpi_dashboard` 17.0.2.0.0 (đã gộp hotfix_2, hotfix_3, xem README của module). Phụ thuộc dữ liệu: `xb_cons_kpi_data` (Opening, nhóm quyền, menu gốc, `responsible_management_id`, cột KH dòng tiền), `deliverable_payment_plan`, `xb_job_deliverable` (báo cáo tiến độ), `xb_account` (`aml_counterpart_rel`), `xb_account_analytic_enforce` (`account_move_line.analytic_account_id`).

## 1. Điểm vào
| Route | Hàm | Kiểm tra | Gọi |
|---|---|---|---|
| `/kpi-board` (http, user, website, GET) | `controllers/main.py:22 portal_kpi_board` | `has_group(group_kpi_board_user)`, AccessError → Forbidden | `xb.cons.kpi.report._get_board_view(kw)` → render `xb_website_cons_kpi_dashboard.portal_kpi_board` |
| `/kpi-board/export` (http, user, website, GET) | `controllers/main.py:42 kpi_board_export` | như trên | `_get_board_xlsx_report(period)` (`models/kpi_board_view.py:609`) → `KpiWorkbook` (`models/kpi_xlsx.py`) |

Menu: `menu_kpi_board_dashboard` → `ir.actions.act_url` `action_kpi_board_website` (`views/kpi_board_backend.xml`), groups `xb_cons_kpi_data.group_kpi_board_user`.

## 2. Chuỗi tính
1. `_get_board_view` (`kpi_board_view.py:371`): kiểm nhóm lần nữa; đơn vị `res.company.kpi_board_amount_unit`; `_get_kpi_data`.
2. `_get_kpi_data` (`kpi_report.py:367`): `_normalize_period` (quý hiện tại); dời sau `_get_opening_anchor` (sudo); cắt 12 tháng; `_query_period_flows`; `_get_opening_balances` (`xb.cons.kpi.opening._latest_before_period`, sudo, không lọc state); `_get_project_meta` (ORM theo quyền user, `active_test=False`, chỉ dự án có Opening, search Opening không sudo); cutoff = max tháng có actual của mọi dự án; `closed_ym` theo ngày hôm nay; `prev_flows` chỉ khi kỳ đang chạy; `_kpi_block` từng dự án; nhóm và công ty cộng `forecast_q`.
3. `_query_period_flows` (`kpi_report.py:200`), SQL thô:
   - KH: `deliverable_payment_plan_line` join plan `type='customer' AND state='confirm'`, `project_project.company_id`, nhóm theo tháng `from_date`; `plan_ipc_amount` = DT KH, `plan_amount` = SL KH.
   - DT TH: `account_move_line` posted, TK `511%`/`711%`, ngày `COALESCE(invoice_date, date)`, `-balance`; map dự án qua `project_project.analytic_account_id = aml.analytic_account_id`; loại dòng đối ứng 911 qua `aml_counterpart_rel`, fallback cùng `line_group` có dòng 911.
   - SL TH: `task_deliverable_custom` (status approved, display_type null) join `project_progress_report` (state approve, sale_order_id not null, `week_end_date`) join `sale_order_line` (`completed_qty * price_subtotal / product_uom_qty`) join `sale_order.contract_project_id`.
4. Lớp hiển thị (`kpi_board_view.py`): `enrich` (pace, status_period, status_run, latest_spi, vị trí đường đua); `eval_html` (nhận xét); `gauge_svg` (latest_spi); `chart_svg` (dự báo theo `pace_actual`, pill `final`); bộ lọc `_board_global_filter` cascade cat > mgr > prj; chip `f1..f4` theo `business_unit_id.name`; phân trang mục 4 `S4_PAGE_SIZE=20`.
5. Template `views/kpi_board_portal.xml`: `kpi_lane`, `kpi_race`, `kpi_block_cells`, `kpi_table`, `kpi_chips`, `portal_kpi_board`. JS `static/src/js/kpi_board_portal.js`, `kpi_filter_combo.js` (IIFE, chỉ trình bày: tự submit select, hiệu ứng kim, đường đua). Mọi số tính ở server.

## 3. Hằng số cảnh báo
`_KPI_STATUS_MAP` (`kpi_report.py:9`) và `STATUSES` (`kpi_board_view.py:35`): 1,05 / 0,95 / 0,85 / 0,70 / -inf. `WAITING` khi SPI None. Ngưỡng bám kế hoạch trong nhận xét: `run_spi >= 0.95`. `_KPI_COMMENTS` (tiếng Anh) tính ở `_get_kpi_data` nhưng trang không dùng.

## 4. Phát hiện
| Mã | Khóa | Vị trí |
|---|---|---|
| HT-DA-072 | `xb.cons.kpi.report\|forecast_mismatch_chart\|kpi_board_view.py\|chart_svg` | `kpi_board_view.py:245-251,323` so với `kpi_report.py:55,110` |
| HT-DA-073 | `xb.cons.kpi.report\|comment_month_label\|kpi_board_view.py\|eval_html` | `kpi_board_view.py:186-187` |
| HT-DA-074 | `xb.cons.kpi.opening\|opening_draft_counted\|kpi_opening.py\|_latest_before_period` | `xb_cons_kpi_data/models/kpi_opening.py:106-123`, `kpi_report.py:299,324`, `kpi_cashflow.py:609,616` |
| HT-DA-075 | `xb.cons.kpi.report\|plan_todate_full_month\|kpi_report.py\|_kpi_block` | `kpi_report.py:89`; `kpi_cashflow.py:472-473` |
| HT-DA-076 | `xb.cons.kpi.report\|production_current_price\|kpi_report.py\|_query_period_flows` | `kpi_report.py:265` |
| HT-DA-077 | `xb.cons.kpi.report\|forecast_note_mismatch\|kpi_board_portal.xml\|portal_kpi_board` | ghi chú "Dự báo (DB) = …" trong template, so với `_forecast_latest_spi` |
| HT-DA-078 | `xb.cons.kpi.report\|raw_sql_accounting_access\|kpi_report.py\|_query_period_flows` | SQL thô sổ cái, chỉ giới hạn bởi dự án đọc được |

Tồn đọng đã ghi trong README của module (mục 1–10): hai cách lọc dự án có Opening, sudo khi đọc Opening, chuỗi tiếng Việt viết cứng, writer Excel phụ thuộc dict dòng, JS IIFE, `race_sub`, chức vụ chỉ lấy công ty đang chọn.

## 5. File nguồn
`controllers/main.py`, `models/kpi_report.py`, `models/kpi_board_view.py`, `models/kpi_xlsx.py`, `models/res_company.py`, `views/kpi_board_portal.xml`, `views/kpi_board_backend.xml`, `static/src/js/*.js`; `xb_cons_kpi_data/models/kpi_opening.py`, `project_project.py`, `security/res_groups.xml`.
