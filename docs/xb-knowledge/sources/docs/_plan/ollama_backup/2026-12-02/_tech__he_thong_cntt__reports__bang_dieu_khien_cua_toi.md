# Hồ sơ kỹ thuật: Bảng điều khiển của tôi

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `a2aae7277903e573f37f396ade644551`). Không chép code.

- report_id: `xb_approval_document:action_xb_approval_personal_dashboard`; loại: Màn hình JS (client action); model/xmlid: `xb_approval_document.action_xb_approval_personal_dashboard`
- Tài liệu người dùng: `he_thong_cntt/reports/bang_dieu_khien_cua_toi.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_approval_document` | có | có | xboss/core/xb_approval_document/static/src/js/personal_dashboard_action.js |

## 2. Điểm vào

- Menu `xb_approval_document.menu_xb_approval_dashboard`: Trình ký chủ trương → Bảng điều khiển của tôi (nhóm `-`)
- actions: `xb_approval_document.action_xb_approval_personal_dashboard`

## 6. File nguồn

- `xboss/core/xb_approval_document/static/src/js/personal_dashboard_action.js`
- `xboss/core/xb_approval_document/views/dashboard_views.xml`
