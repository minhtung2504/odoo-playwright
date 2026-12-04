# Hồ sơ kỹ thuật: Sổ cái

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `f40901361ad43b955552634db63fa250`). Không chép code.

- report_id: `xb_account_reports:general_ledger_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `xb_account_reports.general_ledger_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_cai.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports` | có | có | pms-scm-frm/xb_account_reports/data/general_ledger_report_data.xml record xb_account_reports.general_ledger_report<br>pms-scm-frm/xb_account_reports/models/general_ledger_report.py:10 _get_customs_lines_general_ledger<br>pms-scm-frm/xb_account_reports/models/general_ledger_report.py:94 _get_customs_expanded_lines_general_ledger |
| `xb_account_report_filter_account_tag` | không | không | pms-scm-frm/xb_account_report_filter_account_tag/models/account_report.py:90 _get_customs_lines_general_ledger |

## 2. Điểm vào

- Menu `xb_account_reports.general_ledger_client_menu`: Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.general_ledger_client_menu (nhóm `-`)
- Hàm dòng: `_get_customs_lines_general_ledger`

## 6. File nguồn

- `pms-scm-frm/xb_account_reports/data/general_ledger_report_data.xml`
- `pms-scm-frm/xb_account_reports/models/general_ledger_report.py`
