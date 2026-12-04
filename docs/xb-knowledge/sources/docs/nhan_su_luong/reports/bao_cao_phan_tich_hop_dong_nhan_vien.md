---
title: Báo cáo phân tích Hợp đồng - Nhân viên
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_contract_reports:hr.contract.employee.report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Báo cáo phân tích Hợp đồng - Nhân viên

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Nhân viên → Báo cáo → Hợp đồng.
- Ai mở được: Quản trị viên.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo phân tích Hợp đồng - Nhân viên được sử dụng để phân tích biến động nhân sự và tình trạng hợp đồng của nhân viên trong từng tháng. Quản trị viên sử dụng báo cáo này để theo dõi số lượng nhân viên mới, nhân viên nghỉ việc và tổng lương theo từng bộ phận. Dữ liệu báo cáo được trích xuất từ các chứng từ Hợp đồng và thông tin Nhân viên.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nhân viên → Báo cáo → Hợp đồng | Quản trị viên |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích (Pivot) và đồ thị (Graph). Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bản ghi trong danh mục Hợp đồng lao động có trạng thái khác với Hủy và đang ở trạng thái kích hoạt.
*   Hệ thống chỉ lấy các hợp đồng có thông tin nhân viên đi kèm.
*   Dữ liệu được kết hợp với thông tin từ danh mục Nhân viên để lấy các trường như Công ty, Lý do nghỉ việc và Phòng ban.
*   Hệ thống loại bỏ các hợp đồng có trạng thái Hủy hoặc không có thông tin nhân viên.
*   Dữ liệu được mở rộng theo chuỗi thời gian từ ngày bắt đầu hợp đồng đến ngày kết thúc hợp đồng (hoặc đến ngày hiện tại nếu hợp đồng chưa có ngày kết thúc).
*   Các dòng dữ liệu được tính toán dựa trên các mốc thời gian hàng tháng trong khoảng thời gian hợp đồng còn hiệu lực.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các hợp đồng gắn với nhân viên, cung cấp thông tin chi tiết về thời hạn hợp đồng, số lượng nhân viên mới và nhân viên nghỉ việc trong từng tháng.

Báo cáo được chia thành các khối thông tin chính:
*   Thông tin nhân viên: Bao gồm mã nhân viên, tên nhân viên, phòng ban và lý do nghỉ việc.
*   Thông tin hợp đồng: Bao gồm ngày bắt đầu, ngày kết thúc, mức lương và trạng thái hợp đồng.
*   Số liệu phân tích: Bao gồm số lượng nhân viên mới, số lượng nhân viên nghỉ việc và các chỉ số tính toán theo tháng.

Dữ liệu được sắp xếp theo thứ tự thời gian của cột Ngày (tương ứng với tháng/năm của kỳ báo cáo).

Dòng tổng nằm ở cuối mỗi nhóm dữ liệu hoặc cuối báo cáo tùy thuộc vào cấu hình nhóm của báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Hợp đồng | Contract Id | `contract_id` | Mã định danh của hợp đồng | Lấy từ trường ID của hợp đồng | Mã định danh hợp đồng (contract_id) | [Code] |
| Nhân viên | Employee Id | `employee_id` | Mã định danh của nhân viên | Lấy từ trường ID của nhân viên | Mã định danh nhân viên (employee_id) | [Code] |
| Công ty | Company Id | `company_id` | Mã định danh của công ty | Lấy từ trường ID của công ty | Mã định danh công ty (company_id) | [Code] |
| Bộ phận | Department Id | `department_id` | Mã định danh của bộ phận | Lấy từ trường ID của bộ phận | Mã định danh bộ phận (department_id) | [Code] |
| # Nhân viên | # Employees | `employee_count` | Số lượng nhân viên | Gán giá trị cố định là 1 | Số lượng nhân viên (employee_count) | [Code] |
| # Nhân viên phòng ban | # Departure Employee | `count_employee_exit` | Số lượng nhân viên nghỉ việc trong tháng. | Kiểm tra nếu ngày kết thúc hợp đồng trong bảng hợp đồng có giá trị và cùng tháng, cùng năm với chuỗi series. Nếu thỏa mãn, trả về 1, ngược lại trả về 0. | Số lượng nhân viên nghỉ việc (employee_count) | [Code] |
| # Nhân viên mới | # New Employees | `count_new_employee` | Số lượng nhân viên mới. | Kiểm tra nếu chuỗi series trùng với ngày bắt đầu hợp đồng. Nếu trùng, trả về 1, ngược lại trả về 0. | Số lượng nhân viên mới (count_new_employee) | [Code] |
| Hợp đồng thời hạn | Duration Contract | `age_sum` | Thời gian hợp đồng trong tháng. | Tính toán dựa trên ngày bắt đầu và ngày kết thúc hợp đồng so với chuỗi series. Nếu ngày bắt đầu trùng tháng và năm với chuỗi series, lấy (31 - ngày bắt đầu)/30. Nếu ngày kết thúc trống, trả về 1. Nếu ngày kết thúc trùng tháng và năm với chuỗi series, lấy (ngày kết thúc/30). Các trường hợp khác trả về 1. | Hợp đồng thời hạn (age_sum) | [Code] |
| Tiền công/tiền lương | Wage | `wage` | Tiền lương của hợp đồng. | Lấy từ trường tiền lương trên hợp đồng. | Tiền công/tiền lương (wage) | [Code] |
| Ngày | Date | `date` | Ngày báo cáo. | Lấy từ chuỗi series. | Ngày (date) | [Code] |
| Các tháng của ngày đầu tiên của tháng này kể từ ngày 01/01/1970 | Months of first date of this month since 01/01/1970 | `start_date_months` | Số tháng của ngày đầu tiên của tháng này kể từ ngày 01/01/1970 | Lấy giá trị EXTRACT(EPOCH FROM serie)/2628028.8. | Số tháng của ngày đầu tiên của tháng này kể từ ngày 01/01/1970 (start_date_months) | [Code] |
| Các tháng của ngày đầu tiên của tháng này kể từ ngày 01/01/1970 | Months of last date of this month since 01/01/1970 | `end_date_months` | Số tháng của ngày cuối cùng của tháng này kể từ ngày 01/01/1970 | Tính dựa trên điều kiện c.date_end không NULL và cùng tháng năm với serie thì lấy EXTRACT(EPOCH FROM c.date_end)/2628028.8. Nếu không thỏa mãn, lấy EXTRACT(EPOCH FROM (date_trunc('month', serie) + interval '1 month' - interval '1 day'))/2628028.8. | Số tháng của ngày cuối cùng của tháng này kể từ ngày 01/01/1970 (end_date_months) | [Code] |
| Ngày cuối cùng kết thúc hợp đồng | Date Last Contract Ended | `date_end_contract` | Ngày cuối cùng kết thúc hợp đồng | Lấy từ trường contract_end của bảng hr_contract. | Ngày cuối cùng kết thúc hợp đồng (date_end_contract) | [Code] |
| Ngày hợp đồng đầu tiên bắt đầu | Date First Contract Started | `contract_start` | Ngày hợp đồng đầu tiên bắt đầu | Lấy từ trường MIN(date_start) của bảng hr_contract. | Ngày hợp đồng đầu tiên bắt đầu (contract_start) | [Code] |
| Lý do kỷ luật | Departure Reason | `departure_reason_id` | Lý do kỷ luật | Lấy từ trường departure_reason_id của bảng hr_employee. | Lý do kỷ luật (departure_reason_id) | [Code] |
| Ngân sách nhân sự thường niên | Annual Employee Budget | `final_yearly_costs` | Tổng ngân sách nhân sự hàng năm của nhân viên. | Tính dựa trên giá trị của trường wage và thời gian làm việc trong năm. | Ngân sách nhân sự hàng năm (final_yearly_costs) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Số dư đầu kỳ
Số dư đầu kỳ được tính bằng tổng giá trị của các dòng trong báo cáo tính đến thời điểm trước ngày bắt đầu của kỳ báo cáo.
Công thức: `Tổng (Giá trị) của các dòng có ngày trước ngày bắt đầu của kỳ báo cáo`.
Quy tắc ngày: Hệ thống lấy ngày bắt đầu của kỳ báo cáo từ trường `date` (tương ứng với `serie` trong truy vấn SQL).
Quy tắc làm tròn: Chưa xác định [?].

Số dư cuối kỳ
Số dư cuối kỳ được tính bằng tổng giá trị của các dòng trong báo cáo tính đến thời điểm cuối cùng của kỳ báo cáo.
Công thức: `Tổng (Giá trị) của các dòng có ngày nằm trong kỳ báo cáo`.
Quy tắc ngày: Hệ thống lấy ngày kết thúc của kỳ báo cáo dựa trên dữ liệu từ trường `date` (tương ứng với `serie` trong truy vấn SQL).
Quy tắc làm tròn: Chưa xác định [?].

Dòng tổng
Không có dòng tổng riêng.

## 9. Ví dụ
| Hợp đồng | Nhân viên | Công ty | Bộ phận | # Nhân viên | # Nhân viên nghỉ việc trong tháng | # Nhân viên mới | Hợp đồng thời hạn | Tiền công/tiền lương | Ngày |
|---|---|---|---|---|---|---|---|---|---|
| CON-001 | EMP-001 | CO-01 | DEP-01 | 1 | 0 | 1 | 1 | 10,000,000 | 2023-10-01 |
| CON-002 | EMP-002 | CO-01 | DEP-01 | 1 | 1 | 0 | 1 | 12,000,000 | 2023-10-01 |
| CON-003 | EMP-003 | CO-01 | DEP-02 | 1 | 0 | 0 | 1 | 8,000,000 | 2023-10-01 |

Kiểm tra phép tính:
10,000,000 + 12,000,000 = 22,000,000 (Tổng tiền lương của hai nhân viên đầu tiên)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nhân viên → Báo cáo → Hợp đồng | Quản trị viên |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột # Nhân viên lấy từ đâu?
Gán giá trị cố định là 1. Nguồn: Số lượng nhân viên. Xem mục 7.

#### Cột # Nhân viên phòng ban lấy từ đâu?
Kiểm tra nếu ngày kết thúc hợp đồng trong bảng hợp đồng có giá trị và cùng tháng, cùng năm với chuỗi series. Nếu thỏa mãn, trả về 1, ngược lại trả về 0. Nguồn: Số lượng nhân viên nghỉ việc. Xem mục 7.

#### Cột # Nhân viên mới lấy từ đâu?
Kiểm tra nếu chuỗi series trùng với ngày bắt đầu hợp đồng. Nếu trùng, trả về 1, ngược lại trả về 0. Nguồn: Số lượng nhân viên mới. Xem mục 7.

#### Cột Hợp đồng thời hạn lấy từ đâu?
Tính toán dựa trên ngày bắt đầu và ngày kết thúc hợp đồng so với chuỗi series. Nếu ngày bắt đầu trùng tháng và năm với chuỗi series, lấy (31 - ngày bắt đầu)/30. Nếu ngày kết thúc trống, trả về 1. Nếu ngày kết thúc trùng tháng và năm với chuỗi series, lấy (ngày kết thúc/30). Các trường hợp khác trả về 1. Nguồn: Hợp đồng thời hạn. Xem mục 7.

#### Cột Tiền công/tiền lương lấy từ đâu?
Lấy từ trường tiền lương trên hợp đồng. Nguồn: Tiền công/tiền lương (wage). Xem mục 7.

#### Vì sao số dư đầu kỳ khác số dư cuối kỳ?
Số dư đầu kỳ tính từ tổng giá trị các dòng có ngày trước ngày bắt đầu của kỳ báo cáo. Số dư cuối kỳ tính từ tổng giá trị các các dòng có ngày nằm trong kỳ báo cáo.

#### Vì sao báo cáo thiếu dòng tổng?
Hệ thống không có dòng tổng riêng.

#### Vì sao báo cáo thiếu màn hình chọn điều kiện riêng?
Báo cáo mở dạng phân tích sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
