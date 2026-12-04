# Hồ sơ kỹ thuật: Sổ theo dõi thuế giá trị gia tăng (S61-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `6ec44cc8a555bf4f104c435951aafc41`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:s61dn_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_xb_account_reports_tt200.s61dn_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_theo_doi_thue_gia_tri_gia_tang_s61_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s61dn_report_data_so-theo-doi-thue-GTGT.xml record l10n_vn_xb_account_reports_tt200.s61dn_report<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s61dn_so_theo_doi_thue_gtgt.py:12 _get_customs_lines_s61dn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt200.menu_report_s61dn`: Kế toán → Báo cáo → Báo cáo thuế → Sổ theo dõi thuế giá trị gia tăng (S61-DN) (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_s61dn`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s61dn_report_data_so-theo-doi-thue-GTGT.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s61dn_so_theo_doi_thue_gtgt.py`
