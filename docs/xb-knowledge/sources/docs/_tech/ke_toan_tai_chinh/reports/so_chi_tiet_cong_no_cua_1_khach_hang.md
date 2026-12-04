# Hồ sơ kỹ thuật: Sổ chi tiết công nợ của 1 khách hàng

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `ac10b25b837f1137796e4ef07b674816`). Không chép code.

- report_id: `xb_account_reports_custom:account.partner.ledger.wizard`; loại: Wizard (PDF/Excel); model/xmlid: `account.partner.ledger.wizard`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_chi_tiet_cong_no_cua_1_khach_hang_xb_account_reports_custom.ollama.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports_custom` | có | có | pms-scm-frm/xb_account_reports_custom/data/partner_ledger_detail_report_data.xml record xb_account_reports_custom.partner_ledger_detail_report<br>pms-scm-frm/xb_account_reports_custom/models/partner_ledger_detail_report.py:309 _get_customs_lines_partner_ledger_detail_report<br>pms-scm-frm/xb_account_reports_custom/models/partner_ledger_detail_report.py:368 _get_customs_expanded_lines_partner_ledger_detail_report<br>pms-scm-frm/xb_account_reports_custom/views/account_report_action.xml record xb_account_reports_custom.action_print_partner_ledger_detail<br>pms-scm-frm/xb_account_reports_custom/wizard/account_partner_ledger_wizard.py:10 AccountPartnerLedgerWizard<br>pms-scm-frm/xb_account_reports_custom/wizard/account_partner_ledger_wizard_views.xml record xb_account_reports_custom.action_account_partner_ledger_wizard<br>pms-scm-frm/xb_account_reports_custom/wizard/account_partner_ledger_wizard_views.xml record xb_account_reports_custom.view_account_partner_ledger_wizard |

## 2. Điểm vào

- Menu `xb_account_reports_custom.menu_account_partner_ledger_report`: Kế toán → Báo cáo → Báo cáo đối tác → Sổ chi tiết công nợ của 1 khách hàng (nhóm `-`)
- actions: `xb_account_reports_custom.action_account_partner_ledger_wizard`
- parsers: `report.xb_account_reports_custom.report_partner_ledger_detail`
- live_reports: `xb_account_reports_custom.partner_ledger_detail_report`
- In: `xb_account_reports_custom.action_print_partner_ledger_detail` (qweb-pdf, template `xb_account_reports_custom.report_partner_ledger_detail`)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `date_from` | Từ ngày | Date | lambda self: fields.Date.today().replace(day=1) | True | - | - | pms-scm-frm/xb_account_reports_custom/wizard/account_partner_ledger_wizard.py:14 |
| `date_to` | Đến ngày | Date | fields.Date.context_today | True | - | - | pms-scm-frm/xb_account_reports_custom/wizard/account_partner_ledger_wizard.py:15 |
| `account_ids` | Tài khoản | Many2many | - | True | - | - | pms-scm-frm/xb_account_reports_custom/wizard/account_partner_ledger_wizard.py:16 |
| `partner_ids` | Đối tác | Many2many | - | True | - | - | pms-scm-frm/xb_account_reports_custom/wizard/account_partner_ledger_wizard.py:17 |
| `company_id` | Công ty | Many2one | lambda self: self.env.company | - | - | - | pms-scm-frm/xb_account_reports_custom/wizard/account_partner_ledger_wizard.py:18 |
| `analytic_account_ids` | Tài khoản phân tích | Many2many | - | - | - | - | pms-scm-frm/xb_account_reports_custom/wizard/account_partner_ledger_wizard.py:19 |

Khóa context theo lớp:

## 5. Cờ rủi ro (script)

`act_url`, `client_action`, `init_filter_options`, `sudo`, `xlsxwriter`

## 6. File nguồn

- `pms-scm-frm/xb_account_reports_custom/data/partner_ledger_detail_report_data.xml`
- `pms-scm-frm/xb_account_reports_custom/models/partner_ledger_detail_report.py`
- `pms-scm-frm/xb_account_reports_custom/views/account_report_action.xml`
- `pms-scm-frm/xb_account_reports_custom/wizard/account_partner_ledger_wizard.py`
- `pms-scm-frm/xb_account_reports_custom/wizard/account_partner_ledger_wizard_views.xml`
