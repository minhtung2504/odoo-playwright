# Hồ sơ kỹ thuật: Thống kê vấn đề dự án

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `f37f52179de17685ca870497ff453b11`). Không chép code.

- report_id: `xb_project_issue:project.issue.report`; loại: Phân tích (SQL view); model/xmlid: `project.issue.report`
- Tài liệu người dùng: `du_an_thi_cong/reports/thong_ke_van_de_du_an.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_project_issue` | có | có | project/xb_project_issue/report/project_issue_report.py:7 ProjectIssueReport |

## 2. Điểm vào

- Menu `xb_project_issue.menu_project_issue_report_tree`: Dự án → Báo cáo → xb_project_issue.menu_project_issue_report_tree (nhóm `-`)
- actions: `xb_project_issue.action_project_issue_report`, `xb_project_issue.action_project_issue_report_filtered`
- Bảng nguồn SQL: `mail_message`, `project_issue`, `project_task`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `project/xb_project_issue/report/project_issue_report.py`
