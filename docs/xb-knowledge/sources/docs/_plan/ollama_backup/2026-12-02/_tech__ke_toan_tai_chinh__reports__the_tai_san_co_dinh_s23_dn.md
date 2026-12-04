# Hồ sơ kỹ thuật: Thẻ Tài sản cố định (S23-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `90617ac6b766941cecb4e74f72ecc067`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:s23dn_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_xb_account_reports_tt200.s23dn_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/the_tai_san_co_dinh_s23_dn_l10n_vn_xb_account_reports_tt200.ollama.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s23dn_report_data_fixed_asset_card.xml record l10n_vn_xb_account_reports_tt200.s23dn_report<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s23dn_fixed_asset_card.py:18 _get_customs_lines_s23dn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt200.menu_report_s23dn`: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Thẻ Tài sản cố định (S23-DN) (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_s23dn`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s23dn_report_data_fixed_asset_card.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s23dn_fixed_asset_card.py`
