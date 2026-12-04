# Hồ sơ kỹ thuật: Báo cáo phân tích phân ca

Sinh tự động bởi `xb_report.py` ngày 2026-11-30 từ `docs/_registry/reports.json` (md5 nguồn `d772b7041f115355a57667282d52953b`). Không chép code.

- report_id: `xb_planning:planning.analysis.report`; loại: Phân tích (SQL view); model/xmlid: `planning.analysis.report`
- Tài liệu người dùng: `he_thong_cntt/reports/bao_cao_phan_tich_phan_ca.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_planning` | có | có | xboss/core/xb_planning/report/planning_analysis_report.py:9 PlanningAnalysisReport |
| `xb_planning_hr_skills` | có | có | xboss/core/xb_planning_hr_skills/report/planning_analysis_report.py:6 PlanningAnalysisReport |
| `cc1_planning` | có | có | cc1/cc1_planning/report/planning_analysis_report.py:3 PlanningAnalysisReport |

## 2. Điểm vào

- Menu `xb_planning.planning_menu_planning_analysis`: Lập kế hoạch → Báo cáo → Phân tích Kế hoạch (nhóm `xb_planning.group_planning_user`)
- actions: `xb_planning.planning_report_action_analysis`
- Bảng nguồn SQL: `planning_slot`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `cc1/cc1_planning/report/planning_analysis_report.py`
- `xboss/core/xb_planning/report/planning_analysis_report.py`
- `xboss/core/xb_planning_hr_skills/report/planning_analysis_report.py`
