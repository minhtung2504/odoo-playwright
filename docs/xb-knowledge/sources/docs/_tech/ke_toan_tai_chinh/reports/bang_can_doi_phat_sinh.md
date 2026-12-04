# Hồ sơ kỹ thuật: Bảng cân đối phát sinh

Sinh tự động bởi `xb_report.py` ngày 2026-11-28 từ `docs/_registry/reports.json` (md5 nguồn `709b54f81776c5a8487f5fbf33c5f47d`). Không chép code.

- report_id: `l10n_vn_cc1_account_reports:cc1_trial_balance_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_cc1_account_reports.cc1_trial_balance_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_can_doi_phat_sinh.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports` | có | có | pms-scm-frm/xb_account_reports/models/trial_balance_report.py:16 _get_customs_columns_header_trial_balance<br>pms-scm-frm/xb_account_reports/models/trial_balance_report.py:36 _get_customs_lines_trial_balance |
| `xb_account_report_filter_account_tag` | không | không | pms-scm-frm/xb_account_report_filter_account_tag/models/account_report.py:83 _get_customs_lines_trial_balance |
| `hrr4_frm` | không | không | pms-scm-frm/hrr4_frm/models/trial_balance_report.py:8 _get_customs_lines_trial_balance |
| `l10n_vn_cc1_account_reports` | có | có | pms-scm-frm/l10n_vn_cc1_account_reports/data/trial_balance_cc1_columns.xml record l10n_vn_cc1_account_reports.cc1_trial_balance_report |
| `hotfix_l10n_vn_cc1_account_reports_3` | không | có | hotfix/hotfix_l10n_vn_cc1_account_reports_3/models/account_report.py:11 _get_customs_lines_trial_balance |

## 2. Điểm vào

- Menu `xb_account_reports.trial_balance_client_menu`: Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.trial_balance_client_menu (nhóm `-`)
- Hàm dòng: `_get_customs_lines_trial_balance`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_cc1_account_reports/data/trial_balance_cc1_columns.xml`
- `pms-scm-frm/xb_account_reports/models/trial_balance_report.py`
