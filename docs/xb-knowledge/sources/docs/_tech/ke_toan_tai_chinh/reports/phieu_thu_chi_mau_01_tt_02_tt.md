# Hồ sơ kỹ thuật: Phiếu Thu/Chi (Mẫu 01-TT/02-TT)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `d0cb56075e0b81dbccda2c032e91ea44`). Không chép code.

- report_id: `l10n_vn_xb:act_report_account_payment`; loại: In chứng từ; model/xmlid: `l10n_vn_xb.act_report_account_payment`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/phieu_thu_chi_mau_01_tt_02_tt_l10n_vn_xb.ollama.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb` | có | có | xboss/hcm/l10n_vn_xb/reports/account_payment_report.py:5 ReportAccountPayment<br>xboss/hcm/l10n_vn_xb/views/report.xml record l10n_vn_xb.act_report_account_payment |

## 2. Điểm vào


## 6. File nguồn

- `xboss/hcm/l10n_vn_xb/reports/account_payment_report.py`
- `xboss/hcm/l10n_vn_xb/views/report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: l10n_vn_xb:act_report_account_payment

- Model: `account.payment`; report_type: `qweb-pdf`; report_name: `l10n_vn_xb.report_account_payment`; output_file: `-`
- print_report_name: `-`
- Lớp action: l10n_vn_xb (xboss/hcm/l10n_vn_xb/views/report.xml)

## QWeb
- Template: `l10n_vn_xb.report_account_payment`; t-call: ['l10n_vn_xb.report_account_move_payment_receipt_document', 'web.html_container']
- Chuỗi kế thừa: l10n_vn_xb.report_account_payment (xboss/hcm/l10n_vn_xb/views/report_account_payment.xml)

Vòng lặp: `doc in docs`

Ô in ra:
- `{'tag': 't', 't-value': "'01-TT' if doc.move_id.in_out_payment == 'in' else '02-TT'"}`
- `{'tag': 't', 't-value': 'doc.env.user.lang'}`
- `{'tag': 't', 't-value': 'doc.move_id'}`

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 4
- Không thấy trường thiếu.
