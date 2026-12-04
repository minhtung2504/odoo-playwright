# Hồ sơ kỹ thuật: Bảng cân đối phát sinh công nợ

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `8bc606cf7f6c576b4b5e37a4782a6282`). Không chép code.

- report_id: `xb_account_reports_custom:balance.detail.report.wizard`; loại: Wizard (PDF/Excel); model/xmlid: `balance.detail.report.wizard`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_can_doi_phat_sinh_cong_no.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports_custom` | có | có | pms-scm-frm/xb_account_reports_custom/data/balance_detail_report_data.xml record xb_account_reports_custom.balance_detail_report<br>pms-scm-frm/xb_account_reports_custom/models/balance_detail_report.py:16 _get_customs_lines_balance_detail_report<br>pms-scm-frm/xb_account_reports_custom/models/balance_detail_report.py:291 _get_customs_expanded_lines_balance_detail_report<br>pms-scm-frm/xb_account_reports_custom/views/account_report_action.xml record xb_account_reports_custom.action_print_balance_detail_wizard<br>pms-scm-frm/xb_account_reports_custom/wizard/balance_detail_report_wizard.py:29 BalanceDetailReportWizard<br>pms-scm-frm/xb_account_reports_custom/wizard/balance_detail_report_wizard_views.xml record xb_account_reports_custom.action_balance_detail_report_wizard<br>pms-scm-frm/xb_account_reports_custom/wizard/balance_detail_report_wizard_views.xml record xb_account_reports_custom.view_balance_detail_report_wizard_form |

## 2. Điểm vào

- Menu `xb_account_reports_custom.menu_action_balance_detail_report`: Kế toán → Báo cáo → Báo cáo tài chính → Bảng cân đối phát sinh công nợ (nhóm `-`)
- actions: `xb_account_reports_custom.action_balance_detail_report_wizard`
- parsers: `report.xb_account_reports_custom.report_balance_detail_wizard`
- live_reports: `xb_account_reports_custom.balance_detail_report`
- In: `xb_account_reports_custom.action_print_balance_detail_wizard` (qweb-pdf, template `xb_account_reports_custom.report_balance_detail_wizard`)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `date_from` | Từ ngày | Date | lambda self: fields.Date.today().replace(day=1) | True | - | - | pms-scm-frm/xb_account_reports_custom/wizard/balance_detail_report_wizard.py:33 |
| `date_to` | Đến ngày | Date | fields.Date.context_today | True | - | - | pms-scm-frm/xb_account_reports_custom/wizard/balance_detail_report_wizard.py:34 |
| `account_ids` | Tài khoản | Many2many | - | - | - | - | pms-scm-frm/xb_account_reports_custom/wizard/balance_detail_report_wizard.py:35 |
| `partner_ids` | Đối tác | Many2many | - | - | - | - | pms-scm-frm/xb_account_reports_custom/wizard/balance_detail_report_wizard.py:40 |
| `company_id` | Công ty | Many2one | lambda self: self.env.company | - | - | - | pms-scm-frm/xb_account_reports_custom/wizard/balance_detail_report_wizard.py:41 |
| `analytic_account_ids` | Vụ việc | Many2many | - | - | - | - | pms-scm-frm/xb_account_reports_custom/wizard/balance_detail_report_wizard.py:42 |

Khóa context theo lớp:

## 5. Cờ rủi ro (script)

`act_url`, `cr_execute`, `init_filter_options`, `sudo`, `xlsxwriter`

## 6. File nguồn

- `pms-scm-frm/xb_account_reports_custom/data/balance_detail_report_data.xml`
- `pms-scm-frm/xb_account_reports_custom/models/balance_detail_report.py`
- `pms-scm-frm/xb_account_reports_custom/views/account_report_action.xml`
- `pms-scm-frm/xb_account_reports_custom/wizard/balance_detail_report_wizard.py`
- `pms-scm-frm/xb_account_reports_custom/wizard/balance_detail_report_wizard_views.xml`
