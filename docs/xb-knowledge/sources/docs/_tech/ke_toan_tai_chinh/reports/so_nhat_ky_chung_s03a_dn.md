# Hồ sơ kỹ thuật: Sổ nhật ký chung (S03a-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `7e4f6cb3e250da0b4bcc7c0d6cce595e`). Không chép code.

- report_id: `l10n_vn_xb_account_reports:l10n_vn.s03adn`; loại: Wizard (PDF/Excel); model/xmlid: `l10n_vn.s03adn`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_nhat_ky_chung_s03a_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports` | có | có | pms-scm-frm/l10n_vn_xb_account_reports/data/general_journal_s03adn_report_data.xml record l10n_vn_xb_account_reports.general_journal_s03adn_report<br>pms-scm-frm/l10n_vn_xb_account_reports/models/general_journal_s03adn.py:9 _get_customs_lines_general_journal_s03adn<br>pms-scm-frm/l10n_vn_xb_account_reports/reports/report_l10n_vn_s03adn.py:4 ReportL10nVnS03adn<br>pms-scm-frm/l10n_vn_xb_account_reports/views/account_report_view.xml record l10n_vn_xb_account_reports.report_l10n_vn_s03adn_action<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03adn.py:7 WizardL10nVnS03adn<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03adn.xml record l10n_vn_xb_account_reports.account_common_report_s03adn_view<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03adn.xml record l10n_vn_xb_account_reports.l10n_vn_s03adn_action |
| `l10n_vn_cc1_account_reports_s03a_dn` | có | không | pms-scm-frm/l10n_vn_cc1_account_reports_s03a_dn/views/l10n_vn_s03adn_views.xml record l10n_vn_cc1_account_reports_s03a_dn.account_common_report_s03adn_view_cc1<br>pms-scm-frm/l10n_vn_cc1_account_reports_s03a_dn/views/l10n_vn_s03adn_views.xml view l10n_vn_cc1_account_reports_s03a_dn.account_common_report_s03adn_view_cc1<br>pms-scm-frm/l10n_vn_cc1_account_reports_s03a_dn/wizards/l10n_vn_s03adn.py:12 WizardL10nVnS03adn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports.l10n_vn_s03adn_menu`: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ nhật ký chung (S03a-DN) (nhóm `account.group_account_user,account.group_account_manager`)
- actions: `l10n_vn_xb_account_reports.l10n_vn_s03adn_action`
- parsers: `report.l10n_vn_xb_account_reports.report_s03adn`
- live_reports: `l10n_vn_xb_account_reports.general_journal_s03adn_report`
- In: `l10n_vn_xb_account_reports.report_l10n_vn_s03adn_action` (qweb-pdf, template `l10n_vn_xb_account_reports.report_s03adn`)
- Excel: route `/general-journal/download/xlsx/<int:wizard_id>` (pms-scm-frm/l10n_vn_xb_account_reports/controllers/main.py)
- Excel: route `/invoice-declaration-purchase/download/pdf/<int:wizard_id>` (pms-scm-frm/l10n_vn_xb_account_reports/controllers/main.py)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `company_id` | Công ty | Many2one | lambda self: self.env.company | True | True | 1 | xboss/core/xb_account_base/wizard/account_report_common.py:9 |
| `journal_ids` | Sổ nhật ký | Many2many | False | False | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03adn.py:19 |
| `date_from` | Ngày bắt đầu | Date | _default_date_from | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03adn.py:17 |
| `date_to` | Ngày kết thúc | Date | fields.Date.context_today | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03adn.py:18 |
| `target_move` | Lọc bút toán | Selection | 'posted' | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03adn.py:21 |
| `analytic_account_ids` | Tài khoản phân tích | Many2many | - | - | - | not include_analytic_distribution | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03adn.py:22 |
| `include_analytic_distribution` | Xuất thông tin phân bổ phân tích? | Boolean | - | - | - | - | pms-scm-frm/l10n_vn_cc1_account_reports_s03a_dn/wizards/l10n_vn_s03adn.py:15 |
| `analytic_plan_ids` | Kế hoạch phân tích | Many2many | - | include_analytic_distribution | - | not include_analytic_distribution | pms-scm-frm/l10n_vn_cc1_account_reports_s03a_dn/wizards/l10n_vn_s03adn.py:19 |

Khóa context theo lớp:
- `xb_account_base` xboss/core/xb_account_base/wizard/account_report_common.py:31 (không gọi super): `company_id`, `date_from`, `date_to`, `journal_ids`, `state`, `strict_range`
- `l10n_vn_xb_account_reports` pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03adn.py:92: `account_ids`, `custom_analytic_account_ids`, `journal_ids`, `target_type`
- `l10n_vn_cc1_account_reports_s03a_dn` pms-scm-frm/l10n_vn_cc1_account_reports_s03a_dn/wizards/l10n_vn_s03adn.py:39: `custom_analytic_account_ids`

## 4. Khóa dòng `_get_lines` theo lớp

- `l10n_vn_xb_account_reports` pms-scm-frm/l10n_vn_xb_account_reports/reports/report_l10n_vn_s03adn.py:10 (viết lại, không gọi super): 

## 5. Cờ rủi ro (script)

`act_url`, `client_action`, `init_filter_options`, `report_action`, `validate_date`, `version_mismatch`, `xlsxwriter`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_cc1_account_reports_s03a_dn/views/l10n_vn_s03adn_views.xml`
- `pms-scm-frm/l10n_vn_cc1_account_reports_s03a_dn/wizards/l10n_vn_s03adn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/data/general_journal_s03adn_report_data.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports/models/general_journal_s03adn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/reports/report_l10n_vn_s03adn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/views/account_report_view.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03adn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s03adn.xml`
