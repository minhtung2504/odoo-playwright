# Hồ sơ kỹ thuật: Bảng cân đối phát sinh công nợ công trình

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `55a10b532fe4d90b62f6198a930e7331`). Không chép code.

- report_id: `xb_account_reports_custom:project_balance_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `xb_account_reports_custom.project_balance_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_can_doi_phat_sinh_cong_no_cong_trinh.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports_custom` | có | có | pms-scm-frm/xb_account_reports_custom/data/project_balance_report_data.xml record xb_account_reports_custom.project_balance_report<br>pms-scm-frm/xb_account_reports_custom/models/project_balance_report.py:37 _get_customs_lines_project_balance_report<br>pms-scm-frm/xb_account_reports_custom/models/project_balance_report.py:40 _get_customs_expanded_lines_project_balance_report |

## 2. Điểm vào

- Hàm dòng: `_get_customs_lines_project_balance_report`

## 6. File nguồn

- `pms-scm-frm/xb_account_reports_custom/data/project_balance_report_data.xml`
- `pms-scm-frm/xb_account_reports_custom/models/project_balance_report.py`
