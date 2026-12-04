# Hồ sơ kỹ thuật: Chi tiết phiếu lương theo Đăng ký đóng góp

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `9dfd78023b715f8a27780601cfb0c099`). Không chép code.

- report_id: `xb_hr_payroll:payslip.lines.contribution.register`; loại: Wizard (PDF/Excel); model/xmlid: `payslip.lines.contribution.register`
- Tài liệu người dùng: `nhan_su_luong/reports/chi_tiet_phieu_luong_theo_dang_ky_dong_gop_xb_hr_payroll.ollama.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_payroll` | có | có | xboss/hcm/xb_hr_payroll/wizard/hr_payroll_contribution_register_report.py:6 PayslipLinesContributionRegister<br>xboss/hcm/xb_hr_payroll/wizard/hr_payroll_contribution_register_report_views.xml record xb_hr_payroll.action_payslip_lines_contribution_register<br>xboss/hcm/xb_hr_payroll/wizard/hr_payroll_contribution_register_report_views.xml record xb_hr_payroll.view_payslip_lines_contribution_register |

## 2. Điểm vào

- actions: `xb_hr_payroll.action_payslip_lines_contribution_register`

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `date_from` | Từ ngày | Date | datetime.now().strftime('%Y-%m-01') | True | - | - | xboss/hcm/xb_hr_payroll/wizard/hr_payroll_contribution_register_report.py:10 |
| `date_to` | Đến ngày | Date | str(datetime.now() + relativedelta.relativedelta(months=+1, day=1, days=-1))[:10] | True | - | - | xboss/hcm/xb_hr_payroll/wizard/hr_payroll_contribution_register_report.py:12 |

Khóa context theo lớp:

## 5. Cờ rủi ro (script)

`report_action`

## 6. File nguồn

- `xboss/hcm/xb_hr_payroll/wizard/hr_payroll_contribution_register_report.py`
- `xboss/hcm/xb_hr_payroll/wizard/hr_payroll_contribution_register_report_views.xml`
