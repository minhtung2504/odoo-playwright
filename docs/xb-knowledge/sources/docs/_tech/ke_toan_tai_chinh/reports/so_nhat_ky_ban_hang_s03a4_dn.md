# Hồ sơ kỹ thuật: Sổ Nhật ký bán hàng (S03a4-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `7a0db1b68ba05c71974605a9aafec473`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:s03a4dn_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_xb_account_reports_tt200.s03a4dn_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_nhat_ky_ban_hang_s03a4_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s03a4dn_report_data_so_nhat_ky_ban_hang.xml record l10n_vn_xb_account_reports_tt200.s03a4dn_report<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s03a4dn_so_nhat_ky_ban_hang.py:9 _get_customs_lines_s03a4dn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt200.menu_report_s03a4dn`: Kế toán → Báo cáo → Báo cáo bán hàng → Sổ Nhật ký bán hàng (S03a4-DN) (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_s03a4dn`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s03a4dn_report_data_so_nhat_ky_ban_hang.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s03a4dn_so_nhat_ky_ban_hang.py`
