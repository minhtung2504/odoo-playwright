# Hồ sơ kỹ thuật: Báo cáo SLA

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `e36977db964f33e5c8eb2e9970da217f`). Không chép code.

- report_id: `xb_helpdesk:report.helpdesk.sla`; loại: Phân tích (SQL view); model/xmlid: `report.helpdesk.sla`
- Tài liệu người dùng: `he_thong_cntt/reports/bao_cao_sla.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_helpdesk` | có | có | xboss/core/xb_helpdesk/reports/report_helpdesk_sla.py:4 ReportHelpdeskTicket |

## 2. Điểm vào

- Menu `xb_helpdesk.menu_helpdesk_sla_report`: Trung tâm Hỗ trợ → Báo cáo → xb_helpdesk.menu_helpdesk_sla_report (nhóm `-`)
- actions: `xb_helpdesk.report_helpdesk_sla_action`
- Bảng nguồn SQL: `helpdesk_sla_line`, `helpdesk_ticket`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `xboss/core/xb_helpdesk/reports/report_helpdesk_sla.py`
