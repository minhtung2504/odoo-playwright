# Hồ sơ kỹ thuật: Sổ chi tiết bán hàng (S35-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `e6fec3bc0ee0dab8cad0332455681453`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:s35dn_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_xb_account_reports_tt200.s35dn_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_chi_tiet_ban_hang_s35_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s35dn_report_data_so_chi_tiet_ban_hang.xml record l10n_vn_xb_account_reports_tt200.s35dn_report<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s35dn_so_chi_tiet_ban_hang.py:9 _get_customs_lines_s35dn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt200.menu_report_s35dn`: Kế toán → Báo cáo → Báo cáo bán hàng → Sổ chi tiết bán hàng (S35-DN) (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_s35dn`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s35dn_report_data_so_chi_tiet_ban_hang.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s35dn_so_chi_tiet_ban_hang.py`
