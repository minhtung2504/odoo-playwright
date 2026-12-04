# Hồ sơ kỹ thuật: Sổ chi tiết thuế GTGT được hoàn lại (S62-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `d571412d19406a48385f6527b1c70c11`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:s62dn_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_xb_account_reports_tt200.s62dn_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_chi_tiet_thue_gtgt_duoc_hoan_lai_s62_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s62dn_report_data_so_chi_tiet_thue_gtgt_duoc_hoan_lai.xml record l10n_vn_xb_account_reports_tt200.s62dn_report<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s62dn_so_chi_tiet_thue_gtgt_duoc_hoan_lai.py:7 _get_customs_lines_s62dn |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt200.menu_report_s62dn`: Kế toán → Báo cáo → Báo cáo thuế → Sổ chi tiết thuế GTGT được hoàn lại (S62-DN) (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_s62dn`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/s62dn_report_data_so_chi_tiet_thue_gtgt_duoc_hoan_lai.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_s62dn_so_chi_tiet_thue_gtgt_duoc_hoan_lai.py`
