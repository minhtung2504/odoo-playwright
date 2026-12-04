# Hồ sơ kỹ thuật: Sổ chi tiết tài khoản (S38-DN)

Tài liệu người dùng: [so_chi_tiet_tai_khoan_s38dn.md](../../../ke_toan_tai_chinh/reports/so_chi_tiet_tai_khoan_s38dn.md). Cập nhật 2026-11-28. Nguồn: `xboss-odoo` (gốc `pms-scm-frm/`, trừ khi ghi khác).

## 1. Các lớp ghi đè
| Lớp | Module | Version | Đã cài | Trong modules.json | Thay đổi |
|---|---|---|---|---|---|
| 0 | `xb_account_base` (`xboss/core/`) | 17.0.0.1.6 | có | có | `account.common.report`, `_build_contexts`, `_query_get` (dựng lại bản CE 15) |
| 1 | `l10n_vn_xb_account_reports` | 17.0.0.1.31 | có | có (B, B024) | Wizard `l10n_vn.s38dn`, parser `report.l10n_vn_xb_account_reports.report_s38dn`, template QWeb, Excel, route xlsx |
| 2 | `l10n_vn_xb_account_reports_s38_dn` | 17.0.0.1.4 | có | **không** | Thêm `include_partner`, `include_analytic_distribution`, `analytic_plan_ids`; viết lại `_get_lines` **không gọi super**; account.report `s38dn_report` (suffix `s38dn_hrr4`) + nút Watch Report; paperformat A4 ngang |
| 3 | `l10n_vn_cc1_account_reports_s38_dn` | 17.0.1.0.4 | có | **không** | Bộ lọc `ctp_account_ids`; thêm dòng chưa có đối ứng; lọc theo cặp đối ứng; viết lại `_export_excel`; đổi suffix sang `s38dn_cc1_detail`; template PDF thay khối `page`; post_init dịch đè nhãn |
| - | `hotfix_l10n_vn_xb_account_reports_9` (`hotfix/`) | 17.0.1.0.0 | **không** | không | Ghi đè `_get_lines` (11 dòng). Không tính vào kết quả |
| - | `l10n_vn_xb_account_reports_s03bdn` | - | - | - | Sổ cái S03b-DN kế thừa wizard và parser này. Lớp 3 tách riêng bằng context `s38dn_base_lines` |

Lớp 2 và 3 đang cài nhưng chưa đăng ký trong `modules.json`, nên cần BA quyết định có đăng ký hay không. Nguồn trạng thái cài: `Phân hệ (ir.module.module).xlsx`.

## 2. Điểm vào
- Menu `l10n_vn_xb_account_reports.l10n_vn_s38dn_menu` (`l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.xml:45`), parent `l10n_vn_xb.account_reports_vn_menu` (`xboss/hcm/l10n_vn_xb/views/root_menu.xml:4`, nhóm `account.group_account_readonly`), nhóm `account.group_account_user`.
- Action `l10n_vn_s38dn_action` (form, target new). View `account_common_report_s38dn_view` kế thừa `xb_account_base.account_common_report_view`, cùng các view mở rộng: `l10n_vn_xb_account_reports_s38_dn/wizards/l10n_vn_s38dn.xml` (nút Watch Report), `.../views/l10n_vn_s38dn.xml` (field mới), `l10n_vn_cc1_account_reports_s38_dn/views/l10n_vn_s38dn_views.xml` (domain `root_plan_id`).
- `target_move` bị đặt `readonly=1` (`l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.xml:30`).
- Report action `report_l10n_vn_s38dn_action` (`views/account_report_view.xml:2`, qweb-pdf). Paperformat được lớp 2 thay bằng `paperformat_portrait_s38dn` (A4 Landscape).
- Excel: `check_report_excel` (`wizards/l10n_vn_s38dn.py:72`) → route `/account-detail-sheet/download/xlsx/<id>` (`controllers/main.py:44`) → `download_excel` → `report_excel` → `_export_excel` (lớp 3: `l10n_vn_cc1_account_reports_s38_dn/wizards/l10n_vn_s38dn.py:108`).
- Xem trực tiếp: `action_open_report` (`l10n_vn_xb_account_reports_s38_dn/wizards/l10n_vn_s38dn.py:36`) → client action `account_report` → `_get_customs_lines_s38dn_cc1_detail` (`l10n_vn_cc1_account_reports_s38_dn/models/account_report.py:220`) → dựng wizard ảo (`_s38dn_cc1_detail_wizard_values` :71, `_s38dn_cc1_detail_report_data` :96) → cùng `_get_lines`. Xuất PDF/xlsx từ màn hình: `action_export_report` :232 tạo wizard thật rồi gọi `check_report` / `check_report_excel`.
- Mở từ báo cáo khác: `xb_account_reports_custom/models/account_counterpart_summary_report.py:214` (`_counterpart_summary_s38dn_action`) truyền `ctp_account_ids`, `include_partner=True`, `analytic_plan_ids` = tham số `analytic.project_plan`.

## 3. Bộ lọc qua 4 tầng
| Field | Mặc định (tầng 1) | Context (tầng 2) | Điều kiện (tầng 3) | Ảnh hưởng (tầng 4) |
|---|---|---|---|---|
| `date_from` | `fields.Date.today().replace(day=1, month=1)` tính lúc import (`wizards/l10n_vn_s38dn.py:12`) | `date_from`, `strict_range=True` | `date >= date_from` | Phát sinh |
| (đầu kỳ) | - | `group_by_account_id` (`reports/report_l10n_vn_s38dn.py:23`) gọi lại với `date_from` = đầu năm TC (`company.compute_fiscalyear_dates`), `date_to = date_from − 1`, `strict_range=False` | `date <= d−1 AND (date >= đầu năm TC OR account.include_initial_balance)` | `initial_bal` |
| `date_to` | `fields.Date.today` | `date_to` | `date <= date_to` | Phát sinh, đầu kỳ, đối soát gián tiếp (`max_date <= date_to`) |
| `target_move` | `posted`, readonly trên form | `state` | `parent_state = 'posted'`; `'all'` thì không lọc | Màn hình trực tiếp: `include_unposted_entry` → `target_move='all'` |
| `target_type` | `journal` | `account` → `journal_ids=False`, mở rộng TK con `code =ilike '<code>%'` (`wizards/l10n_vn_s38dn.py:46-66`) | `account_id in` / `journal_id in` | Khối tài khoản |
| `journal_ids` | mọi sổ của công ty (onchange `company_id`) | `journal_ids` | `journal_id in` | Cả đầu kỳ |
| `partner_ids` | - | `partner_ids` | `partner_id in` (không quy về commercial) | Cả đầu kỳ |
| `analytic_account_ids` | - | Lớp 3 `_s38dn_analytic_filter_ids` (:46): chỉ khi `include_analytic_distribution` và TK thuộc `root_plan_id` của plan đã chọn → `custom_analytic_account_ids` | `analytic_distribution in` | Cả đầu kỳ, đủ 100% số tiền dòng |
| `analytic_plan_ids` | - | form | - | Cột phân tích |
| `check_split_counterpart_line` | False | context | - | Tách dòng theo `countered_amt`; dòng chưa đối ứng chia theo tỷ trọng `abs(balance)` phía đối diện |
| `include_extra_info`, `include_partner`, `include_analytic_distribution` | False | context | - | Cột |
| `ctp_account_ids` (Json, lớp 3) | - | chỉ qua báo cáo tổng hợp đối ứng | Lọc Python sau truy vấn (`_s38dn_cc1_filter_counterpart` :41), bỏ `is_manyxmany` | Đầu kỳ cặp đối ứng tính bằng SQL riêng (`_s38dn_cc1_counterpart_opening` :82) |
| `company_id` | `env.company`, readonly | `company_id` | `company_id =` | - |

## 4. Nguồn từng cột
| Cột (expression_label ở màn hình) | Nguồn |
|---|---|
| `date` | `aml.date` / `ctp_aml.date` khi tách |
| `ref_name`, `ref_date` | `move_id.name`, `move_id.date` |
| `description` | `aml.name` (truy vấn `sum_name`) |
| `ref_partner`, `partner_name` | `partner_id.commercial_partner_id.ref/name` (lớp 2, `_get_lines`) |
| `counterpart_account` | `ctp_aml_ids.account_id.code` (`xb_account_counterpart`); dòng chưa đối ứng: các dòng phía ngược lại cùng bút toán (`_s38dn_cc1_uncountered_lines` :150) |
| `debit`, `credit` | `aml.debit/credit` theo `is_debit()`; khi tách là `account.move.line.ctp.countered_amt` |
| `balance_debit`, `balance_credit` | `progress = progress_debit − progress_credit`, lũy kế từ đầu kỳ; lớp 3 tính lại sau khi chèn dòng chưa đối ứng (`_s38dn_cc1_add_uncountered_lines` :196) |
| `analytic_<plan>` | `analytic_distribution` → mã/tên TK phân tích theo plan |
| `ref_indirect`, `indirect_counterpart` | `_get_indirect_ctp_amls` (`reports/report_l10n_vn_s38dn.py:155`): `matched_debit_ids`/`matched_credit_ids` của dòng đối ứng với `max_date <= date_to` |
| Cộng số phát sinh | `_do_query(group_by_account=True)` (:82): `SUM(debit)`, `SUM(credit)` theo `account_id`; lớp 3 ghi đè khi lọc cặp đối ứng |

Truy vấn dòng chi tiết (`_do_query(group_by_account=False)`) chỉ lấy dòng có `HAVING sum(ctp.countered_amt) <> 0`. Lớp 3 bổ sung lại các dòng chưa đối ứng bằng `_s38dn_cc1_uncountered_amls` (:121), vì `xb_account_counterpart` bỏ qua số âm (ví dụ bút toán ghi âm từ 3 dòng).

## 5. Phát hiện
| Mã | Vị trí |
|---|---|
| HT-KT-228 | `l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:12` |
| HT-KT-229 | `xboss/core/xb_account_base/models/account_move_line.py:118` (`state == 'all'`) + `l10n_vn_cc1_account_reports_s38_dn/models/account_report.py:83` |
| HT-KT-230 | `l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:41` (`check_report` không gọi `_validate_date_from_and_date_to`) |
| HT-KT-231 | `l10n_vn_xb_account_reports/models/account_move_line.py:7` |
| HT-KT-232 | `reports/report_l10n_vn_s38dn.py:134` (`do_query`, TODO dùng `fields.Date.today()`) |
| HT-KT-233 | `_query_get` `partner_id in` so với `commercial_partner_id` ở lớp 2 |
| HT-KT-234 | `l10n_vn_cc1_account_reports_s38_dn/models/report_l10n_vn_s38dn.py:41` |
| HT-KT-235 | `l10n_vn_cc1_account_reports_s38_dn/models/report_l10n_vn_s38dn.py:150` |
| HT-KT-236 | `reports/report_l10n_vn_s38dn.py:23` (`group_by_account_id` chỉ đưa vào TK có trong `results` khi `results` khác rỗng) |

Lỗi đã được lớp trên xử lý (ghi lại để đối chiếu khi gỡ module):
- **Lớp 1, PDF so sánh `'' > 0`.** Khi số dư bằng 0, `progress` mang giá trị `''` (`reports/report_l10n_vn_s38dn.py:244,272,299`, template `views/report_l10n_vn_s38dn.xml:117`). Lớp 2 sửa bằng cách luôn trả số.
- **Lớp 1, cuối kỳ ≠ đầu kỳ + phát sinh** khi có dòng chưa đối ứng. Lớp 3 sửa bằng cách chèn lại các dòng đó.

## 6. Test có sẵn
`l10n_vn_xb_account_reports/tests/test_account_detail_sheet.py`: `test_01_moves_state_on_report`, `test_02_period_on_report`, `test_03_journals_on_report`, `test_04_accounts_on_report`, `test_05_partners_on_report`. Các test này chỉ đọc, chưa chạy. Chúng kiểm tra lớp 1 và không bao phủ lớp 2–3.
