# Hồ sơ kỹ thuật: Phiếu lương

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `d0b95e9915d2fa45b36e8fd749a9f669`). Không chép code.

- report_id: `xb_hr_payroll:action_report_payslip`; loại: In chứng từ; model/xmlid: `xb_hr_payroll.action_report_payslip`
- Tài liệu người dùng: `nhan_su_luong/reports/phieu_luong_xb_hr_payroll.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_payroll` | có | có | xboss/hcm/xb_hr_payroll/views/hr_payroll_report.xml record xb_hr_payroll.action_report_payslip |
| `xb_hr_overtime_payroll` | có | có | xboss/hcm/xb_hr_overtime_payroll/views/report_payslip_templates.xml template xb_hr_overtime_payroll.report_payslip |
| `xb_hr_payroll_attendance` | không | có | xboss/hcm/xb_hr_payroll_attendance/views/report_payslip_templates.xml template xb_hr_payroll_attendance.report_payslip |

## 2. Điểm vào


## 6. File nguồn

- `xboss/hcm/xb_hr_overtime_payroll/views/report_payslip_templates.xml`
- `xboss/hcm/xb_hr_payroll/views/hr_payroll_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_hr_payroll:action_report_payslip

- Model: `hr.payslip`; report_type: `qweb-pdf`; report_name: `xb_hr_payroll.report_payslip`; output_file: `-`
- print_report_name: `'Payslip - %s' % (object.employee_id.name)`
- Lớp action: xb_hr_payroll (xboss/hcm/xb_hr_payroll/views/hr_payroll_report.xml)

## QWeb
- Template: `xb_hr_payroll.report_payslip`; t-call: ['web.external_layout', 'web.html_container']
- Chuỗi kế thừa: xb_hr_payroll.report_payslip (xboss/hcm/xb_hr_payroll/views/report_payslip_templates.xml); xb_hr_overtime_payroll.report_payslip (xboss/hcm/xb_hr_overtime_payroll/views/report_payslip_templates.xml); xb_hr_payroll_attendance.report_payslip (xboss/hcm/xb_hr_payroll_attendance/views/report_payslip_templates.xml); hrr4_hcm.report_payslip_inherit_hrr4_hcm (pms-scm-frm/hrr4_hcm/views/report_payslip_templates.xml); hrr4_hcm.report_payslip_attendance_inherit_hrr4_hcm (pms-scm-frm/hrr4_hcm/views/report_payslip_templates.xml)

Bảng trong `xb_hr_payroll.report_payslip`: th = []
  - tr foreach=None: [['Name'], ['t-field=o.employee_id'], ['Job Position'], ['t-field=employee.job_id']]
  - tr foreach=None: [['Address'], ['t-value=employee.get_employee_address()', 't-esc=address_employee']]
  - tr foreach=None: [['Email'], ['t-field=employee.work_email'], ['Identification No'], ['t-field=employee.identification_id']]
  - tr foreach=None: [['Reference'], ['t-field=o.number'], ['Bank Account'], ['t-field=employee.bank_account_id']]
  - tr foreach=None: [['Date From'], ['t-field=o.date_from'], ['Date To'], ['t-field=o.date_to']]

Bảng trong `xb_hr_payroll.report_payslip`: th = []
  - tr foreach=None: [['Duty Working Hours'], ['t-field=o.duty_working_hours'], [''], ['Duty Working Days'], ['t-field=o.duty_working_days']]
  - tr foreach=None: [['Actual Worked Hours'], ['t-field=o.worked_hours'], [''], ['Actual Worked Days'], ['t-field=o.worked_days']]
  - tr foreach=None: [['Total Leave Hours'], ['t-field=o.leave_hours'], [''], ['Total Leave Days'], ['t-field=o.leave_days']]
  - tr foreach=None: [['Total Unpaid Leave Hours'], ['t-field=o.unpaid_leave_hours'], [''], ['Total Unpaid Leave Days'], ['t-field=o.unpaid_leave_days']]

Bảng trong `xb_hr_payroll.report_payslip`: th = ['Code', 'Name', 'Quantity/rate', 'Amount', 'Total']
  - tr foreach=o.line_ids.filtered(lambda line: line.appears_on_payslip): [['t-field=line.code'], ['t-field=line.name'], ['t-field=line.quantity'], ['t-esc=line.amount'], ['t-esc=line.total']]

Bảng trong `xb_hr_overtime_payroll.report_payslip`: th = ['#', 'Start Date', 'End Date', 'Planned Hours', 'Actual Hours', 'Untaxed Amount', 'Pay Rate (%)', 'Taxed Amount', 'Sub Total']
  - tr foreach=o.overtime_plan_line_ids.sudo(): [['t-esc=number'], ['t-field=line.date_start'], ['t-field=line.date_end'], ['t-field=line.planned_hours'], ['t-field=line.actual_hours'], ['t-field=line.standard_pay'], ['t-field=line.pay_rate'], ['t-field=line.extra_pay'], ['t-field=line.actual_overtime_pay']]
  - tr foreach=None: [['Total:'], ['t-esc=total_standard_pay'], [''], ['t-esc=total_extra_pay'], ['t-esc=total_actual_overtime_pay']]

Bảng trong `xb_hr_payroll_attendance.report_payslip`: th = []
  - tr foreach=None: [['Attendance Number'], ['t-field=o.attendance_count']]
  - tr foreach=None: [['Total Attendance Hours'], ['t-field=o.total_attendance_hours']]
  - tr foreach=None: [['Valid Attendance Hours'], ['t-field=o.valid_attendance_hours']]
  - tr foreach=None: [['Late Coming Hours'], ['t-field=o.late_attendance_hours']]
  - tr foreach=None: [['Early Leave Hours'], ['t-field=o.early_leave_hours']]
  - tr foreach=None: [['Late Comings'], ['t-field=o.late_attendance_count']]

Vòng lặp: `o in docs`; `line in o.line_ids.filtered(lambda line: line.appears_on_payslip)`; `line in o.overtime_plan_line_ids.sudo()`; `line in o.line_ids.filtered(lambda line: line.appears_on_payslip)`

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
- `{'tag': 'span', 't-field': 'o.date_from'}`
- `{'tag': 'span', 't-field': 'o.date_to'}`
- `{'tag': 'span', 't-field': 'o.duty_working_hours'}`
- `{'tag': 'span', 't-field': 'o.duty_working_days'}`
- `{'tag': 'span', 't-field': 'o.worked_hours'}`
- `{'tag': 'span', 't-field': 'o.worked_days'}`
- `{'tag': 'span', 't-field': 'o.leave_hours'}`
- `{'tag': 'span', 't-field': 'o.leave_days'}`
- `{'tag': 'span', 't-field': 'o.unpaid_leave_hours'}`
- `{'tag': 'span', 't-field': 'o.unpaid_leave_days'}`
- `{'tag': 'span', 't-field': 'line.code'}`
- `{'tag': 'span', 't-field': 'line.name'}`
- `{'tag': 'span', 't-field': 'line.quantity'}`
- `{'tag': 'span', 't-esc': 'line.amount'}`
- `{'tag': 'span', 't-esc': 'line.total'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-value': 'number+1'}`
- `{'tag': 't', 't-value': 'total_standard_pay + line.standard_pay'}`
- `{'tag': 't', 't-value': 'total_extra_pay + line.extra_pay'}`
- `{'tag': 't', 't-value': 'total_actual_overtime_pay + line.actual_overtime_pay'}`
- `{'tag': 'span', 't-esc': 'number'}`
- `{'tag': 'span', 't-field': 'line.date_start'}`
- `{'tag': 'span', 't-field': 'line.date_end'}`
- `{'tag': 'span', 't-field': 'line.planned_hours'}`
- `{'tag': 'span', 't-field': 'line.actual_hours'}`
- `{'tag': 'span', 't-field': 'line.standard_pay'}`
- `{'tag': 'span', 't-field': 'line.pay_rate'}`
- `{'tag': 'span', 't-field': 'line.extra_pay'}`
- `{'tag': 'span', 't-field': 'line.actual_overtime_pay'}`
- `{'tag': 'span', 't-esc': 'total_standard_pay'}`
- `{'tag': 'span', 't-esc': 'total_extra_pay'}`
- `{'tag': 'span', 't-esc': 'total_actual_overtime_pay'}`
- `{'tag': 'span', 't-field': 'o.attendance_count'}`
- `{'tag': 'span', 't-field': 'o.total_attendance_hours'}`
- `{'tag': 'span', 't-field': 'o.valid_attendance_hours'}`
- `{'tag': 'span', 't-field': 'o.late_attendance_hours'}`
- `{'tag': 'span', 't-field': 'o.early_leave_hours'}`
- `{'tag': 'span', 't-field': 'o.late_attendance_count'}`
- `{'tag': 'span', 't-field': 'o.early_leave_count'}`
- `{'tag': 'span', 't-field': 'o.missing_checkout_count'}`
- `{'tag': 'span', 't-field': 'line.code'}`
- `{'tag': 'span', 't-field': 'line.name'}`
- `{'tag': 'span', 't-esc': 'line.total'}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 23
- Không thấy trường thiếu.
