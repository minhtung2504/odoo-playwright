# Hồ sơ kỹ thuật: Bảng điều khiển kiểm toán

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `c7acf426b75061ab48c782c476dce9ea`). Không chép code.

- report_id: `xb_project_audit_dashboard:action_audit_plan_dashboard`; loại: Màn hình JS (client action); model/xmlid: `xb_project_audit_dashboard.action_audit_plan_dashboard`
- Tài liệu người dùng: `du_an_thi_cong/reports/bang_dieu_khien_kiem_toan.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_project_audit_dashboard` | có | có | project/xb_project_audit_dashboard/static/src/js/audit_dashboard.js |

## 2. Điểm vào

- Menu `xb_project_audit_dashboard.menu_xb_audit_dashboard`: Bảng điều khiển (nhóm `-`)
- actions: `xb_project_audit_dashboard.action_audit_plan_dashboard`

## 6. File nguồn

- `project/xb_project_audit_dashboard/static/src/js/audit_dashboard.js`
- `project/xb_project_audit_dashboard/views/dashboard_views.xml`
