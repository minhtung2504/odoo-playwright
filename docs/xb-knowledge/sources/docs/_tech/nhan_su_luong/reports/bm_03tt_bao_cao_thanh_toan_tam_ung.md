# Hồ sơ kỹ thuật: BM.03TT - Báo cáo thanh toán tạm ứng

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `a874999aa45a5447fa6a9c8e2f5266c1`). Không chép code.

- report_id: `cc1_approval_report:payment_advance_request_report`; loại: In chứng từ; model/xmlid: `cc1_approval_report.payment_advance_request_report`
- Tài liệu người dùng: `nhan_su_luong/reports/bm_03tt_bao_cao_thanh_toan_tam_ung.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_approval_report` | có | có | pms-scm-frm/cc1_approval_report/views/report_views.xml record cc1_approval_report.payment_advance_request_report |

## 2. Điểm vào


## 6. File nguồn

- `pms-scm-frm/cc1_approval_report/views/report_views.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_approval_report:payment_advance_request_report

- Model: `hr.expense.sheet`; report_type: `qweb-pdf`; report_name: `cc1_approval_report.template_payment_advance_request_report`; output_file: `-`
- print_report_name: `'Payment Advance Request Report %s' % (object.name)`
- Lớp action: cc1_approval_report (pms-scm-frm/cc1_approval_report/views/report_views.xml)

## QWeb
- Template: `cc1_approval_report.template_payment_advance_request_report`; t-call: ['cc1_approval_report.template_payment_request_document', 'web.external_layout', 'web.html_container']
- Chuỗi kế thừa: cc1_approval_report.template_payment_advance_request_report (pms-scm-frm/cc1_approval_report/report/hr_expense_sheet_report.xml)

Vòng lặp: `o in docs`

Ô in ra:
- `{'tag': 't', 't-value': 'o.company_id'}`
- `{'tag': 't', 't-value': "'payment_advance'"}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 1
- Không thấy trường thiếu.
