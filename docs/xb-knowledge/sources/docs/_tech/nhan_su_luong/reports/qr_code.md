# Hồ sơ kỹ thuật: QR Code

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `916bef7cfeab393a7027ce2829659424`). Không chép code.

- report_id: `xb_hr_maintenance:action_report_maintenance_equipment_qr_code`; loại: In chứng từ; model/xmlid: `xb_hr_maintenance.action_report_maintenance_equipment_qr_code`
- Tài liệu người dùng: `nhan_su_luong/reports/qr_code.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_maintenance` | có | có | xboss/core/xb_hr_maintenance/report/maintenance_equipment_qr_code_report.xml record xb_hr_maintenance.action_report_maintenance_equipment_qr_code |

## 2. Điểm vào


## 6. File nguồn

- `xboss/core/xb_hr_maintenance/report/maintenance_equipment_qr_code_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_hr_maintenance:action_report_maintenance_equipment_qr_code

- Model: `maintenance.equipment`; report_type: `qweb-pdf`; report_name: `xb_hr_maintenance.report_maintenance_equipment_qr_code`; output_file: `-`
- print_report_name: `'Equipment QR Code'`
- Lớp action: xb_hr_maintenance (xboss/core/xb_hr_maintenance/report/maintenance_equipment_qr_code_report.xml)

## QWeb
- Template: `xb_hr_maintenance.report_maintenance_equipment_qr_code`; t-call: ['web.basic_layout', 'web.html_container']
- Chuỗi kế thừa: xb_hr_maintenance.report_maintenance_equipment_qr_code (xboss/core/xb_hr_maintenance/report/maintenance_equipment_qr_code_report.xml)

Vòng lặp: `o in docs`

Ô in ra:
- `{'tag': 'img', 't-att-src': 'image_data_uri(o._qr_code_image_base64())'}`
- `{'tag': 't', 't-esc': 'o.display_name'}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 2
- Không thấy trường thiếu.
