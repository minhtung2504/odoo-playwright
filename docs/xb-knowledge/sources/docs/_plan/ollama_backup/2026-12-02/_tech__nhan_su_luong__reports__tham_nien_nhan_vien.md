# Hồ sơ kỹ thuật: Thâm niên nhân viên

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `fba7fd01951846b881e39fe25dedf9c1`). Không chép code.

- report_id: `xb_hr_seniority:hr.employee.seniority`; loại: Phân tích (SQL view); model/xmlid: `hr.employee.seniority`
- Tài liệu người dùng: `nhan_su_luong/reports/tham_nien_nhan_vien.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_seniority` | có | có | xboss/hcm/xb_hr_seniority/report/hr_employee_seniority.py:8 SeniorityReport |

## 2. Điểm vào

- Menu `xb_hr_seniority.menu_hr_employee_seniority`: Nhân viên → Nhân viên → Thâm niên công tác (nhóm `-`)
- actions: `xb_hr_seniority.action_hr_employee_seniority_report`
- Bảng nguồn SQL: `hr_department`, `hr_employee`, `hr_job`, `res_company`, `resource_calendar`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`, `sudo`

## 6. File nguồn

- `xboss/hcm/xb_hr_seniority/report/hr_employee_seniority.py`
