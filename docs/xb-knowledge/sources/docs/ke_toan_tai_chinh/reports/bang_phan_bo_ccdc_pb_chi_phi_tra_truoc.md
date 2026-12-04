---
title: Bảng phân bổ CCDC/ PB chi phí trả trước
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb_account_reports_tt200:ccdc_allocation_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Bảng phân bổ CCDC/ PB chi phí trả trước

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Bảng phân bổ CCDC/ PB chi phí trả trước.
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng phân bổ CCDC/ PB chi phí trả trước được sử dụng để theo dõi và quản lý việc phân bổ giá trị của công cụ dụng cụ (CCDC) hoặc chi phí trả trước trong kỳ kế toán. Nhân viên kế toán sử dụng báo cáo này để kiểm tra số liệu phân bổ định kỳ dựa trên dữ liệu từ các tài sản và danh mục tài sản đã được thiết lập trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Bảng phân bổ CCDC/ PB chi phí trả trước | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | không |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các tài sản thuộc loại chi phí (category_id.type = 'expense') thuộc các công ty đang đăng nhập.
*   Hệ thống chỉ lấy các tài sản có trạng thái không phải là Dự thảo và Đã hủy.
*   Dữ liệu được lọc trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc của kỳ báo cáo (date <= date_to).
*   Nếu người dùng chọn loại tài sản, hệ thống sẽ lọc theo loại tài sản tương ứng.
*   Nếu người dùng chọn danh mục tài sản, hệ thống sẽ lọc theo danh mục tài sản được chọn.
*   Nếu người dùng chọn danh sách tài sản cụ thể, hệ thống sẽ lọc theo các ID tài sản đó.
*   Các tài sản không nằm trong kỳ phân bổ (không còn đang trong quá trình phân bổ trong khoảng thời gian báo cáo) sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các tài sản cố định (CCDC) đang trong quá trình phân bổ trong khoảng thời gian được chọn.

Báo cáo được chia thành các nhóm thông tin chính:
*   Thông tin định danh: Tên tài sản, Mã tài sản, Tài khoản tài sản.
*   Thông tin phân bổ: Ngày bắt đầu phân bổ, Đơn vị tính, Số lượng.

Thứ tự sắp xếp mặc định của báo cáo là theo Ngày và ID của tài sản.

Dòng tổng không được hiển thị trong báo cáo này.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên công cụ dụng cụ | Tool Name | `name` | Tên của công cụ dụng cụ. | Lấy từ trường tên của tài sản. | Tên của tài sản (name) | [Code] |
| Mã công cụ | Tool Code | `code` | Mã định danh của công cụ dụng cụ. | Lấy từ trường mã của tài sản. | Mã của tài sản (code) | [Code] |
| Tài khoản | Account | `asset_account` | Tài khoản kế toán của loại tài sản. | Lấy từ tài khoản tài sản của loại tài sản nếu có. | Tên hiển thị của tài khoản tài sản thuộc loại tài sản (asset_account) | [Code] |
| Ngày tính phân bổ | Allocation Start Date | `allocation_date` | Ngày bắt đầu tính phân bổ. | Lấy từ trường ngày bắt đầu phương pháp nếu có, nếu không có thì lấy từ ngày của tài sản. | Ngày bắt đầu phương pháp hoặc ngày của tài sản (allocation_date) | [Code] |
| ĐVT | Unit of Measure | `uom_name` | Đơn vị tính của tài sản. | Để trống. | Đơn vị tính (uom_name) | [Code] |
| Số lượng | Quantity | `quantity` | Số lượng của tài sản. | Lấy từ tổng số lượng của các dòng bút toán gốc. Nếu không có dữ liệu thì lấy giá trị 1.0. | Số lượng (quantity) | [Code] |
| Giá trị CCDC | Original Value | `original_value` | [?] | Chưa xác định [?] | Giá trị CCDC (original_value) | [?] |
| Số kỳ phân bổ | Total Allocation Periods | `number_of_periods` | [?] | [?] | [?] | [?] |
| Số kỳ phân bổ lũy kế đến cuối kỳ trước | Cumulative Allocation Periods Before Period | `periods_before` | Số kỳ phân bổ tích lũy từ thời điểm bắt đầu đến trước kỳ báo cáo. | Lấy từ trường periods_before của đối tượng. | Số kỳ phân bổ lũy kế đến cuối kỳ trước (periods_before) | [Code] |
| Lũy kế phân bổ đến cuối kỳ trước | Cumulative Allocated Value Before Period | `accumulated_before` | Giá trị phân bổ tích lũy từ thời điểm bắt đầu đến trước kỳ báo cáo. | Lấy từ trường accumulated_before của đối tượng. | Lũy kế phân bổ đến cuối kỳ trước (accumulated_before) | [Code] |
| Số kỳ phân bổ trong kỳ | Current Period Allocation Periods | `periods_in_period` | Số kỳ phân bổ thuộc về kỳ báo cáo hiện tại. | Lấy từ trường periods_in_period của đối tượng. | Số kỳ phân bổ trong kỳ (periods_in_period) | [Code] |
| Giá trị phân bổ trong kỳ | Current Period Allocation | `allocation_in_period` | Giá trị phân bổ thuộc về kỳ báo cáo hiện tại. | Lấy từ trường allocation_in_period của đối tượng. | Giá trị phân bổ trong kỳ (allocation_in_period) | [Code] |
| Tổng giá trị đã phân bổ | Total Allocated Value | `total_allocated` | Tổng giá trị đã phân bổ của tài sản. | Lấy từ trường tổng giá trị đã phân bổ của tài sản. | Tổng giá trị đã phân bổ (total_allocated) | [Code] |
| Số kỳ phân bổ còn lại | Remaining Allocation Periods | `remaining_periods` | Số kỳ phân bổ còn lại của tài sản. | Lấy từ trường số kỳ phân bổ còn lại của tài sản. | Số kỳ phân bổ còn lại (remaining_periods) | [Code] |
| Giá trị còn lại | Remaining Value | `remaining_value` | Giá trị còn lại của tài sản. | Lấy từ trường giá trị còn lại của tài sản. | Giá trị còn lại (remaining_value) | [Code] |
| Mã vụ việc | Job Code | `analytic_case` | Mã vụ việc của tài sản. | Lấy từ trường mã vụ việc của tài sản. | Mã vụ việc (analytic_case) | [Code] |
| Mã bộ phận | Department Code | `department` | Mã bộ phận quản lý tài sản. | Lấy từ trường Mã bộ phận (department) của tài sản. | Mã bộ phận (department) | [Code] |
| Ghi chú | Note | `note` | Nội dung ghi chú cho tài sản. | Lấy từ trường Ghi chú (note) của tài sản. | Ghi chú (note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Truy cập vào menu Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Bảng phân bổ CCDC/ PB chi phí trả trước.

#### Các bộ lọc
Hệ thống cung cấp các bộ lọc để giới hạn dữ liệu hiển thị:
- Đầu kỳ: Xác định thời điểm bắt đầu lấy dữ liệu phân bổ.
- Dòng phát sinh: Lọc các dòng có biến động trong khoảng thời gian chọn.
- Dòng tổng: Hiển thị tổng hợp dữ liệu theo các tiêu chí nhóm.
- Cuối kỳ: Xác định thời điểm kết thúc dữ liệu hiển thị.
- Cột hiển thị: Lựa chọn các cột thông tin cần xem trên báo cáo.

#### So sánh các hình thức xuất báo cáo
- Xem trực tiếp trên màn hình: Hiển thị đầy đủ các cột và hàng dựa trên cấu hình hiển thị của người dùng.
- In PDF: Định dạng chuẩn để in ấn, giữ nguyên các cột và hàng theo cấu trúc báo cáo.
- Xuất Excel: Xuất dữ liệu ra file Excel để xử lý thêm. Các cột và hàng giữ nguyên như trên màn hình nhưng định dạng số và ngày tháng tuân theo quy chuẩn Excel.

#### Ví dụ số liệu minh họa
Bảng sau mô tả cách tính toán các giá trị trong báo cáo dựa trên một bộ dữ liệu giả định.

| Tên công cụ dụng cụ | Mã công cụ | Tài khoản | Ngày tính phân bổ | ĐVT | Số lượng | Giá trị CCDC | Số kỳ phân bổ | Số kỳ phân bổ lũy kế đến cuối kỳ trước | Lũy kế phân bổ đến cuối kỳ trước | Số kỳ phân bổ trong kỳ | Giá trị phân bổ trong kỳ | Tổng giá trị đã phân bổ | Số kỳ phân bổ còn lại | Giá trị còn lại | Mã vụ việc | Mã bộ phận | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Máy in A | MC001 | 111 | 01/01/2023 | Cái | 1.0 | 10,000,000 | 10 | 2 | 2,000,000 | 1 | 1,000,000 | 3,000,000 | 8 | 8,000,000 | JV01 | DEP01 | Mới nhập |
| Bàn làm việc | BV002 | 111 | 01/01/2023 | Cái | 1.0 | 5,000,000 | 5 | 1 | 1,000,000 | 1 | 1,000,000 | 2,000,000 | 4 | 4,000,000 | JV01 | DEP01 | Đã sử dụng |
| Ghế xoay | GX003 | 111 | 01/01/2023 | Cái | 1.0 | 2,000,000 | 2 | 0 | 0 | 1 | 1,000,000 | 1,000,000 | 1 | 1,000,000 | JV02 | DEP02 | Mới |

Phép tính kiểm tra:
2,000,000 (Lũy kế phân bổ đến cuối kỳ trước) + 1,000,000 (Giá trị phân bổ trong kỳ) = 3,000,000 (Tổng giá trị đã phân bổ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Bảng phân bổ CCDC/ PB chi phí trả trước | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số lượng lấy từ đâu?
Lấy từ tổng số lượng của các dòng bút toán gốc. Nếu không có dữ liệu thì lấy giá trị 1.0. Nguồn: Số lượng (quantity). Xem mục 7.

#### Cột Số kỳ phân bổ lũy kế đến cuối kỳ trước lấy từ đâu?
Lấy từ trường periods_before của đối tượng. Nguồn: Số kỳ phân bổ lũy kế đến cuối kỳ trước. Xem mục 7.

#### Cột Lũy kế phân bổ đến cuối kỳ trước lấy từ đâu?
Lấy từ trường accumulated_before của đối tượng. Nguồn: Lũy kế phân bổ đến cuối kỳ trước. Xem mục 7.

#### Cột Số kỳ phân bổ trong kỳ lấy từ đâu?
Lấy từ trường periods_in_period của đối tượng. Nguồn: Số kỳ phân bổ trong kỳ. Xem mục 7.

#### Cột Giá trị phân bổ trong kỳ lấy từ đâu?
Lấy từ trường allocation_in_period của đối tượng. Nguồn: Giá trị phân bổ trong kỳ. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng?
Báo cáo không có dòng tổng riêng.

#### Vì sao báo cáo thiếu dòng số dư?
Bản thiết kế không có dòng số dư.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
