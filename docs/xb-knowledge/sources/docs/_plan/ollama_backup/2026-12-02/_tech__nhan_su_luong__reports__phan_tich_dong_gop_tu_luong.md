# Hồ sơ kỹ thuật: Phân tích Đóng góp từ Lương

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `4f444d303d3f107199ed218e6a87cb96`). Không chép code.

- report_id: `xb_hr_payroll:hr.payroll.contribution.analysis`; loại: Phân tích (SQL view); model/xmlid: `hr.payroll.contribution.analysis`
- Tài liệu người dùng: `nhan_su_luong/reports/phan_tich_dong_gop_tu_luong.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_payroll` | có | có | xboss/hcm/xb_hr_payroll/report/hr_payroll_contribution_analysis.py:4 PayrollContributionAnalysis |

## 2. Điểm vào

- Menu `xb_hr_payroll.hr_menu_hr_payroll_contribution_analysis`: Lương → Báo cáo → Phân tích đóng góp từ lương (nhóm `xb_hr_payroll.group_hr_payroll_user`)
- actions: `xb_hr_payroll.action_hr_payroll_contribution_analysis`
- Bảng nguồn SQL: `hr_payroll_contribution_history`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `xboss/hcm/xb_hr_payroll/report/hr_payroll_contribution_analysis.py`
