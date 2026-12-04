# Hồ sơ kỹ thuật: Blanket Order

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `9e21651392c9667d5d27859aa9031d21`). Không chép code.

- report_id: `sale_blanket_order:report_blanket_order`; loại: In chứng từ; model/xmlid: `sale_blanket_order.report_blanket_order`
- Tài liệu người dùng: `ban_hang/reports/blanket_order.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `sale_blanket_order` | có | có | pms-scm-frm/sale_blanket_order/report/report.xml record sale_blanket_order.report_blanket_order |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/sale_blanket_order/report/report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: sale_blanket_order:report_blanket_order

- Model: `sale.blanket.order`; report_type: `qweb-pdf`; report_name: `sale_blanket_order.report_blanketorder`; output_file: `-`
- print_report_name: `'Blanket Order - %s' % object.name`
- Lớp action: sale_blanket_order (pms-scm-frm/sale_blanket_order/report/report.xml)

## QWeb
- Template: `sale_blanket_order.report_blanketorder`; t-call: ['sale_blanket_order.report_blanketorder_document', 'web.html_container']
- Chuỗi kế thừa: sale_blanket_order.report_blanketorder (pms-scm-frm/sale_blanket_order/report/templates.xml)

Vòng lặp: `doc in docs`

Ô in ra:

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
