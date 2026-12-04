# Hồ sơ kỹ thuật: Nhật ký thi công

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `816517654d30a04f670854d7ba44b10f`). Không chép code.

- report_id: `xb_project_daily_log:report_project_daily_log`; loại: In chứng từ; model/xmlid: `xb_project_daily_log.report_project_daily_log`
- Tài liệu người dùng: `du_an_thi_cong/reports/nhat_ky_thi_cong.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_project_daily_log` | có | có | project/xb_project_daily_log/report/project_daily_log_report.xml record xb_project_daily_log.report_project_daily_log |

## 2. Điểm vào


## 6. File nguồn

- `project/xb_project_daily_log/report/project_daily_log_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_project_daily_log:report_project_daily_log

- Model: `project.daily.log`; report_type: `controller`; report_name: `xb_project_daily_log.report_project_daily_log`; output_file: `pdf`
- print_report_name: `'Construction_Daily_Log_%s' % (object.name.replace('/', '-') or '')`
- Lớp action: xb_project_daily_log (project/xb_project_daily_log/report/project_daily_log_report.xml)
- File mẫu: `project/xb_project_daily_log/templates/template_project_daily_log.ods`

## Bảng cột theo vòng lặp

Vòng lặp `i, rain in enumerate(o.rain_line_ids, 1)` (sheet Daily Log, hàng thân 11)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Nhiệt độ / Temp (°C): / # | `i` |
| 2 | Nhiệt độ / Temp (°C): / Rain Start | `rain.rain_start_char or ''` |
| 4 | Lượng mưa / Rainfall: / Rain End | `rain.rain_end_char or ''` |
| 6 | Rain Sum | `("{:.2f` |

Vòng lặp `i, person in enumerate(o.personnel_line_ids, 1)` (sheet Daily Log, hàng thân 21)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | # | `i` |
| 2 | Chức vụ / Position | `person.position_name or ''` |
| 6 | Số lượng | `person.quantity or ''` |

Vòng lặp `i, equip in enumerate(o.equipment_line_ids, 1)` (sheet Daily Log, hàng thân 26)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | # | `i` |
| 2 | Máy móc thiết bị | `equip.equipment_name or ''` |
| 6 | Số lượng | `equip.quantity or ''` |

Vòng lặp `i, acc in enumerate(o.acceptance_line_ids, 1)` (sheet Daily Log, hàng thân 37)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | # | `i` |
| 2 | Đối tượng nghiệm thu | `acc.acceptance_subject or ''` |
| 5 | Vị trí nghiệm thu | `acc.acceptance_location or ''` |

Vòng lặp `i, acc in enumerate(o.material_acceptance_ids)` (sheet Daily Log, hàng thân 43)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Stt | `i` |
| 2 | Số hồ sơ | `acc.name or ''` |
| 3 | Hạng mục | `acc.wbs_id.name or ''` |
| 4 | Bắt đầu | `str(acc.start_datetime or '')` |
| 5 | Kết thúc | `str(acc.end_datetime or '')` |
| 6 | Trạng thái | `dict(acc._fields['state']._description_selection(o.env))[acc.state]` |

Vòng lặp `i, acc in enumerate(o.work_acceptance_ids)` (sheet Daily Log, hàng thân 49)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Stt | `i` |
| 2 | Mã hồ sơ | `acc.name or ''` |
| 3 | Đối tượng nghiệm thu | `acc.inspection_object or ''` |
| 4 | Cấp nghiệm thu | `dict(acc._fields['acceptance_type']._description_selection(o.env))[acc.acceptance_type]` |
| 5 | Bắt đầu | `str(acc.start_datetime or '')` |
| 6 | Kết thúc | `str(acc.end_datetime or '')` |
| 7 | Trạng thái | `dict(acc._fields['state']._description_selection(o.env))[acc.state]` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Daily Log/2/1 | `o.name` |
| Daily Log/3/3 | `o.project_id.name` |
| Daily Log/3/6 | `o.supervision_consultant_id.name` |
| Daily Log/4/3 | `o.report_date` |
| Daily Log/4/6 | `o.construction_contractor_id.name` |
| Daily Log/7/1 | `str(o.print_sequences.get('print_section_temperature_rain') or '') + '. ĐIỀU KIỆN THI CÔNG / CONSTRUCTION CONDITIONS'` |
| Daily Log/8/3 | `str(o.temperature_min or '#') + ' → ' + str(o.temperature_max or '#')` |
| Daily Log/8/6 | `(str(o.rainfall) + ' mm') if o.rainfall else ''` |
| Daily Log/11/1 | `i` |
| Daily Log/11/2 | `rain.rain_start_char or ''` |
| Daily Log/11/4 | `rain.rain_end_char or ''` |
| Daily Log/11/6 | `("{:.2f` |
| Daily Log/13/6 | `("{:.2f` |
| Daily Log/16/1 | `str(o.print_sequences.get('print_section_personnel_machinery') or '') + '. NHÂN SỰ VÀ MÁY MÓC / PERSONNEL AND MACHINERY'` |
| Daily Log/17/3 | `o.personnel_total or ''` |
| Daily Log/17/6 | `o.machinery_total or ''` |
| Daily Log/21/1 | `i` |
| Daily Log/21/2 | `person.position_name or ''` |
| Daily Log/21/6 | `person.quantity or ''` |
| Daily Log/26/1 | `i` |
| Daily Log/26/2 | `equip.equipment_name or ''` |
| Daily Log/26/6 | `equip.quantity or ''` |
| Daily Log/30/1 | `str(o.print_sequences.get('print_section_work_content') or '') + '. NỘI DUNG CÔNG VIỆC THỰC HIỆN / WORK CONTENT PERFORMED'` |
| Daily Log/31/1 | `o.work_content_performed or ''` |
| Daily Log/34/1 | `str(o.print_sequences.get('print_section_acceptance') or '') + '. NỘI DUNG NGHIỆM THU / WORK CONTENT ACCEPTED'` |
| Daily Log/37/1 | `i` |
| Daily Log/37/2 | `acc.acceptance_subject or ''` |
| Daily Log/37/5 | `acc.acceptance_location or ''` |
| Daily Log/43/1 | `i` |
| Daily Log/43/2 | `acc.name or ''` |
| Daily Log/43/3 | `acc.wbs_id.name or ''` |
| Daily Log/43/4 | `str(acc.start_datetime or '')` |
| Daily Log/43/5 | `str(acc.end_datetime or '')` |
| Daily Log/43/6 | `dict(acc._fields['state']._description_selection(o.env))[acc.state]` |
| Daily Log/49/1 | `i` |
| Daily Log/49/2 | `acc.name or ''` |
| Daily Log/49/3 | `acc.inspection_object or ''` |
| Daily Log/49/4 | `dict(acc._fields['acceptance_type']._description_selection(o.env))[acc.acceptance_type]` |
| Daily Log/49/5 | `str(acc.start_datetime or '')` |
| Daily Log/49/6 | `str(acc.end_datetime or '')` |
| Daily Log/49/7 | `dict(acc._fields['state']._description_selection(o.env))[acc.state]` |
| Daily Log/54/1 | `str(o.print_sequences.get('print_section_incidents') or '') + '. SỰ CỐ VÀ VẤN ĐỀ / INCIDENTS AND ISSUES'` |
| Daily Log/55/3 | `o.incident_description or ''` |
| Daily Log/56/3 | `o.incident_remedial_actions or ''` |
| Daily Log/59/1 | `str(o.print_sequences.get('print_section_recommendations') or '') + '. KIẾN NGHỊ / RECOMMENDATIONS'` |
| Daily Log/60/3 | `o.contractor_recommendations or ''` |
| Daily Log/61/3 | `o.supervisor_recommendations or ''` |
| Daily Log/64/1 | `str(o.print_sequences.get('print_section_resolution') or '') + '. GIẢI QUYẾT / RESOLUTION'` |
| Daily Log/65/1 | `o.resolution_opinion or ''` |

## Nhãn tĩnh

NHẬT KÝ THI CÔNG, Dự án / Project:, Tư vấn giám sát:, Ngày báo cáo / Date:, Nhà thầu thi công:, Đối tượng nghiệm thu:, —, Vị trí nghiệm thu:, —, Nhiệt độ / Temp (°C):, Lượng mưa / Rainfall:, #, Rain Start, Rain End, Rain Sum, Rain Summary:, Personnel Total:, Machinery Total:, Personal, #, Chức vụ / Position, Số lượng, Equipment, #, Máy móc thiết bị, Số lượng, #, Đối tượng nghiệm thu, Vị trí nghiệm thu, Nghiệm thu vật liệu:, Stt, Số hồ sơ, Hạng mục, Bắt đầu, Kết thúc, Trạng thái, Nghiệm thu công việc:, Stt, Mã hồ sơ, Đối tượng nghiệm thu, Cấp nghiệm thu, Bắt đầu, Kết thúc, Trạng thái, Mô tả chi tiết (sự cố):, Biện pháp khắc phục:, Nhà thầu thi công:, Giám sát thi công:, Nhà thầu thi công, Tư vấn giám sát, (Ký, ghi rõ họ tên), (Ký, ghi rõ họ tên)

## Điều kiện (if)
- `o.print_section_temperature_rain`
- `o.print_section_personnel_machinery`
- `o.print_section_work_content`
- `o.print_section_acceptance`
- `o.print_section_incidents`
- `o.print_section_recommendations`
- `o.print_section_resolution`

## custom_report()
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 25
- Không thấy trường thiếu.
