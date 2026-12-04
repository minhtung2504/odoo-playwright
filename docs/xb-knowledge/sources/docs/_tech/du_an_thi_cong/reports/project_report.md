# Hồ sơ kỹ thuật: Project Report

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `0e1b5be5ef85db7de72d727563db2035`). Không chép code.

- report_id: `odoo_job_costing_management:project_report`; loại: In chứng từ; model/xmlid: `odoo_job_costing_management.project_report`
- Tài liệu người dùng: `du_an_thi_cong/reports/project_report.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `odoo_job_costing_management` | có | có | pms-scm-frm/odoo_job_costing_management/views/report_reg.xml record odoo_job_costing_management.project_report |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/odoo_job_costing_management/views/report_reg.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: odoo_job_costing_management:project_report

- Model: `project.project`; report_type: `qweb-pdf`; report_name: `odoo_job_costing_management.project_report_id`; output_file: `-`
- print_report_name: `-`
- Lớp action: odoo_job_costing_management (pms-scm-frm/odoo_job_costing_management/views/report_reg.xml)

## QWeb
- Template: `odoo_job_costing_management.project_report_id`; t-call: ['web.html_container', 'web.internal_layout']
- Chuỗi kế thừa: odoo_job_costing_management.project_report_id (pms-scm-frm/odoo_job_costing_management/views/project_report.xml)

Bảng trong `odoo_job_costing_management.project_report_id`: th = []
  - tr foreach=None: [['Customer'], ['Project Manager']]
  - tr foreach=None: [['t-field=doc.partner_id.name'], ['t-field=doc.user_id.name']]

Bảng trong `odoo_job_costing_management.project_report_id`: th = []
  - tr foreach=None: [['Types of Construction'], ['Location']]
  - tr foreach=None: [['t-field=doc.type_of_construction'], ['t-field=doc.location_id']]

Bảng trong `odoo_job_costing_management.project_report_id`: th = ['Task Name', 'Planned Hours', 'Spent Hours', 'Remaining Hours', 'Assigned To', 'Assigning Date', 'Deadline', 'Stage']
  - tr foreach=doc.task_ids: [['t-field=task.name'], ['t-field=task.allocated_hours'], ['t-field=task.effective_hours'], ['t-field=task.remaining_hours'], ['t-field=task.user_ids'], ['t-field=task.date_assign'], ['t-field=task.date_deadline'], ['t-field=task.stage_id.name']]

Vòng lặp: `doc in docs`; `task in doc.task_ids`

Ô in ra:
- `{'tag': 'span', 't-field': 'doc.name'}`
- `{'tag': 'span', 't-field': 'doc.partner_id.name'}`
- `{'tag': 'span', 't-field': 'doc.user_id.name'}`
- `{'tag': 'span', 't-field': 'doc.type_of_construction'}`
- `{'tag': 'address', 't-field': 'doc.location_id'}`
- `{'tag': 'span', 't-field': 'task.name'}`
- `{'tag': 'span', 't-field': 'task.allocated_hours'}`
- `{'tag': 'span', 't-field': 'task.effective_hours'}`
- `{'tag': 'span', 't-field': 'task.remaining_hours'}`
- `{'tag': 'span', 't-field': 'task.user_ids'}`
- `{'tag': 'span', 't-field': 'task.date_assign'}`
- `{'tag': 'span', 't-field': 'task.date_deadline'}`
- `{'tag': 'span', 't-field': 'task.stage_id.name'}`

## Kiểm tra trường
- Biến: {'task in doc.task_ids': 'project.task'}
- Số chuỗi đã dò: 13
- Không thấy trường thiếu.
