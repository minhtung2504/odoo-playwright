# Hồ sơ kỹ thuật: Bảng phân bổ CCDC/ PB chi phí trả trước

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `5bb50916eacb30706a69d04268cbcbc9`). Không chép code.

- report_id: `l10n_vn_xb_account_reports_tt200:ccdc_allocation_report`; loại: Báo cáo kế toán (dòng tùy biến); model/xmlid: `l10n_vn_xb_account_reports_tt200.ccdc_allocation_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bang_phan_bo_ccdc_pb_chi_phi_tra_truoc.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_xb_account_reports_tt200` | có | có | pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/ccdc_allocation_report_data.xml record l10n_vn_xb_account_reports_tt200.ccdc_allocation_report<br>pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_ccdc_allocation.py:30 _get_customs_lines_ccdc |

## 2. Điểm vào

- Menu `l10n_vn_xb_account_reports_tt200.menu_report_ccdc`: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Bảng phân bổ CCDC/ PB chi phí trả trước (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_ccdc`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/data/ccdc_allocation_report_data.xml`
- `pms-scm-frm/l10n_vn_xb_account_reports_tt200/models/account_report_ccdc_allocation.py`
