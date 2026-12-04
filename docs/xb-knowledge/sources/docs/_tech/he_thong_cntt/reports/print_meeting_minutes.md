# Hồ sơ kỹ thuật: Print Meeting Minutes

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `63a21d1d887b8de7444bed4068c27495`). Không chép code.

- report_id: `print_meeting_minutes:report_meeting_minutes`; loại: In chứng từ; model/xmlid: `print_meeting_minutes.report_meeting_minutes`
- Tài liệu người dùng: `he_thong_cntt/reports/print_meeting_minutes.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `print_meeting_minutes` | có | có | pms-scm-frm/print_meeting_minutes/report/meeting_report.xml record print_meeting_minutes.report_meeting_minutes |
| `project_meeting_minutes` | có | có | pms-scm-frm/project_meeting_minutes/report/jobcost_meeting_report.xml template project_meeting_minutes.job_order_meeting_minutes_view |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/print_meeting_minutes/report/meeting_report.xml`
- `pms-scm-frm/project_meeting_minutes/report/jobcost_meeting_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: print_meeting_minutes:report_meeting_minutes

- Model: `calendar.event`; report_type: `qweb-pdf`; report_name: `print_meeting_minutes.meeting_minutes`; output_file: `-`
- print_report_name: `-`
- Lớp action: print_meeting_minutes (pms-scm-frm/print_meeting_minutes/report/meeting_report.xml)

## QWeb
- Template: `print_meeting_minutes.meeting_minutes`; t-call: ['web.html_container', 'web.internal_layout']
- Chuỗi kế thừa: print_meeting_minutes.meeting_minutes (pms-scm-frm/print_meeting_minutes/report/meeting_report.xml); project_meeting_minutes.job_order_meeting_minutes_view (pms-scm-frm/project_meeting_minutes/report/jobcost_meeting_report.xml)

Bảng trong `print_meeting_minutes.meeting_minutes`: th = []
  - tr foreach=None: [['Meeting Date'], ['t-field=doc.start_date'], ['Meeting Location'], ['t-field=doc.location']]

Bảng trong `print_meeting_minutes.meeting_minutes`: th = []
  - tr foreach=None: [['Presenter'], ['t-field=doc.presenter_id'], [''], ['']]

Bảng trong `print_meeting_minutes.meeting_minutes`: th = []
  - tr foreach=None: [['Meeting Attendees'], ['']]
  - tr foreach=doc.partner_ids: [['t-esc=line_index+1'], ['t-field=line.name']]

Bảng trong `print_meeting_minutes.meeting_minutes`: th = []
  - tr foreach=None: [['Agenda Topic'], ['']]
  - tr foreach=None: [['t-field=doc.agenda_topic'], ['']]
  - tr foreach=None: [['Discussion'], ['']]
  - tr foreach=None: [['t-field=doc.description'], ['']]
  - tr foreach=None: [['Action Items'], ['']]
  - tr foreach=None: [['t-field=doc.action_items'], ['']]

Bảng trong `project_meeting_minutes.job_order_meeting_minutes_view`: th = []
  - tr foreach=None: [['Project'], [''], ['t-field=doc.project_id.name'], ['']]
  - tr foreach=None: [['Analytic Account'], [''], ['t-field=doc.analytic_id.name'], ['']]
  - tr foreach=None: [['Job Order'], [''], ['t-field=doc.task_id.name'], ['']]
  - tr foreach=None: [['Job Cost Sheet'], [''], ['t-field=doc.costsheet_id.number'], ['']]
  - tr foreach=None: [['Job Cost Sheet Line'], [''], ['t-field=doc.costsheet_line_id'], ['']]

Vòng lặp: `doc in docs`; `line in doc.partner_ids`

Ô in ra:
- `{'tag': 'span', 't-field': 'doc.name'}`
- `{'tag': 'span', 't-field': 'doc.start_date'}`
- `{'tag': 'span', 't-field': 'doc.location'}`
- `{'tag': 'span', 't-field': 'doc.start'}`
- `{'tag': 'span', 't-field': 'doc.location'}`
- `{'tag': 'span', 't-field': 'doc.presenter_id'}`
- `{'tag': 'span', 't-field': 'doc.user_id'}`
- `{'tag': 'span', 't-field': 'doc.facilitator'}`
- `{'tag': 'span', 't-field': 'doc.note_taker'}`
- `{'tag': 'span', 't-field': 'doc.time_keeper'}`
- `{'tag': 'span', 't-esc': 'line_index+1'}`
- `{'tag': 'span', 't-field': 'line.name'}`
- `{'tag': 'span', 't-field': 'doc.agenda_topic'}`
- `{'tag': 'span', 't-field': 'doc.description'}`
- `{'tag': 'span', 't-field': 'doc.action_items'}`
- `{'tag': 'span', 't-field': 'doc.conclusion'}`
- `{'tag': 'span', 't-field': 'doc.project_id.name'}`
- `{'tag': 'span', 't-field': 'doc.analytic_id.name'}`
- `{'tag': 'span', 't-field': 'doc.task_id.name'}`
- `{'tag': 'span', 't-field': 'doc.costsheet_id.number'}`
- `{'tag': 'span', 't-field': 'doc.costsheet_line_id'}`

## Kiểm tra trường
- Biến: {'line in doc.partner_ids': 'res.partner'}
- Số chuỗi đã dò: 19
- Không thấy trường thiếu.
