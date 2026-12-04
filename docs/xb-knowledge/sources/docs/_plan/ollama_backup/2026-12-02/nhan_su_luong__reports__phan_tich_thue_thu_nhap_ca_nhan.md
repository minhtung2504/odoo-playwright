---
title: Phân tích Thuế thu nhập cá nhân
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_payroll:payslip.personal.income.tax.analysis
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Phân tích Thuế thu nhập cá nhân

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Lương → Báo cáo → Phân tích Thuế thu nhập cá nhân.
- Ai mở được: Người dùng Nội bộ.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Phân tích Thuế thu nhập cá nhân giúp bộ phận Nhân sự và Kế toán theo dõi chi tiết mức thuế thu nhập cá nhân của từng nhân viên. Báo cáo này được sử dụng để đối soát dữ liệu thuế dựa trên các quy định pháp luật hiện hành. Dữ liệu được trích xuất từ các chứng từ Phiếu lương và quy tắc tính thuế cá nhân.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Lương → Báo cáo → Phân tích Thuế thu nhập cá nhân | Người dùng Nội bộ |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích (SQL view) và hỗ trợ xem dưới dạng Pivot và Đồ thị. Người dùng có thể xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bản ghi trong bảng Phân tích Thuế thu nhập cá nhân (`payslip_personal_income_tax`), kết nối với Phiếu lương (`hr_payslip`), Nhân viên (`hr_employee`), Quy tắc thuế cá nhân (`personal_tax_rule`), Công ty (`res_company`) và Bậc quy tắc thuế cá nhân (`personal_tax_rule_escalation`).
*   Hệ thống chỉ lấy các bản ghi có trạng thái của Phiếu lương khác với 'hủy'.
*   Dữ liệu được nhóm theo mã nhân viên, chính sách thuế cá nhân, mức cơ sở, mức trần, tỷ lệ thuế, số thuế, quy tắc thuế cá nhân, phiếu lương, tổng lương gộp, bậc quy tắc thuế cá nhân, ngày tính lương và công ty.
*   Các bản ghi có trạng thái Phiếu lương là 'xác nhận' hoặc 'hoàn thành' được phân loại vào nhóm 'đã xác nhận', các trạng thái khác được phân loại vào nhóm 'nháp'.
*   Dữ liệu được lọc theo công ty dựa trên cấu hình hiện tại của hệ thống.
*   Dữ liệu được lọc theo khoảng ngày dựa trên trường ngày tính lương của Phiếu lương.
*   Dữ liệu được lọc theo trạng thái của Phiếu lương.
*   Dữ liệu được lọc theo mã nhân viên.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Phân tích Thuế thu nhập cá nhân hiển thị danh sách các dòng dữ liệu từ bảng `payslip_personal_income_tax`. Báo cáo được nhóm theo các trường: Mã nhân viên, Chính sách thuế cá nhân, Mức cơ sở, Mức trên, và Số tiền thuế.

Dữ liệu được sắp xếp theo thứ tự: Mã nhân viên, Chính sách thuế cá nhân, Mức cơ sở, Mức trên, và Số tiền thuế.

Dòng tổng nằm ở cuối mỗi nhóm dữ liệu.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Nhân viên | Employee | `employee_id` | [?] | [?] | [?] | [?] |
| Mã số Thẻ | Badge ID | `barcode` | [?] | [?] | [?] | [?] |
| Chính sách thuế | Tax Policy | `personal_tax_policy` | [?] | [?] | [?] | [?] |
| Cơ sở tính thuế | Tax Computation Base | `base` | [?] | [?] | [?] | [?] |
| Thu nhập bị tính thuế | Taxed Income | `upper_base` | [?] | [?] | [?] | [?] |
| Thuế suất trung bình (%) | Average Rate (%) | `rate` | Tỷ lệ thuế suất trung bình của từng dòng dữ liệu. | Lấy giá trị Thuế chia cho Lương tổng rồi nhân với 100. | Tỷ lệ thuế suất trung bình (rate) | [Code] |
| Giá trị Thuế | Tax Amount | `tax_amount` | Số tiền thuế thu nhập cá nhân. | Lấy từ trường Giá trị Thuế (tax_amount). | Giá trị Thuế (tax_amount) | [Code] |
| Lương tổng | Gross Salary | `gross_salary` | Tổng lương của nhân viên. | Lấy từ trường Lương tổng (gross_salary). | Lương tổng (gross_salary) | [Code] |
| Quy tắc Thuế TNCN | Personal Tax Rule | `personal_tax_rule_id` | Quy tắc thuế thu nhập cá nhân áp dụng. | Lấy từ trường Quy tắc Thuế TNCN (personal_tax_rule_id). | Quy tắc Thuế TNCN (personal_tax_rule_id) | [Code] |
| Phiếu lương | Payslip | `slip_id` | Định danh phiếu lương. | Lấy từ trường Phiếu lương (slip_id). | Phiếu lương (slip_id) | [Code] |
| Thuế Luỹ tiến | Tax Escalation | `personal_tax_rule_escalation_id` | [?] | Lấy từ trường personal_tax_rule_escalation_id. | ID của quy tắc lũy tiến (personal_tax_rule_escalation_id) | [Code] |
| Ngày | Date | `date` | [?] | Lấy từ trường date_to. | Ngày (date) | [Code] |
| Tình trạng | Status | `state` | [?] | Nếu trạng thái phiếu lương là verify hoặc done thì hiển thị verified, còn lại hiển thị draft. | Tình trạng (state) | [Code] |
| Công ty | Company | `company_id` | [?] | Lấy từ trường company_id. | Công ty (company_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Nhân viên | Mã số Thẻ | Chính sách thuế | Cơ sở tính thuế | Thu nhập bị tính thuế | Thuế suất trung bình (%) | Giá trị Thuế | Lương tổng | Quy tắc Thuế TNCN | Phiếu lương | Thuế Luỹ tiến | Ngày | Tình trạng | Công ty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nguyễn Văn A | 001 | Chính sách A | 10,000,000 | 10,000,000 | 10.00 | 1,000,000 | 11,000,000 | Quy tắc 1 | SL001 | ID_01 | 2023-10-01 | verified | Công ty X |
| Trần Thị B | 002 | Chính sách B | 20,000,000 | 20,000,000 | 15.00 | 3,000,000 | 22,000,000 | Quy tắc 2 | SL002 | ID_02 | 2023-10-01 | verified | Công ty X |
| Lê Văn C | 003 | Chính sách A | 30,000,000 | 30,000,000 | 20.00 | 6,000,000 | 35,000,000 | Quy tắc 1 | SL003 | ID_01 | 2023-10-01 | draft | Công ty X |

Kiểm tra phép tính:
10.00 (%) * 10,000,000 = 1,000,000
15.00 (%) * 20,000,000 = 3,000,000
20.00 (%) * 30,000,000 = 6,000,000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Lương → Báo cáo → Phân tích Thuế thu nhập cá nhân | Người dùng Nội bộ |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Thuế suất trung bình (%) lấy từ đâu?
Lấy giá trị Thuế chia cho Lương tổng rồi nhân với 100. Nguồn: Tỷ lệ thuế suất trung bình (rate). Xem mục 7.

#### Cột Giá trị Thuế lấy từ đâu?
Lấy từ trường Giá trị Thuế (tax_amount). Nguồn: Giá trị Thuế. Xem mục 7.

#### Cột Lương tổng lấy từ đâu?
Lấy từ trường Lương tổng (gross_salary). Nguồn: Lương tổng. Xem mục 7.

#### Cột Quy tắc Thuế TNCN lấy từ đâu?
Lấy từ trường Quy tắc Thuế TNCN (personal_tax_rule_id). Nguồn: Quy tắc Thuế TNCN. Xem mục 7.

#### Cột Phiếu lương lấy từ đâu?
Lấy từ trường Phiếu lương (slip_id). Nguồn: Phiếu lương. Xem mục 7.

#### Vì sao báo cáo Phân tích Thuế thu nhập cá nhân có các dòng tổng và số dư?
Hệ thống không có dòng tổng riêng. Các dòng tổng và số dư được hiển thị dựa trên các bộ lọc và nhóm theo các trường ở mục 7.

#### Vì sao báo cáo Phân tích Thuế thu nhập cá nhân có các dòng tổng và số dư?
Hệ thống không có dòng lồng ghép. Dòng tổng và số lử dư được xác định bởi các bộ lọc và lồng ghép theo các trường ở mục 7.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
