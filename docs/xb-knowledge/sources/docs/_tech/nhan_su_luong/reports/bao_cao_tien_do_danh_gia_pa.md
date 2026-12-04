# Hồ sơ kỹ thuật: Báo cáo tiến độ đánh giá PA

Sinh tự động bởi `xb_report.py` ngày 2026-12-02 từ `docs/_registry/reports.json` (md5 nguồn `9d35062fb30dd852bf9e8abad1daac45`). Không chép code.

- report_id: `cc1_pa:hr.appraisal.report.wizard`; loại: Wizard (PDF/Excel); model/xmlid: `hr.appraisal.report.wizard`
- Tài liệu người dùng: `nhan_su_luong/reports/bao_cao_tien_do_danh_gia_pa_cc1_pa.ollama.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_pa` | có | có | cc1/cc1_pa/wizard/hr_appraisal_report_wizard.py:6 HrAppraisalReportWizard<br>cc1/cc1_pa/wizard/hr_appraisal_report_wizard_views.xml record cc1_pa.action_print_pa_progress_report<br>cc1/cc1_pa/wizard/hr_appraisal_report_wizard_views.xml record cc1_pa.action_print_pa_result_summary<br>cc1/cc1_pa/wizard/hr_appraisal_report_wizard_views.xml record cc1_pa.hr_appraisal_report_wizard_view_form |

## 2. Điểm vào

- Menu `cc1_pa.menu_pa_progress_report`: Đánh giá → Báo cáo → Báo cáo tiến độ đánh giá PA (nhóm `xb_hr_appraisal.group_hr_appraisal_manager`)
- Menu `cc1_pa.menu_pa_result_summary`: Đánh giá → Báo cáo → Bảng tổng hợp kết quả PA (nhóm `xb_hr_appraisal.group_hr_appraisal_manager`)
- actions: `cc1_pa.action_print_pa_progress_report`, `cc1_pa.action_print_pa_result_summary`

## 3. Bộ lọc

| Field | Nhãn VI | Kiểu | Mặc định (code) | Bắt buộc | Chỉ đọc | Ẩn khi | Khai báo |
|---|---|---|---|---|---|---|---|
| `report_id` | Báo cáo | Many2one | - | True | - | context.get('not_selected_report', False) | cc1/cc1_pa/wizard/hr_appraisal_report_wizard.py:18 |
| `date_start` | Ngày bắt đầu | Date | lambda self: self._default_date_start() | - | - | - | cc1/cc1_pa/wizard/hr_appraisal_report_wizard.py:20 |
| `date_end` | Ngày kết thúc | Date | lambda self: self._default_date_end() | - | - | - | cc1/cc1_pa/wizard/hr_appraisal_report_wizard.py:21 |
| `sort_by` | Sắp xếp theo | Selection | 'department_id' | - | - | 1 | cc1/cc1_pa/wizard/hr_appraisal_report_wizard.py:22 |

Khóa context theo lớp:

## 5. Cờ rủi ro (script)

`report_action`

## 6. File nguồn

- `cc1/cc1_pa/wizard/hr_appraisal_report_wizard.py`
- `cc1/cc1_pa/wizard/hr_appraisal_report_wizard_views.xml`
