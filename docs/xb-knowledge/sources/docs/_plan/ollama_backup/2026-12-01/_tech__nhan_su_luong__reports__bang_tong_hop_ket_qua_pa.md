# Hồ sơ kỹ thuật: Bảng tổng hợp kết quả PA

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `0fc1cc453d3cfdf50f9f5359c69ce31d`). Không chép code.

- report_id: `cc1_pa:action_report_print_pa_result_summary`; loại: In chứng từ; model/xmlid: `cc1_pa.action_report_print_pa_result_summary`
- Tài liệu người dùng: `nhan_su_luong/reports/bang_tong_hop_ket_qua_pa.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_pa` | có | có | cc1/cc1_pa/data/ir_actions_report.xml record cc1_pa.action_report_print_pa_result_summary |

## 2. Điểm vào


## 6. File nguồn

- `cc1/cc1_pa/data/ir_actions_report.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_pa:action_report_print_pa_result_summary

- Model: `hr.appraisal`; report_type: `controller`; report_name: `pa_result_summary`; output_file: `xlsx`
- print_report_name: `'PA Result Summary'`
- Lớp action: cc1_pa (cc1/cc1_pa/data/ir_actions_report.xml)
- File mẫu: `cc1/cc1_pa/templates/pa_result_summary_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `idx, pa in enumerate(data['_object_'])` (sheet KẾT QUẢ PA, hàng thân 4)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | THÔNG TIN CÁ NHÂN / STT | `idx + 1` |
| 2 | THÔNG TIN CÁ NHÂN / Mã nhân viên | `pa.employee_id.code or ''` |
| 3 | THÔNG TIN CÁ NHÂN / Họ và tên | `pa.employee_id.name or ''` |
| 4 | THÔNG TIN CÁ NHÂN / Khối | `pa.department_id.parent_id.name or ''` |
| 5 | THÔNG TIN CÁ NHÂN / Phòng Ban | `pa.department_id.name or ''` |
| 6 | THÔNG TIN CÁ NHÂN / Vị trí hiện tại | `pa.employee_id.job_id.name or ''` |
| 7 | THÔNG TIN CÁ NHÂN / Tên cấp N | `pa.manager_ids and pa.manager_ids[0].name or ''` |
| 8 | THÔNG TIN CÁ NHÂN / Tên cấp N+1 | `pa.indirect_manager_id.name or ''` |
| 9 | KẾT QUẢ THÀNH TÍCH CHUNG / KPI | `pa.kpi_score / 100` |
| 10 | KẾT QUẢ THÀNH TÍCH CHUNG / Năng lực chung | `pa.capacity_score / 100` |
| 11 | KẾT QUẢ THÀNH TÍCH CHUNG / Kết quả thành tích chung | `pa.pa_score / 100` |

Vòng lặp `idx, pa in enumerate(data['_object_'])` (sheet DATA, hàng thân 8)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | THÔNG TIN CÁ NHÂN / STT / 0 | `idx + 1` |
| 2 | Mã nhân viên / 1 | `pa.employee_id.code or ''` |
| 3 | 31/12/2024 / Họ và tên / 2 | `pa.employee_id.name or ''` |
| 4 | Khối / 3 | `pa.department_id.parent_id.name or ''` |
| 5 | Phòng Ban / 4 | `pa.department_id.name or ''` |
| 6 | Vị trí hiện tại / 5 | `pa.employee_id.job_id.name or ''` |
| 7 | Cấp bậc / 6 | `pa.employee_id.grade_id.code or ''` |
| 8 | Loại hợp đồng / 7 | `pa.employee_id.sudo().get_last_contract() and dict(data['_object_'].env['hr.contract.type']._fields['job_type']._description_selection(data['_object_'].env)).get(pa.employee_id.sudo().get_last_contract().job_type) or ''` |
| 9 | Ngày vào công ty / 6 | `pa.employee_id.first_contract_date or ''` |
| 15 | 15 / ĐÁNH GIÁ THÀNH TÍCH / KẾT QUẢ CÔNG VIỆC 2024 (KPI) / Tài chính / 10 | `sum(sum(line.ratio_complete * kpi.weight / 100 for line in kpi.line_ids.filtered(lambda l: l.kpi_group == 'Tài chính')) for kpi in pa.kpi_assessment_ids) / 100` |
| 16 | 16 / ĐÁNH GIÁ THÀNH TÍCH / KẾT QUẢ CÔNG VIỆC 2024 (KPI) / Khách hàng / 11 | `sum(sum(line.ratio_complete * kpi.weight / 100 for line in kpi.line_ids.filtered(lambda l: l.kpi_group == 'Khách hàng')) for kpi in pa.kpi_assessment_ids) / 100` |
| 17 | 17 / ĐÁNH GIÁ THÀNH TÍCH / KẾT QUẢ CÔNG VIỆC 2024 (KPI) / Quy trình / 12 | `sum(sum(line.ratio_complete * kpi.weight / 100 for line in kpi.line_ids.filtered(lambda l: l.kpi_group == 'Quy trình')) for kpi in pa.kpi_assessment_ids) / 100` |
| 18 | 18 / ĐÁNH GIÁ THÀNH TÍCH / KẾT QUẢ CÔNG VIỆC 2024 (KPI) / Con Người / 13 | `sum(sum(line.ratio_complete * kpi.weight / 100 for line in kpi.line_ids.filtered(lambda l: l.kpi_group == 'Con người')) for kpi in pa.kpi_assessment_ids) / 100` |
| 19 | 26 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Quản trị sự thay đổi / 14 | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Quản trị sự thay đổi').mapped('level_progress')) / 20` |
| 20 | 27 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Quản lý dự án / 15 | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Quản lý dự án').mapped('level_progress')) / 20` |
| 21 | 28 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Quản trị rủi ro / 16 | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Quản trị rủi ro').mapped('level_progress')) / 20` |
| 22 | 29 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Giải quyết vấn đề & Ra quyết định / 17 | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Khả năng giải quyết vấn đề và ra quyết định').mapped('level_progress')) / 20` |
| 23 | 30 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Lấy khách hàng làm trọng tậm / 18 | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Lấy khách hàng làm trọng tâm').mapped('level_progress')) / 10` |
| 24 | 31 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Kiến thức & Kinh nghiệm / 19 | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Kiến thức & Kinh nghiệm').mapped('level_progress')) / 10` |
| 25 | 32 / ĐÁNH GIÁ THÀNH TÍCH / NĂNG LỰC CHUNG (COMPETENCIES) / Năng lực lãnh đạo (tùy theo cấp bậc) / 20 | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name in ['Xây dựng niềm tin', 'Sự trao quyền', 'Nhạy bén trong kinh doanh', 'Tư duy hoạch định chiến lược']).mapped('level_progress')) / 10` |
| 26 | KẾT QUẢ THÀNH TÍCH CHUNG / KPI (tỷ trọng 80%) / 21 | `pa.kpi_score / 100` |
| 27 | KẾT QUẢ THÀNH TÍCH CHUNG / Năng lực chung (tỷ trọng 20%) / 22 | `pa.capacity_score / 100` |
| 28 | KẾT QUẢ THÀNH TÍCH CHUNG / Kết quả thành tích chung / 23 | `pa.pa_score / 100` |
| 32 | CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP / Tiếp tục làm việc ở vị trí cũ / 26 | `pa.proposed_roadmap == 'continue_current' and 'X' or ''` |
| 33 | CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP / Làm việc tại vị trí cũ nhưng thay đổi Phòng Ban / Bộ phận khác / 27 | `pa.proposed_roadmap == 'current_position_new_dept' and 'X' or ''` |
| 34 | CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP / Thuyên chuyển sang một vị trí khác cùng cấp nhưng không thay đổi Phòng Ban / Bộ phận khác / 28 | `pa.proposed_roadmap == 'same_level_new_position' and 'X' or ''` |
| 35 | CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP / Thuyên chuyển sang một vị trí khác cùng cấp và thay đổi Phòng Ban / Bộ phận khác / 29 | `pa.proposed_roadmap == 'same_level_new_position_new_dept' and 'X' or ''` |
| 36 | CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP / Thuyên chuyển lên vị trí ở cấp cao hơn nhưng không thay đổi Phòng Ban / Bộ phận khác / 30 | `pa.proposed_roadmap == 'higher_level_same_dept' and 'X' or ''` |
| 37 | CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP / Thuyên chuyển lên vị trí ở cấp cao hơn và thay đổi Phòng Ban / Bộ phận khác / 31 | `pa.proposed_roadmap == 'higher_level_new_dept' and 'X' or ''` |
| 38 | CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP / Chuyển hướng nghề nghiệp (Thay đổi ngành nghề) / 32 | `pa.proposed_roadmap == 'career_shift' and 'X' or ''` |
| 39 | CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP / Ý kiến của Cấp quản lý / 33 | `pa.proposed_manager_content or ''` |

Vòng lặp `idx, department in enumerate(data['_object_'].mapped('department_id').sorted('name'))` (sheet % Analyst, hàng thân 6)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | Stt | `idx + 1` |
| 2 | Tổng Công Ty | `department.company_id.name or ''` |
| 3 | Khối | `department.parent_id.name or ''` |
| 4 | Phòng Ban / Tổng | `department.name or ''` |

Vòng lặp `department in data['_object_'].mapped('department_id.parent_id').sorted('name')` (sheet KHỐI, hàng thân 2)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | ? | `department.name or ''` |

Vòng lặp `department in data['_object_'].mapped('department_id').sorted('name')` (sheet PHÒNG BAN, hàng thân 2)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | ? | `department.name or ''` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| KẾT QUẢ PA/4/1 | `idx + 1` |
| KẾT QUẢ PA/4/2 | `pa.employee_id.code or ''` |
| KẾT QUẢ PA/4/3 | `pa.employee_id.name or ''` |
| KẾT QUẢ PA/4/4 | `pa.department_id.parent_id.name or ''` |
| KẾT QUẢ PA/4/5 | `pa.department_id.name or ''` |
| KẾT QUẢ PA/4/6 | `pa.employee_id.job_id.name or ''` |
| KẾT QUẢ PA/4/7 | `pa.manager_ids and pa.manager_ids[0].name or ''` |
| KẾT QUẢ PA/4/8 | `pa.indirect_manager_id.name or ''` |
| KẾT QUẢ PA/4/9 | `pa.kpi_score / 100` |
| KẾT QUẢ PA/4/10 | `pa.capacity_score / 100` |
| KẾT QUẢ PA/4/11 | `pa.pa_score / 100` |
| DATA/8/1 | `idx + 1` |
| DATA/8/2 | `pa.employee_id.code or ''` |
| DATA/8/3 | `pa.employee_id.name or ''` |
| DATA/8/4 | `pa.department_id.parent_id.name or ''` |
| DATA/8/5 | `pa.department_id.name or ''` |
| DATA/8/6 | `pa.employee_id.job_id.name or ''` |
| DATA/8/7 | `pa.employee_id.grade_id.code or ''` |
| DATA/8/8 | `pa.employee_id.sudo().get_last_contract() and dict(data['_object_'].env['hr.contract.type']._fields['job_type']._description_selection(data['_object_'].env)).get(pa.employee_id.sudo().get_last_contract().job_type) or ''` |
| DATA/8/9 | `pa.employee_id.first_contract_date or ''` |
| DATA/8/15 | `sum(sum(line.ratio_complete * kpi.weight / 100 for line in kpi.line_ids.filtered(lambda l: l.kpi_group == 'Tài chính')) for kpi in pa.kpi_assessment_ids) / 100` |
| DATA/8/16 | `sum(sum(line.ratio_complete * kpi.weight / 100 for line in kpi.line_ids.filtered(lambda l: l.kpi_group == 'Khách hàng')) for kpi in pa.kpi_assessment_ids) / 100` |
| DATA/8/17 | `sum(sum(line.ratio_complete * kpi.weight / 100 for line in kpi.line_ids.filtered(lambda l: l.kpi_group == 'Quy trình')) for kpi in pa.kpi_assessment_ids) / 100` |
| DATA/8/18 | `sum(sum(line.ratio_complete * kpi.weight / 100 for line in kpi.line_ids.filtered(lambda l: l.kpi_group == 'Con người')) for kpi in pa.kpi_assessment_ids) / 100` |
| DATA/8/19 | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Quản trị sự thay đổi').mapped('level_progress')) / 20` |
| DATA/8/20 | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Quản lý dự án').mapped('level_progress')) / 20` |
| DATA/8/21 | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Quản trị rủi ro').mapped('level_progress')) / 20` |
| DATA/8/22 | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Khả năng giải quyết vấn đề và ra quyết định').mapped('level_progress')) / 20` |
| DATA/8/23 | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Lấy khách hàng làm trọng tâm').mapped('level_progress')) / 10` |
| DATA/8/24 | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name == 'Kiến thức & Kinh nghiệm').mapped('level_progress')) / 10` |
| DATA/8/25 | `sum(pa.skill_ids.filtered(lambda s: s.skill_id.name in ['Xây dựng niềm tin', 'Sự trao quyền', 'Nhạy bén trong kinh doanh', 'Tư duy hoạch định chiến lược']).mapped('level_progress')) / 10` |
| DATA/8/26 | `pa.kpi_score / 100` |
| DATA/8/27 | `pa.capacity_score / 100` |
| DATA/8/28 | `pa.pa_score / 100` |
| DATA/8/32 | `pa.proposed_roadmap == 'continue_current' and 'X' or ''` |
| DATA/8/33 | `pa.proposed_roadmap == 'current_position_new_dept' and 'X' or ''` |
| DATA/8/34 | `pa.proposed_roadmap == 'same_level_new_position' and 'X' or ''` |
| DATA/8/35 | `pa.proposed_roadmap == 'same_level_new_position_new_dept' and 'X' or ''` |
| DATA/8/36 | `pa.proposed_roadmap == 'higher_level_same_dept' and 'X' or ''` |
| DATA/8/37 | `pa.proposed_roadmap == 'higher_level_new_dept' and 'X' or ''` |
| DATA/8/38 | `pa.proposed_roadmap == 'career_shift' and 'X' or ''` |
| DATA/8/39 | `pa.proposed_manager_content or ''` |
| % Analyst/6/1 | `idx + 1` |
| % Analyst/6/2 | `department.company_id.name or ''` |
| % Analyst/6/3 | `department.parent_id.name or ''` |
| % Analyst/6/4 | `department.name or ''` |
| KHỐI/2/1 | `department.name or ''` |
| PHÒNG BAN/2/1 | `department.name or ''` |

## Nhãn tĩnh

Hướng dẫn:* Check curve Công ty: chỉ nhập "CC1" vào ô "Công ty"* Check curve Khối: chọn thêm "tên Khối" tại ô "Khối" (ô "Phòng Ban" để trống)* Check curve Phòng/Ban: chọn "tên Phòng/Ban" tại ô "Phòng / Ban"Lưu ý: Khi ô "Khối" và ô "Phòng/Ban" đều có dữ liệu, biểu đồ sẽ thể hiện phần check của Phòng/Ban, Bảng thống kế, Công ty:, TỔNG CÔNG TY XÂY DỰNG SỐ 1 - CTCP, Đã đánh giá, 1, Khối:, Chưa đánh giá, 0, Ban, Scores, Không đạt yêu cầu, Chưa đạt yêu cầu, Đạt yêu cầu, Đạt mong đợi, Vượt mong đợi, Curve, 0, 0, 0, 0, 0, Actual, 0, 0, 0, 0, 0, % Curve, #DIV/0!, #DIV/0!, #DIV/0!, #DIV/0!, #DIV/0!, %Actual, #DIV/0!, #DIV/0!, #DIV/0!, #DIV/0!, #DIV/0!, THÔNG TIN CÁ NHÂN, KẾT QUẢ THÀNH TÍCH CHUNG, STT, Mã nhân viên, Họ và tên, Khối, Phòng Ban, Vị trí hiện tại, Tên cấp N, Tên cấp N+1, KPI, Năng lực chung, Kết quả thành tích chung, Xếp loại thành tích, Vượt mong đợi, 1, 31/12/2024, 7, 8, 9, 10, 15, 16, 17, 18, 26, 27, 28, 29, 30, 31, 32, 2, THÔNG TIN CÁ NHÂN, ĐÁNH GIÁ THÀNH TÍCH, KẾT QUẢ THÀNH TÍCH CHUNG, CAREER ORIENTATION / ĐỊNH HƯỚNG NGHỀ NGHIỆP, Ghi chú, 3, STT, Mã nhân viên, Họ và tên, Khối, Phòng Ban, Vị trí hiện tại, Cấp bậc, Loại hợp đồng, Ngày vào công ty, Thâm niên làm việc (tháng), KẾ HOẠCH CÔNG VIỆC 2024 (KPI), KẾT QUẢ CÔNG VIỆC 2024 (KPI), NĂNG LỰC CHUNG (COMPETENCIES), 4, Tài chính, Khách hàng, Quy trình, Con Người, Tài chính, Khách hàng, Quy trình, Con Người, Quản trị sự thay đổi, Quản lý dự án, Quản trị rủi ro, Giải quyết vấn đề & Ra quyết định, Lấy khách hàng làm trọng tậm, Kiến thức & Kinh nghiệm, Năng lực lãnh đạo (tùy theo cấp bậc), KPI (tỷ trọng 80%), Năng lực chung (tỷ trọng 20%), Kết quả thành tích chung, Xếp loại thành tích, Kết quả thành tích chung(Sau calibration), Xếp loại thành tích(Sau calibration), Tiếp tục làm việc ở vị trí cũ, Làm việc tại vị trí cũ nhưng thay đổi Phòng Ban / Bộ phận khác, Thuyên chuyển sang một vị trí khác cùng cấp nhưng không thay đổi Phòng Ban / Bộ phận khác, Thuyên chuyển sang một vị trí khác cùng cấp và thay đổi Phòng Ban / Bộ phận khác, Thuyên chuyển lên vị trí ở cấp cao hơn nhưng không thay đổi Phòng Ban / Bộ phận khác, Thuyên chuyển lên vị trí ở cấp cao hơn và thay đổi Phòng Ban / Bộ phận khác, Chuyển hướng nghề nghiệp (Thay đổi ngành nghề), Ý kiến của Cấp quản lý, 2025-02-16T00:00:00* Cột 27: + Nơi mong muốn? + Thời gian mong muốn?* Cột 28-30: + Vị trí mong muốn? + Thời gian mong muốn?* Cột 31-33: + Vị trí mong muốn? + Nơi mong muôn?+ Thời gian mong muốn?Thông tin chi tiết, 5, Remarks, 0, 1, 2, 3, 4, 5, 6, 7, 6, 9, 10, 11, 12, 13, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 24, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, X, #VALUE!, Vượt mong đợi, Đã đánh giá, Curve, Actual, Stt, Tổng Công Ty, Khối, Phòng Ban, Tổng nhân sự, Vượt mong đợi, Đạt mong đợi, Đạt yêu cầu, Chưa đạt yêu cầu, Không đạt yêu cầu, Vượt mong đợi, Đạt mong đợi, Đạt yêu cầu, Chưa đạt yêu cầu, Không đạt yêu cầu, 5%, 15%, 60%, 15%, 5%, 5%, 15%, 60%, 15%, 5%, Tổng, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0

## Điều kiện (if)

## custom_report()
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 1
- Không thấy trường thiếu.
- Phát hiện từ mẫu: Mẫu in chọn dữ liệu theo tên viết cứng: Khả năng giải quyết vấn đề và ra quyết định, Kiến thức & Kinh nghiệm, Lấy khách hàng làm trọng tâm, Quản lý dự án, Quản trị rủi ro, Quản trị sự thay đổi (cc1/cc1_pa/templates/pa_result_summary_template.ods)
