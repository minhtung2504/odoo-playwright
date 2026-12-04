# Hồ sơ kỹ thuật: Sổ chi tiết thuế GTGT được miễn giảm (S63-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `77228dbb22827efdcebbd2a2b1a8be89`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:s63dn_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_xb_account_reports_tt200.s63dn_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_chi_tiet_thue_gtgt_duoc_mien_giam_s63_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s63dn_report_data_so_theo_doi_thue_gtgt_duoc_mien_giam.xml record l10n_vn_xb_account_reports_tt200.s63dn_report<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s63dn_so_theo_doi_thue_gtgt_duoc_mien_giam.py:9 _get_customs_lines_s63dn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt200.menu_report_s63dn`: Kế toán → Báo cáo → Báo cáo thuế → Sổ chi tiết thuế GTGT được miễn giảm (S63-DN) (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_s63dn`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s63dn_report_data_so_theo_doi_thue_gtgt_duoc_mien_giam.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s63dn_so_theo_doi_thue_gtgt_duoc_mien_giam.py`
