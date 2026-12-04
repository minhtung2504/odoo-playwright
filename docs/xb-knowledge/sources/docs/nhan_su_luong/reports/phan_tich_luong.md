---
title: Phân tích Lương
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_payroll:hr.payroll.analysis
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Phân tích Lương

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Lương → Báo cáo → Phân tích Lương.
- Ai mở được: xb_hr_payroll.group_hr_payroll_team_leader.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Phân tích Lương được sử dụng để theo dõi và đánh giá chi tiết các khoản lương của nhân viên. Quản lý nhân sự và trưởng nhóm lương sử dụng báo cáo này để kiểm tra dữ liệu từ các dòng phiếu lương. Báo cáo lấy số liệu từ các dòng phiếu lương (`hr_payslip_line`) và các thông tin liên quan đến quy tắc lương, cấu trúc lương và thông tin nhân viên.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Lương → Báo cáo → Phân tích Lương | xb_hr_payroll.group_hr_payroll_team_leader |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và bảng xoay (pivot). Hệ thống hỗ trợ xem trực tiếp trên màn hình và xuất báo cáo dưới dạng PDF hoặc Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các dòng chi tiết phiếu lương (`hr_payslip_line`).
- Chỉ lấy các dòng thuộc phiếu lương có trạng thái khác với Hủy.
- Dữ liệu được liên kết với thông tin phiếu lương (`hr.payslip`), quy định lương (`salary.rules`), cấu trúc lương (`salary.structures`), nhân viên (`hr.employee`) và danh mục đóng góp (`contribution.register.categories`).
- Các dòng có trạng thái Hủy bị loại bỏ khỏi báo cáo.
- Các trường thông tin bao gồm: mã vạch nhân viên, tổng số tiền, chi phí theo công ty, ngày xác nhận, ngày bắt đầu, ngày kết thúc, trạng thái, ngày tạo, lương tháng 13, phòng ban, mã phiếu lương và loại danh mục đóng góp.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Phân tích Lương hiển thị dữ liệu từ các dòng chi tiết trong phiếu lương. Báo cáo được chia thành các nhóm thông tin chính bao gồm: thông tin định danh (Mã đăng ký, Quy định lương, Cấu trúc lương), thông tin nhân viên (Mã vạch, Nhân viên), thông tin chi tiết dòng (Số tiền, Chi phí công ty), và thông tin quản lý (Công ty, Công việc, Ngày xác nhận, Trạng thái, Ngày tạo, Lương tháng 13, Phòng ban, ID phiếu lương, Danh mục đăng ký đóng góp).

Dữ liệu được sắp xếp theo thứ tự mặc định của hệ thống. Các dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày xác nhận | Date Confirmed | `date_confirmed` | Ngày xác nhận của phiếu lương. | Lấy từ trường date_confirmed. | Ngày xác nhận (ps.date_confirmed) | [Code] |
| Từ ngày | Date From | `date_from` | Ngày bắt đầu của kỳ lương. | Lấy từ trường date_from. | Từ ngày (ps.date_from) | [Code] |
| Đến ngày | Date To | `date_to` | Ngày kết thúc của kỳ lương. | Lấy từ trường date_to. | Đến ngày (ps.date_to) | [Code] |
| Ngày tạo | Date Created | `date_create` | Ngày hệ thống tạo bản ghi. | Lấy từ trường create_date. | Ngày tạo (ps.create_date) | [Code] |
| Phiếu lương | Payslip | `slip_id` | [?] | Lấy từ trường ID của phiếu lươnng (ps.id). | ID của phiếu lương (ps.id) | [Code] |
| Ghi nhận đóng góp | Contribution Register | `register_id` | [?] | Lấy từ trường register_id của dòng lương. | ID của ghi nhận đóng góp (l.register_id) | [Code] |
| Quy tắc tính lương | Salary Rule | `salary_rule_id` | [?] | Lấy từ trường salary_rule_id của dòng lương. | ID của quy tắc tính lương (salrule.id) | [Code] |
| Tên Quy Tắc lương | Salary Rule Name | `salary_rule_name` | Giá trị của quy tắc lương tương ứng với tên quy tắc lương. | Lấy giá trị từ trường Tên Quy Tắc lương (salary_rule_name). | Tên Quy Tắc lương (salary_rule_name) | [Code] |
| Cấu trúc lương | Salary Structure | `struct_id` | Cấu trúc lương của dòng chi tiết lương. | Lấy từ trường cấu trúc lương (struct_id). | Cấu trúc lương (struct_id) | [Code] |
| Nhóm | Category | `category_id` | Nhóm của dòng chi tiết lương. | Lấy từ trường nhóm (category_id). | Nhóm (category_id) | [Code] |
| Nhân viên | Employee | `employee_id` | Nhân viên của dòng chi tiết lương. | Lấy từ trường nhân viên (employee_id). | Nhân viên (employee_id) | [Code] |
| Mã số Thẻ | Badge ID | `barcode` | Mã số thẻ của nhân viên. | Lấy từ trường mã số thẻ (barcode). | Mã số Thẻ (barcode) | [Code] |
| Phòng/Ban | Department | `department_id` | Phòng/Ban của phiếu lương. | Lấy từ trường department_id trên phiếu lương. | Phòng/Ban của phiếu lương (department_id) | [Code] |
| Chức vụ | Job Position | `job_id` | Chức vụ của nhân viên. | Lấy từ trường job_id trên phiếu lương. | Chức vụ của nhân viên (job_id) | [Code] |
| Số tiền | Amount | `amount` | Tổng số tiền của dòng lương. | Lấy từ trường total trên dòng lương. | Tổng số tiền của dòng lương (total) | [Code] |
| Chi phí Công ty | Company Cost | `company_cost` | Số tiền thuộc về chi phí công ty. | Nếu trường paid_by_company là True thì lấy giá trị của trường total, ngược lại lấy 0.0. | Chi phí Công ty (company_cost) | [Code] |
| Công ty | Company Id | `company_id` | Công ty quản lý phiếu lương. | Lấy từ trường company_id. | Công ty (company_id) | [Code] |
| Trạng thái | State | `state` | Trạng thái của phiếu lương. | Lấy từ trường state. | Trạng thái (state) | [Code] |
| Lương tháng 13 | 13th-Month Pay | `thirteen_month_pay` | Trạng thái thanh toán lương tháng 13. | Lấy từ trường thirteen_month_pay. | Lương tháng 13 (thirteen_month_pay) | [Code] |
| Quy tắc xuất hiện trên phiếu lương | Rules Appear on Payslip | `rule_appears_on_payslip` | [?] | Lấy từ trường rule_appears_on_payslip. | Quy tắc xuất hiện trên phiếu lương (rule_appears_on_payslip) | [Code] |
| Nhóm Ghi nhận đóng góp | Contribution Register Category | `contribution_register_category_id` | Nhóm phân loại cho việc ghi nhận đóng góp. | Lấy từ trường Nhóm Ghi nhận đóng góp (contribution_register_category_id). | Nhóm Ghi nhận đóng góp (contribution_register_category_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Báo cáo Phân tích Lương cung cấp cái nhìn chi tiết về các dòng chi tiết lương, cho phép quản trị viên và bộ phận nhân sự theo dõi sự phân bổ lương theo quy tắc, cấu trúc và nhóm khác nhau.

#### Cách xem báo cáo
Truy cập vào menu: Lương → Báo cáo → Phân tích Lương.

#### Các bộ lọc
Báo cáo hỗ trợ các bộ lọc sau để giới hạn dữ liệu hiển thị:
*   Từ ngày và Đến ngày: Lọc các phiếu lương có ngày xác nhận nằm trong khoảng thời gian chọn.
*   Phòng/Ban: Lọc dữ liệu theo đơn vị tổ chức.
*   Chức vụ: Lọc dữ liệu theo vị trí công việc của nhân viên.
*   Trạng thái: Lọc theo trạng thái của phiếu lương.

Khi áp dụng các bộ lọc này, hệ thống sẽ lọc các dòng phát sinh và dòng tổng trong báo cáo dựa trên điều kiện của phiếu lương tương ứng.

#### Cột báo cáo


#### Ví dụ số liệu minh họa
Bảng sau trình bày ví dụ về dữ liệu báo cáo với các dòng lương khác nhau.

| Ngày xác nhận | Từ ngày | Đến ngày | Ngày tạo | Phiếu lương | Ghi nhận đóng góp | Quy tắc tính lương | Tên Quy Tắc lương | Cấu trúc lương | Nhóm | Nhân viên | Mã số Thẻ | Phòng/Ban | Chức vụ | Số tiền | Chi phí Công ty | Công ty | Trạng thái | Lương tháng 13 | Quy tắc xuất hiện trên phiếu lương | Nhóm Ghi nhận đóng góp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2023-10-01 | 2023-09-01 | 2023-09-30 | 2023-10-01 | 1 | 10 | 1 | Lương cơ bản | 1 | 1 | 101 | B001 | 1 | 1 | 1000 | 1000 | 1 | 1 | 1 | 1 |
| 2023-10-01 | 2023-09-01 | 2023-09-30 | 2023-10-01 | 1 | 10 | 1 | Lương cơ bản | 1 | 1 | 101 | B001 | 1 | 1 | 2000 | 0 | 1 | 1 | 1 | 1 |
| 2023-10-01 | 2023-09-01 | 2023-09-30 | 2023-10-01 | 1 | 10 | 1 | Lương cơ bản | 1 | 1 | 101 | B001 | 1 | 1 | 3000 | 0 | 1 | 1 | 1 | 1 |

Kiểm tra phép tính: 1000 + 2000 = 3000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Lương → Báo cáo → Phân tích Lương | xb_hr_payroll.group_hr_payroll_team_leader |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Số tiền lấy từ đâu?
Lấy từ trường total trên dòng lương. Nguồn: Tổng số tiền của dòng lương (total). Xem mục 7.

#### Cột Chi phí Công ty lấy từ đâu?
Nếu trường paid_by_company là True thì lấy giá trị của trường total, ngược lại lấy 0.0. Nguồn: Chi phí Công ty. Xem mục 7.

#### Cột Ngày xác nhận lấy từ đâu?
Lấy từ trường date_confirmed. Nguồn: Ngày xác nhận. Xem mục 7.

#### Cột Từ ngày lấy từ đâu?
Lấy từ trường date_from. Nguồn: Từ ngày. Xem mục 7.

#### Cột Đến ngày lấy từ đâu?
Lấy từ trường date_to. Nguồn: Đến ngày. Xem mục 7.

#### Vì sao báo cáo Phân tích Lương thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo Phân tích Lương có thể hiển thị kết quả khác nhau giữa các bộ lọc?
Kết quả thay đổi dựa trên ô tìm kiếm, bộ lọc và nhóm theo các trường tại mục 7.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
