# Hồ sơ kỹ thuật: Sổ chi tiết hợp đồng (S35-DN) - CC1

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `6e50b29963e7a8dfd617fc19848e9798`). Không chép code.

- report_id: `xb_account_reports_custom:contract_detail_report_cc1`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `xb_account_reports_custom.contract_detail_report_cc1`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/so_chi_tiet_hop_dong_s35_dn_cc1.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports_custom` | có | có | pms-scm-frm/xb_account_reports_custom/data/contract_detail_report_data.xml record xb_account_reports_custom.contract_detail_report_cc1<br>pms-scm-frm/xb_account_reports_custom/models/contract_detail_report.py:339 _get_customs_expanded_lines_contract_detail_report_cc1<br>pms-scm-frm/xb_account_reports_custom/models/contract_detail_report.py:49 _get_customs_lines_contract_detail_report_cc1 |

## 2. Điểm vào

- Hàm dòng: `_get_customs_lines_contract_detail_report_cc1`

## 6. File nguồn

- `pms-scm-frm/xb_account_reports_custom/data/contract_detail_report_data.xml`
- `pms-scm-frm/xb_account_reports_custom/models/contract_detail_report.py`
