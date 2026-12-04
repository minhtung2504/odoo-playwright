---
title: Thâm niên nhân viên
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_seniority:hr.employee.seniority
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Thâm niên nhân viên

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Nhân viên → Nhân viên → Thâm niên công tác.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Thâm niên nhân viên được sử dụng để quản lý và theo dõi thời gian công tác của nhân viên trong doanh nghiệp. Bộ phận Nhân sự sử dụng báo cáo này để thống kê số lượng hợp đồng và nhân sự theo từng giai đoạn thời gian, dựa trên dữ liệu từ các hợp đồng lao động.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nhân viên → Nhân viên → Thâm niên công tác | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích (SQL view). Người dùng có thể xem trực tiếp trên màn hình và xuất báo cáo ra định dạng PDF hoặc Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu lấy từ các bản ghi Hợp đồng lao động (`hr_contract`).
*   Hệ thống kết nối với thông tin Nhân viên (`hr_employee`), Phòng ban (`hr_department`), Vị trí công việc (`hr_job`), Lịch làm việc (`resource_calendar`) và Công ty (`res_company`).
*   Các dòng dữ liệu được chọn dựa trên các trường: Tên hợp đồng, Ngày bắt đầu, Ngày kết thúc, Trạng thái hợp đồng, ID nhân viên, ID vị trí công việc, ID phòng ban, ID lịch làm việc và ID công ty.
*   Hệ thống tính toán số lượng hợp đồng và số lượng nhân viên cho mỗi bản ghi.
*   Dữ liệu được phân loại dựa trên điều kiện thử việc: nếu trường thử nghiệm (`is_trial`) là `True` thì được xác định là đang trong thời gian thử việc.
*   Các dòng dữ liệu được nhóm theo Tên hợp đồng, ID hợp đồng, Ngày bắt đầu, Ngày kết thúc, Trạng thái, ID nhân viên, ID vị trí công việc, ID phòng ban, ID lịch làm việc, Trạng thái thử việc và ID công ty.
*   Dữ liệu được lọc và hiển thị theo các khoảng thời gian và trạng thái dựa trên các điều kiện từ báo cáo gốc. [?]

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Thâm niên nhân viên hiển thị danh sách các hợp đồng lao động dựa trên thời gian bắt đầu và kết thúc. Dữ liệu được nhóm theo tên hợp đồng, mã hợp đồng, ngày bắt đầu, ngày kết thúc và trạng thái.

Hệ thống sắp xếp các dòng theo thứ tự thời gian bắt đầu (`date_start`) và mã hợp đồng (`id`).

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Số Hợp đồng | Contract Reference | `name` | Số định danh của hợp đồng. | Lấy từ trường name của hợp đồng. | Số Hợp đồng (name) | [Code] |
| Hợp đồng | Contract | `contract_id` | Thông tin hợp đồng liên quan. | Lấy từ trường contract_id của hợp đồng. | Hợp đồng (contract_id) | [Code] |
| Ngày bắt đầu | Start Date | `date_start` | [?] | Lấy từ trường date_start của hợp đồng. | Ngày bắt đầu (date_start) | [Code] |
| Ngày kết thúc | End Date | `date_end` | Ngày kết thúc của hợp đồng. | Lấy từ trường date_end của hợp đồng. | Ngày kết thúc (date_end) | [Code] |
| Thử việc | Trial | `is_trial` | Cho biết trạng thái thử việc của hợp đồng. | Lấy giá trị từ trường is_trial của hợp đồng. Nếu giá trị là False hoặc NULL thì trả về False. | Trạng thái thử việc (hr_contract.is__trial) | [?] |
| Nhân viên | Employee | `employee_id` | Cho biết nhân viên gắn với hợp đồng. | Lấy ID của nhân viên từ trường employee_id. | Nhân viên (hr_employee.id) | [?] |
| Chức danh | Job Position | `job_id` | Cho biết chức danh của nhân viên. | Lấy ID của chức danh từ trường job_id. | Chức danh (hr_job.id) | [?] |
| Phòng ban | Department | `department_id` | Cho biết phòng ban của nhân viên. | Lấy ID của phòng ban từ trường department_id. | Phòng ban (hr_department.id) | [?] |
| Lịch làm việc | Working Schedule | `resource_calendar_id` | Cho biết lịch làm việc của nhân viên. | Lấy từ trường resource_calendar_id. | Lịch làm việc (resource_calendar_id) | [Code] |
| Công ty | Company | `company_id` | Cho biết công ty quản lý nhân viên. | Lấy từ trường company_id. | Công ty (company_id) | [Code] |
| Tình trạng | Status | `state` | [?] | Lấy từ trường state. | Tình trạng (state) | [Code] |
| SL Hợp đồng | Contracts Count | `contracts_count` | Cho biết số lượng hợp đồng. | Đếm số lượng ID của hợp đồng (c.id). | Số lượng hợp đồng (contracts_count) | [Code] |
| SL Nhân viên | Employees Count | `employees_count` | Số lượng nhân viên gắn với hợp đồng. | Đếm số lượng bản ghi employee_id. | Số lượng nhân viên (employees_count) | [Code] |
| Năm phục vụ | Service Years | `service_years` | Số năm làm việc của nhân viên. | Chưa xác định [?] | Năm phục vụ (service_years) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
Báo cáo Thâm niên nhân viên cung cấp thông tin chi tiết về thời gian làm việc và các thông tin liên quan của nhân viên dựa trên hợp đồng.

#### Các bộ lọc
Báo cáo hỗ trợ các bộ lọc sau:
- Thời gian: Lọc dữ liệu theo khoảng thời gian bắt đầu và kết thúc.
- Phòng ban: Lọc dữ liệu theo phòng ban của nhân viên.
- Chức danh: Lọc dữ liệu theo chức danh của nhân viên.
- Công ty: Lọc dữ liệu theo công ty quản lý nhân viên.

Các bộ lọc này ảnh hưởng đến:
- Đầu kỳ: Không ảnh hưởng.
- Dòng phát sinh: Lọc các dòng hợp đồng và nhân viên thuộc phạm vi chọn.
- Dòng tổng: Tổng hợp số lượng hợp đồng và nhân viên trong phạm vi chọn.
- Cuối kỳ: Không ảnh hưởng.
- Cột hiển thị: Không ảnh hưởng.

#### So sánh các cách xem báo cáo
- Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột dữ liệu trong SQL view.
- In PDF: Hiển thị các cột dữ liệu tương ứng với định dạng báo cáo chuẩn.
- Xuất Excel: Xuất dữ liệu tương ứng với các cột trong SQL view.

#### Bảng cột


#### Ví dụ
Ví dụ số liệu minh họa cho báo cáo:

| Số Hợp đồng | Hợp đồng | Ngày bắt đầu | Ngày kết thúc | Thử việc | Nhân viên | Chức danh | Phòng ban | Lịch làm việc | Công ty | Tình trạng | SL Hợp đồng | SL Nhân viên | Năm phục vụ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CON-001 | 1 | 2020-01-01 | 2023-01-01 | False | 10 | 5 | 2 | 1 | 1 | open | 1 | 1 | 3 |
| CON-002 | 2 | 2021-06-01 | 2024-06-01 | True | 10 | 5 | 2 | 1 | 1 | open | 1 | 1 | 3 |
| CON-003 | 3 | 2022-01-01 | 2025-01-01 | False | 11 | 5 | 2 | 1 | 1 | open | 1 | 1 | 3 |

Phép tính kiểm tra:
1 + 1 = 2 (Số lượng hợp đồng của CON-001 và CON-002)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nhân viên → Nhân viên → Thâm niên công tác | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột SL Hợp đồng lấy từ đâu?
Đếm số lượng ID của hợp đồng (c.id). Nguồn: Số lượng hợp đồng. Xem mục 7.

#### Cột SL Nhân viên lấy từ đâu?
Đếm số lượng bản ghi employee_id. Nguồn: Số lượng nhân viên. Xem mục 7.

#### Cột Số Hợp đồng lấy từ đâu?
Lấy từ trường name của hợp đồng. Nguồn: Số Hợp đồng (name). Xem mục 7.

#### Cột Hợp đồng lấy từ đâu?
Lấy từ trường contract_id của hợp đồng. Nguồn: Hợp đồng. Xem mục 7.

#### Cột Ngày bắt đầu lấy từ đâu?
Lấy từ trường date_start của hợp đồng. Nguồn: Ngày bắt đầu. Xem mục 7.

#### Vì sao báo cáo Thâm niên nhân viên không có dòng tổng và số dư?
Báo cáo không có dòng tổng riêng và không có số dư đầu kỳ hoặc cuối kỳ.

#### Vì sao báo cáo Thâm niên nhân viên thiếu dòng dữ liệu?
Báo cáo sử dụng bộ lọc và nhóm theo các trường tại mục 7 thay vì màn hình chọn điều kiện riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
