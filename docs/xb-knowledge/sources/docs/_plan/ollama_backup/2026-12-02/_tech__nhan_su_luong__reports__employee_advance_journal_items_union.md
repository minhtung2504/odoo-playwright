# Hồ sơ kỹ thuật: Employee Advance Journal Items Union

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `7abbce57211d972d9301c34c47480ad6`). Không chép code.

- report_id: `xb_hr_expense_advance_opening:employee.advance.union`; loại: Phân tích (SQL view); model/xmlid: `employee.advance.union`
- Tài liệu người dùng: `nhan_su_luong/reports/employee_advance_journal_items_union.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_expense_advance_opening` | có | có | pms-scm-frm/xb_hr_expense_advance_opening/report/employee_advance_union.py:6 EmployeeAdvanceUnion |
| `hotfix_xb_hr_expense_advance_opening` | không | không | hotfix/hotfix_xb_hr_expense_advance_opening/report/employee_advance_union.py:6 EmployeeAdvanceUnion |
| `hotfix_xb_hr_expense_advance_opening_2` | không | không | hotfix/hotfix_xb_hr_expense_advance_opening_2/report/employee_advance_union.py:4 EmployeeAdvanceUnion |

## 2. Điểm vào

- Bảng nguồn SQL: `account_move_line`, `account_payment`, `employee_advance`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `pms-scm-frm/xb_hr_expense_advance_opening/report/employee_advance_union.py`
