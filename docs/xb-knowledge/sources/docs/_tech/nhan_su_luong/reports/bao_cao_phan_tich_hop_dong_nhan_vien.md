# Hồ sơ kỹ thuật: Báo cáo phân tích Hợp đồng - Nhân viên

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `23d87fc439e481936e3ef4b0192682a6`). Không chép code.

- report_id: `xb_hr_contract_reports:hr.contract.employee.report`; loại: Phân tích (SQL view); model/xmlid: `hr.contract.employee.report`
- Tài liệu người dùng: `nhan_su_luong/reports/bao_cao_phan_tich_hop_dong_nhan_vien.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_contract_reports` | có | có | xboss/hcm/xb_hr_contract_reports/report/hr_contract_employee_report.py:8 HrContractEmployeeReport |
| `xb_hr_contract_salary` | không | không | xboss/hcm/xb_hr_contract_salary/report/hr_contract_employee_report.py:7 HrContractEmployeeReport |

## 2. Điểm vào

- Menu `xb_hr_contract_reports.menu_report_contract_employee_all`: Nhân viên → Báo cáo → Hợp đồng (nhóm `hr_contract.group_hr_contract_manager`)
- actions: `xb_hr_contract_reports.contract_employee_report_action`
- Bảng nguồn SQL: `hr_contract`, `hr_employee`, `serie`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `xboss/hcm/xb_hr_contract_reports/report/hr_contract_employee_report.py`
