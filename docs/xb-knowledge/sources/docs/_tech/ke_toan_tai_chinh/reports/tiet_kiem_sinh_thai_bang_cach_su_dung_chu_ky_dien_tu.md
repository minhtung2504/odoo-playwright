# Hồ sơ kỹ thuật: Tiết kiệm sinh thái bằng cách sử dụng chữ ký điện tử

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `e8ccebfcfd707c8640df465610245b5d`). Không chép code.

- report_id: `xb_sign:sign_report_green_savings_action`; loại: In chứng từ; model/xmlid: `xb_sign.sign_report_green_savings_action`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/tiet_kiem_sinh_thai_bang_cach_su_dung_chu_ky_dien_tu.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_sign` | có | có | xboss/core/xb_sign/views/sign_template_views.xml record xb_sign.sign_report_green_savings_action |

## 2. Điểm vào


## 6. File nguồn

- `xboss/core/xb_sign/views/sign_template_views.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_sign:sign_report_green_savings_action

- Model: `sign.template`; report_type: `qweb-html`; report_name: `xb_sign.green_savings_report`; output_file: `-`
- print_report_name: `-`
- Lớp action: xb_sign (xboss/core/xb_sign/views/sign_template_views.xml)

## QWeb
- Template: `xb_sign.green_savings_report`; t-call: ['web.basic_layout', '{{ green_report_container_template }}']
- Chuỗi kế thừa: xb_sign.green_savings_report (xboss/core/xb_sign/report/green_saving_reports.xml)

Vòng lặp: 

Ô in ra:
- `{'tag': 't', 't-value': "'xb_sign.green_report_container' if report_type == 'html' else 'xb_sign.green_report_container_pdf'"}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
