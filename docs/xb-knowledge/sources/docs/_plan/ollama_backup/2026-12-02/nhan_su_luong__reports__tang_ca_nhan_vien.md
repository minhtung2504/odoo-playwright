---
title: Tăng ca Nhân viên
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_overtime:hr.employee.overtime
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Tăng ca Nhân viên

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Tăng ca → Báo cáo → Phân tích Tăng ca.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Tăng ca Nhân viên được sử dụng để phân tích dữ liệu làm thêm giờ của nhân viên, phục vụ cho bộ phận Nhân sự và Quản lý trực tiếp. Báo cáo tổng hợp dữ liệu từ các chứng từ kế hoạch tăng ca, cho phép theo dõi số giờ dự kiến, số giờ thực tế và sự chênh lệch giữa các loại hình tăng ca. Báo cáo lấy số liệu từ các dòng chi tiết của kế hoạch tăng ca (`hr_overtime_plan_line`).

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Tăng ca → Báo cáo → Phân tích Tăng ca | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích (SQL view). Người dùng có thể xem trực tiếp trên màn hình và xuất dữ liệu ra định dạng PDF hoặc Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các dòng của kế hoạch tăng ca (`hr_overtime_plan_line`) kết hợp với kế hoạch tăng ca (`hr_overtime_plan`), lý do tăng ca (`hr_overtime_reason`), lịch làm việc (`resource_calendar`), nhân viên (`hr_employee`), hợp đồng (`hr_contract`), quy tắc tăng ca (`hr_overtime_rule`), mã quy tắc (`hr_overtime_rule_code`), công ty (`res_company`), và các thông tin liên quan đến phép (`resource_calendar_leaves`), phòng ban (`hr_department`), vị trí công việc (`hr_job`).
*   Hệ thống lọc các dòng có ID lớn hơn 0 (`otpl.id > 0`).
*   Dữ liệu bao gồm các thông tin về thời gian bắt đầu, thời gian kết thúc, chế độ công nhận, múi giờ, số giờ dự kiến, số giờ thực tế, số giờ chênh lệch, số tiền tăng ca dự kiến, số tiền tăng ca thực tế, số tiền lương chuẩn, số lượng kế hoạch, số lượng hợp đồng, số lượng nhân viên, tỷ lệ trả lương, và thông tin về phiếu lương (nếu có).
*   Dữ liệu bổ sung bao gồm số giờ chấm công khớp (`matched_attendance_hours`) và số giờ chấm công chưa khớp (`unmatched_attendance_hours`) từ module chấm công.
*   Dữ liệu bao gồm thông tin tham chiếu phiếu lương (`payslip_ref`) từ mối quan hệ giữa dòng kế hoạch tăng ca và phiếu lương.
*   Các dòng không có ID hoặc không thuộc về các thực thể liên kết được xác định trong các phép nối (JOIN) sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Tăng ca Nhân viên hiển thị dữ liệu tổng hợp từ các dòng kế hoạch tăng ca, kết nối với thông tin nhân viên, hợp đồng, quy định tăng ca và phiếu lương.

Báo cáo được chia thành các nhóm thông tin chính:
*   Thông tin định danh: Bao gồm ngày bắt đầu, ngày kết thúc, lý do tăng ca, chế độ công nhận, múi giờ và ID lịch làm việc.
*   Số liệu thời gian: Tổng số giờ kế hoạch, số giờ thực tế và số giờ chênh lệch.
*   Số liệu tiền lương: Tổng tiền lương kế hoạch, thực tế và lương chuẩn (đã quy đổi theo tỷ giá tiền tệ).
*   Thông tin bổ sung: Mã quy định, ID hợp đồng, ID công việc, ID phòng ban, số lượng kế hoạch, số lượng hợp đồng và số lượng nhân viên.
*   Dữ liệu bổ sung từ các module: Số giờ chấm công khớp, số giờ chưa khớp và thông tin tham chiếu phiếu lương.

Thứ tự sắp xếp mặc định của báo cáo dựa trên Ngày bắt đầu và ID của dòng kế hoạch tăng ca.

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày bắt đầu | Start Date | `date_start` | [?] | Lấy từ trường date_start. | Ngày bắt đầu (otpl.date_start) | [Code] |
| Ngày kết thúc | End Date | `date_end` | [?] | Lấy từ trường date_end. | Ngày kết thúc (otpl.date_end) | [Code] |
| Lý do | Reason | `reason_id` | [?] | Lấy từ trường reason_id. | Lý do (otp.reason_id) | [Code] |
| Chế độ Nhận diện | Recognition Mode | `recognition_mode` | [?] | Lấy từ trường recognition_mode. | Chế độ Nhận diện (otpl.recognition_mode) | [Code] |
| Múi giờ | Timezone | `tz` | [?] | Lấy từ trường tz. | Múi giờ (otpl.tz) | [Code] |
| Số giờ kế hoạch | Planned Hours | `planned_hours` | Số giờ làm việc kế hoạch | Tổng của trường planned_hours (otpl.planned_hours) trên từng dòng | Số giờ kế hoạch (otpl.planned_hours) | [Code] |
| Số giờ thực tế | Actual Hours | `actual_hours` | Số giờ làm việc thực tế | Tổng của trường actual_hours (otpl.actual_hours) trên từng dòng | Số giờ thực tế (otpl.actual_hours) | [Code] |
| Lệch giờ | Hours Difference | `diff_hours` | Số giờ chênh lệch giữa kế hoạch và thực tế | Tổng của planned_hours trừ actual_hours (otpl.planned_hours - otpl.actual_hours) | Lệch giờ (otpl.planned_hours - otpl.actual_hours) | [Code] |
| Chi trả Tăng ca theo Kế hoạch | Planned Overtime Pay | `planned_overtime_pay` | Số tiền chi trả tăng ca theo kế hoạch | Tổng của planned_overtime_pay nhân với tỷ giá tiền tệ (otpl.planned_overtime_pay * otpl.currency_rate) | Chi trả Tăng ca theo Kế hoạch (otpl.planned_overtime_pay * otpl.currency_rate) | [Code] |
| Tiền Tăng ca Thực tế | Actual Overtime Pay | `actual_overtime_pay` | Số tiền chi trả tăng ca thực tế | Tổng của actual_overtime_pay nhân với tỷ giá tiền tệ (otpl.actual_overtime_pay * otpl.currency_rate) | Tiền Tăng ca Thực tế (otpl.actual_overtime_pay * otpl.currency_rate) | [Code] |
| Chi theo giờ tiêu chuẩn | Standard Pay | `standard_pay` | Số tiền chi trả theo giờ tiêu chuẩn. | Tính bằng tổng (standard_pay * currency_rate). | Số tiền chi trả theo giờ tiêu chuẩn (standard_pay) | [Code] |
| Lịch làm việc | Working Schedule | `resource_calendar_id` | Lịch làm việc của nhân viên. | Lấy từ trường resource_calendar_id. | Lịch làm việc (resource_calendar_id) | [Code] |
| Kế hoạch Tăng ca | Overtime Plan | `overtime_plan_id` | Kế hoạch tăng ca được áp dụng. | Lấy từ trường overtime_plan_id. | Kế hoạch Tăng ca (overtime_plan_id) | [Code] |
| Nhân viên | Employee | `employee_id` | Nhân viên thực hiện tăng ca. | Lấy từ trường employee_id. | Nhân viên (employee_id) | [Code] |
| Quy tắc Tăng ca | Overtime Rule | `hr_overtime_rule_id` | Quy tắc tăng ca áp dụng cho nhân viên. | Lấy từ trường hr_overtime_rule_id. | Quy tắc Tăng ca (hr_overtime_rule_id) | [Code] |
| Mã Quy tắc Tăng ca | Overtime Rule Code | `rule_code_id` | Mã Quy tắc Tăng ca | Lấy từ trường Mã Quy tắc Tăng ca (rule_code_id) trên dòng kế hoạch tăng ca. | Mã Quy tắc Tăng ca (rule_code_id) | [Code] |
| Tỷ lệ chi trả | Pay Rate | `pay_rate` | Tỷ lệ chi trả | Lấy từ trường Tỷ lệ chi trả (pay_rate) trên dòng kế hoạch tăng ca. | Tỷ lệ chi trả (pay_rate) | [Code] |
| Nghỉ toàn cục / nghỉ lễ được khớp | Matched Global/Holiday Leave | `global_leave_id` | Nghỉ toàn cục / nghỉ lễ được khớp | Lấy từ trường Nghỉ toàn cục / nghỉ lễ được khớp (global_leave_id) trên dòng kế hoạch tăng ca. | Nghỉ toàn cục / nghỉ lễ được khớp (global_leave_id) | [Code] |
| Chức danh | Job Position | `job_id` | Chức danh | Lấy từ trường Chức danh (job_id) trên hợp đồng lao động. | Chức danh (job_id) | [Code] |
| Phòng Ban | Department | `department_id` | Phòng Ban | Lấy từ trường Phòng Ban (department_id) trên hợp đồng lao động. | Phòng Ban (department_id) | [Code] |
| Hợp đồng | Contract | `contract_id` | Hợp đồng của nhân viên. | Lấy từ trường contract_id trên bảng hr_contract. | Mã hợp đồng (contract_id) | [Code] |
| SL Kế hoạch | Plans Count | `plans_count` | Số lượng kế hoạch làm việc. | Đếm số lượng bản ghi trên bảng hr_overtime_plan. | Số lượng kế hoạch (plans_count) | [Code] |
| SL Hợp đồng | Contracts Count | `contracts_count` | Số lượng hợp đồng. | Đếm số lượng bản ghi trên bảng hr_contract. | Số lượng hợp đồng (contracts_count) | [Code] |
| SL Nhân viên | Employees Count | `employees_count` | Số lượng nhân viên. | Đếm số lượng bản ghi trên bảng hr_employee. | Số lượng nhân viên (employees_count) | [Code] |
| Công ty | Company | `company_id` | Công ty quản lý. | Lấy từ trường company_id trên bảng res_company. | Mã công ty (company_id) | [Code] |
| Tiền tệ | Currency | `currency_id` | Đơn vị tiền tệ của công ty. | Lấy từ trường Tiền tệ trên hồ sơ công ty. | Tiền tệ (currency_id) | [Code] |
| Vào/Ra được khớp | Matched Attendance | `matched_attendance_hours` | Số giờ vào/ra được khớp với dữ liệu chấm công. | Tính tổng các giá trị tại trường Vào/Ra được khớp. | Vào/Ra được khớp (matched_attendance_hours) | [Code] |
| Vào/Ra không khớp | Unmatched Attendance | `unmatched_attendance_hours` | Số giờ vào/ra không khớp với dữ liệu chấm công. | Tính bằng cách lấy tổng số giờ dự kiến trừ đi tổng số giờ vào/ra được khớp. | Vào/Ra không khớp (unmatched_attendance_hours) | [Code] |
| Chấm công khớp | Matched Timesheet | `matched_timesheet_hours` | Số giờ chấm công khớp với dữ liệu bảng công. | Chưa xác định [?] | Chấm công khớp (matched_timesheet_hours) | [?] |
| Chấm công không khớp | Unmatched Timesheet | `unmatched_timesheet_hours` | Số giờ chấm công không khớp với dữ liệu bảng công. | Chưa xác định [?] | Chấm công không khớp (unmatched_timesheet_hours) | [?] |
| Tham chiếu Phiếu lương | Payslip Ref. | `payslip_ref` | Tham chiếu Phiếu lương. | Lấy tên của các Phiếu lương liên kết với dòng kế hoạch tăng ca. | Tên các Phiếu lương (payslip_ref) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày bắt đầu | Ngày kết thúc | Lý do | Chế độ Nhận diện | Số giờ kế hoạch | Số giờ thực tế | Lệch giờ | Chi trả Tăng ca theo Kế hoạch | Tiền Tăng ca Thực tế |
|---|---|---|---|---|---|---|---|---|
| 01/01/2024 | 01/01/2024 | Làm thêm giờ | Thủ công | 4.0 | 4.0 | 0.0 | 100,000 | 100,000 |
| 02/01/2024 | 02/01/2024 | Làm thêm giờ | Thủ công | 4.0 | 3.0 | -1.0 | 100,000 | 75,000 |
| 03/01/2024 | 03/01/2024 | Làm thêm giờ | Thủ công | 4.0 | 5.0 | 1.0 | 100,000 | 125,000 |

Kiểm tra phép tính:
Số giờ kế hoạch (4.0) - Số giờ thực tế (3.0) = Lệch giờ (-1.0)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Tăng ca → Báo cáo → Phân tích Tăng ca | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Số giờ kế hoạch lấy từ đâu?
Tổng của trường planned_hours (otpl.planned_hours) trên từng dòng. Nguồn: Số giờ kế hoạch. Xem mục 7.

#### Cột Số giờ thực tế lấy từ đâu?
Tổng của trường actual_hours (otpl.actual_hours) trên từng dòng. Nguồn: Số giờ thực tế. Xem mục 7.

#### Cột Lệch giờ lấy từ đâu?
Tổng của planned_hours trừ actual_hours (otpl.planned_hours - otpl.actual_hours). Nguồn: Lệch giờ. Xem mục 7.

#### Cột Chi trả Tăng ca theo Kế hoạch lấy từ đâu?
Tổng của planned_overtime_pay nhân với tỷ giá tiền tệ (otpl.planned_overtime_pay * otpl.currency_rate). Nguồn: Chi trả Tăng ca theo Kế hoạch. Xem mục 7.

#### Cột Tiền Tăng ca Thực tế lấy từ đâu?
Tổng của actual_overtime_pay nhân với tỷ giá tiền tệ (otpl.actual_overtime_pay * otpl.currency_rate). Nguồn: Tiền Tăng ca Thực tế. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-NS-127)?
Hệ thống lấy dữ liệu báo cáo bỏ qua quyền truy cập của người dùng. [?]. Xem mục 13.

#### Vì sao báo cáo Tăng ca Nhân viên không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo Tăng ca Nhân viên thiếu dòng dữ liệu?
Người dùng cần sử dụng ô tìm kiếm và bộ lọc tại mục 7 để lọc dữ liệu trước khi xem báo cáo.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-NS-127 | Hệ thống lấy dữ liệu báo cáo bỏ qua quyền truy cập của người dùng | [?] | Cao | [Code] |

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
