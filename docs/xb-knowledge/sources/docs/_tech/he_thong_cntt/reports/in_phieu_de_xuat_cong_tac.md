# Hồ sơ kỹ thuật: In Phiếu Đề Xuất Công Tác

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `9198ace820960614ce67aea68332038b`). Không chép code.

- report_id: `xb_business_trip_approval:business_trip_request_report`; loại: In chứng từ; model/xmlid: `xb_business_trip_approval.business_trip_request_report`
- Tài liệu người dùng: `he_thong_cntt/reports/in_phieu_de_xuat_cong_tac.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_business_trip_approval` | có | có | xboss/core/xb_business_trip_approval/report/trip_request.xml record xb_business_trip_approval.business_trip_request_report |

## 2. Điểm vào


## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `xboss/core/xb_business_trip_approval/report/trip_request.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_business_trip_approval:business_trip_request_report

- Model: `employee.business.trip.request`; report_type: `qweb-pdf`; report_name: `xb_business_trip_approval.trip_request_to_sign_form`; output_file: `-`
- print_report_name: `-`
- Lớp action: xb_business_trip_approval (xboss/core/xb_business_trip_approval/report/trip_request.xml)

## QWeb
- Template: `xb_business_trip_approval.trip_request_to_sign_form`; t-call: ['web.html_container', 'web.internal_layout']
- Chuỗi kế thừa: xb_business_trip_approval.trip_request_to_sign_form (xboss/core/xb_business_trip_approval/report/trip_request.xml)

Bảng trong `xb_business_trip_approval.trip_request_to_sign_form`: th = ['No.', 'Employee', 'Paid by department', 'Method', 'Stay', 'Travel / Return']
  - tr foreach=doc.trip_request_line_ids: [['t-out=line_index + 1'], ['t-field=line.employee_id', 't-out=line.employee_id.department_id.name'], ['t-field=line.department_id'], ['t-field=line.trip_travel_method_id'], ['t-field=line.trip_stay_method_id'], ['t-field=line.date_from', 't-field=line.date_to']]

Bảng trong `xb_business_trip_approval.trip_request_to_sign_form`: th = ['Approved by(Director/Chief)', 'Confirm expense-sharing(Department Manager)', 'Review by(Department Manager)', 'Requester']
  - tr foreach=None: [[''], [''], [''], ['']]
  - tr foreach=None: [['Date: .../.../.....'], ['Date: .../.../.....'], ['Date: .../.../.....'], ['Date: .../.../.....']]

Vòng lặp: `request in docs`; `line in doc.trip_request_line_ids`

Ô in ra:
- `{'tag': 't', 't-value': 'request._get_trip_approval_request_id()'}`
- `{'tag': 't', 't-out': 'doc.name'}`
- `{'tag': 't', 't-out': 'doc.department_id.name'}`
- `{'tag': 't', 't-out': 'doc.description'}`
- `{'tag': 't', 't-out': 'doc.location'}`
- `{'tag': 't', 't-out': 'doc.to_location'}`
- `{'tag': 'span', 't-out': 'line_index + 1'}`
- `{'tag': 'span', 't-field': 'line.employee_id'}`
- `{'tag': 'span', 't-out': 'line.employee_id.department_id.name'}`
- `{'tag': 'span', 't-field': 'line.department_id'}`
- `{'tag': 'span', 't-field': 'line.trip_travel_method_id'}`
- `{'tag': 'span', 't-field': 'line.trip_stay_method_id'}`
- `{'tag': 'span', 't-field': 'line.date_from'}`
- `{'tag': 'span', 't-field': 'line.date_to'}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 5
- MISSING `doc.location`: model `employee.business.trip.request` không có `location` trong source
- Phát hiện từ mẫu: Mẫu in dùng trường không có trong source (doc.location) (mẫu in)
