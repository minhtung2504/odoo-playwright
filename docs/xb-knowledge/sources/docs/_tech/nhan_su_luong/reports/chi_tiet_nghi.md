# Hồ sơ kỹ thuật: Chi tiết nghỉ

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `05d939cbb747750f5873632c932bc5e0`). Không chép code.

- report_id: `xb_hr_holidays:hr.leave.detail`; loại: Phân tích (SQL view); model/xmlid: `hr.leave.detail`
- Tài liệu người dùng: `nhan_su_luong/reports/chi_tiet_nghi.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_holidays` | có | có | xboss/hcm/xb_hr_holidays/reports/hr_leave_detail.py:6 HrLeaveDetail |

## 2. Điểm vào

- Menu `xb_hr_holidays.hr_leave_details_menu`: Ngày nghỉ → Báo cáo → Chi tiết nghỉ (nhóm `-`)
- actions: `xb_hr_holidays.hr_leave_details_action`
- Bảng nguồn SQL: `hr_leave`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `xboss/hcm/xb_hr_holidays/reports/hr_leave_detail.py`
