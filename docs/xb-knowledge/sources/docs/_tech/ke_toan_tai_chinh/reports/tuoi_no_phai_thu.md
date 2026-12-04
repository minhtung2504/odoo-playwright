# Hồ sơ kỹ thuật: Tuổi nợ phải thu

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `663f34db86026333b179e3d2d5606a95`). Không chép code.

- report_id: `xb_account_reports:aged_receivable_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `xb_account_reports.aged_receivable_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/tuoi_no_phai_thu.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports` | có | có | pms-scm-frm/xb_account_reports/data/aged_receivable_report_data.xml record xb_account_reports.aged_receivable_report<br>pms-scm-frm/xb_account_reports/models/aged_balance_report.py:11 _get_customs_lines_aged_receivable<br>pms-scm-frm/xb_account_reports/models/aged_balance_report.py:285 _get_customs_expanded_lines_aged_receivable |
| `xb_account_reports_export_ods` | có | có | pms-scm-frm/xb_account_reports_export_ods/data/ir_attachment_data.xml record xb_account_reports.aged_receivable_report |
| `hotfix_xb_account_reports_11` | không | không | hotfix/hotfix_xb_account_reports_11/data/aged_balance_report_data.xml record xb_account_reports.aged_receivable_report<br>hotfix/hotfix_xb_account_reports_11/data/ir_attachment_data.xml record xb_account_reports.aged_receivable_report |
| `l10n_vn_xb_account_reports` | có | có | pms-scm-frm/l10n_vn_xb_account_reports/data/aged_balance_report_data.xml record xb_account_reports.aged_receivable_report |

## 2. Điểm vào

- Menu `xb_account_reports.aged_receivable_client_menu`: Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.aged_receivable_client_menu (nhóm `-`)
- Hàm dòng: `_get_customs_lines_aged_receivable`

## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports/data/aged_balance_report_data.xml`
- `pms-scm-frm/xb_account_reports/data/aged_receivable_report_data.xml`
- `pms-scm-frm/xb_account_reports/models/aged_balance_report.py`
- `pms-scm-frm/xb_account_reports_export_ods/data/ir_attachment_data.xml`
