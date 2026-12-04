# Hồ sơ kỹ thuật: Phân tích Lương

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `f8a07939287ac831f193cc9bb44d884f`). Không chép code.

- report_id: `xb_hr_payroll:hr.payroll.analysis`; loại: Phân tích (SQL view); model/xmlid: `hr.payroll.analysis`
- Tài liệu người dùng: `nhan_su_luong/reports/phan_tich_luong.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_payroll` | có | có | xboss/hcm/xb_hr_payroll/report/hr_payroll_analysis.py:4 HrPayrollAnalysis |

## 2. Điểm vào

- Menu `xb_hr_payroll.hr_menu_hr_payslip_line_analysis`: Lương → Báo cáo → Phân tích Lương (nhóm `xb_hr_payroll.group_hr_payroll_team_leader`)
- actions: `xb_hr_payroll.action_hr_payroll_analysis`
- Bảng nguồn SQL: `hr_payslip_line`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `xboss/hcm/xb_hr_payroll/report/hr_payroll_analysis.py`
