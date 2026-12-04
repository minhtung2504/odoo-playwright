# Hồ sơ kỹ thuật: Sổ cái đối tác theo dự án

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `c2affe565ad003ac5177fc4e44ff6ab1`). Không chép code.

- report_id: `xb_account_partner_ledger_by_project_report:partner_ledger_by_business_plan_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `xb_account_partner_ledger_by_project_report.partner_ledger_by_business_plan_report`
- Tài liệu người dùng: `du_an_thi_cong/reports/so_cai_doi_tac_theo_du_an.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_partner_ledger_by_project_report` | có | có | pms-scm-frm/xb_account_partner_ledger_by_project_report/data/partner_ledger_report_data.xml record xb_account_partner_ledger_by_project_report.partner_ledger_by_business_plan_report<br>pms-scm-frm/xb_account_partner_ledger_by_project_report/models/partner_ledger_report.py:13 _get_customs_lines_partner_ledger_by_business_plan<br>pms-scm-frm/xb_account_partner_ledger_by_project_report/models/partner_ledger_report.py:143 _get_customs_expanded_lines_partner_ledger_by_business_plan |

## 2. Điểm vào

- Menu `xb_account_partner_ledger_by_project_report.partner_ledger_by_bp_client_menu`: Kế toán → Báo cáo → Báo cáo đối tác → xb_account_partner_ledger_by_project_report.partner_ledger_by_bp_client_menu (nhóm `-`)
- Hàm dòng: `_get_customs_lines_partner_ledger_by_business_plan`

## 6. File nguồn

- `pms-scm-frm/xb_account_partner_ledger_by_project_report/data/partner_ledger_report_data.xml`
- `pms-scm-frm/xb_account_partner_ledger_by_project_report/models/partner_ledger_report.py`
