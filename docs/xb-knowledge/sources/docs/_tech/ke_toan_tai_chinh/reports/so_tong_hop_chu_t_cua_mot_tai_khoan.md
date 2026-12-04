# Hồ sơ kỹ thuật: Sổ tổng hợp chữ T của một tài khoản

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `5870b9feba8cbf3b08b4e8b1bba56153`). Không chép code.

- report_id: `xb_account_reports_custom:t.account.summary.wizard`; loại: Wizard (PDF/Excel); model/xmlid: `t.account.summary.wizard`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_tong_hop_chu_t_cua_mot_tai_khoan.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports_custom` | có | có | pms-scm-frm/xb_account_reports_custom/data/t_account_summary_report_data.xml record xb_account_reports_custom.t_account_summary_report<br>pms-scm-frm/xb_account_reports_custom/models/t_account_summary_report.py:359 _get_customs_expanded_lines_t_account_summary_report<br>pms-scm-frm/xb_account_reports_custom/models/t_account_summary_report.py:39 _get_customs_lines_t_account_summary_report<br>pms-scm-frm/xb_account_reports_custom/views/account_report_action.xml record xb_account_reports_custom.action_print_t_account_summary_wizard<br>pms-scm-frm/xb_account_reports_custom/wizard/t_account_summary_wizard.py:5 TAccountSummaryWizard<br>pms-scm-frm/xb_account_reports_custom/wizard/t_account_summary_wizard_views.xml record xb_account_reports_custom.action_t_account_summary_wizard<br>pms-scm-frm/xb_account_reports_custom/wizard/t_account_summary_wizard_views.xml record xb_account_reports_custom.view_t_account_summary_wizard |

## 2. Điểm vào

- Menu `xb_account_reports_custom.menu_action_t_account_summary_wizard`: Kế toán → Báo cáo → Báo cáo tài chính → Sổ tổng hợp chữ T của một tài khoản (nhóm `-`)
- actions: `xb_account_reports_custom.action_t_account_summary_wizard`
- parsers: `report.xb_account_reports_custom.custom_t_account_summary_report_pdf`
- live_reports: `xb_account_reports_custom.t_account_summary_report`
- In: `xb_account_reports_custom.action_print_t_account_summary_wizard` (qweb-pdf, template `xb_account_reports_custom.custom_t_account_summary_report_pdf`)

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `target_move` | Lọc bút toán | Selection | 'posted' | True | - | - | pms-scm-frm/xb_account_reports_custom/wizard/t_account_summary_wizard.py:9 |
| `date_from` | Ngày bắt đầu | Date | fields.Date.context_today | True | - | - | pms-scm-frm/xb_account_reports_custom/wizard/t_account_summary_wizard.py:14 |
| `date_to` | Ngày kết thúc | Date | fields.Date.context_today | True | - | - | pms-scm-frm/xb_account_reports_custom/wizard/t_account_summary_wizard.py:15 |
| `report_by` | Báo cáo theo | Selection | 'account' | - | - | - | pms-scm-frm/xb_account_reports_custom/wizard/t_account_summary_wizard.py:17 |
| `partner_id` | Đối tác | Many2one | - | - | - | - | pms-scm-frm/xb_account_reports_custom/wizard/t_account_summary_wizard.py:21 |
| `account_id` | Tài khoản | Many2one | - | 1 | - | - | pms-scm-frm/xb_account_reports_custom/wizard/t_account_summary_wizard.py:22 |

Khóa context theo lớp:

## 5. Cờ rủi ro (script)

`act_url`, `init_filter_options`, `sudo`, `xlsxwriter`

## 6. File nguồn

- `pms-scm-frm/xb_account_reports_custom/data/t_account_summary_report_data.xml`
- `pms-scm-frm/xb_account_reports_custom/models/t_account_summary_report.py`
- `pms-scm-frm/xb_account_reports_custom/views/account_report_action.xml`
- `pms-scm-frm/xb_account_reports_custom/wizard/t_account_summary_wizard.py`
- `pms-scm-frm/xb_account_reports_custom/wizard/t_account_summary_wizard_views.xml`
