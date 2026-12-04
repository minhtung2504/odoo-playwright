# Hồ sơ kỹ thuật: Sổ quỹ tiền mặt (S07-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `59d2c9f7ecf879c670e619f31f50edd4`). Không chép code.

- report_id: `l10n_vn_xb_account_reports:l10n_vn.s07dn`; loại: Wizard (PDF/Excel); model/xmlid: `l10n_vn.s07dn`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_quy_tien_mat_s07_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports` | có | có | pms-scm-frm/l10n_vn_xb_account_reports/reports/report_l10n_vn_s07dn.py:6 ReportL10nVnS07dn<br>pms-scm-frm/l10n_vn_xb_account_reports/views/account_report_view.xml record l10n_vn_xb_account_reports.report_l10n_vn_s07dn_action<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.py:8 WizardL10nVnS07dn<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.xml record l10n_vn_xb_account_reports.account_common_report_s07dn_view<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.xml record l10n_vn_xb_account_reports.l10n_vn_s07dn_action |
| `hrr4_account_reports` | không | không | pms-scm-frm/hrr4_account_reports/views/report_l10n_vn_s07dn.xml template hrr4_account_reports.report_s07dn_hrr4<br>pms-scm-frm/hrr4_account_reports/wizards/l10n_vn_s07dn.py:6 WizardL10nVnS07dn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports.l10n_vn_s07dn_menu`: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ quỹ tiền mặt (S07-DN) (nhóm `account.group_account_user`)
- actions: `l10n_vn_xb_account_reports.l10n_vn_s07dn_action`
- parsers: `report.l10n_vn_xb_account_reports.report_s07dn`
- In: `l10n_vn_xb_account_reports.report_l10n_vn_s07dn_action` (qweb-pdf, template `l10n_vn_xb_account_reports.report_s07dn`)
- Excel: route `/account-cash-book/download/xlsx/<int:wizard_id>` (pms-scm-frm/l10n_vn_xb_account_reports/controllers/main.py)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `company_id` | Công ty | Many2one | lambda self: self.env.company | True | True | 1 | xboss/core/xb_account_base/wizard/account_report_common.py:9 |
| `journal_ids` | Sổ nhật ký | Many2many | lambda self: self.env['account.journal'].search([('company_id', '=', self.company_id.id)]) | target_type == 'journal' | - | target_type != 'journal' | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.py:21 |
| `date_from` | Từ ngày | Date | fields.Date.today().replace(day=1, month=1) | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.py:14 |
| `date_to` | Đến ngày | Date | fields.Date.today | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.py:15 |
| `target_move` | Lọc bút toán | Selection | 'posted' | True | - | - | xboss/core/xb_account_base/wizard/account_report_common.py:19 |
| `account_ids` | Tài khoản | Many2many | '' | target_type == 'account' | - | target_type != 'account' | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.py:16 |
| `target_type` | Báo cáo theo | Selection | 'account' | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.py:17 |
| `include_extra_info` | Bao gồm thông tin bổ sung | Boolean | - | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.py:22 |

Khóa context theo lớp:
- `xb_account_base` xboss/core/xb_account_base/wizard/account_report_common.py:31 (không gọi super): `company_id`, `date_from`, `date_to`, `journal_ids`, `state`, `strict_range`
- `l10n_vn_xb_account_reports` pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.py:58: `account_ids`, `journal_ids`, `target_type`

## 4. Khóa dòng `_get_lines` theo lớp

- `l10n_vn_xb_account_reports` pms-scm-frm/l10n_vn_xb_account_reports/reports/report_l10n_vn_s07dn.py:197 (viết lại, không gọi super): `account_name`, `aml_id`, `credit`, `date`, `debit`, `decimal_places`, `direct_ctp_account_id`, `employee_name`, `indirect_ctp_account_id`, `name`, `progress`, `progress_credit`, `progress_debit`, `ref_date`, `ref_indirect_ctp_aml`, `ref_name`, `type`

## 5. Cờ rủi ro (script)

`act_url`, `default_today_fixed`, `report_action`, `validate_date`, `version_mismatch`, `xlsxwriter`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports/reports/report_l10n_vn_s07dn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/views/account_report_view.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.xml`
