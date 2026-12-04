# Hồ sơ kỹ thuật: Budget Report

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `4972388faf5edd63838f692333768225`). Không chép code.

- report_id: `xb_account_budget:budget.report`; loại: Phân tích (SQL view); model/xmlid: `budget.report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/budget_report.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_budget` | có | có | pms-scm-frm/xb_account_budget/reports/budget_report.py:6 BudgetReport |
| `hotfix_xb_account_budget` | có | có | hotfix/hotfix_xb_account_budget/reports/budget_report.py:6 BudgetReport |

## 2. Điểm vào

- Menu `xb_account_budget.budget_report_menu`: Kế toán → Báo cáo → Báo cáo phân tích → Budget Report (nhóm `account.group_account_readonly`)
- actions: `xb_account_budget.budget_report_action`

## 6. File nguồn

- `hotfix/hotfix_xb_account_budget/reports/budget_report.py`
- `pms-scm-frm/xb_account_budget/reports/budget_report.py`
