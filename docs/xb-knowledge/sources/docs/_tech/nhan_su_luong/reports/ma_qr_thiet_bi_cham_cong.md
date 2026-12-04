# Hồ sơ kỹ thuật: Mã QR thiết bị chấm công

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `f734771d04e488f5eece0c6bf3381b30`). Không chép code.

- report_id: `xb_attendance_device_qrcode:action_report_attendance_device_qr_code`; loại: In chứng từ; model/xmlid: `xb_attendance_device_qrcode.action_report_attendance_device_qr_code`
- Tài liệu người dùng: `nhan_su_luong/reports/ma_qr_thiet_bi_cham_cong.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_attendance_device_qrcode` | có | có | xboss/hcm/xb_attendance_device_qrcode/report/attendance_device_qr_code_report.xml record xb_attendance_device_qrcode.action_report_attendance_device_qr_code |

## 2. Điểm vào


## 6. File nguồn

- `xboss/hcm/xb_attendance_device_qrcode/report/attendance_device_qr_code_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_attendance_device_qrcode:action_report_attendance_device_qr_code

- Model: `attendance.device`; report_type: `qweb-html`; report_name: `xb_attendance_device_qrcode.report_attendance_device_qr_code`; output_file: `-`
- print_report_name: `'Device - %s' % (object.name)`
- Lớp action: xb_attendance_device_qrcode (xboss/hcm/xb_attendance_device_qrcode/report/attendance_device_qr_code_report.xml)

## QWeb
- Template: `xb_attendance_device_qrcode.report_attendance_device_qr_code`; t-call: ['web.basic_layout', 'web.html_container']
- Chuỗi kế thừa: xb_attendance_device_qrcode.report_attendance_device_qr_code (xboss/hcm/xb_attendance_device_qrcode/report/attendance_device_qr_code_report.xml)

Vòng lặp: `o in docs`

Ô in ra:
- `{'tag': 'img', 't-att-src': 'image_data_uri(o._get_device_qr_code_img())'}`
- `{'tag': 't', 't-esc': 'o.name'}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 3
- Không thấy trường thiếu.
