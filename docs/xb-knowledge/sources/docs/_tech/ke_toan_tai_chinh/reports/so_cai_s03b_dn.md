# Hồ sơ kỹ thuật: Sổ cái (S03b-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `3b5dd36791709318bc8fafe134e268ec`). Không chép code.

- report_id: `l10n_vn_xb_account_reports:l10n_vn.s03bdn`; loại: Wizard (PDF/Excel); model/xmlid: `l10n_vn.s03bdn`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_cai_s03b_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports` | có | có | pms-scm-frm/l10n_vn_xb_account_reports/data/ledger_s03bdn_report_data.xml record l10n_vn_xb_account_reports.ledger_s03bdn_report<br>pms-scm-frm/l10n_vn_xb_account_reports/models/ledger_s03bdn.py:34 _get_customs_lines_ledger_s03bdn<br>pms-scm-frm/l10n_vn_xb_account_reports/reports/report_l10n_vn_s03bdn.py:4 ReportL10nVnS03bdn<br>pms-scm-frm/l10n_vn_xb_account_reports/views/account_report_view.xml record l10n_vn_xb_account_reports.report_l10n_vn_s03bdn_action<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03bdn.py:7 WizardL10nVnS03bdn<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03bdn.xml record l10n_vn_xb_account_reports.account_common_report_s03bdn_view<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03bdn.xml record l10n_vn_xb_account_reports.l10n_vn_s03bdn_action |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports.l10n_vn_s03bdn_menu`: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ cái (S03b-DN) (nhóm `account.group_account_user`)
- actions: `l10n_vn_xb_account_reports.l10n_vn_s03bdn_action`
- parsers: `report.l10n_vn_xb_account_reports.report_s03bdn`
- live_reports: `l10n_vn_xb_account_reports.ledger_s03bdn_report`
- In: `l10n_vn_xb_account_reports.report_l10n_vn_s03bdn_action` (qweb-pdf, template `l10n_vn_xb_account_reports.report_s03bdn`)
- Excel: route `/ledger/download/xlsx/<int:wizard_id>` (pms-scm-frm/l10n_vn_xb_account_reports/controllers/main.py)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `company_id` | Công ty | Many2one | lambda self: self.env.company | True | True | 1 | xboss/core/xb_account_base/wizard/account_report_common.py:9 |
| `journal_ids` | Sổ nhật ký | Many2many | lambda self: self.env['account.journal'].search([('company_id', '=', self.company_id.id)]) | target_type == 'journal' | - | target_type != 'journal' | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:18 |
| `date_from` | Ngày bắt đầu | Date | fields.Date.today().replace(day=1, month=1) | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:12 |
| `date_to` | Ngày kết thúc | Date | fields.Date.today | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:13 |
| `target_move` | Lọc bút toán | Selection | 'posted' | True | 1 | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:21 |
| `target_type` | Báo cáo theo | Selection | 'account' | - | - | 1 | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03bdn.py:12 |
| `account_ids` | Tài khoản | Many2many | - | target_type == 'account' | - | target_type != 'account' | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:19 |
| `check_split_counterpart_line` | Tách dòng đối ứng | Boolean | - | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:25 |
| `include_extra_info` | Bao gồm thông tin bổ sung | Boolean | - | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:26 |
| `analytic_account_ids` | Tài khoản phân tích | Many2many | - | - | - | - | pms-scm-frm/l10n_vn_cc1_account_reports_s38_dn/wizards/l10n_vn_s38dn.py:16 |
| `include_partner_info` | Bao gồm thông tin đối tượng | Boolean | True | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03bdn.py:13 |

Khóa context theo lớp:
- `xb_account_base` xboss/core/xb_account_base/wizard/account_report_common.py:31 (không gọi super): `company_id`, `date_from`, `date_to`, `journal_ids`, `state`, `strict_range`
- `l10n_vn_xb_account_reports` pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s38dn.py:46: `account_ids`, `check_split_counterpart_line`, `custom_analytic_account_ids`, `journal_ids`, `partner_ids`, `target_type`
- `l10n_vn_xb_account_reports_s38_dn` pms-scm-frm/l10n_vn_xb_account_reports_s38_dn/wizards/l10n_vn_s38dn.py:90: `include_analytic_distribution`, `include_partner`
- `l10n_vn_cc1_account_reports_s38_dn` pms-scm-frm/l10n_vn_cc1_account_reports_s38_dn/wizards/l10n_vn_s38dn.py:38: `ctp_account_ids`, `custom_analytic_account_ids`

## 5. Cờ rủi ro (script)

`act_url`, `client_action`, `init_filter_options`, `report_action`, `validate_date`, `xlsxwriter`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports/data/ledger_s03bdn_report_data.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports/models/ledger_s03bdn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/reports/report_l10n_vn_s03bdn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/views/account_report_view.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03bdn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03bdn.xml`
