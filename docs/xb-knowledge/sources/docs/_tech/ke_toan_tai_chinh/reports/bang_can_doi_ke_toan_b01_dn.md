# Hồ sơ kỹ thuật: Bảng cân đối kế toán (B01-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-11-28 từ `docs/_registry/reports.json` (md5 nguồn `d383ae92a702458e7f815186cb4741e4`). Không chép code.

- report_id: `l10n_vn_xb_account_reports:balance_sheet_c200_report`; loại: Báo cáo tài chính (công thức); model/xmlid: `l10n_vn_xb_account_reports.balance_sheet_c200_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_can_doi_ke_toan_b01_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports` | có | có | pms-scm-frm/l10n_vn_xb_account_reports/data/balance_sheet_c200_report_data.xml record l10n_vn_xb_account_reports.balance_sheet_c200_report<br>pms-scm-frm/l10n_vn_xb_account_reports/data/ir_attachment_data.xml record l10n_vn_xb_account_reports.balance_sheet_c200_report |
| `hrr4_account_reports` | không | không | pms-scm-frm/hrr4_account_reports/data/ir_attachment_data.xml record l10n_vn_xb_account_reports.balance_sheet_c200_report |

## 2. Điểm vào

- Menu `l10n_vn_cc1_account_reports.balance_sheet_c200_report_cc1_menu`: Kế toán → Báo cáo → Statement Reports → Bảng cân đối kế toán (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_balancesheet200`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports/data/balance_sheet_c200_report_data.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports/data/ir_attachment_data.xml`
