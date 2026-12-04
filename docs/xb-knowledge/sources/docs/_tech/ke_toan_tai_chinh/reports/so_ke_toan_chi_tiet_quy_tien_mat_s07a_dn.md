# Hồ sơ kỹ thuật: Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `70d0871eaaec9bc41bef40d0e6d32a86`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:s07adn_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_xb_account_reports_tt200.s07adn_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_ke_toan_chi_tiet_quy_tien_mat_s07a_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s07adn_report_data_so_chi_tiet_quy_tien_mat.xml record l10n_vn_xb_account_reports_tt200.s07adn_report<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s07adn_so_chi_tiet_quy_tien_mat.py:30 _get_customs_lines_s07adn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt200.menu_report_s07adn`: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ kế toán chi tiết quỹ tiền mặt (S07a-DN) (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_s07adn`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s07adn_report_data_so_chi_tiet_quy_tien_mat.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s07adn_so_chi_tiet_quy_tien_mat.py`
