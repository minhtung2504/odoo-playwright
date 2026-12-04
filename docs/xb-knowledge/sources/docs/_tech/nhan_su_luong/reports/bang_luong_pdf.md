# Hồ sơ kỹ thuật: Bảng lương (PDF)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `568ed6933214e5146d617581ab97c567`). Không chép code.

- report_id: `xb_hr_payroll:payslip_batch_report`; loại: In chứng từ; model/xmlid: `xb_hr_payroll.payslip_batch_report`
- Tài liệu người dùng: `nhan_su_luong/reports/bang_luong_pdf.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_payroll` | có | có | xboss/hcm/xb_hr_payroll/views/hr_payroll_report.xml record xb_hr_payroll.payslip_batch_report |

## 2. Điểm vào


## 6. File nguồn

- `xboss/hcm/xb_hr_payroll/views/hr_payroll_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_hr_payroll:payslip_batch_report

- Model: `hr.payslip.run`; report_type: `qweb-pdf`; report_name: `xb_hr_payroll.report_payslipbatch`; output_file: `-`
- print_report_name: `'Payslip Batch - %s - %s' % (object.name, object.company_id.name)`
- Lớp action: xb_hr_payroll (xboss/hcm/xb_hr_payroll/views/hr_payroll_report.xml)

## QWeb
- Template: `xb_hr_payroll.report_payslipbatch`; t-call: ['web.html_container', 'xb_hr_payroll.report_payslipbatch_document']
- Chuỗi kế thừa: xb_hr_payroll.report_payslipbatch (xboss/hcm/xb_hr_payroll/views/report_payslipbatch_templates.xml)

Vòng lặp: `o in docs`

Ô in ra:

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
