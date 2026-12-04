---
title: Thâm niên nhân viên
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_seniority:hr.employee.seniority
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Thâm niên nhân viên

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Nhân viên → Nhân viên → Thâm niên công tác.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Thâm niên nhân viên giúp bộ phận Nhân sự theo dõi thời gian công tác của nhân viên dựa trên hợp đồng lao động. Báo cáo này tổng hợp số lượng hợp đồng và số lượng nhân viên theo từng giai đoạn thời gian và trạng thái hợp đồng. Dữ liệu được trích xuất từ các hợp đồng lao động (`hr.contract`) và thông tin nhân viên (`hr.employee`).

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nhân viên → Nhân viên → Thâm niên công tác | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích (SQL view). Người dùng có thể xem trực tiếp trên màn hình và xuất dữ liệu ra định dạng PDF hoặc Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu lấy từ các bản ghi Hợp đồng lao động (`hr_contract`).
*   Hệ thống lấy dữ liệu từ các trường: Tên hợp đồng, Ngày bắt đầu, Ngày kết thúc, Trạng thái, và các thông tin liên quan đến Nhân viên, Bộ phận, Công việc, Lịch làm việc và Công ty.
*   Hệ thống kết hợp dữ liệu từ các bảng liên quan để xác định số lượng hợp đồng và số lượng nhân viên.
*   Dữ liệu được lọc dựa trên các trường hợp ngày bắt đầu và ngày kết thúc của hợp đồng, bao gồm cả các trường hợp có ngày kết thúc thử việc.
*   Dòng dữ liệu được xác định dựa trên việc nhóm theo Tên hợp đồng, ID hợp đồng, Ngày bắt đầu, Ngày kết thúc, Trạng thái, ID nhân viên, ID công việc, ID bộ phận, ID lịch làm việc, Trạng thái thử việc và ID công ty.
*   Dữ liệu được lấy từ các hợp đồng có liên kết với Nhân viên, Bộ phận, Công việc, Lịch làm việc và Công ty.
*   Dòng dữ liệu bị loại nếu không có liên kết với Nhân viên hoặc Lịch làm việc.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Thâm niên nhân viên hiển thị danh sách các hợp đồng lao động dựa trên thời gian bắt đầu và kết thúc. Dữ liệu được nhóm theo tên hợp đồng, mã hợp đồng, ngày bắt đầu, ngày kết thúc và trạng thái hợp đồng.

Thứ tự sắp xếp mặc định của báo cáo dựa trên ngày bắt đầu hợp đồng và mã định danh hợp đồng.

Báo cáo hiển thị các dòng dữ liệu chi tiết cho từng hợp đồng. Các dòng tổng chưa được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số Hợp đồng | Contract Reference | `name` | [?] | [?] | [?] | [?] |
| Hợp đồng | Contract | `contract_id` | [?] | [?] | [?] | [?] |
| Ngày bắt đầu | Start Date | `date_start` | [?] | [?] | [?] | [?] |
| Ngày kết thúc | End Date | `date_end` | [?] | [?] | [?] | [?] |
| Thử việc | Trial | `is_trial` | [?] | [?] | [?] | [?] |
| Nhân viên | Employee | `employee_id` | Nhân viên | Lấy từ hồ sơ nhân viên | Mã nhân viên (employee_id) | [Code] |
| Chức danh | Job Position | `job_id` | Chức danh | Lấy từ hồ sơ hợp đồng | Mã chức danh (job_id) | [Code] |
| Phòng ban | Department | `department_id` | Phòng ban | Lấy từ hồ sơ hợp đồng | Mã phòng ban (department_id) | [Code] |
| Lịch làm việc | Working Schedule | `resource_calendar_id` | Lịch làm việc | Lấy từ hồ sơ hợp đồng | Mã lịch làm việc (resource_calendar_id) | [Code] |
| Công ty | Company | `company_id` | Công ty | Lấy từ hồ sơ hợp đồng | Mã công ty (company_id) | [Code] |
| Tình trạng | Status | `state` | Trạng thái của hợp đồng. | Lấy từ trường trạng thái của hợp đồng. | Trạng thái (state) | [Code] |
| SL Hợp đồng | Contracts Count | `contracts_count` | Số lượng hợp đồng. | Đếm số lượng bản ghi hợp đồng. | Số lượng hợp đồng (contracts_count) | [Code] |
| SL Nhân viên | Employees Count | `employees_count` | Số lượng nhân viên. | Đếm số lượng bản ghi nhân viên. | Số lượng nhân viên (employees_count) | [Code] |
| Năm phục vụ | Service Years | `service_years` | Số năm phục vụ. | Chưa xác định [?] | Số năm phục vụ (service_years) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Số Hợp đồng | Contract Reference | `name` | [?] | [?] | [?] | [?] |
|---|---|---|---|---|---|---|
| Hợp đồng | Contract | `contract_id` | [?] | [?] | [?] | [?] |
| Ngày bắt đầu | Start Date | `date_start` | [?] | [?] | [?] | [?] |
| Ngày kết thúc | End Date | `date_end` | [?] | [?] | [?] | [?] |
| Thử việc | Trial | `is_trial` | [?] | [?] | [?] | [?] |
| Nhân viên | Employee | `employee_id` | Nhân viên | Lấy từ hồ sơ nhân viên | Mã nhân viên (employee_id) | [Code] |
| Chức danh | Job Position | `job_id` | Chức danh | Lấy từ hồ sơ hợp đồng | Mã chức danh (job_id) | [Code] |
| Phòng ban | Department | `department_id` | Phòng ban | Lấy từ hồ sơ hợp đồng | Mã phòng ban (department_id) | [Code] |
| Lịch làm việc | Working Schedule | `resource_calendar_id` | Lịch làm việc | Lấy từ hồ sơ hợp đồng | Mã lịch làm việc (resource_calendar_id) | [Code] |
| Công ty | Company | `company_id` | Công ty | Lấy từ hồ sơ hợp đồng | Mã công ty (company_id) | [Code] |
| Tình trạng | Status | `state` | Trạng thái của hợp đồng. | Lấy từ trường trạng thái của hợp đồng. | Trạng thái (state) | [Code] |
| SL Hợp đồng | Contracts Count | `contracts_count` | Số lượng hợp đồng. | Đếm số lượng bản ghi hợp đồng. | Số lượng hợp đồng (contracts_count) | [Code] |
| SL Nhân viên | Employees Count | `employees_count` | Số lượng nhân viên. | Đếm số lượng bản ghi nhân viên. | Số lượng nhân viên (employees_count) | [Code] |
| Năm phục vụ | Service Years | `service_years` | Số năm phục vụ. | Chưa xác định [?] | Số năm phục vụ (service_years) | [?] |

Số liệu minh họa:

| Số Hợp đồng | Hợp đồng | Ngày bắt đầu | Ngày kết thúc | Thử việc | Nhân viên | Chức danh | Phòng ban | Lịch làm việc | Công ty | Tình trạng | SL Hợp đồng | SL Nhân viên | Năm phục vụ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CON-001 | CON-001 | 01/01/2020 | 01/01/2023 | Không | NV001 | Quản lý | Nhân sự | Lịch A | Công ty A | Đã hoàn thành | 1 | 1 | 3 |
| CON-002 | CON-002 | 01/02/2021 | 01/02/2024 | Có | NV002 | Nhân viên | Kinh doanh | Lịch B | Công ty A | 1 | 1 | 3 |
| CON-003 | CON-003 | 01/03/2022 | 01/03/2025 | Không | NV003 | Kỹ thuật | Sản xuất | Lịch A | Đang hoạt động | 1 | 1 | 3 |

Kiểm tra phép tính:
1 (SL Hợp đồng) + 1 (SL Nhân viên) = 2 (Tổng số bản ghi trong danh sách)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nhân viên → Nhân viên → Thâm niên công tác | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột SL Hợp đồng lấy từ đâu?
Đếm số lượng bản ghi hợp đồng. Nguồn: Số lượng hợp đồng. Xem mục 7.

#### Cột SL Nhân viên lấy từ đâu?
Đếm số lượng bản ghi nhân viên. Nguồn: Số lượng nhân viên. Xem mục 7.

#### Cột Nhân viên lấy từ đâu?
Lấy từ hồ sơ nhân viên. Nguồn: Mã nhân viên. Xem mục 7.

#### Cột Chức danh lấy từ đâu?
Lấy từ hồ sơ hợp đồng. Nguồn: Mã chức danh. Xem mục 7.

#### Cột Phòng ban lấy từ đâu?
Lấy từ hồ sơ hợp đồng. Nguồn: Mã phòng ban. Xem mục 7.

#### Vì sao báo cáo Thâm niên nhân viên thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo Thâm niên nhân viên thiếu dòng số dư?
Bập cáo không có dòng số dư.

#### Vì sao báo cáo Thâm niên nhân viên hiển thị các dòng khác nhau?
Báo cáo mở dạng phân tích sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
