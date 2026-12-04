# Hồ sơ kỹ thuật: Sổ theo dõi thanh toán bằng ngoại tệ (S33-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `f4b730c60854f24c68d83b168b01f887`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:s33dn_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_xb_account_reports_tt200.s33dn_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_theo_doi_thanh_toan_bang_ngoai_te_s33_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s33dn_report_data_so_theo_doi_thanh_toan_bang_ngoai_te.xml record l10n_vn_xb_account_reports_tt200.s33dn_report<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s33dn_so_theo_doi_thanh_toan_bang_ngoai_te.py:8 _get_customs_lines_s33dn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt200.menu_report_s33dn`: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ theo dõi thanh toán bằng ngoại tệ (S33-DN) (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_s33dn`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s33dn_report_data_so_theo_doi_thanh_toan_bang_ngoai_te.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s33dn_so_theo_doi_thanh_toan_bang_ngoai_te.py`
