# Hồ sơ kỹ thuật: Bảng cân đối kế toán

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `c53f4604fac356bef027df4fd5f3f812`). Không chép code.

- report_id: `l10n_vn_cc1_account_reports:balance_sheet_c200_report_cc1`; loại: Báo cáo tài chính (công thức); model/xmlid: `l10n_vn_cc1_account_reports.balance_sheet_c200_report_cc1`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_can_doi_ke_toan_l10n_vn_cc1_account_reports.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_cc1_account_reports` | có | có | pms-scm-frm/l10n_vn_cc1_account_reports/data/balance_sheet_c200_cc1_report_data.xml record l10n_vn_cc1_account_reports.balance_sheet_c200_report_cc1<br>pms-scm-frm/l10n_vn_cc1_account_reports/data/ir_attachment_data.xml record l10n_vn_cc1_account_reports.balance_sheet_c200_report_cc1 |
| `hrr4_account_reports` | không | không | pms-scm-frm/hrr4_account_reports/data/balance_sheet_c200_cc1_report_data.xml record l10n_vn_cc1_account_reports.balance_sheet_c200_report_cc1 |

## 2. Điểm vào

- Menu `l10n_vn_cc1_account_reports.balance_sheet_c200_report_cc1_menu`: Kế toán → Báo cáo → Statement Reports → Bảng cân đối kế toán (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_balance_sheet_c200_cc1`

## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_cc1_account_reports/data/balance_sheet_c200_cc1_report_data.xml`
- `pms-scm-frm/l10n_vn_cc1_account_reports/data/ir_attachment_data.xml`
