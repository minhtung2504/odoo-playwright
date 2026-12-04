# Hồ sơ kỹ thuật: Dòng bút toán đối ứng

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `541fd63f701d8843f92eac0cb3d7d7f2`). Không chép code.

- report_id: `xb_account:move.line.views`; loại: Phân tích (SQL view); model/xmlid: `move.line.views`
- Tài liệu người dùng: `ke_toan_tai_chinh/reports/dong_but_toan_doi_ung.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_account` | có | có | pms-scm-frm/xb_account/report/move_line_views.py:5 JournalItemViews |
| `hotfix_move_line_views` | không | không | hotfix/hotfix_move_line_views/models/move_line_views.py:4 JournalItemViews |

## 2. Điểm vào

- Menu `xb_account.menu_action_move_line_views_form`: Kế toán → Kế toán → Sổ nhật ký → xb_account.menu_action_move_line_views_form (nhóm `base.group_no_one`)
- actions: `xb_account.action_move_line_views_form`
- Bảng nguồn SQL: `account_account`, `account_move`, `account_move_line`, `corresponding`

## 6. File nguồn

- `pms-scm-frm/xb_account/report/move_line_views.py`
