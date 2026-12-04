# Hồ sơ kỹ thuật: Bảng kê chứng từ

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `ad17dc3c25c09b969091404fe1119f79`). Không chép code.

- report_id: `xb_account_reports_custom:statement_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `xb_account_reports_custom.statement_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_ke_chung_tu.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports_custom` | có | có | pms-scm-frm/xb_account_reports_custom/data/statement_report_data.xml record xb_account_reports_custom.statement_report<br>pms-scm-frm/xb_account_reports_custom/models/account_counterpart_statement_report.py:173 _get_customs_expanded_lines_account_counterpart_statement_report<br>pms-scm-frm/xb_account_reports_custom/models/account_counterpart_statement_report.py:8 _get_customs_lines_account_counterpart_statement_report<br>pms-scm-frm/xb_account_reports_custom/models/statement_contract_report.py:302 _get_customs_expanded_lines_statement_report<br>pms-scm-frm/xb_account_reports_custom/models/statement_report.py:210 _get_customs_expanded_lines_statement_report<br>pms-scm-frm/xb_account_reports_custom/models/statement_report.py:81 _get_customs_lines_statement_report |

## 2. Điểm vào

- Menu `xb_account_reports_custom.menu_action_statement_report`: Kế toán → Báo cáo → Báo cáo tổng hợp → Bảng kê chứng từ (S42a-DN) (nhóm `-`)
- Hàm dòng: `_get_customs_lines_statement_report`

## 6. File nguồn

- `pms-scm-frm/xb_account_reports_custom/data/statement_report_data.xml`
- `pms-scm-frm/xb_account_reports_custom/models/account_counterpart_statement_report.py`
- `pms-scm-frm/xb_account_reports_custom/models/statement_contract_report.py`
- `pms-scm-frm/xb_account_reports_custom/models/statement_report.py`
