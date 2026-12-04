---
title: Phân tích Đóng góp từ Lương
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_payroll:hr.payroll.contribution.analysis
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Phân tích Đóng góp từ Lương

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Lương → Báo cáo → Phân tích đóng góp từ lương.
- Ai mở được: xb_hr_payroll.group_hr_payroll_user.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Phân tích Đóng góp từ Lương được sử dụng bởi bộ phận Nhân sự và Kế toán để theo dõi chi tiết các khoản đóng góp bảo hiểm và các loại phí khác của nhân viên. Báo cáo tổng hợp dữ liệu từ các bản ghi lịch sử đóng góp từ lương, cho phép phân tích biến động theo từng ngày trong giai đoạn quy định. Dữ liệu được trích xuất từ các chứng từ lịch sử đóng góp từ lương của nhân viên.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Lương → Báo cáo → Phân tích đóng góp từ lương | xb_hr_payroll.group_hr_payroll_user |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và bảng xoay (pivot). Người dùng có thể xem trực tiếp trên màn hình, xuất ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu lấy từ lịch sử đóng góp lương của nhân viên (`hr_payroll_contribution_history`).
- Các dòng dữ liệu được mở rộng theo từng ngày trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc của mỗi bản ghi lịch sử.
- Hệ thống lấy các thông tin định danh bao gồm mã nhân viên, trạng thái, và các ID liên quan đến đăng ký đóng góp lương, loại đóng góp, đăng ký đóng góp của nhân viên và đăng ký đóng góp của công ty.
- Điều kiện lọc dòng hiện tại là ID của bản ghi phải lớn hơn 0.
- Các dòng dữ liệu được nhóm theo ID bản ghi, ID đăng ký đóng góp lương, ID loại đóng góp, ID đăng ký đóng góp của nhân viên, ID đăng ký đóng góp của công ty, loại đóng góp của nhân viên và loại đóng góp của công ty.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các bản ghi đóng góp từ lương của nhân viên. Dữ liệu được nhóm theo các trường: Mã đăng ký đóng góp, Loại đóng góp, Mã đăng ký đóng góp của nhân viên, Mã đăng ký đóng góp của công ty, Danh mục đóng góp của nhân viên và Danh mục đóng góp của công ty.

Báo cáo sắp xếp theo thứ tự ID của bản ghi. Các dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Đến ngày | Date To | `date_to` | Ngày kết thúc của bản ghi lịch sử đóng góp từ lương. | Lấy từ trường date_to của bảng hr_payroll_contribution_history. | Ngày kết thúc (date_to) | [Code] |
| Từ ngày | Date From | `date_from` | Ngày bắt đầu của bản ghi lịch sử đóng góp từ Lương. | Lấy từ trường date_from của bảng hr_payroll_contribution_history. | Ngày bắt đầu (date_from) | [Code] |
| Đăng ký Đóng góp từ Lương | Payroll Contribution Register | `payroll_contribution_reg_id` | Định danh bản ghi đăng ký đóng góp từ lương. | Lấy từ trường payroll_contribution_reg_id của bảng hr_payroll_contribution_history. | Đăng ký Đóng góp từ Lương (payroll_contribution_reg_id) | [Code] |
| Kiểu Đăng ký Đóng góp từ Lương | Payroll Contribution Register Type | `payroll_contribution_type_id` | Loại kiểu đăng ký đóng góp từ lương. | Lấy từ trường payroll_contribution_type_id của bảng hr_payroll_contribution_history. | Kiểu Đăng ký Đóng góp từ Lương (payroll_contribution_type_id) | [Code] |
| Đóng góp bởi Nhân viên | Employee Contribution | `employee_contrib_reg_id` | Cho biết loại đóng góp của nhân viên. | Lấy từ trường Đóng góp bởi Nhân viên (employee_contrib_reg_id). | Loại đóng góp của nhân viên (employee_contrib_reg_id) | [Code] |
| Công ty Đóng góp | Company Contribution | `company_contrib_reg_id` | [?] | Lấy từ trường Công ty Đóng góp (company_contrib_reg_id). | Loại đóng góp của công ty (company_contrib_reg_id) | [Code] |
| Nhân viên | Employee | `employee_id` | Cho biết nhân viên thực hiện đóng góp. | Lấy từ trường Nhân viên (employee_id). | Nhân viên (employee_id) | [Code] |
| Trạng thái | State | `state` | Cho biết trạng thái của bản ghi đóng góp. | Lấy từ trường Trạng thái (state). | Trạng thái (state) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Không có số dư đầu kỳ.
Không có số dư cuối kỳ.

## 9. Ví dụ
| Đến ngày | Từ ngày | Đăng ký Đóng góp từ Lương | Kiểu Đăng ký Đóng góp từ Lương | Đóng góp bởi Nhân viên | Công ty Đóng góp | Nhân viên | Trạng thái |
|---|---|---|---|---|---|---|---|
| 31/12/2023 | 01/01/2023 | REG001 | Type A | ID_EMP_01 | ID_COMP_01 | NV01 | Đã duyệt |
| 31/12/2023 | 01/01/2023 | REG002 | Type B | ID_EMP_02 | ID_COMP_01 | NV02 | Đang xử lý |
| 31/12/2023 | 01/01/2023 | REG003 | Type A | ID_EMP_01 | ID_COMP_02 | NV01 | Đã duyệt |

Phép tính kiểm tra:
Số dòng bản ghi (3) = Số dòng Đóng góp bởi Nhân viên (3)

> **Lưu ý:** Ý nghĩa của cột Công ty Đóng góp chưa xác định [?].

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Lương → Báo cáo → Phân tích đóng góp từ lương | xb_hr_payroll.group_hr_payroll_user |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Đến ngày lấy từ đâu?
Lấy từ trường date_to của bảng hr_payroll_contribution_history. Nguồn: Ngày kết thúc. Xem mục 7.

#### Cột Từ ngày lấy từ đâu?
Lấy từ trường date_from của bảng hr_payroll_contribution_history. Nguồn: Ngày bắt đầu. Xem mục 7.

#### Cột Đăng ký Đóng góp từ Lương lấy từ đâu?
Lấy từ trường payroll_contribution_reg_id của bảng hr_payroll_contribution_history. Nguồn: Đăng ký Đóng góp từ Lương. Xem mục 7.

#### Cột Kiểu Đăng ký Đóng góp từ Lương lấy từ đâu?
Lấy từ trường payroll_contribution_type_id của bảng hr_payroll_contribution_history. Nguồn: Kiểu Đăng ký Đóng góp từ Lương. Xem mục 7.

#### Cột Đóng góp bởi Nhân viên lấy từ đâu?
Lấy từ trường Đóng góp bởi Nhân viên (employee_contrib_reg_id). Nguồn: Loại đóng góp của nhân viên. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-NS-128)?
Truy vấn SQL tạo báo cáo không có điều kiện lọc theo công ty. Dữ liệu báo cáo hiển thị sai lệch giữa các công ty trong cùng hệ thống. Xem mục 13.

#### Vì sao báo cáo không có dòng tổng và số dư?
Hệ thống không thiết lập dòng tổng riêng và không hiển thị số dư đầu kỳ hoặc cuối kỳ trong báo cáo này.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo mở dạng phân tích sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường tại mục 7.

#### Vì sao báo cáo không có số dư?
Báo cáo không có số dư đầu kỳ và không có số dư cuối kỳ.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-NS-128 | Truy vấn SQL tạo báo cáo không có điều kiện lọc theo công ty | Dữ liệu báo cáo hiển thị sai lệch giữa các công ty trong cùng hệ thống | Cao | [Code] |

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
