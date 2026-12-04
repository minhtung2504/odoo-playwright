---
title: Budget Report
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: xb_account_budget:budget.report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Budget Report

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo phân tích → Budget Report.
- Ai mở được: Hiển thị tính năng kế toán - Chỉ đọc.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Budget Report dùng để theo dõi và phân tích việc thực hiện ngân sách của doanh nghiệp. Bộ phận kế toán và quản lý dự án sử dụng báo cáo này để so sánh số liệu thực tế với kế hoạch đã phê duyệt. Dữ liệu báo cáo được tổng hợp từ các bút toán phân tích, các dòng phân tích và các dòng đơn hàng mua hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo phân tích → Budget Report | Hiển thị tính năng kế toán - Chỉ đọc |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng bảng phân tích (SQL view) và hỗ trợ xem dưới các kiểu xem khác nhau bao gồm đồ thị, bảng xoay và dạng cây. Người dùng có thể xem trực tiếp trên màn hình và xuất báo cáo ra định dạng PDF hoặc Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Mức tin cậy: [Code]

### Dữ liệu nào được đưa vào

*   Dữ liệu được lấy từ các loại chứng từ: bút toán kế toán (`account.move.line`), dòng ngân sách (`crossovered.budget.line`), dòng phân tích (`account.analytic.line`), đơn mua hàng (`purchase.order`) và dòng đơn mua hàng (`purchase.order.line`).
*   Hệ thống lấy dữ liệu từ tất cả các kế hoạch phân tích (`account.analytic.plan`) bao gồm kế hoạch dự án và các loại kế hoạch khác.
*   Dữ liệu được gộp từ các nguồn trên bằng phép toán hợp (`UNION ALL`).
*   Các điều kiện lọc và loại trừ dòng chưa xác định [?].

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị dữ liệu từ các nguồn khác nhau bao gồm dòng ngân sách, dòng phân tích và dòng đơn hàng mua. Dữ liệu được gộp chung và hiển thị trong một bảng duy nhất.

Báo cáo chia thành các nhóm dựa trên loại kế hoạch và loại dòng dữ liệu. Các dòng dữ liệu được sắp xếp theo thứ tự:
1. Dòng ngân sách
2. Dòng phân tích
3. Dòng đơn hàng mua

Các dòng tổng được hiển thị tại vị trí chưa xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Account Id | Account Id | `account_id` | Mã định danh của tài khoản kế toán. | Lấy từ trường Tài khoản (account_id). | Số của tài khoản (account_id) | [Code] |
| Tài khoản KT quản trị | Analytic Account | `auto_account_id` | Tài khoản kế toán quản trị. | [?] | Số của tài khoản quản trị (auto_account_id) | [Code] |
| Date | Date | `date` | Ngày của bút toán. | Lấy từ trường Ngày (date). | [?] | [Code] |
| Model | Model | `res_model` | Mô mình của bút toán. | [?] | Mô hình của bút toán (res_model) | [Code] |
| Description | Description | `description` | Mô tả của bút toán. | [?] | Mô tả bịa | [?] |
| Company Id | Company Id | `company_id` | Công ty quản lý ngân sách | Lấy từ trường Công ty (company_id) | Mã công ty (company_id) | [Code] |
| User Id | User Id | `user_id` | [?] | [?] | [?] | [?] |
| Type | Type | `line_type` | [?] | [?] | [?] | [?] |
| Ngân sách | Budget | `budget` | [?] | [?] | [?] | [?] |
| Committed | Committed | `committed` | [?] | [?] | [?] | [?] |
| Achieved | Achieved | `achieved` | Số lượng thực tế đạt được | Lấy từ trường achieved (float) | Số lượng thực tế đạt được (achieved) | [Code] |
| Budget Analytic Id | Budget Analytic Id | `budget_analytic_id` | [?] | [?] | [?] | [?] |
| Budget Line Id | Budget Line Id | `budget_line_id` | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Account Id | Account Id | `account_id` | Mã định danh của tài khoản kế toán. | Lấy từ trường Tài khoản (account_id). | Số của tài khoản (account_id) | [Code] |
| Tài khoản KT quản trị | Analytic Account | `auto_account_id` | Tài khoản kế toán quản trị. | Chưa xác định [?] | Số của tài khoản quản trị (auto_account_id) | [Code] |
| Date | Date | `date` | Ngày của bút toán. | Lấy từ trường Ngày (date). | Chưa xác định [?] | [Code] |
| Model | Model | `res_model` | Mô mình của bút toán. | Chưa xác định [?] | Chưa xác định [?] | [Code] |
| Description | Description | `description` | Mô tả của bút toán. | Chưa xác định [?] | Mô tả bịa [?] | [?] |
| Company Id | Company Id | `company_id` | Công ty quản lý ngân sách | Lấy từ trường Công ty (company_id) | Mã công ty (company_id) | [Code] |
| User Id | User Id | `user_id` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Type | Type | `line_type` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Ngân sách | Budget | `budget` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Committed | Committed | `committed` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Achieved | Achieved | `achieved` | Số lượng thực tế đạt được | Lấy từ trường achieved (float) | Số lượng thực tế đạt được (achieved) | [Code] |
| Budget Analytic Id | Budget Analytic Id | `budget_analytic_id` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Budget Line Id | Budget Line Id | `budget_line_id` | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] | [?] |

| Account Id | Tài khoản KT quản trị | Date | Model | Description | Company Id | User Id | Type | Ngân sách | Committed | Achieved | Budget Analytic Id | Budget Line Id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ACC001 | ANA01 | 01/01/2024 | Budget | Mua sắm thiết bị | CO01 | USER01 | Fixed | 1000 | 500 | 500 | ANA_01 | BL_01 |
| ACC002 | ANA01 | 02/01/2024 | Budget | Thuê văn phòng | CO01 | USER01 | Variable | 2000 | 1000 | 1000 | ANA_02 | BL_02 |
| ACC003 | ANA02 | 03/01/2024 | Budget | Chi phí tiếp thị | CO01 | USER01 | Variable | 5000 | 2000 | 2000 | ANA_03 | BL_03 |

Kiểm tra phép tính:
1000 (Ngân sách) - 500 (Committed) = 500 (Achieved) (Số liệu minh họa)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo phân tích → Budget Report | Hiển thị tính năng kế toán - Chỉ đọc |

## 12. Hỏi đáp
#### Cột Achieved lấy từ đâu?
Lấy từ trường achieved (float). Nguồn: Số lượng thực tế đạt được (achieved). Xem mục 7.

#### Cột Account Id lấy từ đâu?
Lấy từ trường Tài khoản (account_id). Nguồn: Số của tài khoản. Xem mục 7.

#### Cột Date lấy từ đâu?
Lấy từ trường Ngày (date). Xem mục 7.

#### Cột Company Id lấy từ đâu?
Lấy từ trường Công ty (company_id). Nguồn: Mã công ty. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng. Người dùng sử dụng bộ lọc và nhóm theo các trường ở mục 7 để phân tích dữ liệu.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo mở dạng phân tích, sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7 để thay thế cho việc hiển thị dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng lình tổng riêng. Người dùng sử dụng bộ lọc và tạo nhóm theo các trường ở mục 7 để phân tích dữ liệu.

#### Vì sao báo cáo thiếu lình tổng?
Bập cáo không có dòng tổng riêng. Người dùng sử dụng bộ lọc và tạo nhóm các trường ở mục 7 để phân tích dữ liệu.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
