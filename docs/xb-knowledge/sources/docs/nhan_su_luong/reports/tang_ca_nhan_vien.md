---
title: Tăng ca Nhân viên
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_overtime:hr.employee.overtime
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Tăng ca Nhân viên

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Tăng ca → Báo cáo → Phân tích Tăng ca.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Tăng ca Nhân viên được sử dụng để phân tích tình hình làm thêm giờ của nhân viên, phục vụ cho bộ phận Nhân sự và Quản lý trực tiếp. Báo cáo lấy dữ liệu từ các dòng kế hoạch tăng ca, tổng hợp số giờ dự kiến, số giờ thực tế và các khoản chi trả liên quan.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Tăng ca → Báo cáo → Phân tích Tăng ca | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích (SQL view). Người dùng có thể xem trực tiếp trên màn hình và xuất báo cáo ra định dạng PDF hoặc Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
* Lấy dữ liệu từ các dòng của Kế hoạch tăng ca nhân viên.
* Lấy dữ liệu từ các bản ghi Kế hoạch tăng ca nhân viên có ID lớn hơn 0.
* Dữ liệu được kết nối với các thông tin liên quan bao gồm: Lý do tăng ca, Lịch làm việc, Nhân viên, Hợp đồng, Quy tắc tăng ca, Mã quy tắc, Công ty, Phòng ban, Công việc và Loại nghỉ phép toàn cầu.
* Dòng dữ liệu được lấy từ các bản ghi có sự liên kết với Kế hoạch tăng ca và các thông tin nhân sự liên quan.
* Dòng dữ liệu được lấy từ các bản ghi có sự liên kết với các phiếu lương thông qua mối quan hệ giữa dòng kế hoạch và phiếu lương.
* Dòng dữ liệu được lấy từ các bản ghi có sự liên kết với dữ liệu chấm công (số giờ chấm công khớp và số giờ chưa khớp).

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Tăng ca Nhân viên hiển thị dữ liệu chi tiết về kế hoạch và thực tế tăng ca của nhân viên. Báo cáo được chia thành các nhóm thông tin chính bao gồm: thông tin định danh (nhân viên, bộ phận, công việc), thời gian (ngày bắt đầu, ngày kết thúc, múi giờ), lý do và chế độ công nhận, cùng với các chỉ số định lượng về giờ làm và tiền lương.

Dữ liệu được sắp xếp theo thứ tự thời gian bắt đầu (`date_start`) và ID của dòng dữ liệu.

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày bắt đầu | Start Date | `date_start` | Thời điểm bắt đầu làm việc tăng ca. | Lấy từ trường date_start. | Ngày bắt đầu (date_start) | [Code] |
| Ngày kết thúc | End Date | `date_end` | Thời điểm kết thúc làm việc tăng ca. | Lấy từ trường date_end. | Ngày kết thúc (date_end) | [Code] |
| Lý do | Reason | `reason_id` | Lý do thực hiện làm việc tăng ca. | Lấy từ trường reason_id. | Lý do (reason_id) | [Code] |
| Chế độ Nhận diện | Recognition Mode | `recognition_mode` | Chế độ nhận diện cho việc làm việc tăng ca. | Lấy từ trường recognition_mode. | Chế độ Nhận diện (recognition_mode) | [Code] |
| Múi giờ | Timezone | `tz` | Cho biết múi giờ của dòng dữ liệu. | Lấy từ trường tz. | Múi giờ (tz) | [Code] |
| Số giờ kế hoạch | Planned Hours | `planned_hours` | Cho biết số giờ làm việc theo kế hoạch. | Tính tổng (sum) của trường planned_hours. | Số giờ kế hoạch (planned_hours) | [Code] |
| Số giờ thực tế | Actual Hours | `actual_hours` | Cho biết số giờ làm việc thực tế. | Tính tổng (sum) của trường actual_hours. | Số giờ thực tế (actual__hours) | [Code] |
| Lệch giờ | Hours Difference | `diff_hours` | Cho biết sự chênh lệch giữa số giờ kế hoạch và thực tế. | Tính tổng (sum) của planned_hours trừ actual_hours. | Lệch giờ (diff_hours) | [Code] |
| Chi trả Tăng ca theo Kế hoạch | Planned Overtime Pay | `planned_overtime_pay` | Số tiền chi trả tăng ca theo kế hoạch. | Tổng của planned_overtime_pay nhân với currency_rate. | Số tiền chi trả tăng ca theo kế hoạch (planned_overtime_pay) | [Code] |
| Tiền Tăng ca Thực tế | Actual Overtime Pay | `actual_overtime_pay` | Số tiền chi trả tăng ca thực tế. | Tổng của actual_overtime_pay nhân với currency_rate. | Số tiền chi trả tăng ca thực tế (actual_overtime_pay) | [Code] |
| Chi theo giờ tiêu chuẩn | Standard Pay | `standard_pay` | Số tiền chi trả theo giờ tiêu chuẩn. | Tổng của standard_pay nhân lân với currency_rate. | Số tiền chi trả theo giờ tiêu chuẩn (standard_pay) | [Code] |
| Lịch làm việc | Working Schedule | `resource_calendar_id` | Lịch làm việc của nhân viên. | Lấy từ trường resource_calendar_id. | Lịch làm việc (resource_calendar_id) | [Code] |
| Kế hoạch Tăng ca | Overtime Plan | `overtime_plan_id` | Cho biết kế hoạch tăng ca của nhân viên. | Lấy từ trường overtime_plan_id. | Kế hoạch Tăng ca (overtime_plan_id) | [Code] |
| Nhân viên | Employee | `employee_id` | Cho biết nhân viên thực hiện tăng ca. | Lấy từ trường employee_id. | Nhân viên (employee_id) | [Code] |
| Quy tắc Tăng ca | Overtime Rule | `hr_overtime_rule_id` | Cho biết quy tắc tăng ca áp dụng. | Lấy từ trường hr_overtime_rule_id. | Quy tắc Tăng ca (hr_overtime_rule_id) | [Code] |
| Mã Quy tắc Tăng ca | Overtime Rule Code | `rule_code_id` | Cho biết mã quy tắc tăng ca. | Lấy từ trường rule_code_id. | Mã Quy tắc Tăng ca (rule_code_id) | [Code] |
| Tỷ lệ chi trả | Pay Rate | `pay_rate` | Cho biết tỷ lệ chi trả của dòng tăng ca. | Lấy từ trường pay_rate trên dòng kế hoạch tăng ca. | Tỷ lệ chi trả (pay_rate) | [Code] |
| Nghỉ toàn cục / nghỉ lễ được khớp | Matched Global/Holiday Leave | `global_leave_id` | Cho biết loại nghỉ toàn cục hoặc nghỉ lễ được khớp với dòng tăng ca. | Lấy từ trường global_leave_id trên dòng kế hoạch tăng ca. | Nghỉ toàn cục / nghỉ lễ được khớp (global_leave_id) | [Code] |
| Chức danh | Job Position | `job_id` | Cho biết chức danh của nhân viên. | Lấy từ trường job_id trên hợp đồng lao động. | Chức danh (job_id) | [Code] |
| Phòng Ban | Department | `department_id` | Cho biết phòng ban của nhân viên. | Lấy từ trường department_id trên hợp đồng lao động. | Phòng Ban (department_id) | [Code] |
| Hợp đồng | Contract | `contract_id` | Cho biết hợp đồng của nhân viên. | Lấy từ trường contract_id. | Hợp đồng (contract_id) | [Code] |
| SL Kế hoạch | Plans Count | `plans_count` | Cho biết số lượng kế hoạch. | Tính bằng hàm COUNT(otp.id). | Số lượng kế hoạch (plans_count) | [Code] |
| SL Hợp đồng | Contracts Count | `contracts_count` | Cho biết số lượng hợp đồng. | Tính bằng hàm COUNT(c.id). | Số lượng hợp đồng (contracts_count) | [Code] |
| SL Nhân viên | Employees Count | `employees_count` | Cho biết số lượng nhân viên. | Tính bằng hàm COUNT(emp.id). | Số lượng nhân viên (employees_count) | [Code] |
| Công ty | Company | `company_id` | Công ty quản lý nhân viên. | Lấy từ trường company_id. | Công ty (company_id) | [Code] |
| Tiền tệ | Currency | `currency_id` | Đơn vị tiền tệ của báo cáo. | Lấy từ trường currency_id. | Tiền tệ (currency_id) | [Code] |
| Vào/Ra được khớp | Matched Attendance | `matched_attendance_hours` | Số giờ làm việc được khớp với dữ liệu chấm công. | Tính bằng tổng các giá trị matched_attendance_hours. | Vào/Ra được khớp (matched_attendance_hours) | [Code] |
| Vào/Ra không khớp | Unmatched Attendance | `unmatched_attendance_hours` | Số giờ làm việc không khớp với dữ liệu chấm công. | Tính bằng cách lấy tổng planned_hours trừ đi tổng matched_attendance_hours. | Vào/Ra không khớp (unmatched_attendance_hours) | [Code] |
| Chấm công khớp | Matched Timesheet | `matched_timesheet_hours` | Số giờ chấm công khớp với kế hoạch. | Tổng các giá trị matched_attendance_hours. | Số giờ chấm công khớp (matched_attendance_hours) | [Code] |
| Chấm công không khớp | Unmatched Timesheet | `unmatched_timesheet_hours` | Số giờ chấm công không khớp với kế hoạch. | Tổng số giờ kế hoạch trừ đi tổng số giờ chấm công khớp. | Số giờ chấm công không khớp (unmatched_attendance_hours) | [Code] |
| Tham chiếu Phiếu lương | Payslip Ref. | `payslip_ref` | Danh sách tên phiếu lương liên quan. | Lấy từ trường names trong bảng payslip_info. | Tham chiếu Phiếu lương (payslip_ref) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo này cung cấp dữ liệu phân tích về việc làm tăng ca của nhân viên, cho phép quản lý theo dõi sự chênh lệch giữa kế hoạch và thực tế.

#### Các thông số hiển thị



#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo Tăng ca Nhân viên.

| Ngày bắt đầu | Ngày kết thúc | Lý do | Chế độ Nhận diện | Múi giờ | Số giờ kế hoạch | Số giờ thực tế | Lệch giờ | Chi trả Tăng ca theo Kế hoạch | Tiền Tăng ca Thực tế | Chi theo giờ tiêu chuẩn | Lịch làm việc | Kế hoạch Tăng ca | Nhân viên | Quy tắc Tăng ca | Mã Quy tắc Tăng ca | Tỷ lệ chi trả | Nghỉ toàn cục / nghỉ lễ được khớp | Chức danh | Phòng Ban | Hợp đồng | SL Kế hoạch |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2023-10-01 | 2023-10-01 | Đột xuất | Thủ công | +07:00 | 4 | 5 | 1 | 100,000 | 125,000 | 50,000 | Lịch A | Kế hoạch 1 | NV01 | Quy tắc 1 | R01 | 150% | Nghỉ lễ | Nhân viên | Phòng Nhân sự | HĐ01 | 1 |
| 2023-10-02 | 2023-10-02 | Dự án | Tự động | +07:00 | 8 | 8 | 0 | 200,000 | 200,000 | 50,000 | Lịch A | Kế hoạch 2 | NV02 | Quy tắc 1 | R01 | 150% | - | Nhân viên | Phòng Kỹ thuật | HĐ02 | 1 |
| 2023-10-03 | 2023-10-03 | Bảo trì | Thủ công | +07:00 | 2 | 3 | 1 | 50,000 | 75,000 | 50,000 | Lịch B | Kế hoạch 3 | NV03 | Quy tắc 2 | R02 | 200% | - | Quản lý | Phòng Sản xuất | HĐ03 | 1 |

Kiểm tra phép tính: 4 + 1 = 5 (Số giờ kế hoạch + Lệch giờ = Số giờ thực tế).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Tăng ca → Báo cáo → Phân tích Tăng ca | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Số giờ kế hoạch lấy từ đâu?
Tính tổng (sum) của trường planned_hours. Nguồn: Số giờ kế hoạch. Xem mục 7.

#### Cột Số giờ thực tế lấy từ đâu?
Tính tổng (sum) của trường actual_hours. Nguồn: Số giờ thực tế. Xem mục 7.

#### Cột Lệch giờ lấy từ đâu?
Tính tổng (sum) của planned_hours trừ actual_hours. Nguồn: Lệch giờ. Xem mục 7.

#### Cột Chi trả Tăng ca theo Kế hoạch lấy từ đâu?
Tổng của planned_overtime_pay nhân với currency_rate. Nguồn: Số tiền chi trả tăng ca theo kế hoạch. Xem mục 7.

#### Cột Tiền Tăng ca Thực tế lấy từ đâu?
Tổng của actual_overtime_pay nhân với currency_rate. Nguồn: Số tiền chi trả tăng ca thực tế. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-NS-127)?
Hệ thống lấy dữ liệu báo cáo bỏ qua quyền truy cập của người dùng. [?]. Xem mục 13.

#### Vì sao báo cáo Tăng ca Nhân viên không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo Tăng ca Nhân viên thiếu dòng dữ liệu?
Báo cáo hiển thị dựa trên các ô tìm kiếm và bộ lọc tại mục 7.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-NS-127 | Hệ thống lấy dữ liệu báo cáo bỏ qua quyền truy cập của người dùng | [?] | Cao | [Code] |

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
