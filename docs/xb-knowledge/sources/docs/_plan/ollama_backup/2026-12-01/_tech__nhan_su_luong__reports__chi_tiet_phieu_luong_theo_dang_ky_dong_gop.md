# Hồ sơ kỹ thuật: Chi tiết phiếu lương theo Đăng ký đóng góp

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `3bd9144298f59c02957997d2e407dff1`). Không chép code.

- report_id: `xb_hr_payroll:action_contribution_register`; loại: In chứng từ; model/xmlid: `xb_hr_payroll.action_contribution_register`
- Tài liệu người dùng: `nhan_su_luong/reports/chi_tiet_phieu_luong_theo_dang_ky_dong_gop_xb_hr_payroll.ollama.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_payroll` | có | có | xboss/hcm/xb_hr_payroll/report/report_contribution_register.py:8 ContributionRegisterReport<br>xboss/hcm/xb_hr_payroll/views/hr_payroll_report.xml record xb_hr_payroll.action_contribution_register |

## 2. Điểm vào


## 6. File nguồn

- `xboss/hcm/xb_hr_payroll/report/report_contribution_register.py`
- `xboss/hcm/xb_hr_payroll/views/hr_payroll_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_hr_payroll:action_contribution_register

- Model: `hr.contribution.register`; report_type: `qweb-pdf`; report_name: `xb_hr_payroll.report_contributionregister`; output_file: `-`
- print_report_name: `-`
- Lớp action: xb_hr_payroll (xboss/hcm/xb_hr_payroll/views/hr_payroll_report.xml)

## QWeb
- Template: `xb_hr_payroll.report_contributionregister`; t-call: ['web.external_layout', 'web.html_container']
- Chuỗi kế thừa: xb_hr_payroll.report_contributionregister (xboss/hcm/xb_hr_payroll/views/report_contributionregister_templates.xml)

Bảng trong `xb_hr_payroll.report_contributionregister`: th = ['PaySlip Name', 'Code', 'Name', 'Quantity/Rate', 'Amount', 'Total']
  - tr foreach=lines_data.get(o.id, []): [['t-esc=line.slip_id.name'], ['t-esc=line.code'], ['t-esc=line.name'], ['t-esc=line.quantity'], ['t-esc=line.amount'], ['t-esc=line.total']]

Bảng trong `xb_hr_payroll.report_contributionregister`: th = []
  - tr foreach=None: [['Total'], ['t-esc=lines_total.get(o.id)']]

Vòng lặp: `o in docs`; `line in lines_data.get(o.id, [])`

Ô in ra:
- `{'tag': 'p', 't-field': 'o.name'}`
- `{'tag': 'p', 't-esc': "data['form']['date_from']"}`
- `{'tag': 'p', 't-esc': "data['form']['date_to']"}`
- `{'tag': 'span', 't-esc': 'line.slip_id.name'}`
- `{'tag': 'span', 't-esc': 'line.code'}`
- `{'tag': 'span', 't-esc': 'line.name'}`
- `{'tag': 'span', 't-esc': 'line.quantity'}`
- `{'tag': 'span', 't-esc': 'line.amount'}`
- `{'tag': 'span', 't-esc': 'line.total'}`
- `{'tag': 'span', 't-esc': 'lines_total.get(o.id)'}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 2
- Không thấy trường thiếu.
