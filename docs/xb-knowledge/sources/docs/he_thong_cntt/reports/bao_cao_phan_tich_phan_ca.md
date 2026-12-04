---
title: Báo cáo phân tích phân ca
linh_vuc: Hệ thống & CNTT
loai: bao_cao
bao_cao: -
report_id: xb_planning:planning.analysis.report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Báo cáo phân tích phân ca

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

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
Báo cáo mở dưới dạng bảng phân tích và biểu đồ. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các bản ghi trong danh sách Ca làm việc.
- Các dòng dữ liệu được chọn dựa trên các trường: ID ca làm việc, số giờ phân bổ, tỷ lệ phần trăm phân bổ, công ty, phòng ban, nhân viên, thời điểm kết thúc, chức danh công việc, quản lý, tên ca làm việc, cảnh báo xuất bản, yêu cầu đổi ca, tài nguyên, loại tài nguyên, vai trò, định kỳ, thời điểm bắt đầu, trạng thái, người dùng và số ngày làm việc.
- Dữ liệu được nhóm theo các trường: ID ca làm việc, số giờ phân bổ, tỷ lệ phần trăm phân bổ, công ty, phòng ban, nhân viên, thời điểm kết thúc, chức danh công việc, quản lý, tên ca làm việc, cảnh báo xuất bản, tài nguyên, loại tài nguyên, vai trò, định kỳ, thời điểm bắt đầu, trạng thái, người dùng và số ngày làm việc.
- Các dòng dữ liệu được lọc và hiển thị dựa trên các trường: ID ca làm việc, số giờ phân bổ, tỷ lệ phần trăm phân bổ, công ty, phòng ban, nhân viên, thời điểm kết thúc, chức danh công việc, quản lý, tên ca làm việc, cảnh báo xuất bản, yêu cầu đổi ca, tài nguyên, loại tài nguyên, vai trò, định kỳ, thời điểm bắt đầu, trạng thái, người dùng và số ngày làm việc.
- Dữ liệu bổ sung từ lớp cài đặt bao gồm trường ID trang tính.
- Các điều kiện lọc về trạng thái, công ty, khoảng ngày và loại tài khoản chưa xác định [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các ca làm việc dựa trên dữ liệu từ bảng Ca làm việc. Báo cáo được chia thành các nhóm thông tin chính bao gồm: thông tin định danh ca làm việc (ID, tên, quản lý), thông tin nhân sự (nhân viên, bộ phận, chức danh), thông tin thời gian (ngày bắt đầu, ngày kết thúc, số ngày làm việc), và các thông tin chi tiết về phân bổ (số giờ phân bổ, tỷ lệ phần trăm phân bổ, trạng thái, loại tài nguyên).

Dữ liệu được sắp xếp theo thứ tự mặc định của hệ thống dựa trên các trường thông tin trong báo cáo. Các dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Giờ phân bổ | Allocated Hours | `allocated_hours` | Số giờ được phân bổ cho ca làm việc. | Lấy từ trường Giờ phân bổ (allocated_hours). | Số giờ phân bổ (allocated_hours) | [Code] |
| Thời gian phân bổ (%) | Allocated Time (%) | `allocated_percentage` | Tỷ lệ phần trăm thời gian được phân bổ. | Lấy từ trường Thời gian phân bổ (%) (allocated_percentage). | Thời gian phân bổ (%) (allocated_percentage) | [Code] |
| Công ty | Company | `company_id` | Công ty quản lý ca làm việc. | Lấy từ trường Công ty (company_id). | Công ty (company_id) | [Code] |
| Bộ phận | Department Id | `department_id` | [?] | Lấy từ trường Bộ phận (department_id). | Bộ phận (department_id) | [Code] |
| Nhân viên | Employee | `employee_id` | Cho biết nhân viên thực hiện công việc. | Lấy từ trường employee_id. | Nhân viên (employee_id) | [Code] |
| Ngày kết thúc | End Date | `end_datetime` | Cho biết thời điểm kết thúc của ca làm việc. | Lấy từ trường end_datetime. | Ngày kết thúc (end_datetime) | [Code] |
| Chức danh công việc | Job Title | `job_title` | Chỗ cho biết chức danh công việc của nhân viên. | Lấy từ trường job_title. | Chức danh công việc (job_title) | [Code] |
| Quản lý | Manager | `manager_id` | Cho biết người quản lý trực tiếp. | Lấy từ trường manager_id. | Quản lý (manager_id) | [Code] |
| Ghi chú | Note | `name` | Cho biết nội dung ghi chú của ca làm việc. | Lấy từ trường name (planning_slot.name). | Ghi chú (name) | [Code] |
| Được sửa đổi kể từ lần công bố cuối cùng | Modified Since Last Publication | `publication_warning` | Cho biết trạng thái thay đổi của ca làm việc. | Lấy từ trường publication_warning (planning_slot.publication_warning). | Được sửa đổi kể từ lần công bố cuối cùng (publication_warning) | [Code] |
| Định kì | Recurrency Id | `recurrency_id` | Cho biết loại định kỳ của ca làm việc. | Lấy từ trường recurrency_id (planning_slot.recurrency_id). | Định kì (recurrency_id) | [Code] |
| Nhân viên | Resource | `resource_id` | Cho biết nhân viên được phân bổ cho ca làm việc. | Lấy từ trường resource_id (planning_slot.resource_id). | Nhân viên (resource_id) | [Code] |
| Loại | Type | `resource_type` | Cho biết loại tài nguyên. | Lấy từ trường resource_type. | Loại tài nguyên (resource_type) | [Code] |
| Vai trò | Role | `role_id` | Cho biết vai trò của nhân viên. | Lấy từ trường role_id. | Vai trò (role_id) | [Code] |
| Ngày bắt đầu | Start Date | `start_datetime` | Cho biết thời điểm bắt đầu. | Lấy từ trường start_datetime. | Ngày bắt đầu (start_datetime) | [Code] |
| Trạng thái | Status | `state` | Cho biết trạng thái của ca làm việc. | Lấy từ trường state. | Trạng thái (state) | [Code] |
| Người dùng | User | `user_id` | Người dùng thực hiện thao tác trên hệ thống. | Lấy từ trường user_id. | Người dùng (user_id) | [Code] |
| Ngày làm việc | Working Days | `working_days_count` | Số ngày làm việc của ca làm việc. | Lấy từ trường working_days_count. | Số ngày làm việc (working_days_count) | [Code] |
| Lập kế hoạch khung giờ | Planning Slot | `slot_id` | Khung giờ được lập kế hoạch. | Lấy từ trường slot_id. | Lập kế hoạch khung giờ (slot_id) | [Code] |
| Đã có yêu cầu đổi sang ca làm việc này chưa? | Has there been a request to switch on this shift slot? | `request_to_switch` | Trạng thái yêu cầu đổi ca làm việc. | Lấy từ trường request_to_switch. | Đã có yêu cầu đổi sang ca làm việc này chưa? (request_to_switch) | [Code] |
| Các kĩ năng | Skills | `employee_skill_ids` | Danh sách các kĩ năng của nhân viên. | Lấy từ trường kỹ thuật employee_skill_ids. | Các kĩ năng (employee_skill_ids) | [?] |
| Bảng | Sheet | `sheet_id` | Định danh của trang tính trong báo cáo phân tích phân ca. | Lấy từ trường sheet_id. | Mã định danh trang tính (sheet_id) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Giờ phân bổ | Thời gian phân bổ (%) | Công ty | Bộ phận | Nhân viên | Ngày kết thúc | Chức danh công việc | Quản lý | Ghi chú | Được sửa đổi kể từ lần công bố cuối cùng | Định kì | Nhân viên | Loại | Vai trò | Ngày bắt đầu | Trạng thái | Người dùng | Ngày làm việc | Lập kế hoạch khung giờ | Đã có yêu cầu đổi sang ca làm việc này chưa? | Các kĩ năng | Bảng |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 100 | Công ty A | Phòng Nhân sự | Nguyễn Văn A | 2023-12-31 | Nhân viên | Trần Văn B | Ghi chú 1 | Không | Hàng tuần | Nhân viên | Nhân viên | Vai trò 1 | 2023-12-01 | Đã lập | Người dùng 1 | 5 | Khung giờ 1 | Có | Kỹ năng 1 | Trang 1 |
| 4 | 50 | Công ty A | Phòng Nhân sự | Trần Văn C | 2023-12-31 | Quản lý | Trần Văn B | Ghi chú 2 | Có | Hàng tháng | Nhân viên | Quản lý | Vai trò 2 | 2023-12-01 | Đang lập | Người dùng 2 | 3 | Khung giờ 2 | Không | Kỹ năng 2 | Trang 2 |
| 2 | 25 | Công ty B | Phòng Kế toán | Lê Văn D | 2023-12-31 | Nhân viên | Lê Văn E | Ghi chú 3 | Không | Không | Nhân viên | Nhân viên | Vai trò 1 | 2023-12-01 | Đã lập | Người dùng 3 | 1 | Khung giờ 3 | Có | Kỹ năng 3 | Trang 3 |

Phép tính kiểm tra:
8 + 4 + 2 = 14 (Số giờ phân bổ tổng cộng)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Lập kế hoạch → Báo cáo → Phân tích Kế hoạch | xb_planning.group_planning_user |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Giờ phân bổ lấy từ đâu?
Lấy từ trường Giờ phân bổ (allocated_hours). Nguồn: Số giờ phân bổ. Xem mục 7.

#### Cột Thời gian phân bổ (%) lấy từ đâu?
Lấy từ trường Thời gian phân bổ (%) (allocated_percentage). Nguồn: Thời gian phân bổ (%). Xem mục 7.

#### Cột Ngày làm việc lấy từ đâu?
Lấy từ trường working_days_count. Nguồn: Số ngày làm việc. Xem mục 7.

#### Cột Công ty lấy từ đâu?
Lấy từ trường Công ty (company_id). Nguồn: Công ty. Xem mục 7.

#### Cột Bộ phận lấy từ đâu?
Lấy từ trường Bộ phận (department_id). Nguồn: Bộ phận. Xem mục 7.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này. Người dùng cần thực hiện phép tính tổng cộng từ các dòng dữ liệu.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Hệ thống & CNTT](../menus/he_thong_cntt.md)
