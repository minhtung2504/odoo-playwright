---
title: Báo cáo phân tích phân ca
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_planning:planning.analysis.report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Báo cáo phân tích phân ca

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Lập kế hoạch → Báo cáo → Phân tích Kế hoạch.
- Ai mở được: xb_planning.group_planning_user.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo phân tích phân ca được sử dụng để quản lý và theo dõi việc phân bổ nguồn lực trong kế hoạch làm việc. Bộ phận quản lý nhân sự và quản lý kế hoạch sử dụng báo cáo này để kiểm tra sự phân bổ giờ làm, tỷ lệ phần trăm và trạng thái của các ca làm việc. Dữ liệu báo cáo được lấy từ các bản ghi ca làm việc trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Lập kế hoạch → Báo cáo → Phân tích Kế hoạch | xb_planning.group_planning_user |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích (Pivot) và đồ thị (Graph). Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu được lấy từ các bản ghi trong danh mục Ca làm việc (Planning Slot).
- Các dòng dữ liệu được nhóm theo các tiêu chí: Mã định danh ca, Số giờ phân bổ, Tỷ lệ phần trăm phân bổ, Công ty, Phòng ban, Nhân viên, Thời điểm kết thúc, Chức danh công việc, Quản lý, Tên ca, Cảnh báo xuất bản, Yêu cầu đổi ca, Tài nguyên, Loại tài nguyên, Vai trò, Định kỳ, Thời điểm bắt đầu, Trạng thái, Người dùng, Số ngày làm việc và Mã tờ trình (Sheet ID).
- Hệ thống lấy dữ liệu từ các trường thuộc bản ghi Ca làm việc và các trường liên quan từ các bảng liên quan (như Chức danh công việc và Loại tài nguyên).
- Các dòng dữ liệu được lọc và hiển thị dựa trên các trường thuộc bản ghi Ca làm việc.
- Các dòng dữ liệu thuộc về các bản ghi Ca làm việc có mã tờ trình (Sheet ID) được bổ sung từ lớp bổ sung.
- Các dòng dữ liệu không thuộc về các bản ghi Ca làm việc hoặc không có trong danh mục Ca làm việc sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các ca làm việc dựa trên dữ liệu từ bảng Ca làm việc. Báo cáo được chia thành các nhóm thông tin chính bao gồm:
*   Thông tin định danh: Mã ca, Tên ca, Loại tài nguyên, Vai trò, Tần suất lặp lại.
*   Thông tin nhân sự: Nhân viên, Phòng ban, Quản lý, Chức danh công việc.
*   Thông tin thời gian và khối lượng: Ngày bắt đầu, Ngày kết thúc, Số giờ phân bổ, Tỷ lệ phần trăm phân bổ, Số ngày làm việc.
*   Trạng thái và cảnh báo: Trạng thái, Cảnh báo xuất bản, Yêu cầu đổi ca.

Dữ liệu được sắp xếp theo Mã ca. Các dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Giờ phân bổ | Allocated Hours | `allocated_hours` | Cho biết số giờ phân bổ. | Lấy từ trường Giờ phân bổ (allocated_hours). | Số Giờ phân bổ (allocated_hours) | [Code] |
| Thời gian phân bổ (%) | Allocated Time (%) | `allocated_percentage` | Cho biết tỷ lệ phần trăm thời gian phân bổ. | Lấy từ trường Thời gian phân bổ (%) (allocated_percentage). | Số Thời gian phân bổ (%) (allocated_percentage) | [Code] |
| Công ty | Company | `company_id` | Cho biết công ty. | Lấy từ trường Công ty (company_id). | Công ty (company_id) | [Code] |
| Bộ phận | Department Id | `department_id` | Cho biết bộ phận. | Lấy từ trường Bộ phận (department_id). | Bộ phận (department_id) | [Code] |
| Nhân viên | Employee | `employee_id` | Cột cho biết nhân viên thực hiện công việc. | Lấy từ trường Nhân viên (employee_id). | Nhân viên (employee_id) | [Code] |
| Ngày kết thúc | End Date | `end_datetime` | Cột cho biết ngày kết thúc của ca làm việc. | Lấy từ trường Ngày kết thúc (end_datetime). | Ngày kết thúc (end_datetime) | [Code] |
| Chức danh công việc | Job Title | `job_title` | Cột cho biết chức danh công việc của nhân viên. | Lấy từ trường Chức danh công việc (job_title). | Chức danh công việc (job_title) | [Code] |
| Quản lý | Manager | `manager_id` | Cột cho biết người quản lý của nhân viên. | Lấy từ trường Quản lý (manager_id). | Quản lý (manager_id) | [Code] |
| Ghi chú | Note | `name` | Cột cho biết Ghi chú. | Lấy từ trường tên (name). | Ghi chú (name) | [Code] |
| Được sửa đổi kể từ lần công bố cuối cùng | Modified Since Last Publication | `publication_warning` | Cột cho biết trạng thái Đã sửa đổi kể từ lần công bố cuối cùng. | Lấy từ trường publication_warning (publication_warning). | Đã sửa đổi kể từ lần công bố cuối cùng (publication_warning) | [Code] |
| Định kì | Recurrency Id | `recurrency_id` | Cột cho biết Định kì. | Lấy từ trường recurrency_id (recurrency_id). | Định kì (recurrency_id) | [Code] |
| Nhân viên | Resource | `resource_id` | Cột cho biết Nhân viên. | Lấy từ trường resource_id (resource_id). | Nhân viên (resource_id) | [Code] |
| Loại | Type | `resource_type` | Cho biết loại tài nguyên. | Lấy từ trường resource_type. | Loại tài nguyên (resource_type) | [Code] |
| Vai trò | Role | `role_id` | Cho biết vai trò của nhân sự. | Lấy từ trường role_id. | Vai trò (role_id) | [Code] |
| Ngày bắt đầu | Start Date | `start_datetime` | Cho biết thời điểm bắt đầu. | [?] | Ngày bắt đầu (start_datetime) | [Code] |
| Trạng thái | Status | `state` | Cho biết trạng thái của ca làm việc. | Lấy từ trường state. | Trạng thái (state) | [Code] |
| Người dùng | User | `user_id` | [?] | Lấy từ trường user_id. | Người dùng (user_id) | [Code] |
| Ngày làm việc | Working Days | `working_days_count` | [?] | Lấy từ trường working_days_count. | Ngày làm việc (working_days_count) | [Code] |
| Lập kế hoạch khung giờ | Planning Slot | `slot_id` | [?] | Lấy từ trường slot_id. | Lập kế hoạch khung giờ (slot_id) | [Code] |
| Đã có yêu cầu đổi sang ca làm việc này chưa? | Has there been a request to switch on this shift slot? | `request_to_switch` | [?] | Lấy từ trường request_to_switch. | Đã có yêu cầu đổi sang ca làm việc này chưa? (request_to_switch) | [Code] |
| Các kĩ năng | Skills | `employee_skill_ids` | Cho biết các kỹ năng của nhân viên. | Lấy từ trường kỹ thuật sheet_id. | Các kĩ năng (employee_skill_ids) | [Code] |
| Bảng | Sheet | `sheet_id` | Cho biết mã bảng. | Lấy từ trường kỹ thuật sheet_id. | Bảng (sheet_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Truy cập báo cáo tại: Lập kế hoạch → Báo cáo → Phân tích Kế hoạch.

Báo cáo này cung cấp cái nhìn tổng quan về việc phân bổ thời gian và nhân sự cho các ca làm việc. Hệ thống hiển thị các thông tin về nhân viên, chức danh, quản lý và các kỹ năng liên quan đến từng ca làm việc.

#### Các cột hiển thị trong báo cáo

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Giờ phân bổ | Allocated Hours | `allocated_hours` | Cho biết số giờ phân bổ. | Lấy từ trường Giờ phân bổ (allocated_hours). | Số Giờ phân bổ (allocated_hours) | [Code] |
| Thời gian phân bổ (%) | Allocated Time (%) | `allocated_percentage` | Cho biết tỷ lệ phần trăm thời gian phân bổ. | Lấy từ trường Thời gian phân bổ (%) (allocated_percentage). | Số Thời gian phân bổ (%) (allocated_percentage) | [Code] |
| Công ty | Company | `company_id` | Cho biết công ty. | Lấy từ trường Công ty (company_id). | Công ty (company_id) | [Code] |
| Bộ phận | Department Id | `department_id` | Cho biết bộ phận. | Lấy từ trường Bộ phận (department_id). | Bộ phận (department_id) | [Code] |
| Nhân viên | Employee | `employee_id` | Cột cho biết nhân viên thực hiện công việc. | Lấy từ trường Nhân viên (employee_id). | Nhân viên (employee_id) | [Code] |
| Ngày kết thúc | End Date | `end_datetime` | Cột cho biết ngày kết thúc của ca làm việc. | Lấy từ trường Ngày kết thúc (end_datetime). | Ngày kết thúc (end_datetime) | [Code] |
| Chức danh công việc | Job Title | `job_title` | Cột cho biết chức danh công việc của nhân viên. | Lấy từ trường Chức danh công việc (job_title). | Chức danh công việc (job_title) | [Code] |
| Quản lý | Manager | `manager_id` | Cột cho biết người quản lý của nhân viên. | Lấy từ trường Quản lý (manager_id). | Quản lý (manager_id) | [Code] |
| Ghi chú | Note | `name` | Cột cho biết Ghi chú. | Lấy từ trường tên (name). | Ghi chú (name) | [Code] |
| Được sửa đổi kể từ lần công bố cuối cùng | Modified Since Last Publication | `publication_warning` | Cột cho biết trạng thái Đã sửa đổi kể từ lần công bố cuối cùng. | Lấy từ trường publication_warning (publication_warning). | Đã sửa đổi kể từ lần công bố cuối cùng (publication_warning) | [Code] |
| Định kì | Recurrency Id | `recurrency_id` | Cột cho biết Định kì. | Lấy từ trường recurrency_id (recurrency_id). | Định kì (recurrency_id) | [Code] |
| Nhân viên | Resource | `resource_id` | Cột cho biết Nhân viên. | Lấy từ trường resource_id (resource_id). | Nhân viên (resource_id) | [Code] |
| Loại | Type | `resource_type` | Cho biết loại tài nguyên. | Lấy từ trường resource_type. | Loại tài nguyên (resource_type) | [Code] |
| Vai trò | Role | `role_id` | Cho biết vai trò của nhân sự. | Lấy từ trường role_id. | Vai trò (role_id) | [Code] |
| Ngày bắt đầu | Start Date | `start_datetime` | Cho biết thời điểm bắt đầu. | Chưa xác định [?] | Ngày bắt đầu (start_datetime) | [Code] |
| Trạng thái | Status | `state` | Cho biết trạng thái của ca làm việc. | Lấy từ trường state. | Trạng thái (state) | [Code] |
| Người dùng | User | `user_id` | Chưa xác định [?] | Lấy từ trường user_id. | Người dùng (user_id) | [Code] |
| Ngày làm việc | Working Days | `working_days_count` | Chưa xác định [?] | Lấy từ trường working_days_count. | Ngày làm việc (working_days_count) | [Code] |
| Lập kế hoạch khung giờ | Planning Slot | `slot_id` | Chưa xác định [?] | Lấy từ trường slot_id. | Lập kế hoạch khung giờ (slot_id) | [Code] |
| Đã có yêu cầu đổi sang ca làm việc này chưa? | Has there been a request to switch on this shift slot? | `request_to_switch` | Chưa xác định [?] | Lấy từ trường request_to_switch. | Đã có yêu cầu đổi sang ca làm việc này chưa? (request_to_switch) | [Code] |
| Các kĩ năng | Skills | `employee_skill_ids` | Cho biết các kỹ năng của nhân viên. | Lấy từ trường kỹ thuật sheet_id. | Các kĩ năng (employee_skill_ids) | [Code] |
| Bảng | Sheet | `sheet_id` | Cho biết mã bảng. | Lấy từ trường kỹ thuật sheet_id. | Bảng (sheet_id) | [Code] |

#### Ví dụ

Ví dụ số liệu minh họa cho báo cáo:

| Giờ phân bổ | Thời gian phân bổ (%) | Công ty | Bộ phận | Nhân viên | Ngày kết thúc | Chức danh công việc | Quản lý | Ghi chú | Được sửa đổi kể từ lần công bố cuối cùng | Định kì | Nhân viên | Loại | Vai trò | Ngày bắt đầu | Trạng thái | Người dùng | Ngày làm việc | Lập kế hoạch khung giờ | Đã có yêu cầu đổi sang ca làm việc này chưa? | Các kĩ năng | Bảng |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 100% | Công ty A | IT | NV01 | 2023-12-31 | Lập trình viên | QM01 | Ghi chú mẫu | Không | Hàng tuần | NV01 | Nhân viên | Cấp 1 | 2023-12-01 | Đã hoàn thành | | 5 | Slot01 | Không | Kỹ năng A | Sheet01 |
| 4 | 50% | Công ty A | HR | NV02 | 2023-12-31 | Tuyển dụng | QM02 | | Không | Hàng tháng | NV02 | Nhân viên | Cấp 2 | 2023-12-01 | Đang chờ | | 3 | Slot02 | Có | Kỹ năng B | Sheet02 |
| 2 | 25% | Công ty B | Sales | NV03 | 2023-12-31 | Bán hàng | QM03 | | Không | Không | NV03 | Nhân viên | Cấp 1 | 2023-12-01 | Đã hoàn thành | | 2 | Slot03 | Không | Kỹ năng C | Sheet03 |

Phép tính kiểm tra:
8 + 4 + 2 = 14 (Tổng Giờ phân bổ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Lập kế hoạch → Báo cáo → Phân tích Kế hoạch | xb_planning.group_planning_user |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Giờ phân bổ lấy từ đâu?
Lấy từ trường Giờ phân bổ (allocated_hours). Nguồn: Số Giờ phân bổ. Xem mục 7.

#### Cột Thời gian phân bổ (%) lấy từ đâu?
Lấy từ trường Thời gian phân bổ (%) (allocated_percentage). Nguồn: Số Thời gian phân bổ (%). Xem mục 7.

#### Cột Ngày làm việc lấy từ đâu?
Lấy từ trường working_days_count. Nguồn: Ngày làm việc. Xem mục 7.

#### Cột Công ty lấy từ đâu?
Lấy từ trường Công ty (company_id). Nguồn: Công ty. Xem mục 7.

#### Cột Bộ phận lấy từ đâu?
Lấy từ trường Bộ phận (department_id). Nguồn: Bộ phận. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo sử dụng các bộ lọc và nhóm theo các trường tại mục 7 để hiển thị dữ liệu.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
