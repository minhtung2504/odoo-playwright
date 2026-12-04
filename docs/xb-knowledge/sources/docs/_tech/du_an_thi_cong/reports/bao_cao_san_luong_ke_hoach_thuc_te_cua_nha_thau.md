# Hồ sơ kỹ thuật: Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `23faafed44c82c3f0e5184f900248584`). Không chép code.

- report_id: `deliverable_payment_plan:action_output_dashboard_subcontract`; loại: Màn hình JS (client action); model/xmlid: `deliverable_payment_plan.action_output_dashboard_subcontract`
- Tài liệu người dùng: `du_an_thi_cong/reports/bao_cao_san_luong_ke_hoach_thuc_te_cua_nha_thau.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `deliverable_payment_plan` | có | có | pms-scm-frm/deliverable_payment_plan/static/src/components/dashboard/dashboard.js |

## 2. Điểm vào

- Menu `deliverable_payment_plan.menu_output_dashboard_subcontract`: Jobs → Đối tác → Báo cáo Sản Lượng Kế Hoạch & Thực Tế Của Nhà Thầu (nhóm `project.group_project_user`)
- actions: `deliverable_payment_plan.action_output_dashboard_subcontract`

## 5. Cờ rủi ro (script)

`version_mismatch`

## 6. File nguồn

- `pms-scm-frm/deliverable_payment_plan/static/src/components/dashboard/dashboard.js`
- `pms-scm-frm/deliverable_payment_plan/views/dashboard_menu.xml`
