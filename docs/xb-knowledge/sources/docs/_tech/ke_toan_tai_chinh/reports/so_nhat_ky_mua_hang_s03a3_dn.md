# Hồ sơ kỹ thuật: Sổ nhật ký mua hàng (S03a3-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `6d4d31bf1e689a992d95c389fad2f05d`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:l10n_vn.s03a3dn`; loại: Wizard (PDF/Excel); model/xmlid: `l10n_vn.s03a3dn`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_nhat_ky_mua_hang_s03a3_dn_l10n_vn_xb_account_reports_tt200.ollama.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s03a3dn_purchases_journal.py:10 WizardL10nVnS03a3dn<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s03a3dn_purchases_journal_views.xml record l10n_vn_xb_account_reports_tt200.account_common_report_s03a3dn_view<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s03a3dn_purchases_journal_views.xml record l10n_vn_xb_account_reports_tt200.l10n_vn_s03a3dn_action |

## 2. Điểm vào

- actions: `l10n_vn_xb_account_reports_tt200.l10n_vn_s03a3dn_action`
- Excel: route `/purchases-journal/download/xlsx/<int:wizard_id>` (pms-scm-frm/l10n_vn_xb_account_reports/controllers/main.py)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `company_id` | Công ty | Many2one | lambda self: self.env.company | True | True | 1 | xboss/core/xb_account_base/wizard/account_report_common.py:9 |
| `journal_ids` | - | Many2many | lambda self: self.env['account.journal'].search([('company_id', '=', self.company_id.id)]) | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s03a3dn_purchases_journal.py:17 |
| `date_from` | - | Date | fields.Date.today().replace(day=1, month=1) | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s03a3dn_purchases_journal.py:15 |
| `date_to` | - | Date | fields.Date.today | - | - | - | pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s03a3dn_purchases_journal.py:16 |
| `target_move` | Bút toán đích | Selection | 'posted' | True | - | - | pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s03a3dn_purchases_journal.py:19 |

Khóa context theo lớp:
- `xb_account_base` xboss/core/xb_account_base/wizard/account_report_common.py:31 (không gọi super): `company_id`, `date_from`, `date_to`, `journal_ids`, `state`, `strict_range`
- `l10n_vn_xb_account_reports_tt200` pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s03a3dn_purchases_journal.py:71: `account_ids`, `journal_ids`, `target_type`

## 5. Cờ rủi ro (script)

`act_url`, `default_today_fixed`, `report_action`, `validate_date`, `xlsxwriter`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s03a3dn_purchases_journal.py`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/wizards/l10n_vn_s03a3dn_purchases_journal_views.xml`
