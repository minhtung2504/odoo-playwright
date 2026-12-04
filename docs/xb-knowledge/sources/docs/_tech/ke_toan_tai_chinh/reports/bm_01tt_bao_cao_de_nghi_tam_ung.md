# Hồ sơ kỹ thuật: BM.01TT - Báo cáo đề nghị tạm ứng

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `a874999aa45a5447fa6a9c8e2f5266c1`). Không chép code.

- report_id: `cc1_approval_report:advance_request_report`; loại: In chứng từ; model/xmlid: `cc1_approval_report.advance_request_report`
- Tài liệu người dùng: `nhan_su_luong/reports/bm_01tt_bao_cao_de_nghi_tam_ung.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_approval_report` | có | có | pms-scm-frm/cc1_approval_report/views/report_views.xml record cc1_approval_report.advance_request_report |
| `hotfix_cc1_approval_report_3` | không | không | hotfix/hotfix_cc1_approval_report_3/report/employee_advance_report.xml template hotfix_cc1_approval_report_3.template_advance_request_report |
| `hrr4_approval_report` | không | không | pms-scm-frm/hrr4_approval_report/views/employee_advance_report.xml template hrr4_approval_report.hrr4_template_advance_request_report |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_approval_report/views/report_views.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_approval_report:advance_request_report

- Model: `employee.advance`; report_type: `qweb-pdf`; report_name: `cc1_approval_report.template_advance_request_report`; output_file: `-`
- print_report_name: `'Advance Request Report %s' % (object.name)`
- Lớp action: cc1_approval_report (pms-scm-frm/cc1_approval_report/views/report_views.xml)

## QWeb
- Template: `cc1_approval_report.template_advance_request_report`; t-call: ['cc1_approval_report.cc1_payment_allocation_line_template', 'cc1_approval_report.cc1_signature_template', 'web.external_layout', 'web.html_container']
- Chuỗi kế thừa: cc1_approval_report.template_advance_request_report (pms-scm-frm/cc1_approval_report/report/employee_advance_report.xml); hotfix_cc1_approval_report_3.template_advance_request_report (hotfix/hotfix_cc1_approval_report_3/report/employee_advance_report.xml); hrr4_approval_report.hrr4_template_advance_request_report (pms-scm-frm/hrr4_approval_report/views/employee_advance_report.xml)

Bảng trong `cc1_approval_report.template_advance_request_report`: th = []
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ['t-field=o.employee_id.name'], ['t-field=o.employee_id.job_id.name']]
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ['t-field=o.department_id.name']]
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ['t-field=o.amount']]
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ['t-field=o.label']]
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ["t-out=o._report_get_analytic_account_name() or ''"]]
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ['t-out=o._get_min_due_date_string()']]

Bảng trong `cc1_approval_report.template_advance_request_report`: th = ['STT', 'Ngày chứng từ', 'Số chứng từ', 'Diễn giải', 'Số tiền']
  - tr foreach=o.lines: [['t-out=stt'], [''], [''], ['t-field=line.name', 't-value=o._report_get_analytic_account_name(line.id)', 't-out=line_analytic_name'], ['t-field=line.amount']]
  - tr foreach=None: [['Tổng cộng'], ['t-field=o.amount']]

Bảng trong `hotfix_cc1_approval_report_3.template_advance_request_report`: th = []
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ['t-field=o.employee_id.name'], ['t-field=o.employee_id.job_id.name']]
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ['t-field=o.department_id.name']]
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ['t-field=o.amount']]
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ['t-field=o.label']]
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ["t-out=o._report_get_analytic_account_name() or ''"]]
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ['t-out=o._get_min_due_date_string()']]

Bảng trong `hotfix_cc1_approval_report_3.template_advance_request_report`: th = ['STT', 'Ngày chứng từ', 'Số chứng từ', 'Diễn giải', 'Số tiền']
  - tr foreach=o.lines: [['t-out=stt'], [''], [''], ['t-field=line.name', 't-value=o._report_get_analytic_account_name(line.id)', 't-out=line_analytic_name'], ['t-field=line.amount']]
  - tr foreach=None: [['Tổng cộng'], ['t-field=o.amount']]

Bảng trong `hrr4_approval_report.hrr4_template_advance_request_report`: th = []
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ['t-field=o.employee_id.name'], ['t-field=o.employee_id.job_id.name']]
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ['t-field=o.department_id.name']]
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ['t-field=o.subcontractor_job_id']]
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ['t-field=o.amount']]
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ['t-out=o._amount_to_text_vn(o.amount, o.currency_id.name)']]
  - tr foreach=None: [['t-value=sheet_form_info_count + 1', 't-out=sheet_form_info_count'], ['t-field=o.label']]

Vòng lặp: `o in docs`; `line in o.lines`; `line in o.lines`

Ô in ra:
- `{'tag': 't', 't-value': 'o.company_id'}`
- `{'tag': 'span', 't-field': 'o.name'}`
- `{'tag': 't', 't-out': "(company.name or '').upper()"}`
- `{'tag': 'span', 't-field': 'o.mode_payment'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.employee_id.name'}`
- `{'tag': 'span', 't-field': 'o.employee_id.job_id.name'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.department_id.name'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.amount'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.label'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-out': "o._report_get_analytic_account_name() or ''"}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-out': 'o._get_min_due_date_string()'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.payment_deadline'}`
- `{'tag': 'span', 't-field': 'o.date_return'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.partner_id'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 't', 't-value': "''"}`
- `{'tag': 't', 't-value': 'o.cash_receiver'}`
- `{'tag': 't', 't-value': "o.partner_bank_id and (o.partner_bank_id.acc_holder_name or (o.partner_bank_id.partner_id and o.partner_bank_id.partner_id.name) or '') or ''"}`
- `{'tag': 'span', 't-out': 'cash_receiver', 'if': 'cash_receiver'}`
- `{'tag': 'span', 't-field': 'o.partner_bank_id.acc_number'}`
- `{'tag': 'span', 't-field': 'o.partner_bank_id.bank_id.display_name'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 't', 't-value': '1'}`
- `{'tag': 'span', 't-out': 'stt'}`
- `{'tag': 'span', 't-field': 'line.name'}`
- `{'tag': 't', 't-value': 'o._report_get_analytic_account_name(line.id)'}`
- `{'tag': 'span', 't-out': 'line_analytic_name', 'if': 'not o._report_get_analytic_account_name(check_in_line=True) and line.analytic_distribution and line_analytic_name'}`
- `{'tag': 'span', 't-field': 'line.amount'}`
- `{'tag': 't', 't-value': 'stt + 1'}`
- `{'tag': 'span', 't-field': 'o.amount'}`
- `{'tag': 'span', 't-out': 'o._amount_to_text_vn(o.amount, o.currency_id.name)'}`
- `{'tag': 't', 't-value': 'o.get_sign_position()'}`
- `{'tag': 't', 't-value': 'o.get_number_of_signs_by_row_index(0)'}`
- `{'tag': 't', 't-value': 'o.get_number_of_signs_by_row_index(1)'}`
- `{'tag': 't', 't-value': 'o.get_number_of_signs_by_row_index(2)'}`
- `{'tag': 't', 't-value': 'o.get_number_of_signs_by_row_index(3)'}`
- `{'tag': 't', 't-value': 'o.get_number_of_signs_by_row_index(4)'}`
- `{'tag': 't', 't-value': "'Phòng Kế Toán'"}`
- `{'tag': 't', 't-out': 'o._get_ktf_approve_amount()'}`
- `{'tag': 't', 't-out': 'o._get_ktf_approve_remarks()'}`
- `{'tag': 't', 't-value': 'o.get_number_of_signs_by_row_index(5)'}`
- `{'tag': 't', 't-value': 'o.get_number_of_signs_by_row_index(5)'}`
- `{'tag': 't', 't-value': "'Phòng Nguồn Vốn'"}`
- `{'tag': 't', 't-out': 'o._get_tcf_approve_amount()'}`
- `{'tag': 't', 't-value': 'o.get_number_of_signs_by_row_index(6)'}`
- `{'tag': 't', 't-value': "'Ban Lãnh Đạo'"}`
- `{'tag': 'span', 't-field': 'o.name'}`
- `{'tag': 't', 't-out': "(company.name or '').upper()"}`
- `{'tag': 'span', 't-field': 'o.mode_payment'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.employee_id.name'}`
- `{'tag': 'span', 't-field': 'o.employee_id.job_id.name'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.department_id.name'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.amount'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.label'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-out': "o._report_get_analytic_account_name() or ''"}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-out': 'o._get_min_due_date_string()'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.payment_deadline'}`
- `{'tag': 'span', 't-field': 'o.date_return'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.partner_id'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 't', 't-value': "''"}`
- `{'tag': 't', 't-value': 'o.cash_receiver'}`
- `{'tag': 't', 't-value': "o.partner_bank_id and (o.partner_bank_id.acc_holder_name or (o.partner_bank_id.partner_id and o.partner_bank_id.partner_id.name) or '') or ''"}`
- `{'tag': 'span', 't-out': 'cash_receiver', 'if': 'cash_receiver'}`
- `{'tag': 'span', 't-field': 'o.partner_bank_id.acc_number'}`
- `{'tag': 'span', 't-field': 'o.partner_bank_id.bank_id.display_name'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 't', 't-value': '1'}`
- `{'tag': 'span', 't-out': 'stt'}`
- `{'tag': 'span', 't-field': 'line.name'}`
- `{'tag': 't', 't-value': 'o._report_get_analytic_account_name(line.id)'}`
- `{'tag': 'span', 't-out': 'line_analytic_name', 'if': 'not o._report_get_analytic_account_name(check_in_line=True) and line.analytic_distribution and line_analytic_name'}`
- `{'tag': 'span', 't-field': 'line.amount'}`
- `{'tag': 't', 't-value': 'stt + 1'}`
- `{'tag': 'span', 't-field': 'o.amount'}`
- `{'tag': 'span', 't-out': 'o._amount_to_text_vn(o.amount, o.currency_id.name)'}`
- `{'tag': 't', 't-value': 'o.get_sign_position()'}`
- `{'tag': 't', 't-value': "['1', '2', '3']"}`
- `{'tag': 't', 't-value': "['4', '5', '6']"}`
- `{'tag': 't', 't-value': "['7', '8', '9']"}`
- `{'tag': 't', 't-value': "['10', '11', '12']"}`
- `{'tag': 't', 't-value': "['13', '14', '15']"}`
- `{'tag': 't', 't-value': "'Phòng Kế Toán'"}`
- `{'tag': 't', 't-out': 'o._get_ktf_approve_amount()'}`
- `{'tag': 't', 't-out': 'o._get_ktf_approve_remarks()'}`
- `{'tag': 't', 't-value': "['16', '17', '18']"}`
- `{'tag': 't', 't-value': "'Phòng Nguồn Vốn'"}`
- `{'tag': 't', 't-out': 'o._get_tcf_approve_amount()'}`
- `{'tag': 't', 't-value': "['19', '20', '21']"}`
- `{'tag': 't', 't-value': "'Ban Lãnh Đạo'"}`
- `{'tag': 'span', 't-field': 'o.name'}`
- `{'tag': 't', 't-out': "(company.name or '').upper()"}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.employee_id.name'}`
- `{'tag': 'span', 't-field': 'o.employee_id.job_id.name'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.department_id.name'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.subcontractor_job_id'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.amount'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-out': 'o._amount_to_text_vn(o.amount, o.currency_id.name)'}`
- `{'tag': 't', 't-value': 'sheet_form_info_count + 1'}`
- `{'tag': 't', 't-out': 'sheet_form_info_count'}`
- `{'tag': 'span', 't-field': 'o.label'}`

## Kiểm tra trường
- Biến: {'line in o.lines': 'employee.advance.line'}
- Số chuỗi đã dò: 34
- Không thấy trường thiếu.
