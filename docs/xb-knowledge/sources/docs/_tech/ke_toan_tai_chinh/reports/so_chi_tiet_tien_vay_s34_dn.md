# Hồ sơ kỹ thuật: Sổ chi tiết tiền vay (S34-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `6e47b662fdc8dedeb0a979f3d924ba1b`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:s34dn_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_xb_account_reports_tt200.s34dn_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_chi_tiet_tien_vay_s34_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s34dn_report_data_so_chi_tiet_tien_vay.xml record l10n_vn_xb_account_reports_tt200.s34dn_report<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s34dn_so_chi_tiet_tien_vay.py:12 _get_customs_lines_s34dn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt200.menu_report_s34dn`: Kế toán → Báo cáo → Báo cáo vay → Sổ chi tiết tiền vay (S34-DN) (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_s34dn`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s34dn_report_data_so_chi_tiet_tien_vay.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s34dn_so_chi_tiet_tien_vay.py`
