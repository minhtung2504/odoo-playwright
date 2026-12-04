# Hồ sơ kỹ thuật: Bao gồm phân bổ theo vụ việc?

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `003bf87ce3f97a3cfe7007bb96a39b14`). Không chép code.

- report_id: `xb_account_reports:trial_balance_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `xb_account_reports.trial_balance_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bao_gom_phan_bo_theo_vu_viec.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports` | có | có | pms-scm-frm/xb_account_reports/data/trial_balance_report_data.xml record xb_account_reports.trial_balance_report<br>pms-scm-frm/xb_account_reports/models/trial_balance_report.py:16 _get_customs_columns_header_trial_balance<br>pms-scm-frm/xb_account_reports/models/trial_balance_report.py:36 _get_customs_lines_trial_balance |
| `xb_account_report_filter_account_tag` | không | không | pms-scm-frm/xb_account_report_filter_account_tag/models/account_report.py:83 _get_customs_lines_trial_balance |
| `hrr4_frm` | không | không | pms-scm-frm/hrr4_frm/models/trial_balance_report.py:8 _get_customs_lines_trial_balance |
| `l10n_vn_cc1_account_reports` | có | có | pms-scm-frm/l10n_vn_cc1_account_reports/data/trial_balance_cc1_columns.xml record xb_account_reports.trial_balance_report |
| `hrr4_account_reports` | không | không | pms-scm-frm/hrr4_account_reports/data/ir_attachment_data.xml record xb_account_reports.trial_balance_report |
| `hotfix_l10n_vn_cc1_account_reports_3` | không | có | hotfix/hotfix_l10n_vn_cc1_account_reports_3/models/account_report.py:11 _get_customs_lines_trial_balance |

## 2. Điểm vào

- Menu `xb_account_reports.trial_balance_client_menu`: Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.trial_balance_client_menu (nhóm `-`)
- Menu `xb_account_reports.trial_balance_client_menu`: Kế toán → Báo cáo → Báo cáo kiểm toán → xb_account_reports.trial_balance_client_menu (nhóm `-`)
- Hàm dòng: `_get_customs_lines_trial_balance`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_cc1_account_reports/data/trial_balance_cc1_columns.xml`
- `pms-scm-frm/xb_account_reports/data/trial_balance_report_data.xml`
- `pms-scm-frm/xb_account_reports/models/trial_balance_report.py`
