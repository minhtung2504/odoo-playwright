# Hồ sơ kỹ thuật: Báo cáo theo dõi nợ quá hạn (S10-DN)

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `46a6dd6f2df7be8700912596e1489616`). Không chép code.

- report_id: `l10n_vn_cc1_account_reports:overdue_debt_tracking_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_cc1_account_reports.overdue_debt_tracking_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bao_cao_theo_doi_no_qua_han_s10_dn.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_cc1_account_reports` | có | có | pms-scm-frm/l10n_vn_cc1_account_reports/data/overdue_debt_tracking_report.xml record l10n_vn_cc1_account_reports.overdue_debt_tracking_report<br>pms-scm-frm/l10n_vn_cc1_account_reports/models/overdue_debt_tracking_report.py:16 _get_customs_lines_overdue_debt_tracking |

## 2. Điểm vào

- Menu `l10n_vn_cc1_account_reports.overdue_debt_tracking_client_menu`: Kế toán → Báo cáo → Báo cáo đối tác → Báo cáo theo dõi nợ quá hạn (S10-DN) (nhóm `-`)
- Hàm dòng: `_get_customs_lines_overdue_debt_tracking`

## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_cc1_account_reports/data/overdue_debt_tracking_report.xml`
- `pms-scm-frm/l10n_vn_cc1_account_reports/models/overdue_debt_tracking_report.py`
