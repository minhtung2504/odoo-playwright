# Hồ sơ kỹ thuật: In bảng tính chi phí làm thêm giờ

Sinh tự động bởi `xb_report.py` ngày 2026-12-01 từ `docs/_registry/reports.json` (md5 nguồn `4e096f83baddded3dd71abbe86885131`). Không chép code.

- report_id: `cc1_hr_overtime:action_print_overtime_cost_sheet`; loại: In chứng từ; model/xmlid: `cc1_hr_overtime.action_print_overtime_cost_sheet`
- Tài liệu người dùng: `nhan_su_luong/reports/in_bang_tinh_chi_phi_lam_them_gio.md`

## 1. Các lớp ghi đè

| Module | Đã cài | Đã đăng ký | Vị trí |
|---|---|---|---|
| `cc1_hr_overtime` | có | có | cc1/cc1_hr_overtime/data/ir_actions_report_data.xml record cc1_hr_overtime.action_print_overtime_cost_sheet |

## 2. Điểm vào


## 6. File nguồn

- `cc1/cc1_hr_overtime/data/ir_actions_report_data.xml`

## 7. Mẫu in, bảng cột và kiểm tra trường (report_template_extract.py)

# Mẫu in: cc1_hr_overtime:action_print_overtime_cost_sheet

- Model: `hr.overtime.plan`; report_type: `controller`; report_name: `cc1_hr_overtime.overtime_cost_sheet_template`; output_file: `xlsx`
- print_report_name: `'OVERTIME_COST_SHEET'`
- Lớp action: cc1_hr_overtime (cc1/cc1_hr_overtime/data/ir_actions_report_data.xml)
- File mẫu: `cc1/cc1_hr_overtime/templates/overtime_cost_sheet_template.ods`

## Bảng cột theo vòng lặp

Vòng lặp `idx, doc in enumerate(data['_object_'])` (sheet Sheet1, hàng thân 4)

| Cột | Tiêu đề | Biểu thức |
|---|---|---|
| 1 | STT | `idx+1` |
| 2 | Mã NV | `doc.employee_ids.code` |
| 3 | Họ tên | `doc.employee_ids.name` |
| 4 | Phòng ban | `doc.employee_ids.department_id.name` |
| 5 | Chức danh | `doc.employee_ids.job_id.name` |
| 6 | Ngày | `data._tools_.format_date(doc.date)` |
| 7 | Thứ | `doc.date.weekday() == 6 and 'CN' or doc.date.weekday() + 2` |
| 8 | Giờ làm việc ngoài giờ (kế hoạch) / Từ | `data._tools_.format_duration(doc.time_start)` |
| 9 | Giờ làm việc ngoài giờ (kế hoạch) / Đến | `data._tools_.format_duration(doc.time_end)` |
| 10 | 150,00% / Làm việc thêm giờ vào ban ngày của các ngày trong tuần | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 150%').actual_hours])` |
| 11 | 210,00% / Làm việc thêm giờ vào ban đêm các ngày trong tuần mà CÓ làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00) | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 210%').actual_hours])` |
| 12 | 200,00% / Làm việc thêm giờ vào ban ngày của các ngày nghỉ hàng tuần/ Làm việc thêm giờ vào ban đêm các ngày trong tuần mà KHÔNG làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00) | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 200%').actual_hours])` |
| 13 | 270,00% / Làm việc thêm giờ vào ban đêm của các ngày nghỉ hàng tuần (Thời gian 22:00 đến 06:00) | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 270%').actual_hours])` |
| 14 | 300,00% / Làm việc thêm giờ vào ban ngày của các ngày nghỉ lễ có hưởng lương | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 300%').actual_hours])` |
| 15 | 390,00% / Làm việc thêm giờ vào ban đêm các ngày nghỉ lễ có hưởng lương (Thời gian 22:00 đến 06:00) | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 390%').actual_hours])` |
| 16 | Tổng tiền tăng ca thực tế | `doc.actual_overtime_pay or 0` |

## Mọi ô có biểu thức

| Vị trí | Biểu thức |
|---|---|
| Sheet1/4/1 | `idx+1` |
| Sheet1/4/2 | `doc.employee_ids.code` |
| Sheet1/4/3 | `doc.employee_ids.name` |
| Sheet1/4/4 | `doc.employee_ids.department_id.name` |
| Sheet1/4/5 | `doc.employee_ids.job_id.name` |
| Sheet1/4/6 | `data._tools_.format_date(doc.date)` |
| Sheet1/4/7 | `doc.date.weekday() == 6 and 'CN' or doc.date.weekday() + 2` |
| Sheet1/4/8 | `data._tools_.format_duration(doc.time_start)` |
| Sheet1/4/9 | `data._tools_.format_duration(doc.time_end)` |
| Sheet1/4/10 | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 150%').actual_hours])` |
| Sheet1/4/11 | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 210%').actual_hours])` |
| Sheet1/4/12 | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 200%').actual_hours])` |
| Sheet1/4/13 | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 270%').actual_hours])` |
| Sheet1/4/14 | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 300%').actual_hours])` |
| Sheet1/4/15 | `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 390%').actual_hours])` |
| Sheet1/4/16 | `doc.actual_overtime_pay or 0` |

## Nhãn tĩnh

STT, Mã NV, Họ tên, Phòng ban, Chức danh, Ngày, Thứ, Giờ làm việc ngoài giờ (kế hoạch), Đến, 150,00%, 210,00%, 200,00%, 270,00%, 300,00%, 390,00%, Tổng tiền tăng ca thực tế, Từ, Đến, Làm việc thêm giờ vào ban ngày của các ngày trong tuần, Làm việc thêm giờ vào ban đêm các ngày trong tuần mà CÓ làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00), Làm việc thêm giờ vào ban ngày của các ngày nghỉ hàng tuần/ Làm việc thêm giờ vào ban đêm các ngày trong tuần mà KHÔNG làm thêm giờ vào ban ngày của ngày đó (Thời gian 22:00 đến 06:00), Làm việc thêm giờ vào ban đêm của các ngày nghỉ hàng tuần (Thời gian 22:00 đến 06:00), Làm việc thêm giờ vào ban ngày của các ngày nghỉ lễ có hưởng lương, Làm việc thêm giờ vào ban đêm các ngày nghỉ lễ có hưởng lương (Thời gian 22:00 đến 06:00)

## Điều kiện (if)

## custom_report()
- xb_report `xboss/report/xb_report/models/get_data_export.py:135` (base) nhánh=không; khớp báo cáo này=False; khóa=['_object_', '_tools_', '_user_']
- xb_report_office `xboss/report/xb_report_office/models/base.py:14` (base) nhánh=không; khớp báo cáo này=False; khóa=['BLANK_IMAGE']
- Khóa `data[...]` mẫu dùng: []; chưa thấy nơi đặt: []

## Kiểm tra trường
- Biến: {}
- Số chuỗi đã dò: 10
- Không thấy trường thiếu.
- NHIỀU BẢN GHI `doc.employee_ids.code`: đọc `code` sau `employee_ids` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `doc.employee_ids.name`: đọc `name` sau `employee_ids` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `doc.employee_ids.department_id.name`: đọc `department_id` sau `employee_ids` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `doc.employee_ids.job_id.name`: đọc `job_id` sau `employee_ids` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 150%').actual_hours])`: đọc `actual_hours` sau `filtered(...)` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 210%').actual_hours])`: đọc `actual_hours` sau `filtered(...)` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 200%').actual_hours])`: đọc `actual_hours` sau `filtered(...)` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 270%').actual_hours])`: đọc `actual_hours` sau `filtered(...)` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 300%').actual_hours])`: đọc `actual_hours` sau `filtered(...)` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- NHIỀU BẢN GHI `sum([doc.line_ids.filtered(lambda x: x.rule_code_id.name == 'TC 390%').actual_hours])`: đọc `actual_hours` sau `filtered(...)` (tập có thể > 1 bản ghi): lỗi Expected singleton khi in nếu có từ 2 bản ghi, rỗng nếu không có
- Phát hiện từ mẫu: Mẫu in đọc thẳng giá trị trên danh sách có thể gồm nhiều bản ghi (10 ô) (cc1/cc1_hr_overtime/templates/overtime_cost_sheet_template.ods: employee_ids.code, employee_ids.name, employee_ids.department_id, employee_ids.job_id, filtered(...).actual_hours)
- Phát hiện từ mẫu: Mẫu in chọn dữ liệu theo tên viết cứng: TC 150%, TC 200%, TC 210%, TC 270%, TC 300%, TC 390% (cc1/cc1_hr_overtime/templates/overtime_cost_sheet_template.ods)
