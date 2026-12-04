# Hồ sơ kỹ thuật: Bảng kê chứng từ theo hợp đồng

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `cebc2272dd2f0890e250c23c762157d2`). Không chép code.

- report_id: `xb_account_reports_custom:statement_contract_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `xb_account_reports_custom.statement_contract_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_ke_chung_tu_theo_hop_dong.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports_custom` | có | có | pms-scm-frm/xb_account_reports_custom/data/statement_contract_report_data.xml record xb_account_reports_custom.statement_contract_report<br>pms-scm-frm/xb_account_reports_custom/models/statement_contract_report.py:101 _get_customs_lines_statement_contract_report |

## 2. Điểm vào

- Menu `xb_account_reports_custom.menu_action_statement_contract_report`: Kế toán → Báo cáo → Báo cáo tổng hợp → Bảng kê chứng từ theo hợp đồng (nhóm `-`)
- Hàm dòng: `_get_customs_lines_statement_contract_report`

## 6. File nguồn

- `pms-scm-frm/xb_account_reports_custom/data/statement_contract_report_data.xml`
- `pms-scm-frm/xb_account_reports_custom/models/statement_contract_report.py`
