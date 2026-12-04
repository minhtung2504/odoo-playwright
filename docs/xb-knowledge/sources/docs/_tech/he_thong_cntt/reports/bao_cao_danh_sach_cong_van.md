# Hồ sơ kỹ thuật: Báo cáo danh sách công văn

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `bc5896bf4f2fe22bad2b3ecc458909aa`). Không chép code.

- report_id: `cc1_document:action_report_office_documentary_list`; loại: In chứng từ; model/xmlid: `cc1_document.action_report_office_documentary_list`
- Tài liệu người dùng: `he_thong_cntt/reports/bao_cao_danh_sach_cong_van.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_document` | có | có | xboss/core/cc1_document/report/office_documentary_report_views.xml record cc1_document.action_report_office_documentary_list<br>xboss/core/cc1_document/report/report_office_documentary_list.py:8 ReportOfficeDocumentaryList |

## 2. Điểm vào


## 6. File nguồn

- `xboss/core/cc1_document/report/office_documentary_report_views.xml`
- `xboss/core/cc1_document/report/report_office_documentary_list.py`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_document:action_report_office_documentary_list

- Model: `office.documentary`; report_type: `qweb-html`; report_name: `cc1_document.report_office_documentary_list`; output_file: `-`
- print_report_name: `-`
- Lớp action: cc1_document (xboss/core/cc1_document/report/office_documentary_report_views.xml)

## QWeb
- Template: `cc1_document.report_office_documentary_list`; t-call: ['web.html_container']
- Chuỗi kế thừa: cc1_document.report_office_documentary_list (xboss/core/cc1_document/report/report_office_documentary_list.xml)

Bảng trong `cc1_document.report_office_documentary_list`: th = ['#', 'Số CV đến Ngày nhận', 'Số phát hành Ngày phát hành', 'Trích yếu', 'Tóm tắt nội dung', 'Phụ trách', 'Tình trạng']
  - tr foreach=docs: [['t-out=acc'], ['t-out=o.internal_code', "t-out=o.receipt_date and o.receipt_date.strftime('%d/%m/%Y') or ''"], ['t-out=o.code', "t-out=o.date_issued and o.date_issued.strftime('%d/%m/%Y') or ''", "t-out=o.sender_id and o.sender_id.name or ''"], ["t-out=o.name or ''"], ["t-out=o.content or ''"], ['t-out=t_user.name', 't-out=t_supporter.name', 't-out=task.creator_id.name', 't-out=t_report_to.name'], ['t-out=task.stage_id.name', "t-out=task.date_end.strftime('%d/%m/%Y') or ''"]]

Vòng lặp: `o in docs`; `t_user in task.user_ids`; `t_supporter in task.supporter_ids`; `t_report_to in task.report_to_ids`

Ô in ra:
- `{'tag': 't', 't-value': 'True'}`
- `{'tag': 't', 't-value': '0'}`
- `{'tag': 't', 't-value': 'acc + 1'}`
- `{'tag': 't', 't-value': 'o.linked_task_ids and o.linked_task_ids[0]'}`
- `{'tag': 'span', 't-out': 'acc'}`
- `{'tag': 't', 't-out': 'o.internal_code'}`
- `{'tag': 't', 't-out': "o.receipt_date and o.receipt_date.strftime('%d/%m/%Y') or ''"}`
- `{'tag': 't', 't-out': 'o.code'}`
- `{'tag': 't', 't-out': "o.date_issued and o.date_issued.strftime('%d/%m/%Y') or ''"}`
- `{'tag': 't', 't-out': "o.sender_id and o.sender_id.name or ''"}`
- `{'tag': 't', 't-out': "o.name or ''"}`
- `{'tag': 't', 't-out': "o.content or ''"}`
- `{'tag': 't', 't-out': 't_user.name'}`
- `{'tag': 't', 't-out': 't_supporter.name'}`
- `{'tag': 't', 't-out': 'task.creator_id.name'}`
- `{'tag': 't', 't-out': 't_report_to.name'}`
- `{'tag': 'span', 't-out': 'task.stage_id.name', 'if': 'task.stage_id'}`
- `{'tag': 'span', 't-out': "task.date_end.strftime('%d/%m/%Y') or ''"}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 12
- Không thấy trường thiếu.
