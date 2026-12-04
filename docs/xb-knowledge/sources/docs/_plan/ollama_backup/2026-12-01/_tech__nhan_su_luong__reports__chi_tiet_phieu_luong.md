# Hồ sơ kỹ thuật: Chi tiết phiếu lương

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `e3322de7040056e0dd3a5eb39a1ba450`). Không chép code.

- report_id: `xb_hr_payroll:payslip_details_report`; loại: In chứng từ; model/xmlid: `xb_hr_payroll.payslip_details_report`
- Tài liệu người dùng: `nhan_su_luong/reports/chi_tiet_phieu_luong.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_payroll` | có | có | xboss/hcm/xb_hr_payroll/report/report_payslip_details.py:4 PayslipDetailsReport<br>xboss/hcm/xb_hr_payroll/views/hr_payroll_report.xml record xb_hr_payroll.payslip_details_report |

## 2. Điểm vào


## 6. File nguồn

- `xboss/hcm/xb_hr_payroll/report/report_payslip_details.py`
- `xboss/hcm/xb_hr_payroll/views/hr_payroll_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_hr_payroll:payslip_details_report

- Model: `hr.payslip`; report_type: `qweb-pdf`; report_name: `xb_hr_payroll.report_payslipdetails`; output_file: `-`
- print_report_name: `'Payslip Details - %s' % (object.employee_id.name)`
- Lớp action: xb_hr_payroll (xboss/hcm/xb_hr_payroll/views/hr_payroll_report.xml)

## QWeb
- Template: `xb_hr_payroll.report_payslipdetails`; t-call: ['web.external_layout', 'web.html_container']
- Chuỗi kế thừa: xb_hr_payroll.report_payslipdetails (xboss/hcm/xb_hr_payroll/views/report_payslipdetails_templates.xml)

Bảng trong `xb_hr_payroll.report_payslipdetails`: th = []
  - tr foreach=None: [['Name'], ['t-field=o.employee_id'], ['Job Position'], ['t-field=employee.job_id']]
  - tr foreach=None: [['Address'], ['t-value=employee.get_employee_address()', 't-esc=address_employee']]
  - tr foreach=None: [['Email'], ['t-field=employee.work_email'], ['Identification No'], ['t-field=employee.identification_id']]
  - tr foreach=None: [['Reference'], ['t-field=o.number'], ['Bank Account'], ['t-field=employee.bank_account_id', 't-field=employee.bank_account_id.bank_id']]
  - tr foreach=None: [['Date From'], ['t-field=o.date_from'], ['Date To'], ['t-field=o.date_to']]

Bảng trong `xb_hr_payroll.report_payslipdetails`: th = ['Code', 'Salary Rule Category', 'Total']
  - tr foreach=get_details_by_rule_category.get(o.id, []): [["t-esc=h['code']"], ["t-esc='..'*h['level']", "t-esc=h['rule_category']"], ["t-esc=h['total']"]]

Bảng trong `xb_hr_payroll.report_payslipdetails`: th = ['Code', 'Name', 'Quantity/rate', 'Amount', 'Total']
  - tr foreach=get_lines_by_contribution_register.get(o.id, []): [["t-esc=p.get('code', '')"], ["t-esc=p.get('name', '')"], ["t-esc=p.get('quantity', '')"], ["t-esc=p.get('amount', 0)"], ["t-esc=p.get('total', 0)"]]

Vòng lặp: `o in docs`; `h in get_details_by_rule_category.get(o.id, [])`; `p in get_lines_by_contribution_register.get(o.id, [])`

Ô in ra:
- `{'tag': 'p', 't-field': 'o.name'}`
- `{'tag': 't', 't-value': 'o.employee_id.sudo()'}`
- `{'tag': 'span', 't-field': 'o.employee_id'}`
- `{'tag': 'span', 't-field': 'employee.job_id'}`
- `{'tag': 't', 't-value': 'employee.get_employee_address()'}`
- `{'tag': 'span', 't-esc': 'address_employee'}`
- `{'tag': 'span', 't-field': 'employee.work_email'}`
- `{'tag': 'span', 't-field': 'employee.identification_id'}`
- `{'tag': 'span', 't-field': 'o.number'}`
- `{'tag': 'span', 't-field': 'employee.bank_account_id'}`
- `{'tag': 'span', 't-field': 'employee.bank_account_id.bank_id'}`
- `{'tag': 'span', 't-field': 'o.date_from'}`
- `{'tag': 'span', 't-field': 'o.date_to'}`
- `{'tag': 'span', 't-esc': "h['code']"}`
- `{'tag': 'span', 't-esc': "'..'*h['level']"}`
- `{'tag': 'span', 't-esc': "h['rule_category']"}`
- `{'tag': 'span', 't-esc': "h['total']"}`
- `{'tag': 'span', 't-esc': "p.get('code', '')"}`
- `{'tag': 'span', 't-esc': "p.get('name', '')"}`
- `{'tag': 'span', 't-esc': "p.get('quantity', '')"}`
- `{'tag': 'span', 't-esc': "p.get('amount', 0)"}`
- `{'tag': 'span', 't-esc': "p.get('total', 0)"}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 6
- Không thấy trường thiếu.
