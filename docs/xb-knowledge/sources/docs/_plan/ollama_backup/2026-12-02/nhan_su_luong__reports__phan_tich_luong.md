---
title: Phân tích Lương
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_payroll:hr.payroll.analysis
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Phân tích Lương

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Lương → Báo cáo → Phân tích Lương.
- Ai mở được: xb_hr_payroll.group_hr_payroll_team_leader.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Phân tích Lương giúp quản lý nhân sự và bộ phận lương theo dõi chi tiết các khoản chi trả cho nhân viên. Báo cáo này được sử dụng bởi cấp quản lý và bộ phận nhân sự để kiểm tra cấu trúc lương và các khoản đóng góp. Dữ liệu được trích xuất từ các dòng chi tiết trên phiếu lương (payslip lines).

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Lương → Báo cáo → Phân tích Lương | xb_hr_payroll.group_hr_payroll_team_leader |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và biểu đồ. Người dùng có thể xem báo cáo trực tiếp trên màn hình, xem dưới dạng bảng xoay (Pivot) hoặc biểu đồ (Graph). Báo cáo hỗ trợ xuất ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ các dòng chi tiết phiếu lương (`hr_payslip_line`).
- Hệ thống lọc các phiếu lương có trạng thái khác với Hủy.
- Dữ liệu bao gồm các thông tin về quy tắc lương, cấu trúc lương, nhân viên, mã vạch, tổng số tiền, chi phí theo công ty, ngày xác nhận, ngày bắt đầu, ngày kết thúc, trạng thái, ngày tạo, lương tháng 13, phòng ban và loại danh mục đóng bảo hiểm.
- Các dòng thuộc phiếu lương đã bị hủy sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Phân tích Lương hiển thị danh sách các dòng chi tiết trong phiếu lương. Dữ liệu được nhóm theo các trường thông tin từ phiếu lương và quy tắc lương.

Báo cáo sắp xếp theo thứ tự mặc định của hệ thống dựa trên các trường dữ liệu trong SQL view. Các dòng dữ liệu bao gồm thông tin về quy tắc lương, cấu trúc lương, mã vạch nhân viên và số tiền.

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Ngày xác nhận | Date Confirmed | `date_confirmed` | Ngày xác nhận của phiếu lương. | Lấy từ trường date_confirmed của phiếu lương. | Ngày xác nhận (ps.date_confirmed) | [Code] |
| Từ ngày | Date From | `date_from` | Ngày bắt đầu của kỳ lương. | Lấy từ trường date_from của phiếu lương. | Từ ngày (ps.date_from) | [Code] |
| Đến ngày | Date To | `date_to` | [?] | Lấy từ trường date_to của phiếu lương. | Đến ngày (ps.date_to) | [Code] |
| Ngày tạo | Date Created | `date_create` | Ngày tạo của bản ghi. | Lấy từ trường create_date của phiếu lương. | Ngày tạo (ps.create_date) | [Code] |
| Phiếu lương | Payslip | `slip_id` | Mã định danh của phiếu lương. | Lấy từ trường id của phiếu lương. | Phiếu lương (ps.id) | [Code] |
| Ghi nhận đóng góp | Contribution Register | `register_id` | Cho biết ID của bản ghi đóng góp. | Lấy từ trường register_id. | ID của bản ghi đóng góp (register_id) | [Code] |
| Quy tắc tính lương | Salary Rule | `salary_rule_id` | Cho biết ID của quy tắc tính lương. | Lấy từ trường salary_rule_id. | ID của quy tắc tính lương (salary_rule_id) | [Code] |
| Tên Quy Tắc lương | Salary Rule Name | `salary_rule_name` | Cho biết tên của quy tắc tính lương. | Lấy từ trường salary_rule_name. | Tên Quy Tắc lương (salary_rule_name) | [Code] |
| Cấu trúc lương | Salary Structure | `struct_id` | Cho biết ID của cấu trúc lương. | Lấy từ trường struct_id. | ID của cấu trúc lương (struct_id) | [Code] |
| Nhóm | Category | `category_id` | Cho biết ID của nhóm. | Lấy từ trường category_id. | ID của nhóm (category_id) | [Code] |
| Nhân viên | Employee | `employee_id` | Cho biết nhân viên nào thực hiện nghiệp vụ. | Lấy từ trường Nhân viên (employee_id). | Nhân viên (employee_id) | [Code] |
| Mã số Thẻ | Badge ID | `barcode` | Cho biết mã số thẻ của nhân viên. | Lấy từ trường Mã số Thẻ (barcode). | Mã số Thẻ (barcode) | [Code] |
| Phòng/Ban | Department | `department_id` | Cho biết phòng ban của nhân viên. | Lấy từ trường Phòng/Ban (department_id). | Phòng/Ban (department_id) | [Code] |
| Chức vụ | Job Position | `job_id` | Cho biết chức vụ của nhân viên. | Lấy từ lặp qua bảng payslip (ps.job_id). | Chức vụ (job_id) | [Code] |
| Số tiền | Amount | `amount` | Cho biết số tiền của dòng lương. | Lấy từ trường Tổng (total) của bảng hr_payslip_line (l.total). | Số tiền (total) | [Code] |
| Chi phí Công ty | Company Cost | `company_cost` | [?] | Lấy tổng tiền (l.total) nếu thuộc loại chi phí công ty (categ.paid_by_company = True), nếu không thì bằng 0.0 | Chi phí Công ty (company_cost) | [Code] |
| Công ty | Company Id | `company_id` | [?] | Lấy từ trường Công ty (company_id) | Công ty (company_id) | [Code] |
| Trạng thái | State | `state` | [?] | Lấy từ trường Trạng thái (state) | Trạng thái (state) | [Code] |
| Lương tháng 13 | 13th-Month Pay | `thirteen_month_pay` | [?] | Lấy từ trường Lương tháng 13 (thirteen_month_pay) | Lương tháng 13 (thirteen_month_pay) | [Code] |
| Quy tắc xuất hiện trên phiếu lương | Rules Appear on Payslip | `rule_appears_on_payslip` | [?] | Lấy từ trường Quy tắc xuất hiện trên phiếu lương (rule_appears_on_payslip) | Quy tắc xuất hiện trên phiếu lương (rule_appears_payslip) | [Code] |
| Nhóm Ghi nhận đóng góp | Contribution Register Category | `contribution_register_category_id` | [?] | Lấy từ trường category_id của quy tắc lương (salary_rule.category_id). | Nhóm Ghi nhận đóng góp (contribution_register_category_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Ngày xác nhận | Từ ngày | Đến ngày | Phiếu lương | Nhân viên | Số tiền |
|---|---|---|---|---|---|
| 20/05/2024 | 01/05/2024 | 31/05/2024 | PS001 | Nguyễn Văn A | 10,000,000 |
| 20/05/2024 | 01/05/2024 | 31/05/2024 | PS002 | Trần Thị B | 15,000,000 |
| 20/05/2024 | 01/05/2024 | 31/05/2024 | PS003 | Lê Văn C | 5,000,000 |

Kiểm tra phép tính:
10,000,000 + 15,000,000 + 5,000,000 = 30,000,000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Lương → Báo cáo → Phân tích Lương | xb_hr_payroll.group_hr_payroll_team_leader |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Số tiền lấy từ đâu?
Lấy từ trường Tổng (total) của bảng hr_payslip_line (l.total). Nguồn: Số tiền (total). Xem mục 7.

#### Cột Chi phí Công ty lấy từ đâu?
Lấy tổng tiền (l.total) nếu thuộc loại chi phí công ty (categ.paid_by_company = True), nếu không thì bằng 0.0. Nguồn: Chi phí Công ty. Xem mục 7.

#### Cột Ngày xác nhận lấy từ đâu?
Lấy từ trường date_confirmed của phiếu lương. Nguồn: Ngày xác nhận. Xem mục 7.

#### Cột Từ ngày lấy từ đâu?
Lấy từ trường date_from của phiếu lương. Nguồn: Từ ngày. Xem mục 7.

#### Cột Đến ngày lấy từ đâu?
Lấy từ trường date_to của phiếu lương. Nguồn: Đến ngày. Xem mục 7.

#### Vì sao báo cáo Phân tích Lương thiếu dòng tổng?
Hệ thống không có dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo Phân tích Lương có thể hiển thị kết quả khác nhau giữa các bộ lọc?
Kết quả thay đổi dựa trên các trường được chọn tại mục 7.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
