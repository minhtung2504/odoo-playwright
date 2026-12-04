# Hồ sơ kỹ thuật: Sổ theo dõi chi tiết nguồn vốn kinh doanh (S51-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `884b5b4ff25fdf1997f1a1e0132e9555`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:s51dn_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_xb_account_reports_tt200.s51dn_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_theo_doi_chi_tiet_nguon_von_kinh_doanh_s51_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s51dn_report_data_so_theo_doi_chi_tiet_nguon_von_kinh_doanh.xml record l10n_vn_xb_account_reports_tt200.s51dn_report<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s51dn_so_theo_doi_chi_tiet_nguon_von_kinh_doanh.py:8 _get_customs_lines_s51dn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt200.menu_report_s51dn`: Kế toán → Báo cáo → Báo cáo tổng hợp → Sổ theo dõi chi tiết nguồn vốn kinh doanh (S51-DN) (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_s51dn`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s51dn_report_data_so_theo_doi_chi_tiet_nguon_von_kinh_doanh.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s51dn_so_theo_doi_chi_tiet_nguon_von_kinh_doanh.py`
