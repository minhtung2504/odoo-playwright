# Hồ sơ kỹ thuật: Báo cáo Tuổi tồn kho

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `e58f4144b0909f75e3695caab26afbfe`). Không chép code.

- report_id: `xb_stock_age_report:action_stock_age_report`; loại: Màn hình JS (client action); model/xmlid: `xb_stock_age_report.action_stock_age_report`
- Tài liệu người dùng: `kho_san_xuat/reports/bao_cao_tuoi_ton_kho.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_stock_age_report` | có | có | pms-scm-frm/xb_stock_age_report/static/src/js/stock_age_reports.js |

## 2. Điểm vào

- Menu `xb_stock_age_report.menu_action_stock_age_report`: Tồn kho → Báo cáo → Báo cáo Tuổi tồn kho (nhóm `-`)
- actions: `xb_stock_age_report.action_stock_age_report`

## 6. File nguồn

- `pms-scm-frm/xb_stock_age_report/static/src/js/stock_age_reports.js`
- `pms-scm-frm/xb_stock_age_report/views/menu_action.xml`
