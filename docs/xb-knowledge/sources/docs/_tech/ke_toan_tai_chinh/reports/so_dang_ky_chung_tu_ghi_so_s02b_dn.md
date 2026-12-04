# Hồ sơ kỹ thuật: Sổ Đăng ký Chứng từ ghi sổ (S02b-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `4cd52a24a826f7835c2054d8e42ad14f`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:s02bdn_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_xb_account_reports_tt200.s02bdn_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_dang_ky_chung_tu_ghi_so_s02b_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s02bdn_report_data_so_dang_ky_chung_tu_ghi_so.xml record l10n_vn_xb_account_reports_tt200.s02bdn_report<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s02bdn_so_dang_ky_chung_tu_ghi_so.py:9 _get_customs_lines_s02bdn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt200.menu_report_s02bdn`: Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ Đăng ký Chứng từ ghi sổ (S02b-DN) (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_s02bdn`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s02bdn_report_data_so_dang_ky_chung_tu_ghi_so.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s02bdn_so_dang_ky_chung_tu_ghi_so.py`
