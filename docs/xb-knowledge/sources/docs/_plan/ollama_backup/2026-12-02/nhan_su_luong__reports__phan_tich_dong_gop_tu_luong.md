---
title: Phân tích Đóng góp từ Lương
linh_vuc: Nhân sự & Lương
loai: bao_cao
bao_cao: -
report_id: xb_hr_payroll:hr.payroll.contribution.analysis
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Phân tích Đóng góp từ Lương

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Lương → Báo cáo → Phân tích đóng góp từ lương.
- Ai mở được: xb_hr_payroll.group_hr_payroll_user.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Phân tích Đóng góp từ Lương giúp bộ phận Nhân sự và Kế toán theo dõi chi tiết các khoản đóng góp bảo hiểm và các loại phí khác từ lương của nhân viên. Báo cáo này được sử dụng để đối soát dữ liệu đóng góp theo từng ngày trong kỳ lương. Dữ liệu được trích xuất từ các bản ghi lịch sử đóng góp từ lương của nhân viên.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Lương → Báo cáo → Phân tích đóng góp từ lương | xb_hr_payroll.group_hr_payroll_user |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và bảng xoay (pivot). Người dùng có thể xem trực tiếp trên màn hình và xuất báo cáo ra định dạng PDF hoặc Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Lấy dữ liệu từ bảng lịch sử đóng góp lương của nhân viên.
*   Lấy các dòng có ID lớn hơn 0.
*   Dữ liệu được mở rộng theo từng ngày trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc của mỗi bản ghi lịch sử.
*   Dữ liệu bao gồm thông tin nhân viên, trạng thái, và các thông tin liên quan đến đăng ký đóng góp của nhân viên, loại đóng góp, đăng ký đóng góp của công ty.
*   Chưa xác định [?] điều kiện loại bỏ dòng dữ liệu.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các bản ghi lịch sử đóng góp từ lương của nhân viên. Dữ liệu được nhóm theo các trường: ID bản ghi, Nhân viên, Ngày bắt đầu, Ngày kết thúc, Trạng thái, Đăng ký đóng góp lương, Loại đóng góp lương, Đăng ký đóng góp nhân viên, Đăng ký đóng góp công ty, Danh mục đóng góp nhân viên và Danh mục đóng góp công ty.

Báo cáo sắp xếp theo thứ tự ID bản ghi và Ngày bắt đầu. Các dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Đến ngày | Date To | `date_to` | Ngày kết thúc của kỳ đóng góp từ lương | Lấy từ trường date_to của bảng hr_payroll_contribution_history. Nếu ngày date_to trùng với ngày d trong chuỗi ngày sinh ra, hệ thống giữ nguyên giá trị date_to. Nếu không trùng, hệ thống cộng thêm 1 ngày vào giá trị date_to. | Ngày kết thúc (date_to) | [Code] |
| Từ ngày | Date From | `date_from` | Ngày bắt đầu của kỳ đóng góp từ Lương | Lấy từ trường date_from của bảng hr_payroll_contribution_history. Nếu ngày date_from trùng với ngày d trong chuỗi ngày sinh ra, hệ thống giữ nguyên giá trị date_ thôngép với trường date_from của bảng hr_payroll_contribution_history. Nếu không trùng, hệ thống lấy giá trị ngày d. | Ngày bắt đầu (date_from) | [Code] |
| Đăng ký Đóng góp từ Lương | Payroll Contribution Register | `payroll_contribution_reg_id` | Đăng ký Đóng góp từ Lương | Lấy từ trường payroll_contribution_reg_id của bảng hr_payroll_contribution_history | Đăng ký Đóng góp từ Lương (payroll_contribution_reg_id) | [Code] |
| Kiểu Đăng ký Đóng góp từ Lương | Payroll Contribution Register Type | `payroll_contribution_type_id` | Kiểu Đăng ký Đóng góp từ Lương | Lấy từ trường payroll_contribution_type_id của bảng hr_payroll_contribution_history | Kiểu Đăng ký Đóng góp từ Lương (payroll_contribution_type_id) | [Code] |
| Đóng góp bởi Nhân viên | Employee Contribution | `employee_contrib_reg_id` | Đóng góp bởi Nhân viên | L cả từ trường employee_contrib_reg_id của bảng hr_payroll_contribution_history | Đóng góp bởi Nhân viên (employee_contrib_reg_id) | [Code] |
| Công ty Đóng góp | Company Contribution | `company_contrib_reg_id` | [?] | [?] | [?] | [?] |
| Nhân viên | Employee | `employee_id` | [?] | [?] | [?] | [?] |
| Trạng thái | State | `state` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.
Số dư đầu kỳ: Không có.
Số dư cuối kỳ: Không có.

## 9. Ví dụ
Báo cáo này cung cấp thông tin chi tiết về các khoản đóng góp từ lương trong kỳ báo cáo. Người dùng có thể theo dõi sự phân bổ đóng góp giữa công ty và nhân viên dựa trên các loại đăng ký khác nhau.

Đường dẫn menu: Lương → Báo cáo → Phân tích đóng góp từ lương

#### Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Đến ngày | Date To | `date_to` | Ngày kết thúc của kỳ đóng góp từ lương | Lấy từ trường date_to của bảng hr_payroll_contribution_history. Nếu ngày date_to trùng với ngày d trong chuỗi ngày sinh ra, hệ thống giữ nguyên giá trị date_to. Nếu không trùng, hệ thống cộng thêm 1 ngày vào giá trị date_to. | Ngày kết thúc (date_to) | [Code] |
| Từ ngày | Date From | `date_from` | Ngày bắt đầu của kỳ đóng góp từ Lương | Lấy từ trường date_from của bảng hr_payroll_contribution_history. Nếu ngày date_from trùng với ngày d trong chuỗi ngày sinh ra, hệ thống giữ nguyên giá trị date_from. Nếu không trùng, hệ thống lấy giá trị ngày d. | Ngày bắt đầu (date_from) | [Code] |
| Đăng ký Đóng góp từ Lương | Payroll Contribution Register | `payroll_contribution_reg_id` | Đăng ký Đóng góp từ Lương | Lấy từ trường payroll_contribution_reg_id của bảng hr_payroll_contribution_history | Đăng ký Đóng góp từ Lương (payroll_contribution_reg_id) | [Code] |
| Kiểu Đăng ký Đóng góp từ Lương | Payroll Contribution Register Type | `payroll_contribution_type_id` | Kiểu Đăng ký Đóng góp từ Lương | Lấy từ trường payroll_contribution_type_id của bảng hr_payroll_contribution_history | Kiểu Đăng ký Đóng góp từ Lương (payroll_contribution_type_id) | [Code] |
| Đóng góp bởi Nhân viên | Employee Contribution | `employee_contrib_reg_id` | Đóng góp bởi Nhân viên | Lấy từ trường employee_contrib_reg_id của bảng hr_payroll_contribution_history | Đóng góp bởi Nhân viên (employee_contrib_reg_id) | [Code] |
| Công ty Đóng góp | Company Contribution | `company_contrib_reg_id` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Nhân viên | Employee | `employee_id` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Trạng thái | State | `state` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |

#### Ví dụ số liệu minh họa

Ví dụ số liệu minh họa cho báo cáo Phân tích Đóng góp từ Lương:

Dữ liệu gốc:
- Đăng ký 1: Loại A, Nhân viên đóng 500, Công ty đóng 1000.
- Đăng ký 2: Loại B, Nhân viên đóng 200, Công ty đóng 800.

Kết quả báo cáo:

| Đến ngày | Từ ngày | Đăng ký Đóng góp từ Lương | Kiểu Đăng ký Đóng góp từ Lương | Đóng góp bởi Nhân viên | Công ty Đóng góp |
|---|---|---|---|---|---|
| 31/12/2023 | 01/01/2023 | Đăng ký 1 | Loại A | 500 | 1000 |
| 31/12/2023 | 01/01/2023 | Đăng ký 2 | Loại B | 200 | 800 |

Kiểm tra phép tính:
500 (Đóng góp bởi Nhân viên) + 1000 (Công ty Đóng góp) = 1500 (Tổng đóng góp Đăng ký 1)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Lương → Báo cáo → Phân tích đóng góp từ lương | xb_hr_payroll.group_hr_payroll_user |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Đến ngày lấy từ đâu?
Lấy từ trường date_to của bảng hr_payroll_contribution_history. Nếu ngày date_to trùng với ngày d trong chuỗi ngày sinh ra, hệ thống giữ nguyên giá trị date_to. Nếu không trùng, hệ thống cộng thêm 1 ngày vào giá trị date_to. Nguồn: Ngày kết thúc. Xem mục 7.

#### Cột Từ ngày lấy từ đâu?
Lấy từ trường date_from của bảng hr_payroll_contribution_history. Nếu ngày date_from trùng với ngày d trong chuỗi ngày sinh ra, hệ thống giữ nguyên giá trị date_ thôngép với trường date_from của bảng hr_payroll_contribution_history. Nếu không trùng, hệ thống lấy giá trị ngày d. Nguồn: Ngày bắt đầu. Xem mục 7.

#### Cột Đăng ký Đóng góp từ Lương lấy từ đâu?
Lấy từ trường payroll_contribution_reg_id của bảng hr_payroll_contribution_history. Nguồn: Đăng ký Đóng góp từ Lương. Xem mục 7.

#### Cột Kiểu Đăng ký Đóng góp từ Lương lấy từ đâu?
Lấy từ trường payroll_contribution_type_id của bảng hr_payroll_contribution_history. Nguồn: Kiểu Đăng ký Đóng góp từ Lương. Xem mục 7.

#### Cột Đóng góp bởi Nhân viên lấy từ đâu?
L cả từ trường employee_contrib_reg_id của bảng hr_payroll_contribution_history. Nguồn: Đóng góp bởi Nhân viên. Xem mục 7.

#### Cần lưu ý gì khi dùng báo cáo này (HT-NS-128)?
Truy vấn SQL không có điều kiện lọc theo công ty. Dữ liệu báo cáo hiển thị sai lệch giữa các công ty trong cùng hệ thống. Xem mục 13.

#### Vì sao báo cáo không có dòng tổng riêng?
Hệ thống không thiết lập dòng tổng riêng cho báo cáo này.

#### Vì sao báo cáo không có số dư đầu kỳ và cuối kỳ?
Báo cáo không bao gồm các dòng số dư đầu kỳ và cuối kỳ.

## 13. Đánh giá hiện trạng
| Mã | Phát hiện | Ảnh hưởng | Mức | Mức tin cậy |
|---|---|---|---|---|
| HT-NS-128 | Truy vấn SQL không có điều kiện lọc theo công ty | Dữ liệu báo cáo hiển thị sai lệch giữa các công ty trong cùng hệ thống | Cao | [Code] |

## 14. Xem thêm
- [Menu: Nhân sự & Lương](../menus/nhan_su_luong.md)
