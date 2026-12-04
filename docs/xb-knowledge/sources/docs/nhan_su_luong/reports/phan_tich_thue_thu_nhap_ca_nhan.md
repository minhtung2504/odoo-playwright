---
title: Phân tích Thuế thu nhập cá nhân
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_payroll:payslip.personal.income.tax.analysis
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Phân tích Thuế thu nhập cá nhân

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Lương → Báo cáo → Phân tích Thuế thu nhập cá nhân.
- Ai mở được: Người dùng Nội bộ.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Phân tích Thuế thu nhập cá nhân được sử dụng bởi bộ phận Nhân sự và Kế toán để theo dõi và đánh giá việc tính toán thuế thu nhập cá nhân của nhân viên. Báo cáo lấy dữ liệu từ các phiếu lương đã được xác nhận hoặc hoàn thành, đối chiếu với quy định thuế hiện hành. Báo cáo giúp kiểm tra tỷ lệ thuế và số tiền thuế tương ứng dựa trên các mức lương cơ sở và mức trần quy định trong chính sách thuế.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Lương → Báo cáo → Phân tích Thuế thu nhập cá nhân | Người dùng Nội bộ |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và bảng xoay (Pivot). Người dùng có thể xem trực tiếp trên màn hình, xuất ra định dạng PDF hoặc Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các bản ghi trong bảng Phân tích Thuế thu nhập cá nhân liên kết với Phiếu lương, Nhân viên, Quy tắc thuế thu nhập cá nhân và Công ty.
*   Hệ thống chỉ lấy các bản ghi có trạng thái của Phiếu lương khác với 'hủy'.
*   Dữ liệu được nhóm theo mã nhân viên, chính sách thuế cá nhân, mức cơ sở, mức trên, tỷ lệ, số thuế, quy tắc thuế cá nhân, phiếu lương, lương gộp, cấp bậc quy tắc thuế cá nhân, ngày đến hạn và công ty.
*   Các bản ghi thuộc về các công ty khác nhau hoặc các loại phiếu lương khác nhau sẽ được tách riêng dựa trên điều kiện nhóm.
*   Dữ liệu hiển thị bao gồm thông tin định danh nhân viên (mã vạch), các thông số tính thuế (mức cơ sở, mức trên, số thuế), tỷ lệ thuế và trạng thái của phiếu lương (được phân loại thành 'đã xác nhận' nếu trạng thái là 'xác minh' hoặc 'hoàn thành', ngược lại là 'nháp').

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Phân tích Thuế thu nhập cá nhân hiển thị dữ liệu chi tiết về thuế thu nhập cá nhân của nhân viên dựa trên các phiếu lương.

Báo cáo được chia thành các nhóm dữ liệu chính bao gồm:
*   Thông tin nhân viên: Mã vạch, chính sách thuế cá nhân, mức cơ sở, mức trần.
*   Thông tin lương và thuế: Tổng lương gộp, số tiền thuế, tỷ lệ thuế.
*   Thông tin phiếu lương: Ngày tính lương, trạng thái phiếu lương.

Dữ liệu được sắp xếp theo thứ tự:
1.  Mã nhân viên
2.  Chính sách thuế cá nhân
3.  Mức cơ sở
4.  Mức trần
5.  Số tiền thuế
6.  ID quy tắc thuế cá nhân
7.  ID phiếu lương
8.  Tổng lương gộp
9.  Tỷ lệ thuế
10. ID bậc thang quy tắc thuế cá nhân
11. Ngày tính lương
12. Trạng thái
13. ID công ty

Dòng tổng được hiển thị dựa trên nhóm các trường dữ liệu trong báo cáo. [?]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Nhân viên | Employee | `employee_id` | Người thực hiện công việc. | Lấy từ trường Nhân viên (employee_id). | Mã nhân viên (employee_id) | [Code] |
| Mã số Thẻ | Badge ID | `barcode` | Mã định danh thẻ nhân viên. | Lấy từ trường Mã số Thẻ (barcode). | Mã số Thẻ (barcode) | [Code] |
| Chính sách thuế | Tax Policy | `personal_tax_policy` | Chính sách áp dụng cho việc tính thuế. | Lấy từ trường Chính sách thuế (personal_tax_policy). | Chính sách thuế (personal_tax_policy) | [Code] |
| Cơ sở tính thuế | Tax Computation Base | `base` | Giá trị làm căn cứ tính thuế. | Lấy từ trường Cơ sở tính thuế (base). | Cơ sở tính thuế (base) | [Code] |
| Thu nhập bị tính thuế | Taxed Income | `upper_base` | Số tiền thu nhập thuộc phạm vi tính thuế. | Lấy từ trường upper_base của bảng payslip_personal_income_tax. | Thu nhập bị tính thuế (upper_base) | [Code] |
| Thuế suất trung bình (%) | Average Rate (%) | `rate` | Tỷ lệ phần trăm thuế trên tổng lương. | (l.tax_amount / ps.gross_salary) * 100. | Thuế suất trung bình (%) (rate) | [Code] |
| Giá trị Thuế | Tax Amount | `tax_amount` | Số tiền thuế thu nhập cá nhân. | Lấy từ trường tax_amount của bảng payslip_personal_income_tax. | Giá trị Thuế (tax_amount) | [Code] |
| Lương tổng | Gross Salary | `gross_salary` | Tổng lương của phiếu lương. | Lấy từ trường gross_salary của bảng hr_payslip. | Lương tổng (gross_salary) | [Code] |
| Quy tắc Thuế TNCN | Personal Tax Rule | `personal_tax_rule_id` | Quy tắc áp dụng cho việc tính thuế TNCN. | Lấy từ trường Quy tắc Thuế TNCN (personal_tax_rule_id). | Quy tắc Thuế TNCN (personal_tax_rule_id) | [Code] |
| Phiếu lương | Payslip | `slip_id` | Phiếu lương liên quan đến dữ liệu thuế. | Lấy từ trường Phiếu lương (slip_id). | Phiếu lương (slip_id) | [Code] |
| Thuế Luỹ tiến | Tax Escalation | `personal_tax_rule_escalation_id` | Bậc thuế lũy tiến tương ứng. | Lấy từ trường Thuế Luỹ tiến (personal_tax_rule_escalation_id). | Thuế Luỹ tiến (personal_tax_rule_escalation_id) | [Code] |
| Ngày | Date | `date` | Ngày của phiếu lương. | Lấy từ trường Ngày (date). | Ngày (date) | [Code] |
| Tình trạng | Status | `state` | Cho biết trạng thái của phiếu lương. | Nếu trạng thái của phiếu lương thuộc loại verify hoặc done thì hiển thị verified, ngược lại hiển thị draft. | Trạng thái của phiếu lương (state) | [Code] |
| Công ty | Company | `company_id` | Cho biết công ty quản lý phiếu lương. | Lấy từ trường công ty của phiếu lương. | Công ty của phiếu lương (company_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Nhân viên | Mã số Thẻ | Chính sách thuế | Cơ sở tính thuế | Thu nhập bị tính thuế | Thuế suất trung bình (%) | Giá trị Thuế | Lương tổng | Quy tắc Thuế TNCN | Phiếu lương | Thuế Luỹ tiến | Ngày | Tình trạng | Công ty |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NV001 | B001 | Chính sách A | 10,000,000 | 10,000,000 | 10% | 1,000,000 | 11,000,000 | Quy tắc 1 | SL001 | Bậc 1 | 2023-12-31 | verified | Công ty A |
| NV002 | B002 | Chính sách B | 20,000,000 | 20,000,000 | 15% | 3,000,000 | 22,000,000 | Quy tắc 2 | SL002 | Bậc 2 | 2023-12-31 | verified | Công ty A |
| NV003 | B003 | Chính sách A | 5,000,000 | 5,000,000 | 5% | 250,000 | 6,000,000 | Quy tắc 1 | SL003 | Bậc 1 | 2023-12-31 | draft | Công ty B |

Phép tính kiểm tra:
10,000,000 * 10% = 1,000,000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Lương → Báo cáo → Phân tích Thuế thu nhập cá nhân | Người dùng Nội bộ |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Cơ sở tính thuế lấy từ đâu?
Lấy từ trường Cơ sở tính thuế (base). Nguồn: Cơ sở tính thuế (base). Xem mục 7.

#### Cột Thu nhập bị tính thuế lấy từ đâu?
Lấy từ trường upper_base của bảng payslip_personal_income_tax. Nguồn: Thu nhập bị tính thuế. Xem mục 7.

#### Cột Thuế suất trung bình (%) lấy từ đâu?
(l.tax_amount / ps.gross_salary) * 100. Nguồn: Thuế suất trung bình (%) (rate). Xem mục 7.

#### Cột Giá trị Thuế lấy từ đâu?
Lấy từ trường tax_amount của bảng payslip_personal_income_tax. Nguồn: Giá trị Thuế. Xem mục 7.

#### Cột Lương tổng lấy từ đâu?
Lấy từ trường gross_salary của bảng hr_payslip. Nguồn: Lương tổng. Xem mục 7.

#### Vì sao báo cáo Phân tích Thuế thu nhập cá nhân thiếu dòng tổng?
Báo cáo không có dòng tổng riêng. Người dùng sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7.

#### Vì sao báo cáo Phân tích Thuế thuế nhập cá nhân có sự khác biệt giữa các dòng?
Sự khác biệt xuất hiện do việc sử dụng các bộ lọc và nhóm theo các trường tại mục 7.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
