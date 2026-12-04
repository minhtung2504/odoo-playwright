# Hồ sơ kỹ thuật: Báo cáo kết quả hoạt động kinh doanh

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `28fb8b228b3073083c6384035a48f268`). Không chép code.

- report_id: `l10n_vn_cc1_account_reports:profit_and_loss_cc1_report`; loại: Báo cáo tài chính (công thức); model/xmlid: `l10n_vn_cc1_account_reports.profit_and_loss_cc1_report`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/bao_cao_ket_qua_hoat_dong_kinh_doanh.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `l10n_vn_cc1_account_reports` | có | có | pms-scm-frm/l10n_vn_cc1_account_reports/data/profit_and_loss_cc1_report_data.xml record l10n_vn_cc1_account_reports.profit_and_loss_cc1_report |

## 2. Điểm vào

- Menu `l10n_vn_cc1_account_reports.profit_and_loss_cc1_client_menu`: Kế toán → Báo cáo → Statement Reports → Báo cáo kết quả hoạt động sản xuất kinh doanh (nhóm `account.group_account_user`)
- Hàm dòng: `_get_customs_lines_profit_and_loss_cc1`

## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `pms-scm-frm/l10n_vn_cc1_account_reports/data/profit_and_loss_cc1_report_data.xml`
