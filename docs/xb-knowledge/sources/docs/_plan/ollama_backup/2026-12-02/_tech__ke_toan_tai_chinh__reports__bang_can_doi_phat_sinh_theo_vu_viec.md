# Hồ sơ kỹ thuật: Bảng cân đối phát sinh theo vụ việc

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `ee6f34b00e10adc1a85078bfe8994e6f`). Không chép code.

- report_id: `xb_account_reports_custom:analytic_plan_balance_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `xb_account_reports_custom.analytic_plan_balance_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_can_doi_phat_sinh_theo_vu_viec.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports_custom` | có | có | pms-scm-frm/xb_account_reports_custom/data/analytic_plan_balance_report_data.xml record xb_account_reports_custom.analytic_plan_balance_report<br>pms-scm-frm/xb_account_reports_custom/models/analytic_plan_balance_report.py:244 _get_customs_expanded_lines_analytic_plan_balance_report<br>pms-scm-frm/xb_account_reports_custom/models/analytic_plan_balance_report.py:6 _get_customs_lines_analytic_plan_balance_report |

## 2. Điểm vào

- Menu `xb_account_reports_custom.menu_action_analytic_plan_balance_report`: Kế toán → Báo cáo → Báo cáo tài chính → Bảng cân đối phát sinh theo vụ việc (nhóm `-`)
- Hàm dòng: `_get_customs_lines_analytic_plan_balance_report`

## 6. File nguồn

- `pms-scm-frm/xb_account_reports_custom/data/analytic_plan_balance_report_data.xml`
- `pms-scm-frm/xb_account_reports_custom/models/analytic_plan_balance_report.py`
