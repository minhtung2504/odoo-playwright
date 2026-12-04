# Hồ sơ kỹ thuật: Chứng từ ghi sổ (S02a-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `1867554201e56ec3761fc888dc40fd3f`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:s02adn_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_xb_account_reports_tt200.s02adn_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/chung_tu_ghi_so_s02a_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s02adn_report_data_chung_tu_ghi_so.xml record l10n_vn_xb_account_reports_tt200.s02adn_report<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s02adn_chung_tu_ghi_so.py:10 _get_customs_lines_s02adn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt200.menu_report_s02adn`: Kế toán → Báo cáo → Báo cáo tổng hợp → Chứng từ ghi sổ (S02a-DN) (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_s02adn`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s02adn_report_data_chung_tu_ghi_so.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s02adn_chung_tu_ghi_so.py`
