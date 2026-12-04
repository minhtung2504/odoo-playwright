# Hồ sơ kỹ thuật: Sổ tài sản cố định (S21-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `e33f73b6ea06208a46c92757c1e933af`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:s21dn_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_xb_account_reports_tt200.s21dn_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_tai_san_co_dinh_s21_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s21dn_report_data_fixed_assets_book.xml record l10n_vn_xb_account_reports_tt200.s21dn_report<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s21dn_fixed_assets_book.py:30 _get_customs_lines_s21dn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt200.menu_report_s21dn`: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Sổ tài sản cố định (S21-DN) (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_s21dn`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s21dn_report_data_fixed_assets_book.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s21dn_fixed_assets_book.py`
