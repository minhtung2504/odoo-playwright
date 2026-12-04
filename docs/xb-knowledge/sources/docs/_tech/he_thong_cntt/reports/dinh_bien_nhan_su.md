# Hồ sơ kỹ thuật: Định biên nhân sự

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `4f1682a54be6f98c79bde0fded8dc6a0`). Không chép code.

- report_id: `job_staffing_plan_manpower:staffing_plan_report_custom`; loại: In chứng từ; model/xmlid: `job_staffing_plan_manpower.staffing_plan_report_custom`
- Tài liệu người dùng: `he_thong_cntt/reports/dinh_bien_nhan_su.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `job_staffing_plan_manpower` | có | có | xboss/hcm/job_staffing_plan_manpower/views/staffing_plan_report.xml record job_staffing_plan_manpower.staffing_plan_report_custom |

## 2. Điểm vào


## 6. File nguồn

- `xboss/hcm/job_staffing_plan_manpower/views/staffing_plan_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: job_staffing_plan_manpower:staffing_plan_report_custom

- Model: `staffing.plan.custom`; report_type: `qweb-pdf`; report_name: `job_staffing_plan_manpower.staffing_plan_custom_template`; output_file: `-`
- print_report_name: `-`
- Lớp action: job_staffing_plan_manpower (xboss/hcm/job_staffing_plan_manpower/views/staffing_plan_report.xml)

## QWeb
- Template: `job_staffing_plan_manpower.staffing_plan_custom_template`; t-call: ['web.external_layout', 'web.html_container']
- Chuỗi kế thừa: job_staffing_plan_manpower.staffing_plan_custom_template (xboss/hcm/job_staffing_plan_manpower/views/staffing_plan_report.xml)

Bảng trong `job_staffing_plan_manpower.staffing_plan_custom_template`: th = []
  - tr foreach=None: [['Job Plan'], ['t-field=doc.plan_name'], ['Create Date'], ['t-field=doc.date_created']]
  - tr foreach=None: [['From Date'], ['t-field=doc.from_date'], ['To Date'], ['t-field=doc.to_date']]
  - tr foreach=None: [['Department'], ['t-field=doc.department_id.name'], ['Assigned To'], ['t-field=doc.assign_user_id.name']]
  - tr foreach=None: [['Company'], ['t-field=doc.company_id.name']]

Bảng trong `job_staffing_plan_manpower.staffing_plan_custom_template`: th = []
  - tr foreach=None: [['Job Position'], ['Grade'], ['t-esc=doc.year - 1'], ['t-esc=doc.year'], ['Quarter 1'], ['Quarter 2'], ['Quarter 3'], ['Quarter 4'], ['January'], ['February'], ['March'], ['April'], ['May'], ['June'], ['July'], ['August'], ['September'], ['October'], ['November'], ['December']]
  - tr foreach=doc.staffing_planline_ids: [['t-field=line.job_id.name'], ['t-field=line.grade_id.name'], ['t-field=line.number_this_year'], ['t-field=line.number_last_year'], ['t-field=line.quarter1'], ['t-field=line.quarter2'], ['t-field=line.quarter3'], ['t-field=line.quarter4'], ['t-field=line.month1'], ['t-field=line.month2'], ['t-field=line.month3'], ['t-field=line.month4'], ['t-field=line.month5'], ['t-field=line.month6'], ['t-field=line.month7'], ['t-field=line.month8'], ['t-field=line.month9'], ['t-field=line.month10'], ['t-field=line.month11'], ['t-field=line.month12']]

Bảng trong `job_staffing_plan_manpower.staffing_plan_custom_template`: th = []
  - tr foreach=None: [['Confirmed by'], ['t-field=doc.confirm_user_id.name'], ['Confirmed Date'], ['t-field=doc.confirm_date']]
  - tr foreach=None: [['Approved by'], ['t-field=doc.approve_user_id.name'], ['Approved Date'], ['t-field=doc.approve_date']]
  - tr foreach=None: [['Rejected by'], ['t-field=doc.reject_user_id.name'], ['Rejected Date'], ['t-field=doc.reject_date']]
  - tr foreach=None: [['Done by'], ['t-field=doc.done_user_id.name'], ['Done Date'], ['t-field=doc.done_date']]
  - tr foreach=None: [['Cancelled By'], ['t-field=doc.cancel_user_id.name'], ['Cancel Date'], ['t-field=doc.cancel_date']]

Vòng lặp: `doc in docs`; `line in doc.staffing_planline_ids`

Ô in ra:
- `{'tag': 'span', 't-field': 'doc.name_custom'}`
- `{'tag': 'span', 't-field': 'doc.state'}`
- `{'tag': 'span', 't-field': 'doc.plan_name'}`
- `{'tag': 'span', 't-field': 'doc.date_created'}`
- `{'tag': 'span', 't-field': 'doc.from_date'}`
- `{'tag': 'span', 't-field': 'doc.to_date'}`
- `{'tag': 'span', 't-field': 'doc.department_id.name'}`
- `{'tag': 'span', 't-field': 'doc.assign_user_id.name'}`
- `{'tag': 'span', 't-field': 'doc.company_id.name'}`
- `{'tag': 't', 't-esc': 'doc.year - 1'}`
- `{'tag': 't', 't-esc': 'doc.year'}`
- `{'tag': 'span', 't-field': 'line.job_id.name'}`
- `{'tag': 'span', 't-field': 'line.grade_id.name'}`
- `{'tag': 'span', 't-field': 'line.number_this_year'}`
- `{'tag': 'span', 't-field': 'line.number_last_year'}`
- `{'tag': 'span', 't-field': 'line.quarter1'}`
- `{'tag': 'span', 't-field': 'line.quarter2'}`
- `{'tag': 'span', 't-field': 'line.quarter3'}`
- `{'tag': 'span', 't-field': 'line.quarter4'}`
- `{'tag': 'span', 't-field': 'line.month1'}`
- `{'tag': 'span', 't-field': 'line.month2'}`
- `{'tag': 'span', 't-field': 'line.month3'}`
- `{'tag': 'span', 't-field': 'line.month4'}`
- `{'tag': 'span', 't-field': 'line.month5'}`
- `{'tag': 'span', 't-field': 'line.month6'}`
- `{'tag': 'span', 't-field': 'line.month7'}`
- `{'tag': 'span', 't-field': 'line.month8'}`
- `{'tag': 'span', 't-field': 'line.month9'}`
- `{'tag': 'span', 't-field': 'line.month10'}`
- `{'tag': 'span', 't-field': 'line.month11'}`
- `{'tag': 'span', 't-field': 'line.month12'}`
- `{'tag': 'span', 't-field': 'doc.confirm_user_id.name'}`
- `{'tag': 'span', 't-field': 'doc.confirm_date'}`
- `{'tag': 'span', 't-field': 'doc.approve_user_id.name'}`
- `{'tag': 'span', 't-field': 'doc.approve_date'}`
- `{'tag': 'span', 't-field': 'doc.reject_user_id.name'}`
- `{'tag': 'span', 't-field': 'doc.reject_date'}`
- `{'tag': 'span', 't-field': 'doc.done_user_id.name'}`
- `{'tag': 'span', 't-field': 'doc.done_date'}`
- `{'tag': 'span', 't-field': 'doc.cancel_user_id.name'}`
- `{'tag': 'span', 't-field': 'doc.cancel_date'}`
- `{'tag': 'span', 't-field': 'doc.comment'}`

## Kiểm tra trường
- Biến: {'line in doc.staffing_planline_ids': 'staffing.plan.line.custom'}
- Số chuỗi đã dò: 45
- Không thấy trường thiếu.
