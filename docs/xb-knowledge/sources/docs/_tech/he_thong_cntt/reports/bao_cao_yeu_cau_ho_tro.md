# Hồ sơ kỹ thuật: Báo cáo Yêu cầu hỗ trợ

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `2699ea77910a85cbb082750be45acd02`). Không chép code.

- report_id: `xb_helpdesk:report.helpdesk.ticket`; loại: Phân tích (SQL view); model/xmlid: `report.helpdesk.ticket`
- Tài liệu người dùng: `he_thong_cntt/reports/bao_cao_yeu_cau_ho_tro.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_helpdesk` | có | có | xboss/core/xb_helpdesk/reports/report_helpdesk_ticket.py:4 ReportHelpdeskTicket |

## 2. Điểm vào

- Menu `xb_helpdesk.menu_helpdesk_analysis`: Trung tâm Hỗ trợ → Báo cáo → xb_helpdesk.menu_helpdesk_analysis (nhóm `-`)
- actions: `xb_helpdesk.action_helpdesk_ticket_report`
- Bảng nguồn SQL: `helpdesk_stage`, `helpdesk_team`, `helpdesk_ticket`, `helpdesk_ticket_type`, `res_users`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `xboss/core/xb_helpdesk/reports/report_helpdesk_ticket.py`
