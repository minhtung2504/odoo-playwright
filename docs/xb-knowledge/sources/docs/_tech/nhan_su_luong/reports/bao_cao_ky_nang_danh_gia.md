# Hồ sơ kỹ thuật: Báo cáo kỹ năng đánh giá

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `6828f81d57f84a816c571ef75bd06721`). Không chép code.

- report_id: `xb_hr_appraisal_skills:hr.appraisal.skill.report`; loại: Phân tích (SQL view); model/xmlid: `hr.appraisal.skill.report`
- Tài liệu người dùng: `nhan_su_luong/reports/bao_cao_ky_nang_danh_gia.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `xb_hr_appraisal_skills` | có | có | xboss/hcm/xb_hr_appraisal_skills/report/hr_appraisal_skill_report.py:6 HrAppraisalSkillReport |

## 2. Điểm vào

- Menu `xb_hr_appraisal_skills.menu_appraisal_skills_report`: Đánh giá → Báo cáo → Tiến triển kỹ năng (nhóm `-`)
- actions: `xb_hr_appraisal_skills.hr_appraisal_skill_report_action`
- Bảng nguồn SQL: `hr_appraisal`, `hr_appraisal_skill`, `hr_employee`, `hr_skill_level`

## 5. Cờ rủi ro (script)

`cr_execute`, `create_view`

## 6. File nguồn

- `xboss/hcm/xb_hr_appraisal_skills/report/hr_appraisal_skill_report.py`
