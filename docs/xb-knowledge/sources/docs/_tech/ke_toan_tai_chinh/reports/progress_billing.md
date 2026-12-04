# Hồ sơ kỹ thuật: Progress Billing

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `b7f93049c05b7583720b6fba9a4543ec`). Không chép code.

- report_id: `odoo_customer_progress_billing:customer_progress_billing_custom`; loại: In chứng từ; model/xmlid: `odoo_customer_progress_billing.customer_progress_billing_custom`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/progress_billing.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `odoo_customer_progress_billing` | có | có | pms-scm-frm/odoo_customer_progress_billing/report/progress_bill_report.xml record odoo_customer_progress_billing.customer_progress_billing_custom |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/odoo_customer_progress_billing/report/progress_bill_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: odoo_customer_progress_billing:customer_progress_billing_custom

- Model: `account.move`; report_type: `qweb-pdf`; report_name: `odoo_customer_progress_billing.report_progress_bill`; output_file: `-`
- print_report_name: `-`
- Lớp action: odoo_customer_progress_billing (pms-scm-frm/odoo_customer_progress_billing/report/progress_bill_report.xml)

## QWeb
- Template: `odoo_customer_progress_billing.report_progress_bill`; t-call: ['odoo_customer_progress_billing.progress_report', 'web.html_container']
- Chuỗi kế thừa: odoo_customer_progress_billing.report_progress_bill (pms-scm-frm/odoo_customer_progress_billing/report/progress_bill_report.xml)

Vòng lặp: `o in docs`

Ô in ra:

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 0
- Không thấy trường thiếu.
