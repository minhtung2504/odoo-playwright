# Hồ sơ kỹ thuật: Bảng tổng hợp công nợ tạm ứng

Sinh tự động bởi `xb_report.py` ngày 2026-11-28 từ `docs/_registry/reports.json` (md5 nguồn `7655c9db7d78e0969d0e7716897316de`). Không chép code.

- report_id: `l10n_vn_cc1_account_reports:advance_payment_liability_summary_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_cc1_account_reports.advance_payment_liability_summary_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_tong_hop_cong_no_tam_ung.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_cc1_account_reports` | có | có | pms-scm-frm/l10n_vn_cc1_account_reports/data/advance_payment_liability_summary_report.xml record l10n_vn_cc1_account_reports.advance_payment_liability_summary_report<br>pms-scm-frm/l10n_vn_cc1_account_reports/models/advance_payment_liability_summary_report.py:196 _get_customs_expanded_lines_advance_payment_liability_summary<br>pms-scm-frm/l10n_vn_cc1_account_reports/models/advance_payment_liability_summary_report.py:23 _get_customs_lines_advance_payment_liability_summary |
| `hotfix_l10n_vn_cc1_account_reports` | không | không | hotfix/hotfix_l10n_vn_cc1_account_reports/models/advance_payment_liability_summary_report.py:9 _get_customs_lines_advance_payment_liability_summary |

## 2. Điểm vào

- Hàm dòng: `_get_customs_lines_advance_payment_liability_summary`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_cc1_account_reports/data/advance_payment_liability_summary_report.xml`
- `pms-scm-frm/l10n_vn_cc1_account_reports/models/advance_payment_liability_summary_report.py`
