---
title: Budget Report
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_budget:budget.report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Budget Report

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo phân tích → Budget Report.
- Ai mở được: Hiển thị tính năng kế toán - Chỉ đọc.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Ngân sách (Budget Report) được sử dụng để theo dõi và phân tích tình hình thực hiện ngân sách của đơn vị. Bộ phận kế toán và quản lý dự án sử dụng báo cáo này để so sánh số liệu thực tế với kế hoạch đã phê duyệt. Dữ liệu báo cáo được tổng hợp từ các dòng bút toán, các dòng ngân sách và các dòng đơn hàng mua sắm.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo phân tích → Budget Report | Hiển thị tính năng kế toán - Chỉ đọc |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích và hỗ trợ xem dưới các kiểu xem đồ thị, bảng xoay và dạng cây. Hệ thống cho phép xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Dữ liệu báo cáo

Báo cáo lấy dữ liệu từ các loại chứng từ và dòng nghiệp vụ sau:
*   Dòng ngân sách: Lấy từ các bản kế hoạch ngân sách hiện có trong hệ thống.
*   Dòng phân tích: Lấy từ các dòng phân tích kế toán.
*   Dòng đơn mua hàng: Lấy từ các dòng đơn mua hàng.
*   Điều kiện lọc: Hệ thống lấy dữ liệu dựa trên các kế hoạch ngân sách hiện có [?].
*   Dòng bị loại: Chưa xác định [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Budget Report hiển thị dữ liệu từ các nguồn khác nhau bao gồm dòng ngân sách, dòng phân tích và dòng đơn hàng mua sắm.

Báo cáo được chia thành các khối dữ liệu dựa trên loại kế hoạch:
*   Kế hoạch dự án: Dữ liệu từ các kế hoạch thuộc loại dự án.
*   Các kế hoạch khác: Dữ liệu từ các loại kế hoạch còn lại.

Các dòng dữ liệu được sắp xếp theo thứ tự:
1. Dòng ngân sách
2. Dòng phân tích
3. Dòng đơn hàng mua sắm

Các dòng tổng được hiển thị tại vị trí cuối cùng của mỗi nhóm dữ liệu.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Account Id | Account Id | `account_id` | Mã định danh của tài khoản kế toán. | Lấy từ trường account_id. | Mã định danh của tài khoản (account__id) | [Code] |
| Tài khoản KT quản trị | Analytic Account | `auto_account_id` | [?] | [?] | [?] | [?] |
| Date | Date | `date` | [?] | [?] | [?] | [?] |
| Model | Model | `res_model` | [?] | [?] | [?] | [?] |
| Description | Description | `description` | Mô tả nội dung của dòng ngân sách. | Lấy từ trường description (account.move.line). | Mô tả (description) | [Code] |
| Company Id | Company Id | `company_id` | Mã định danh công ty. | Lấy từ trường company_id (account.move.line). | Mã công ty (company_id) | [Code] |
| User Id | User Id | `user_id` | Mã định danh người dùng. | Lấy từ trường user_id (account.move.line). | Mã người dùng (user_id) | [Code] |
| Type | Type | `line_type` | Loại dòng ngân sách. | Lấy từ trường line_type (account.move.line). | Loại (line_type) | [Code] |
| Ngân sách | Budget | `budget` | Số tiền ngân sách được phê duyệt. | Lấy từ trường budget (account.move.line.budget). | Số của bút toán (account.move.line.budget) | [Code] |
| Committed | Committed | `committed` | Số tiền đã cam kết. | Lấy từ trường committed (account.move.line.committed). | Số của bút toán (account.move.line.committed) | [Code] |
| Achieved | Achieved | `achieved` | Số tiền đã đạt được. | Lấy từ trường achieved (amount.analytic.line.achieved). | Số của bút toán (account.analytic.line.achieved) | [Code] |
| Budget Analytic Id | Budget Analytic Id | `budget_analytic_id` | Định danh của kế hoạch ngân sách. | Lấy từ trường budget_analytic_id (account.move.line.budget_analytic_id). | Số của bút toán (account.move.line.budget_analytic_id) | [Code] |
| Budget Line Id | Budget Line Id | `budget_line_id` | Định danh dòng ngân sách. | Lấy từ trường budget_line_id trên model crossovered.budget.line. | Định danh dòng ngân sách (budget_line_id) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Mức tin cậy: [Code]

### Budget Report

Báo cáo ngân sách cung cấp cái nhìn tổng thể về việc phân bổ và sử dụng ngân sách dựa trên các tài khoản kế toán và kế hoạch ngân sách cụ thể.

#### Cấu trúc báo cáo

Báo cáo hiển thị các thông tin chi tiết về dòng ngân sách bao gồm mã định danh tài khoản, loại dòng, số tiền ngân sách được phê duyệt, số tiền đã cam kết và số tiền thực tế đạt được.



#### Ví dụ số liệu minh họa

Bảng sau hiển thị ví dụ số liệu minh họa cho báo cáo ngân sách với các dòng dữ liệu giả định.

| Account Id | Tài khoản KT quản trị | Date | Model | Description | Company Id | User Id | Type | Ngân sách | Committed | Achieved | Budget Analytic Id | Budget Line Id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ACC001 | - | 2023-10-01 | - | Văn phòng phẩm | CO01 | US01 | 1 | 1000 | 200 | 100 | ID001 | BL001 |
| ACC002 | - | 2023-10-01 | - | Tiếp khách | CO01 | US01 | 1 | 500 | 100 | 50 | ID002 | BL002 |
| ACC003 | - | 2023-10-01 | - | Đào tạo | CO01 | US01 | 1 | 2000 | 0 | 0 | ID003 | BL003 |

Kiểm tra phép tính: 1000 + 500 + 2000 = 3500

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo phân tích → Budget Report | Hiển thị tính năng kế toán - Chỉ đọc |

## 12. Hỏi đáp
#### Cột Ngân sách lấy từ đâu?
Lấy từ trường budget (account.move.line.budget). Nguồn: Số của bút toán. Xem mục 7.

#### Cột Committed lấy từ đâu?
Lấy từ trường committed (account.move.line.committed). Nguồn: Số của bút toán. Xem mục 7.

#### Cột Achieved lấy từ đâu?
Lấy từ trường achieved (amount.analytic.line.achieved). Nguồn: Số của bút toán. Xem mục 7.

#### Cột Account Id lấy từ đâu?
Lấy từ trường account_id. Nguồn: Mã định danh của tài khoản. Xem mục 7.

#### Cột Description lấy từ đâu?
Lấy từ trường description (account.move.line). Nguồn: Mô tả (description). Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng. Người dùng sử dụng bộ lọc và nhóm theo các trường ở mục 7 để phân tích dữ liệu.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo mở dạng phân tích, không có màn hình chọn điều kiện riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
