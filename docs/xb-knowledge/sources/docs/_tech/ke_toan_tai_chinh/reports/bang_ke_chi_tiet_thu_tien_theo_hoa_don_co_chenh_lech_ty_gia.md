# Hồ sơ kỹ thuật: Bảng kê chi tiết thu tiền theo hóa đơn có chênh lệch tỷ giá

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `ed04e6113444b1fd7cb84f3ca576fa9c`). Không chép code.

- report_id: `l10n_vn_cc1_account_reports:invoice_payment_fx_difference_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_cc1_account_reports.invoice_payment_fx_difference_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_ke_chi_tiet_thu_tien_theo_hoa_don_co_chenh_lech_ty_gia.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_cc1_account_reports` | có | có | pms-scm-frm/l10n_vn_cc1_account_reports/data/invoice_payment_fx_difference_report.xml record l10n_vn_cc1_account_reports.invoice_payment_fx_difference_report<br>pms-scm-frm/l10n_vn_cc1_account_reports/models/invoice_payment_fx_difference_report.py:390 _get_customs_lines_invoice_payment_fx_difference |

## 2. Điểm vào

- Hàm dòng: `_get_customs_lines_invoice_payment_fx_difference`

## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_cc1_account_reports/data/invoice_payment_fx_difference_report.xml`
- `pms-scm-frm/l10n_vn_cc1_account_reports/models/invoice_payment_fx_difference_report.py`
