# Hồ sơ kỹ thuật: Sổ chi tiết tài khoản (S38-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-11-28 từ `docs/_registry/reports.json` (md5 nguồn `2e02b3c56dbc798ec9c5f6b7328800ed`). Không chép code.

- report_id: `l10n_vn_xb_account_reports:l10n_vn.s38dn`; loại: Wizard (PDF/Excel); model/xmlid: `l10n_vn.s38dn`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_chi_tiet_tai_khoan_s38dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports` | có | có | pms-scm-frm/l10n_vn_xb_account_reports/reports/report_l10n_vn_s38dn.py:6 ReportL10nVnS38dn<br>pms-scm-frm/l10n_vn_xb_account_reports/views/account_report_view.xml record l10n_vn_xb_account_reports.report_l10n_vn_s38dn_action<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:7 WizardL10nVnS38dn<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.xml record l10n_vn_xb_account_reports.account_common_report_s38dn_view<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.xml record l10n_vn_xb_account_reports.l10n_vn_s38dn_action |
| `l10n_vn_xb_account_reports_s38_dn` | có | không | pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/data/s38dn_report_data.xml record l10n_vn_xb_account_reports_s38_dn.s38dn_report<br>pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/models/report_l10n_vn_s38dn.py:4 ReportL10nVnS38dn<br>pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/views/account_report_view.xml record l10n_vn_xb_account_reports.report_l10n_vn_s38dn_action<br>pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/views/l10n_vn_s38dn.xml record l10n_vn_xb_account_reports_s38_dn.account_common_report_s38dn_view_extend<br>pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/views/l10n_vn_s38dn.xml view l10n_vn_xb_account_reports_s38_dn.account_common_report_s38dn_view_extend<br>pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/views/report_l10n_vn_s38dn.xml template l10n_vn_xb_account_reports_s38_dn.report_s38dn_extended<br>pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/wizards/l10n_vn_s38dn.py:11 WizardL10nVnS38dn<br>pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/wizards/l10n_vn_s38dn.xml record l10n_vn_xb_account_reports_s38_dn.account_common_report_s38dn_view<br>pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/wizards/l10n_vn_s38dn.xml view l10n_vn_xb_account_reports_s38_dn.account_common_report_s38dn_view |
| `hotfix_l10n_vn_xb_account_reports_9` | không | không | hotfix/hotfix_l10n_vn_xb_account_reports_9/report/l10n_vn_xb_report_s38dn.py:4 ReportL10nVnXbS38dn |
| `l10n_vn_cc1_account_reports_s38_dn` | có | không | pms-scm-frm/l10n_vn_cc1_account_reports_s38_dn/data/s38dn_report_data.xml record l10n_vn_xb_account_reports_s38_dn.s38dn_report<br>pms-scm-frm/l10n_vn_cc1_account_reports_s38_dn/models/account_report.py:220 _get_customs_lines_s38dn_cc1_detail<br>pms-scm-frm/l10n_vn_cc1_account_reports_s38_dn/views/l10n_vn_s38dn_views.xml record l10n_vn_cc1_account_reports_s38_dn.account_common_report_s38dn_view_cc1<br>pms-scm-frm/l10n_vn_cc1_account_reports_s38_dn/views/l10n_vn_s38dn_views.xml view l10n_vn_cc1_account_reports_s38_dn.account_common_report_s38dn_view_cc1<br>pms-scm-frm/l10n_vn_cc1_account_reports_s38_dn/views/report_l10n_vn_s38dn.xml template l10n_vn_cc1_account_reports_s38_dn.report_s38dn_cc1<br>pms-scm-frm/l10n_vn_cc1_account_reports_s38_dn/wizards/l10n_vn_s38dn.py:12 WizardL10nVnS38dn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports.l10n_vn_s38dn_menu`: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ chi tiết tài khoản (S38-DN) (nhóm `account.group_account_user`)
- actions: `l10n_vn_xb_account_reports.l10n_vn_s38dn_action`
- parsers: `report.l10n_vn_xb_account_reports.report_s38dn`
- live_reports: `l10n_vn_xb_account_reports_s38_dn.s38dn_report`
- In: `l10n_vn_xb_account_reports.report_l10n_vn_s38dn_action` (qweb-pdf, template `l10n_vn_xb_account_reports.report_s38dn`)
- Excel: route `/account-detail-sheet/download/xlsx/<int:wizard_id>` (pms-scm-frm/l10n_vn_xb_account_reports/controllers/main.py)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `company_id` | Công ty | Many2one | lambda self: self.env.company | True | True | 1 | xboss/core/xb_account_base/wizard/account_report_common.py:9 |
| `journal_ids` | Sổ nhật ký | Many2many | lambda self: self.env['account.journal'].search([('company_id', '=', self.company_id.id)]) | target_type == 'journal' | - | target_type != 'journal' | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:18 |
| `date_from` | Ngày bắt đầu | Date | fields.Date.today().replace(day=1, month=1) | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:12 |
| `date_to` | Ngày kết thúc | Date | fields.Date.today | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:13 |
| `target_move` | Lọc bút toán | Selection | 'posted' | True | 1 | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:21 |
| `target_type` | Báo cáo theo | Selection | 'journal' | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:14 |
| `account_ids` | Tài khoản | Many2many | - | target_type == 'account' | - | target_type != 'account' | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:19 |
| `partner_ids` | Đối tác | Many2many | - | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:20 |
| `check_split_counterpart_line` | Tách dòng đối ứng | Boolean | - | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:25 |
| `include_extra_info` | Bao gồm thông tin bổ sung | Boolean | - | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:26 |
| `analytic_account_ids` | Tài khoản phân tích | Many2many | - | - | - | not include_analytic_distribution | pms-scm-frm/l10n_vn_cc1_account_reports_s38_dn/wizards/l10n_vn_s38dn.py:16 |
| `include_partner` | Xuất thông tin đối tác? | Boolean | False | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/wizards/l10n_vn_s38dn.py:14 |
| `include_analytic_distribution` | Xuất thông tin phân bổ phân tích? | Boolean | False | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/wizards/l10n_vn_s38dn.py:19 |
| `analytic_plan_ids` | Kế hoạch phân tích | Many2many | - | include_analytic_distribution | - | not include_analytic_distribution | pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/wizards/l10n_vn_s38dn.py:25 |

Khóa context theo lớp:
- `xb_account_base` xboss/core/xb_account_base/wizard/account_report_common.py:31 (không gọi super): `company_id`, `date_from`, `date_to`, `journal_ids`, `state`, `strict_range`
- `l10n_vn_xb_account_reports` pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:46: `account_ids`, `check_split_counterpart_line`, `custom_analytic_account_ids`, `journal_ids`, `partner_ids`, `target_type`
- `l10n_vn_xb_account_reports_s38_dn` pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/wizards/l10n_vn_s38dn.py:90: `include_analytic_distribution`, `include_partner`
- `l10n_vn_cc1_account_reports_s38_dn` pms-scm-frm/l10n_vn_cc1_account_reports_s38_dn/wizards/l10n_vn_s38dn.py:38: `ctp_account_ids`, `custom_analytic_account_ids`

## 4. Khóa dòng `_get_lines` theo lớp

- `l10n_vn_xb_account_reports` pms-scm-frm/l10n_vn_xb_account_reports/reports/report_l10n_vn_s38dn.py:188 (viết lại, không gọi super): `account_id`, `account_name`, `credit`, `date`, `debit`, `decimal_places`, `indirect_ctp_account_id`, `name`, `partner_name`, `progress`, `progress_credit`, `progress_debit`, `ref_date`, `ref_indirect_ctp_aml`, `ref_name`, `type`
- `l10n_vn_xb_account_reports_s38_dn` pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/models/report_l10n_vn_s38dn.py:66 (viết lại, không gọi super): `account_id`, `account_name`, `analytic_distribution`, `analytic_plans`, `credit`, `date`, `debit`, `decimal_places`, `display`, `indirect_ctp_account_id`, `invoice_no`, `move_id`, `name`, `partner_name`, `plan_id`, `progress`, `progress_credit`, `progress_debit`, `ref_date`, `ref_indirect_ctp_aml`, `ref_name`, `ref_partner`, `serial_no`, `type`

## 5. Cờ rủi ro (script)

`act_url`, `client_action`, `default_today_fixed`, `init_filter_options`, `report_action`, `validate_date`, `xlsxwriter`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_cc1_account_reports_s38_dn/data/s38dn_report_data.xml`
- `pms-scm-frm/l10n_vn_cc1_account_reports_s38_dn/models/account_report.py`
- `pms-scm-frm/l10n_vn_cc1_account_reports_s38_dn/views/l10n_vn_s38dn_views.xml`
- `pms-scm-frm/l10n_vn_cc1_account_reports_s38_dn/views/report_l10n_vn_s38dn.xml`
- `pms-scm-frm/l10n_vn_cc1_account_reports_s38_dn/wizards/l10n_vn_s38dn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/reports/report_l10n_vn_s38dn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/views/account_report_view.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/data/s38dn_report_data.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/models/report_l10n_vn_s38dn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/views/account_report_view.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/views/l10n_vn_s38dn.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/views/report_l10n_vn_s38dn.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/wizards/l10n_vn_s38dn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/wizards/l10n_vn_s38dn.xml`
