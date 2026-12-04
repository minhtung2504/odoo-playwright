# Hồ sơ kỹ thuật: Notes

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `bbc777e1e019a69c21e42c8fa5a6321e`). Không chép code.

- report_id: `odoo_job_costing_management:print_note_report`; loại: In chứng từ; model/xmlid: `odoo_job_costing_management.print_note_report`
- Tài liệu người dùng: `du_an_thi_cong/reports/notes.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `odoo_job_costing_management` | có | có | pms-scm-frm/odoo_job_costing_management/views/report_noteview.xml record odoo_job_costing_management.print_note_report |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/odoo_job_costing_management/views/report_noteview.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: odoo_job_costing_management:print_note_report

- Model: `project.task`; report_type: `qweb-pdf`; report_name: `odoo_job_costing_management.note_report_id`; output_file: `-`
- print_report_name: `-`
- Lớp action: odoo_job_costing_management (pms-scm-frm/odoo_job_costing_management/views/report_noteview.xml)

## QWeb
- Template: `odoo_job_costing_management.note_report_id`; t-call: ['web.html_container', 'web.internal_layout']
- Chuỗi kế thừa: odoo_job_costing_management.note_report_id (pms-scm-frm/odoo_job_costing_management/views/report_noteview.xml)

Bảng trong `odoo_job_costing_management.note_report_id`: th = []

Vòng lặp: `doc in docs`; `tag in doc.tag_ids`

Ô in ra:
- `{'tag': 'span', 't-field': 'tag.name'}`
- `{'tag': 'span', 't-field': 'doc.project_id'}`
- `{'tag': 'span', 't-field': 'doc.task_id'}`
- `{'tag': 'span', 't-field': 'doc.user_ids'}`
- `{'tag': 'span', 't-field': 'doc.memo'}`

## Kiểm tra trường
- Biến: {'tag in doc.tag_ids': 'project.tags'}
- Số chuỗi đã dò: 7
- MISSING `doc.user_id`: model `project.task` không có `user_id` trong source
- MISSING `doc.memo`: model `project.task` không có `memo` trong source
- Phát hiện từ mẫu: Mẫu in dùng trường không có trong source (doc.user_id) (mẫu in)
- Phát hiện từ mẫu: Mẫu in dùng trường không có trong source (doc.memo) (mẫu in)
