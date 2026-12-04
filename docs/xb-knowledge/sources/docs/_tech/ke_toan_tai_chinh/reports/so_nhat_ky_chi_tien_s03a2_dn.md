# Hồ sơ kỹ thuật: Sổ Nhật ký chi tiền (S03a2-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `d2bbaef3bf32cdb204029517ddb77c3e`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:s03a2dn_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_xb_account_reports_tt200.s03a2dn_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_nhat_ky_chi_tien_s03a2_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s03a2dn_report_data_so_nhat_ky_chi_tien.xml record l10n_vn_xb_account_reports_tt200.s03a2dn_report<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s03a2dn_so_nhat_ky_chi_tien.py:10 _get_customs_lines_s03a2dn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt200.menu_report_s03a2dn`: Kế toán → Báo cáo → Báo cáo ngân hàng & tiền mặt → Sổ Nhật ký chi tiền (S03a2-DN) (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_s03a2dn`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s03a2dn_report_data_so_nhat_ky_chi_tien.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s03a2dn_so_nhat_ky_chi_tien.py`
