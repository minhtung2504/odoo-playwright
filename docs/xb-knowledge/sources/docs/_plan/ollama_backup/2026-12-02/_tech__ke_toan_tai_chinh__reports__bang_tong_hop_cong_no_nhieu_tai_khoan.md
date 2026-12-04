# Hồ sơ kỹ thuật: Bảng tổng hợp công nợ nhiều tài khoản

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `2ef8e08724481052e77eae3f91769685`). Không chép code.

- report_id: `xb_account_reports_custom:partner_debt_balance_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `xb_account_reports_custom.partner_debt_balance_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_tong_hop_cong_no_nhieu_tai_khoan.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports_custom` | có | có | pms-scm-frm/xb_account_reports_custom/data/partner_debt_balance_report_data.xml record xb_account_reports_custom.partner_debt_balance_report<br>pms-scm-frm/xb_account_reports_custom/models/partner_debt_balance_report.py:222 _get_customs_expanded_lines_partner_debt_balance_report<br>pms-scm-frm/xb_account_reports_custom/models/partner_debt_balance_report.py:8 _get_customs_lines_partner_debt_balance_report |

## 2. Điểm vào

- Menu `xb_account_reports_custom.menu_action_partner_debt_balance_report`: Kế toán → Báo cáo → Báo cáo tài chính → Bảng tổng hợp công nợ nhiều tài khoản (nhóm `-`)
- Hàm dòng: `_get_customs_lines_partner_debt_balance_report`

## 6. File nguồn

- `pms-scm-frm/xb_account_reports_custom/data/partner_debt_balance_report_data.xml`
- `pms-scm-frm/xb_account_reports_custom/models/partner_debt_balance_report.py`
