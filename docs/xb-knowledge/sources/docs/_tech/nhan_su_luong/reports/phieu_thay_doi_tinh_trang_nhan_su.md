# Hồ sơ kỹ thuật: Phiếu thay đổi tình trạng nhân sự

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `e7d8153bceef6dbfc5c302372069e1fe`). Không chép code.

- report_id: `cc1_hcm_recruitment:action_print_cc1_thay_doi_tinh_trang_nhan_su`; loại: In chứng từ; model/xmlid: `cc1_hcm_recruitment.action_print_cc1_thay_doi_tinh_trang_nhan_su`
- Tài liệu người dùng: `nhan_su_luong/reports/phieu_thay_doi_tinh_trang_nhan_su.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_hcm_recruitment` | có | có | cc1/cc1_hcm_recruitment/data/ir_actions_report.xml record cc1_hcm_recruitment.action_print_cc1_thay_doi_tinh_trang_nhan_su |

## 2. Điểm vào


## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `cc1/cc1_hcm_recruitment/data/ir_actions_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_hcm_recruitment:action_print_cc1_thay_doi_tinh_trang_nhan_su

- Model: `hr.applicant`; report_type: `controller`; report_name: `cc1_thay_doi_tinh_trang_nhan_su`; output_file: `pdf`
- print_report_name: `'[%s] Phiếu thay đổi tình trạng nhân sự' % (object.partner_name or 'N/A')`
- Lớp action: cc1_hcm_recruitment (cc1/cc1_hcm_recruitment/data/ir_actions_report.xml)
- File mẫu: `cc1/cc1_hcm_recruitment/templates/odt/CC1_PHIEU_THAY_DOI_TINH_TRANG_NHAN_SU.odt`

## Bảng cột theo vòng lặp

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Bảng2/1/1 | `data._object_.emp_id.name and data._object_.emp_id.name.upper() or ''` |
| Bảng2/1/2 | `data._object_.emp_id.code or ''` |
| Bảng2/2/2 | `data._tools_.format_date(data._object_.emp_id.first_contract_date)` |
| Bảng3/2/1 | `data._object_.status_change == 'promotion' and '' or ''` |
| Bảng3/2/2 | `data._object_.status_change == 'transfer' and '' or ''` |
| Bảng3/2/3 | `data._object_.status_change == 'salary_adjustment' and '' or ''` |
| Bảng4/2/2 | `data.contract.department_id.name or ''` |
| Bảng4/2/6 | `data._object_.department_id.name or ''` |
| Bảng4/3/2 | `data.contract.job_id.name or ''` |
| Bảng4/3/6 | `data._object_.job_id.name or ''` |
| Bảng4/4/2 | `data.contract.job_level_id.code or ''` |
| Bảng4/4/6 | `data._object_.level_id.code or ''` |
| Bảng4/5/2 | `data._tools_.format_amount(data.contract.wage, data.company.currency_id)` |
| Bảng4/5/6 | `data._tools_.format_amount(data._object_.salary_proposed, data.company.currency_id)` |
| Bảng4/6/2 | `data._tools_.format_amount(data.contract and data.contract._get_advatage_amount_by_field('HTNO', in_contract=True) or 0, data.company.currency_id)` |
| Bảng4/6/6 | `data._tools_.format_amount(data._object_._get_advatage_amount_by_contract_type('HTNO', in_contract=True), data.company.currency_id)` |
| Bảng4/7/2 | `data._tools_.format_amount(data.contract and data.contract._get_advatage_amount_by_field('PCCT', in_contract=True) or 0, data.company.currency_id)` |
| Bảng4/7/6 | `data._tools_.format_amount(data._object_._get_advatage_amount_by_contract_type('PCCT', in_contract=True), data.company.currency_id)` |
| Bảng4/8/2 | `data._tools_.format_amount(data.contract and data.contract._get_advatage_amount_by_field('HSNL', in_contract=True) or 0, data.company.currency_id)` |
| Bảng4/8/6 | `data._tools_.format_amount(data._object_._get_advatage_amount_by_contract_type('HSNL', in_contract=True), data.company.currency_id)` |
| Bảng4/9/2 | `data._tools_.format_amount(data.contract and data.contract._get_advatage_amount_by_field('PCTN', in_contract=True) or 0, data.company.currency_id)` |
| Bảng4/9/6 | `data._tools_.format_amount(data._object_._get_advatage_amount_by_contract_type('PCTN', in_contract=True), data.company.currency_id)` |
| Bảng4/10/2 | `data._tools_.format_amount(data.contract and data.contract._get_advatage_amount_by_field('PCKN', in_contract=True) or 0, data.company.currency_id)` |
| Bảng4/10/6 | `data._tools_.format_amount(data._object_._get_advatage_amount_by_contract_type('PCKN', in_contract=True), data.company.currency_id)` |
| Bảng4/11/2 | `data._tools_.format_date(data.contract.date_start)` |
| Bảng4/11/6 | `data._tools_.format_date(data._object_.availability)` |
| Bảng4/13/1 | `data._tools_.format_amount(data.salary_gap.get('total_current', 0), data.company.currency_id)` |
| Bảng4/13/2 | `data._tools_.format_amount(data.salary_gap.get('total_new', 0), data.company.currency_id)` |
| Bảng4/13/6 | `data._tools_.format_amount(data.salary_gap.get('gap', 0), data.company.currency_id)` |
| Bảng4/13/9 | `data.salary_gap.get('gap_rate', 0.0)` |
| Bảng4/14/2 | `data._tools_.format_amount(data._object_.request_id.min_salary, data.company.currency_id)` |
| Bảng4/14/4 | `data._tools_.format_amount(data._object_.request_id.mid_salary, data.company.currency_id)` |
| Bảng4/14/8 | `data._tools_.format_amount(data._object_.request_id.max_salary, data.company.currency_id)` |
| Bảng4/15/2 | `data._tools_.format_amount(data._object_.request_id.min_salary_level, data.company.currency_id)` |
| Bảng4/15/4 | `data._tools_.format_amount(data._object_.request_id.mid_salary_level, data.company.currency_id)` |
| Bảng4/15/8 | `data._tools_.format_amount(data._object_.request_id.max_salary_level, data.company.currency_id)` |
| Bảng4/16/2 | `data.salary_bracket.get('rate_min_company', 0.0)` |
| Bảng4/16/4 | `data.salary_bracket.get('rate_mid_company', 0.0)` |
| Bảng4/16/8 | `data.salary_bracket.get('rate_max_company', 0.0)` |
| Bảng4/17/2 | `data.salary_bracket.get('rate_min_level', 0.0)` |
| Bảng4/17/4 | `data.salary_bracket.get('rate_mid_level', 0.0)` |
| Bảng4/17/8 | `data.salary_bracket.get('rate_max_level', 0.0)` |
| Bảng4/18/2 | `data._object_.contract_type_probation_id and '' or ''` |
| Bảng4/18/3 | `not data._object_.contract_type_probation_id and '' or ''` |
| Bảng4/19/5 | `data._tools_.format_date(data.probation.get('start_date'), date_format='MM/yyyy')` |
| Bảng4/19/9 | `data._tools_.format_date(data.probation.get('end_date'), date_format='MM/yyyy')` |
| Bảng4/20/2 | `data._tools_.format_amount(data.probation.get('probation_salary', 0), data.company.currency_id)` |
| Bảng4/20/9 | `data._tools_.format_amount(data._object_._get_advatage_amount_by_contract_type('HTNO', 'probation', in_contract=True), data.company.currency_id)` |
| Bảng5/1/1 | `data._object_.comment_manager or ''` |
| Bảng5/3/1 | `data._object_.emp_id.name and data._object_.emp_id.name.upper() or ''` |
| Bảng5/3/2 | `data._object_.get_workflow_signing_data('TPB').get('status', '') or '' ; data._object_.get_workflow_signing_data('TPB').get('user', '') or '' ; data._object_.get_workflow_signing_data('TPB').get('date', '')` |
| Bảng5/3/3 | `data._object_.get_workflow_signing_data('GDK_PTGDCN').get('status', '') or '' ; data._object_.get_workflow_signing_data('GDK_PTGDCN').get('user', '') or '' ; data._object_.get_workflow_signing_data('GDK_PTGDCN').get('date', '')` |
| Bảng5/3/4 | `data._object_.get_workflow_signing_data('PHCNS').get('status', '') or '' ; data._object_.get_workflow_signing_data('PHCNS').get('user', '') or '' ; data._object_.get_workflow_signing_data('PHCNS').get('date', '')` |
| Bảng6/1/1 | `data.hr_department_legal_name or 'N/A'` |
| Bảng6/1/2 | `data.company.hr_department_id.sudo().manager_id.job_id.name or 'N/A'` |
| Bảng6/2/1 | `data._object_.comment_hr or ''` |
| Bảng6/2/2 | `data._object_.get_workflow_signing_data('GDKHCNS').get('status', '') or '' ; data._object_.get_workflow_signing_data('GDKHCNS').get('user', '') or '' ; data._object_.get_workflow_signing_data('GDKHCNS').get('date', '')` |
| Bảng9/1/1 | `data._object_.comment_bom or ''` |
| Bảng9/1/2 | `data._object_.get_workflow_signing_data('TGD').get('status', '') or '' ; data._object_.get_workflow_signing_data('TGD').get('user', '') or '' ; data._object_.get_workflow_signing_data('TGD').get('date', '')` |

## Nhãn tĩnh

Tình trạng thay đổi/Status for this change, Hiện tại/Current, Mới/New, Phòng ban/Department, Chức vụ/Position, Cấp bậc/Level, Mức lương/Salary, Trợ cấp nhà ở/House Allowance, Trợ cấp công trường/Site Allowance(Mức PC có thể thay đổi theo chính sách chung của Công ty), Trợ cấp hồ sơ năng lực/Competency profile allowance, Phụ cấp trách nhiệm/Responsibility Allowance, Phụ cấp kiêm nhiệm/Incharge Allowance, Hiệu lực từ/Effected from date, Tổng mức cũ/Total Current, Tổng mức mới/Total New, Chênh lệch/GAP, %, Khung lương của công ty, Khung lương Thực tế theo cấp bậc, So sánh Lương mới/Khung lương Công ty, So sánh Lương mới/Lương thực tế theo cấp bậc, Áp dụng thời gian thử việc/Probation Applying, Thời gian thử việc/Probation period, Tháng/month, Từ/from, Đến/to, Lương thử việc/Probation salary, Trợ cấp nhà ở/House Allowance, Nhân viên/Employee, Trưởng Phòng Ban tiếp nhận/HOD, GĐ khối/Phó TGĐ chức năng/BOM, Trưởng Phòng QTNNL/HRM, THAY ĐỔI TÌNH TRẠNG NHÂN SỰ, EMPLOYEE STATUS CHANGE

## Điều kiện (if)

## custom_report()
- cc1_hcm_recruitment `cc1/cc1_hcm_recruitment/models/hr_applicant.py:1211` (hr.applicant) nhánh=['cc1_thay_doi_tinh_trang_nhan_su', 'cc1_thu_moi_nhan_viec']; khớp báo cáo này=True; khóa=['company', 'company_contact', 'contract', 'hr_department_legal_name', 'hr_department_legal_name_short', 'management_info', 'probation', 'probation_info', 'salary_bracket', 'salary_gap']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
