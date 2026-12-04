# Hồ sơ kỹ thuật: Mã QR báo cáo tài liệu

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `d832df66c753aaf8d1520d1341ff54a6`). Không chép code.

- report_id: `xb_document_base:action_report_document_document_qr_code`; loại: In chứng từ; model/xmlid: `xb_document_base.action_report_document_document_qr_code`
- Tài liệu người dùng: `he_thong_cntt/reports/ma_qr_bao_cao_tai_lieu.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_document_base` | có | có | xboss/core/xb_document_base/report/document_document_qr_code_report.xml record xb_document_base.action_report_document_document_qr_code |
| `cc1_document` | có | có | xboss/core/cc1_document/report/document_document.xml template cc1_document.report_document_document_qr_code_explorer |

## 2. Điểm vào


## 6. File nguồn

- `xboss/core/cc1_document/report/document_document.xml`
- `xboss/core/xb_document_base/report/document_document_qr_code_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: xb_document_base:action_report_document_document_qr_code

- Model: `document.document`; report_type: `qweb-html`; report_name: `xb_document_base.report_document_document_qr_code`; output_file: `-`
- print_report_name: `'Document - %s' % (object.name)`
- Lớp action: xb_document_base (xboss/core/xb_document_base/report/document_document_qr_code_report.xml)

## QWeb
- Template: `xb_document_base.report_document_document_qr_code`; t-call: ['web.basic_layout', 'web.html_container']
- Chuỗi kế thừa: xb_document_base.report_document_document_qr_code (xboss/core/xb_document_base/report/document_document_qr_code_report.xml); cc1_document.report_document_document_qr_code_explorer (xboss/core/cc1_document/report/document_document.xml)

Vòng lặp: `o in docs`

Ô in ra:
- `{'tag': 'img', 't-att-src': 'image_data_uri(o._get_qr_code_value())'}`
- `{'tag': 't', 't-esc': 'o.name'}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 2
- Không thấy trường thiếu.
