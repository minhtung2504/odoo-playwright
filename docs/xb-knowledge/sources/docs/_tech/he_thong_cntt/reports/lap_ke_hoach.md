# Hồ sơ kỹ thuật: Lập kế hoạch

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `6b1799402e84874e4cffc80355a0889e`). Không chép code.

- report_id: `xb_planning:report_planning_slot`; loại: In chứng từ; model/xmlid: `xb_planning.report_planning_slot`
- Tài liệu người dùng: `he_thong_cntt/reports/lap_ke_hoach.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_planning` | có | có | xboss/core/xb_planning/report/planning_report_views.xml record xb_planning.report_planning_slot |

## 2. Điểm vào


## 6. File nguồn

- `xboss/core/xb_planning/report/planning_report_views.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_planning:report_planning_slot

- Model: `planning.slot`; report_type: `qweb-pdf`; report_name: `xb_planning.slot_report`; output_file: `-`
- print_report_name: `'Planning'`
- Lớp action: xb_planning (xboss/core/xb_planning/report/planning_report_views.xml)

## QWeb
- Template: `xb_planning.slot_report`; t-call: ['web.external_layout', 'web.html_container', 'xb_planning.resource_planning']
- Chuỗi kế thừa: xb_planning.slot_report (xboss/core/xb_planning/report/planning_report_templates.xml)

Vòng lặp: `resource in grouped_slots`

Ô in ra:
- `{'tag': 't', 't-value': 'docs._group_slots_by_resource()'}`
- `{'tag': 'span', 't-out': 'resource.name', 'if': 'resource'}`
- `{'tag': 't', 't-value': 'grouped_slots[resource]'}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 1
- Không thấy trường thiếu.
