# Hồ sơ kỹ thuật: Phân tích Thuế thu nhập cá nhân

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `416c9ec4c72d1eb4ecafe0f6e089b8fb`). Không chép code.

- report_id: `xb_hr_payroll:payslip.personal.income.tax.analysis`; loại: Phân tích (SQL view); model/xmlid: `payslip.personal.income.tax.analysis`
- Tài liệu người dùng: `nhan_su_luong/reports/phan_tich_thue_thu_nhap_ca_nhan.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_payroll` | có | có | xboss/hcm/xb_hr_payroll/report/payslip_personal_income_tax_analysis.py:5 PayslipPersonalIncomeTaxAnalysis |

## 2. Điểm vào

- Menu `xb_hr_payroll.menu_payslip_personal_income_tax_analysis`: Lương → Báo cáo → Phân tích Thuế thu nhập cá nhân (nhóm `base.group_user`)
- actions: `xb_hr_payroll.action_payslip_personal_income_tax_analysis`
- Bảng nguồn SQL: `hr_employee`, `hr_payslip`, `personal_tax_rule`, `personal_tax_rule_escalation`, `res_company`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `xboss/hcm/xb_hr_payroll/report/payslip_personal_income_tax_analysis.py`
