# Hồ sơ kỹ thuật: Overview

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `909519530dce0839673e35cd85952f53`). Không chép code.

- report_id: `xb_account_overview:frm_action_overview`; loại: Màn hình JS (client action); model/xmlid: `xb_account_overview.frm_action_overview`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/overview.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account_overview` | có | có | - |
| `xb_menu_overview` | có | có | pms-scm-frm/xb_menu_overview/static/src/js/menu_overview.js |

## 2. Điểm vào

- Menu `xb_account_overview.menu_frm_overview`: Kế toán → Overview (nhóm `-`)
- actions: `xb_account_overview.frm_action_overview`

## 6. File nguồn

- `pms-scm-frm/xb_account_overview/views/overview_views.xml`
- `pms-scm-frm/xb_menu_overview/static/src/js/menu_overview.js`
