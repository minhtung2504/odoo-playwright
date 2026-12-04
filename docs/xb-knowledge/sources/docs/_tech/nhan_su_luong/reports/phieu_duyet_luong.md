# Hồ sơ kỹ thuật: Phiếu duyệt lương

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `e7d8153bceef6dbfc5c302372069e1fe`). Không chép code.

- report_id: `cc1_hcm_recruitment:action_print_phieu_duyet_luong`; loại: In chứng từ; model/xmlid: `cc1_hcm_recruitment.action_print_phieu_duyet_luong`
- Tài liệu người dùng: `nhan_su_luong/reports/phieu_duyet_luong.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_hcm_recruitment` | có | có | cc1/cc1_hcm_recruitment/data/ir_actions_report.xml record cc1_hcm_recruitment.action_print_phieu_duyet_luong |

## 2. Điểm vào


## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `cc1/cc1_hcm_recruitment/data/ir_actions_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_hcm_recruitment:action_print_phieu_duyet_luong

- Model: `hr.applicant`; report_type: `controller`; report_name: `phieu_duyet_luong_ung_vien`; output_file: `pdf`
- print_report_name: `'[%s] Phiếu duyệt lương' % (object.partner_name or 'N/A')`
- Lớp action: cc1_hcm_recruitment (cc1/cc1_hcm_recruitment/data/ir_actions_report.xml)
- File mẫu: `cc1/cc1_hcm_recruitment/templates/odt/CC1_PHIEU_DUYET_LUONG.odt`

## Bảng cột theo vòng lặp

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Table2/1/3 | `data._object_.partner_name or ''` |
| Table2/1/6 | `data._object_.job_id.name or ''` |
| Table2/2/3 | `data._object_.department_id.name or ''` |
| Table2/2/6 | `data._tools_.format_date(data._object_.interview_round_2)` |
| Table2/3/3 | `data._object_.user_id.employee_id.name or ''` |
| Table2/3/6 | `data._object_.user_id.employee_id.job_id.name or ''` |
| Table3/1/1 | `data.hr_department_legal_name or 'N/A'` |
| Table3/2/1 | `data._object_.job_id.name or ''` |
| Table3/2/4 | `data._object_.level_id.name or ''` |
| Table3/3/1 | `data._tools_.format_date(data._object_.date_receive_job or '')` |
| Table3/3/4 | `data._object_._get_applicant_probation_info().get('number_of_days', 0)` |
| Table3/5/2 | `data._object_.contract_type_id.value_duration ; data._object_.contract_type_id.contract_duration_unit == 'months' and 'tháng' or 'ngày'` |
| Table3/10/1 | `data._tools_.formatLang(sum([data._object_.salary_proposed, data._object_._get_advatage_amount_by_contract_type('HTNO')]))[:-3] ; data._tools_.formatLang(data._object_._get_advatage_amount_by_contract_type('HTNO'))[:-3]` |
| Table3/12/1 | `data._object_.reason_propose_salary_again or ''` |
| Table4/1/1 | `data.hr_department_legal_name or 'N/A'` |
| Table4/1/2 | `data.company.hr_department_id.sudo().manager_id.job_id.name or 'N/A'` |
| Table4/2/1 | `data._object_.get_workflow_signing_data('PHCNS').get('status', '') or '' ; data._object_.get_workflow_signing_data('PHCNS').get('user', '') or '' ; data._object_.get_workflow_signing_data('PHCNS').get('date', '')` |
| Table4/2/2 | `data._object_.get_workflow_signing_data('GDKHCNS').get('status', '') or '' ; data._object_.get_workflow_signing_data('GDKHCNS').get('user', '') or '' ; data._object_.get_workflow_signing_data('GDKHCNS').get('date', '')` |
| Table4/2/3 | `data._object_.get_workflow_signing_data('TGD').get('status', '') or '' ; data._object_.get_workflow_signing_data('TGD').get('user', '') or '' ; data._object_.get_workflow_signing_data('TGD').get('date', '')` |
| Table4/2/4 | `data._object_.get_workflow_signing_data('CT').get('status', '') or '' ; data._object_.get_workflow_signing_data('CT').get('user', '') or '' ; data._object_.get_workflow_signing_data('CT').get('date', '')` |

## Nhãn tĩnh

PHIẾU DUYỆT TUYỂN DỤNG, Số hiệu:Ngày hiệu lực:Lần ban hành: 01Trang: 1/1, Tên ứng viên, :, Vị trí dự tuyển, :, Bộ phận, :, Ngày phỏng vấn, :, Tên người phỏng vấn, :, Chức vụ, :, Loại Hợp đồng Lao động:,  HĐLĐ Không xác định thời hạn, Loại Hợp đồng Lao động:,  HĐLĐ Xác định thời hạn,  HĐLĐ Không xác định thời hạn, Phúc lợi khác: Theo chính sách công ty, Tổng Giám Đốc, Chủ Tịch

## Điều kiện (if)
- `data._object_.contract_type_id and data._object_.contract_type_id.value_duration > 0`
- `data._object_.contract_type_id and data._object_.contract_type_id.value_duration <= 0`
- `data._object_.reason_propose_salary_again`

## custom_report()
- cc1_hcm_recruitment `cc1/cc1_hcm_recruitment/models/hr_applicant.py:1211` (hr.applicant) nhánh=['cc1_thay_doi_tinh_trang_nhan_su', 'cc1_thu_moi_nhan_viec']; khớp báo cáo này=False; khóa=['company', 'company_contact', 'contract', 'hr_department_legal_name', 'hr_department_legal_name_short', 'management_info', 'probation', 'probation_info', 'salary_bracket', 'salary_gap']
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
