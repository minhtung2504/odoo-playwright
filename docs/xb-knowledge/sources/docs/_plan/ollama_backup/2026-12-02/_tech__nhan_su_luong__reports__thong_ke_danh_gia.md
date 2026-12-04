# Hồ sơ kỹ thuật: Thống kê đánh giá

Sinh tự động bởi `xb_report.py` ngày 2026-11-29 từ `docs/_registry/reports.json` (md5 nguồn `88f67e6f9a49683e0fb61e8781b05038`). Không chép code.

- report_id: `xb_hr_appraisal:hr.appraisal.report`; loại: Phân tích (SQL view); model/xmlid: `hr.appraisal.report`
- Tài liệu người dùng: `nhan_su_luong/reports/thong_ke_danh_gia.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_appraisal` | có | có | xboss/hcm/xb_hr_appraisal/report/hr_appraisal_report.py:12 HrAppraisalReport |

## 2. Điểm vào

- Menu `xb_hr_appraisal.menu_appraisal_analysis_report`: Đánh giá → Báo cáo → Phân tích Đánh giá (nhóm `-`)
- actions: `xb_hr_appraisal.action_appraisal_report_all`
- Bảng nguồn SQL: `calendar_event`, `hr_appraisal`, `hr_employee`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `xboss/hcm/xb_hr_appraisal/report/hr_appraisal_report.py`
