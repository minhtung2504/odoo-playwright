# Hồ sơ kỹ thuật: Sổ tiền gửi ngân hàng (S08-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `859428bf7fa0bb1bf01246849240bd95`). Không chép code.

- report_id: `l10n_vn_xb_account_reports:l10n_vn.s08dn`; loại: Wizard (PDF/Excel); model/xmlid: `l10n_vn.s08dn`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_tien_gui_ngan_hang_s08_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports` | có | có | pms-scm-frm/l10n_vn_xb_account_reports/data/account_bank_book_s08dn_report_data.xml record l10n_vn_xb_account_reports.account_bank_book_s08dn_report<br>pms-scm-frm/l10n_vn_xb_account_reports/models/account_bank_book_s08dn.py:33 _get_customs_lines_bank_book_s08dn<br>pms-scm-frm/l10n_vn_xb_account_reports/reports/report_l10n_vn_s08dn.py:4 ReportL10nVnS08dn<br>pms-scm-frm/l10n_vn_xb_account_reports/views/account_report_view.xml record l10n_vn_xb_account_reports.report_l10n_vn_s08dn_action<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s08dn.py:8 WizardL10nVnS08dn<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s08dn.xml record l10n_vn_xb_account_reports.account_common_report_s08dn_view<br>pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s08dn.xml record l10n_vn_xb_account_reports.l10n_vn_s08dn_action |
| `hotfix_l10n_vn_xb_account_reports_12` | không | không | hotfix/hotfix_l10n_vn_xb_account_reports_12/wizards/l10n_vn_s08dn.py:6 WizardL10nVnS08dn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports.l10n_vn_s08dn_menu`: Kế toán → Báo cáo → Báo cáo kế toán Việt Nam → Sổ tiền gửi ngân hàng (S08-DN) (nhóm `account.group_account_user`)
- actions: `l10n_vn_xb_account_reports.l10n_vn_s08dn_action`
- parsers: `report.l10n_vn_xb_account_reports.report_s08dn`
- live_reports: `l10n_vn_xb_account_reports.account_bank_book_s08dn_report`
- In: `l10n_vn_xb_account_reports.report_l10n_vn_s08dn_action` (qweb-pdf, template `l10n_vn_xb_account_reports.report_s08dn`)
- Excel: route `/account-bank-book/download/xlsx/<int:wizard_id>` (pms-scm-frm/l10n_vn_xb_account_reports/controllers/main.py)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `company_id` | Công ty | Many2one | lambda self: self.env.company | True | True | 1 | xboss/core/xb_account_base/wizard/account_report_common.py:9 |
| `journal_ids` | Sổ nhật ký | Many2many | lambda self: self.env['account.journal'].search([('company_id', '=', self.company_id.id)]) | target_type == 'journal' | - | target_type != 'journal' | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s08dn.py:15 |
| `date_from` | Từ ngày | Date | fields.Date.today().replace(day=1, month=1) | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.py:14 |
| `date_to` | Đến ngày | Date | fields.Date.today | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.py:15 |
| `target_move` | Lọc bút toán | Selection | 'posted' | True | - | - | xboss/core/xb_account_base/wizard/account_report_common.py:19 |
| `account_ids` | Tài khoản | Many2many | '' | target_type == 'account' | - | target_type != 'account' | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s08dn.py:14 |
| `target_type` | Báo cáo theo | Selection | 'account' | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.py:17 |
| `include_extra_info` | Bao gồm thông tin bổ sung | Boolean | - | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.py:22 |
| `show_partner_and_ref` | Hiển thị tên NCC/KH và Mã vụ việc | Boolean | False | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s08dn.py:16 |

Khóa context theo lớp:
- `xb_account_base` xboss/core/xb_account_base/wizard/account_report_common.py:31 (không gọi super): `company_id`, `date_from`, `date_to`, `journal_ids`, `state`, `strict_range`
- `l10n_vn_xb_account_reports` pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s07dn.py:58: `account_ids`, `journal_ids`, `target_type`

## 4. Khóa dòng `_get_lines` theo lớp

- `l10n_vn_xb_account_reports` pms-scm-frm/l10n_vn_xb_account_reports/reports/report_l10n_vn_s08dn.py:10: 

## 5. Cờ rủi ro (script)

`act_url`, `client_action`, `init_filter_options`, `report_action`, `validate_date`, `version_mismatch`, `xlsxwriter`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports/data/account_bank_book_s08dn_report_data.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports/models/account_bank_book_s08dn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/reports/report_l10n_vn_s08dn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/views/account_report_view.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s08dn.py`
- `pms-scm-frm/l10n_vn_xb_account_reports/wizards/l10n_vn_s08dn.xml`
