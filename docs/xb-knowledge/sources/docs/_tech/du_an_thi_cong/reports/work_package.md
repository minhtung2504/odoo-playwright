# Hồ sơ kỹ thuật: Work Package

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `2cbdae05744f3fa9c06775764730babb`). Không chép code.

- report_id: `job_costing_work_package:report_work_package`; loại: In chứng từ; model/xmlid: `job_costing_work_package.report_work_package`
- Tài liệu người dùng: `du_an_thi_cong/reports/work_package.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `job_costing_work_package` | có | có | pms-scm-frm/job_costing_work_package/report/work_package_report.xml record job_costing_work_package.report_work_package |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/job_costing_work_package/report/work_package_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: job_costing_work_package:report_work_package

- Model: `project.work.package`; report_type: `qweb-pdf`; report_name: `job_costing_work_package.report_project_work_template`; output_file: `-`
- print_report_name: `-`
- Lớp action: job_costing_work_package (pms-scm-frm/job_costing_work_package/report/work_package_report.xml)

## QWeb
- Template: `job_costing_work_package.report_project_work_template`; t-call: ['web.external_layout', 'web.html_container']
- Chuỗi kế thừa: job_costing_work_package.report_project_work_template (pms-scm-frm/job_costing_work_package/report/work_package_report_template.xml)

Bảng trong `job_costing_work_package.report_project_work_template`: th = []
  - tr foreach=None: [['Name'], ['t-field=o.name'], ['Responsible User'], ['t-field=o.user_id']]
  - tr foreach=None: [['Project'], ['t-field=o.project_id'], ['Date'], ['t-field=o.date']]
  - tr foreach=None: [['Customer'], ['t-field=o.partner_id'], ['Company'], ['t-field=o.company_id']]

Bảng trong `job_costing_work_package.report_project_work_template`: th = []
  - tr foreach=None: [['Number'], ['Job'], ['Planned Hours'], ['Remaining Hours'], ['Assigned To'], ['Start Date'], ['End Date']]
  - tr foreach=o.task_ids: [['t-field=task.job_number'], ['t-field=task.name'], ['t-field=task.allocated_hours'], ['t-field=task.remaining_hours'], ['t-field=task_custom.name'], ['t-field=task.date_assign'], ['t-field=task.date_end']]

Vòng lặp: `o in docs`; `task in o.task_ids`; `task_custom in task.user_ids`

Ô in ra:
- `{'tag': 'span', 't-field': 'o.number'}`
- `{'tag': 'span', 't-field': 'o.name'}`
- `{'tag': 'span', 't-field': 'o.user_id'}`
- `{'tag': 'span', 't-field': 'o.project_id'}`
- `{'tag': 'span', 't-field': 'o.date'}`
- `{'tag': 'span', 't-field': 'o.partner_id'}`
- `{'tag': 'span', 't-field': 'o.company_id'}`
- `{'tag': 'span', 't-field': 'task.job_number'}`
- `{'tag': 'span', 't-field': 'task.name'}`
- `{'tag': 'span', 't-field': 'task.allocated_hours'}`
- `{'tag': 'span', 't-field': 'task.remaining_hours'}`
- `{'tag': 'span', 't-field': 'task_custom.name'}`
- `{'tag': 'span', 't-field': 'task.date_assign'}`
- `{'tag': 'span', 't-field': 'task.date_end'}`

## Kiểm tra trường
- Biến: {'task in o.task_ids': 'project.task', 'task_custom in task.user_ids': 'res.users'}
- Số chuỗi đã dò: 14
- Không thấy trường thiếu.
