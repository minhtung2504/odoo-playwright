# Hồ sơ kỹ thuật: Tổng quan báo cáo

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `a5b53a5bc9ac2aa46b63bbe3bd9ebdc3`). Không chép code.

- report_id: `xb_account_reports_overview:frm_action_reports_overview`; loại: Màn hình JS (client action); model/xmlid: `xb_account_reports_overview.frm_action_reports_overview`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/tong_quan_bao_cao.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_reports_overview` | có | có | pms-scm-frm/xb_account_reports_overview/static/src/js/menu_reports_overview.js |

## 2. Điểm vào

- Menu `xb_account_reports_overview.menu_frm_reports_overview`: Kế toán → Báo cáo → Tổng quan báo cáo (nhóm `-`)
- actions: `xb_account_reports_overview.frm_action_reports_overview`

## 6. File nguồn

- `pms-scm-frm/xb_account_reports_overview/static/src/js/menu_reports_overview.js`
- `pms-scm-frm/xb_account_reports_overview/views/reports_overview_views.xml`
