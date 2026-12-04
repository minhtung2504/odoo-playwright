# Hồ sơ kỹ thuật: Tất cả đề nghị tạm ứng/thanh toán

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `f9161f2170b02b986d7dac45b360cb87`). Không chép code.

- report_id: `xb_approval_request_union:approval.request.union`; loại: Phân tích (SQL view); model/xmlid: `approval.request.union`
- Tài liệu người dùng: `he_thong_cntt/reports/tat_ca_de_nghi_tam_ung_thanh_toan.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_approval_request_union` | có | có | pms-scm-frm/xb_approval_request_union/report/approval_request_union.py:9 ApprovalRequestUnion |
| `hotfix_approval_request_union` | không | không | hotfix/hotfix_approval_request_union/models/approval_request_union.py:6 ApprovalRequestUnion |
| `hotfix_xb_approval_request_union` | không | không | hotfix/hotfix_xb_approval_request_union/models/approval_request_union.py:4 ApprovalRequestUnion |
| `hotfix_xb_hr_expense_employee_advance_request_1` | không | không | hotfix/hotfix_xb_hr_expense_employee_advance_request_1/models/approval_request_union.py:6 ApprovalRequestUnion |

## 2. Điểm vào

- Menu `xb_approval_request_union.approval_request_menu`: Phê duyệt → Quản lý → Tất cả đề nghị thanh toán (nhóm `-`)
- actions: `xb_approval_request_union.approval_request_union_action`
- Bảng nguồn SQL: `employee_advance`, `hr_expense_sheet`, `res_currency`, `workflow_node`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `pms-scm-frm/xb_approval_request_union/report/approval_request_union.py`
