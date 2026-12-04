# Hồ sơ kỹ thuật: Bảng kê chi tiết thu tiền của hóa đơn

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `ae8ec5234113be5cddc0cb3b4b6f1de4`). Không chép code.

- report_id: `l10n_vn_cc1_account_reports:invoice_payment_detail_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_cc1_account_reports.invoice_payment_detail_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_ke_chi_tiet_thu_tien_cua_hoa_don.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_cc1_account_reports` | có | có | pms-scm-frm/l10n_vn_cc1_account_reports/data/invoice_payment_detail_report.xml record l10n_vn_cc1_account_reports.invoice_payment_detail_report<br>pms-scm-frm/l10n_vn_cc1_account_reports/models/invoice_payment_detail_report.py:113 _get_customs_lines_invoice_payment_detail |

## 2. Điểm vào

- Menu `l10n_vn_cc1_account_reports.invoice_payment_detail_client_menu`: Kế toán → Báo cáo → Báo cáo đối tác → Bảng kê chi tiết thu tiền của hóa đơn (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_invoice_payment_detail`

## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_cc1_account_reports/data/invoice_payment_detail_report.xml`
- `pms-scm-frm/l10n_vn_cc1_account_reports/models/invoice_payment_detail_report.py`
