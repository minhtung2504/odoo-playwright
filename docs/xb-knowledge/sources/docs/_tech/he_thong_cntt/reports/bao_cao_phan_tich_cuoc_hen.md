# Hồ sơ kỹ thuật: Báo cáo phân tích cuộc hẹn

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `37c38f82e66938f33367f216c5c449d6`). Không chép code.

- report_id: `xb_appointment:appointment.report`; loại: Phân tích (SQL view); model/xmlid: `appointment.report`
- Tài liệu người dùng: `he_thong_cntt/reports/bao_cao_phan_tich_cuoc_hen.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_appointment` | có | có | xboss/core/xb_appointment/report/appointment_report.py:5 AppointmentReport |

## 2. Điểm vào

- Menu `xb_appointment.menu_report_dashboard`: Cuộc hẹn → Báo cáo (nhóm `-`)
- actions: `xb_appointment.appointment_report_action_pivot`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `xboss/core/xb_appointment/report/appointment_report.py`
