# Hồ sơ kỹ thuật: Sổ cái đối tác

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `bd513a94d989af01ba592b9512cf4970`). Không chép code.

- report_id: `xb_account_reports:partner_ledger_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `xb_account_reports.partner_ledger_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_cai_doi_tac.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports` | có | có | pms-scm-frm/xb_account_reports/data/partner_ledger_report_data.xml record xb_account_reports.partner_ledger_report<br>pms-scm-frm/xb_account_reports/models/partner_ledger_report.py:102 _get_customs_expanded_lines_partner_ledger<br>pms-scm-frm/xb_account_reports/models/partner_ledger_report.py:13 _get_customs_lines_partner_ledger |
| `xb_account_reports_export_ods` | có | có | pms-scm-frm/xb_account_reports_export_ods/data/ir_attachment_data.xml record xb_account_reports.partner_ledger_report |
| `l10n_vn_xb_account_reports` | có | có | pms-scm-frm/l10n_vn_xb_account_reports/models/partner_ledger_report.py:10 _get_customs_expanded_lines_partner_ledger |

## 2. Điểm vào

- Menu `xb_account_reports.partner_ledger_client_menu`: Kế toán → Báo cáo → Báo cáo đối tác → xb_account_reports.partner_ledger_client_menu (nhóm `-`)
- Hàm dòng: `_get_customs_lines_partner_ledger`

## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports/models/partner_ledger_report.py`
- `pms-scm-frm/xb_account_reports/data/partner_ledger_report_data.xml`
- `pms-scm-frm/xb_account_reports/models/partner_ledger_report.py`
- `pms-scm-frm/xb_account_reports_export_ods/data/ir_attachment_data.xml`
