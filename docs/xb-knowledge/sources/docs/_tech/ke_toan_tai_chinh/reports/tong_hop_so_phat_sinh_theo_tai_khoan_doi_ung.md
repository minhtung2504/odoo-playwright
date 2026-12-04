# Hồ sơ kỹ thuật: Tổng hợp số phát sinh theo tài khoản đối ứng

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `7e2a0befce4c280327abdc628ff0cc7b`). Không chép code.

- report_id: `xb_account_reports_custom:account_counterpart_summary_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `xb_account_reports_custom.account_counterpart_summary_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/tong_hop_so_phat_sinh_theo_tai_khoan_doi_ung.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports_custom` | có | có | pms-scm-frm/xb_account_reports_custom/data/account_counterpart_summary_report_data.xml record xb_account_reports_custom.account_counterpart_summary_report<br>pms-scm-frm/xb_account_reports_custom/models/account_counterpart_summary_report.py:201 _get_customs_expanded_lines_account_counterpart_summary_report<br>pms-scm-frm/xb_account_reports_custom/models/account_counterpart_summary_report.py:38 _get_customs_lines_account_counterpart_summary_report |

## 2. Điểm vào

- Hàm dòng: `_get_customs_lines_account_counterpart_summary_report`

## 6. File nguồn

- `pms-scm-frm/xb_account_reports_custom/data/account_counterpart_summary_report_data.xml`
- `pms-scm-frm/xb_account_reports_custom/models/account_counterpart_summary_report.py`
