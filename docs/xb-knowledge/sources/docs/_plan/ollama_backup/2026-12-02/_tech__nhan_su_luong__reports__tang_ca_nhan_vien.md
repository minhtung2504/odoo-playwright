# Hồ sơ kỹ thuật: Tăng ca Nhân viên

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `589f201c7a5df2083640c1e53a398dd9`). Không chép code.

- report_id: `xb_hr_overtime:hr.employee.overtime`; loại: Phân tích (SQL view); model/xmlid: `hr.employee.overtime`
- Tài liệu người dùng: `nhan_su_luong/reports/tang_ca_nhan_vien.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_overtime` | có | có | xboss/hcm/xb_hr_overtime/report/hr_employee_overtime.py:9 EmployeeOvertime |
| `xb_hr_overtime_attendance` | có | có | xboss/hcm/xb_hr_overtime_attendance/report/hr_employee_overtime.py:4 EmployeeOvertime |
| `xb_hr_overtime_timesheet` | không | có | xboss/hcm/xb_hr_overtime_timesheet/report/hr_employee_overtime.py:4 EmployeeOvertime |
| `xb_hr_overtime_payroll` | có | có | xboss/hcm/xb_hr_overtime_payroll/report/hr_employee_overtime.py:4 EmployeeOvertime |

## 2. Điểm vào

- Menu `xb_hr_overtime.menu_hr_employee_overtime`: Tăng ca → Báo cáo → Phân tích Tăng ca (nhóm `-`)
- actions: `xb_hr_overtime.action_hr_employee_overtime_report`
- Bảng nguồn SQL: `hr_contract`, `hr_department`, `hr_employee`, `hr_job`, `hr_overtime_plan`, `hr_overtime_reason`, `hr_overtime_rule`, `hr_overtime_rule_code`, `hr_payslip`, `overtime_plan_line_hr_payslip_rel`, `payslip_info`, `res_company`, `resource_calendar`, `resource_calendar_leaves`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`, `sudo`

## 6. File nguồn

- `xboss/hcm/xb_hr_overtime/report/hr_employee_overtime.py`
- `xboss/hcm/xb_hr_overtime_attendance/report/hr_employee_overtime.py`
- `xboss/hcm/xb_hr_overtime_payroll/report/hr_employee_overtime.py`
