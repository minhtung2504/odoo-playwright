---
title: Bảng phân bổ CCDC theo năm
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_cc1_account_reports:ccdc_yearly_allocation_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Bảng phân bổ CCDC theo năm

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng phân bổ CCDC theo năm dùng để theo dõi và quản lý việc phân bổ tài sản cố định hàng năm của doanh nghiệp. Bộ phận kế toán sử dụng báo cáo này để kiểm soát số dư và giá trị phân bổ của từng loại tài sản theo đơn vị hoặc phòng ban. Dữ liệu báo cáo được trích xuất từ các chứng từ tài sản cố định có trạng thái đang hoạt động và thuộc loại chi phí.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | không |
| Mở rộng tất cả | có |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các tài sản thuộc loại chi phí (expense) có trạng thái đang mở (open), đã ghi sổ (book), bình thường (normal) hoặc nhập kho (stock_in).
*   Hệ thống lọc các tài sản dựa trên ngày lập trước hoặc bằng với ngày chọn trong bộ lọc, thuộc các công ty đang đăng nhập.
*   Dữ liệu chỉ bao gồm các tài sản không có loại tài sản (type_id) nếu trường này tồn tại trên hệ thống.
*   Hệ thống lọc theo danh mục tài sản và danh sách tài sản cụ thể nếu người dùng chọn trong bộ lọc.
*   Các tài sản không thuộc loại chi phí hoặc có trạng thái không nằm trong danh sách cho phép sẽ bị loại bỏ khỏi báo cáo.
*   Dữ liệu được nhóm và sắp xếp theo phòng ban và mã phòng ban trước khi hiển thị.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng dòng tổng quát của toàn bộ tài sản cố định (TSCĐ) trong năm tài chính được chọn.

Báo cáo được chia thành các khối dựa trên đơn vị quản lý và loại tài sản. Các dòng dữ liệu được nhóm theo:
- Mã đơn vị
- Mã loại tài sản
- Tên loại tài sản

Thứ tự sắp xếp các nhóm dựa trên mã đơn vị và mã loại tài sản theo thứ tự bảng chữ cái.

Các dòng chi tiết hiển thị ở cấp độ 3, bao gồm thông tin về tài sản và giá trị phân bổ. Dòng tổng của từng nhóm đơn vị nằm ở cấp độ 2, hiển thị ngay sau khi nhóm đó kết thúc.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Stt | No. | `stt` | Số thứ tự của dòng dữ liệu. | Tăng dần từ 1 cho mỗi dòng dữ liệu. | Số thứ tự (stt) | [Code] |
| Tên công cụ dụng cụ | Tool Name | `asset_name` | Tên của công cụ dụng cụ. | Lấy từ trường Tên công cụ dụng cụ (asset_name). | Tên công cụ dụng cụ (asset_name) | [Code] |
| Số lượng | Quantity | `quantity` | Số lượng của công cụ dụng cụ. | Lấy từ trường Số lượng (quantity). | Số lượng (quantity) | [Code] |
| Số thẻ CCDC | Tool Card No. | `card_number` | Số thẻ của công cụ dụng cụ. | Lấy từ trường Số thẻ CCDC (card_number). | Số thẻ CCDC (card_number) | [Code] |
| Ngày đưa vào sử dụng | Date in Use | `date_in_use` | Ngày bắt đầu đưa vào sử dụng. | Lấy từ trường Ngày đưa vào sử dụng (date_in_use). | Ngày đưa vào sử dụng (date_in_use) | [Code] |
| Giá trị | Original Value | `original_value` | Giá trị ban đầu của tài sản. | Lấy từ trường Giá trị (original_value) của tài sản. | Giá trị của tài sản (original_value) | [Code] |
| Tổng số tháng phân bổ | Total Allocation Months | `total_months` | Tổng số tháng cần phân bổ. | Lấy từ trường Tổng số tháng phân bổ (total_months) của tài sản. | Tổng số tháng phân bổ (total_months) | [Code] |
| Giá trị phân bổ 01 tháng | Monthly Allocation Value | `monthly_value` | Giá trị phân bổ hàng tháng. | Tính bằng cách lấy Giá trị (original_value) chia cho Tổng số tháng phân bổ (total_months). | Giá trị phân bổ 01 tháng (monthly_value) | [Code] |
| Số tháng phân bổ lũy kế đến cuối kỳ (Năm N-1) | Cumulative Months Prior Year | `cum_months_prior` | Số tháng phân bổ lũy kế đến cuối kỳ của năm trước. | Lấy từ trường Số tháng phân bổ lũy kế đến cuối kỳ (Năm N-1) (cum_months_prior) của tài sản. | Số tháng phân bổ lũy kế đến cuối kỳ (Năm N-1) (cum_months_prior) | [Code] |
| Giá trị lũy kế đã phân bổ đến cuối kỳ | Cumulative Value Prior Year | `cum_value_prior` | Giá trị lũy kế đã phân bổ đến cuối kỳ của năm trước. | Lấy từ trường Giá trị lũy kế đã phân bổ đến cuối kỳ (cum_value_prior) của tài sản. | Giá trị lũy kế đã phân bổ đến cuối kỳ (cum_value_prior) | [Code] |
| Giá trị phân bổ tháng 1 | Allocation Month 1 | `alloc_m01` | Giá trị phân bổ tháng 1 | Lấy giá trị từ trường Giá trị phân bổ tháng 1 (alloc_m01) | Giá trị phân bổ tháng 1 (alloc_m01) | [Code] |
| Giá trị phân bổ tháng 2 | Allocation Month 2 | `alloc_m02` | Giá trị phân bổ tháng 2 | Lấy giá trị từ trường Giá trị phân bổ tháng 2 (alloc_m02) | Giá trị phân bổ tháng 2 (alloc_m02) | [Code] |
| Giá trị phân bổ tháng 3 | Allocation Month 3 | `alloc_m03` | Giá trị phân bổ tháng 3 | Lấy giá trị từ trường giá trị phân bổ tháng 3 (alloc_m03) | Giá trị phân bổ tháng 3 (alloc_m03) | [Code] |
| Giá trị phân bổ tháng 4 | Allocation Month 4 | `alloc_m04` | Giá trị phân bổ tháng 4 | Lấy giá trị từ trường Giá trị phân bổ tháng 4 (alloc_m04) | Giá trị phân bổ tháng 4 (alloc_m04) | [?] |
| Giá trị phân bổ tháng 5 | Allocation Month 5 | `alloc_m05` | Giá trị phân bổ tháng 5 | Lấy giá trị từ trường Giá trị phân bổ tháng 5 (alloc_m05) | Giá trị phân bổ tháng 5 (alloc_m05) | [Code] |
| Giá trị phân bổ tháng 6 | Allocation Month 6 | `alloc_m06` | Giá trị phân bổ tháng 6 | Lấy giá trị phân bổ từ dữ liệu tài sản. | Giá trị phân bổ tháng 6 (alloc_m06) | [Code] |
| Giá trị phân bổ tháng 7 | Allocation Month 7 | `alloc_m07` | Giá trị phân bổ tháng 7 | Lấy giá trị phân bổ từ dữ liệu tài sản. | Giá trị phân bổ tháng 7 (alloc_m07) | [Code] |
| Giá trị phân bổ tháng 8 | Allocation Month 8 | `alloc_m08` | Giá trị phân bổ tháng 8 | Lấy giá trị phân bổ từ dữ liệu tài sản. | Giá trị phân bổ tháng 8 (alloc_m08) | [Code] |
| Giá trị phân bổ tháng 9 | Allocation Month 9 | `alloc_m09` | Giá trị phân bổ tháng 9 | [?] | Giá trị phân bổ tháng 9 (alloc_m09) | [Code] |
| Giá trị phân bổ tháng 10 | Allocation Month 10 | `alloc_m10` | Giá trị phân bổ tháng 10 | Lấy giá trị phân bổ từ dữ liệu tài sản. | Giá trị phân bổ tháng 10 (alloc_m10) | [Code] |
| Giá trị phân bổ tháng 11 | Allocation Month 11 | `alloc_m11` | [?] | Lấy giá trị phân bổ của tháng 11 từ dữ liệu tài sản. | Giá trị phân bổ tháng 11 (alloc_m11) | [Code] |
| Giá trị phân bổ tháng 12 | Allocation Month 12 | `alloc_m12` | [?] | Lấy giá trị phân bổ của tháng 12 từ dữ liệu tài sản. | Giá trị phân bổ tháng 12 (alloc_m12) | [Code] |
| Tổng giá trị phân bổ trong kỳ (năm) | Year Total Allocation | `year_total` | [?] | [?] | Tổng giá trị phân bổ trong kỳ (năm) (year__total) | [Code] |
| Giá trị còn lại đầu năm N | Remaining Value Year Start | `rem_value_year_start` | [?] | Lấy giá trị còn lại của tài sản tại thời điểm bắt đầu đầu năm. | Giá trị còn lại đầu năm N (rem_value_year_start) | [Code] |
| Số tháng phân bổ còn lại đến cuối năm | Remaining Months Year End | `rem_months_year_end` | [?] | Tính số tháng phân bổ còn lại cho đến thời điểm cuối năm. | Số tháng phân bổ còn lại đến cuối năm (rem_months_year_end) | [Code] |
| Mã bộ phận | Department Code | `dept_code` | Mã bộ phận | Lấy từ trường Mã bộ phận (dept_code) | Mã bộ phận (dept_code) | [Code] |
| Mã vụ việc | Job Code | `job_code` | Mã vụ việc | Lấy từ trường Mã vụ việc (job_code) | Mã vụ việc (job_code) | [Code] |
| Mã phí | Expense Code | `expense_code` | Mã phí | Lấy từ trường Mã phí (expense_code) | Mã phí (expense_code) | [Code] |
| TK phân bổ | Allocation Account | `alloc_account` | TK phân bổ | Lấy từ trường TK phân bổ (alloc_account) | TK phân bổ (alloc_account) | [Code] |
| Tài khoản chi phí | Expense Account | `expense_account` | Tài khoản chi phí | Lấy từ trường Tài khoản chi phí (expense_account) | Tài khoản chi phí (expense_account) | [Code] |
| Ghi chú | Note | `note` | [?] | Lấy từ trường Ghi chú (note) của tài sản. | Ghi chú (note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Hệ thống tính toán dòng tổng dựa trên tổng các giá trị chi tiết của tài sản trong năm tài chính được chọn.
Công thức: `Tổng = Tổng (Giá trị chi tiết)`
Quy tắc ngày: Dữ liệu được lọc theo ngày nhỏ hơn hoặc bằng ngày hiện tại (`date_to`) và thuộc các trạng thái `open`, `book`, `normal`, `stock_in`.
Quy tắc làm tròn: Chưa xác định [?].

Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
Dữ liệu gốc (số liệu minh họa):
*   Tên công cụ dụng cụ: Máy tính xách tay
*   Số lượng: 1
*   Số thẻ CCDC: CCDC-001
*   Ngày đưa vào sử dụng: 01/01/2023
*   Giá trị: 12,000,000
*   Tổng số tháng phân bổ: 12
*   Số tháng phân bổ lũy kế đến cuối kỳ (Năm N-1): 0
*   Giá trị lũy kế đã phân bổ đến cuối kỳ: 0
*   Giá trị phân bổ tháng 1: 1,000,000
*   Giá trị phân bổ tháng 2: 1,000,000
*   Giá trị phân bổ tháng 3: 1,000,000
*   Giá trị phân bổ tháng 4: 1,000,000
*   Giá trị phân bổ tháng 5: 1,000,000
*   Giá trị phân bổ tháng 6: 1,000,000
*   Giá trị phân bổ tháng 7: 1,000,000
*   Giá trị phân bổ tháng 8: 1,000,000
*   Giá trị phân bổ tháng 9: 1,000,000
*   Giá trị phân bổ tháng 10: 1,000,000

Bảng kết quả (số liệu minh họa):

| Stt | Tên công cụ dụng cụ | Số lượng | Số thẻ CCDC | Ngày đưa vào sử dụng | Giá trị | Tổng số tháng phân bổ | Giá trị phân bổ 01 tháng | Giá trị phân bổ tháng 1 | Giá trị phân bổ tháng 2 | Giá trị phân bổ tháng 3 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Máy tính xách tay | 1 | CCDC-001 | 01/01/2023 | 12,000,000 | 12 | 1,000,000 | 1,000,000 | 1,000,000 |

Kiểm tra phép tính:
Giá trị (12,000,000) / Tổng số tháng phân bổ (12) = Giá trị phân bổ 01 tháng (1,000,000)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Số lượng lấy từ đâu?
Lấy từ trường Số lượng (quantity). Nguồn: Số lượng (quantity). Xem mục 7.

#### Cột Giá trị lấy từ đâu?
Lấy từ trường Giá trị (original_value) của tài sản. Nguồn: Giá trị của tài sản. Xem mục 7.

#### Cột Tổng số tháng phân bổ lấy từ đâu?
Lấy từ trường Tổng số tháng phân bổ (total_months) của tài sản. Nguồn: Tổng số tháng phân bổ. Xem mục 7.

#### Cột Giá trị phân bổ 01 tháng lấy từ đâu?
Tính bằng cách lấy Giá trị (original_value) chia cho Tổng số tháng phân bổ (total_months). Nguồn: Giá trị phân bổ 01 tháng. Xem mục 7.

#### Cột Số tháng phân bổ lũy kế đến cuối kỳ (Năm N-1) lấy từ đâu?
Lấy từ trường Số tháng phân bổ lũy kế đến cuối kỳ (Năm N-1) (cum_months_prior) của tài sản. Nguồn: Số tháng phân bổ lũy kế đến cuối kỳ (Năm N-1). Xem mục 7.

#### Vì sao báo cáo thiếu dòng?
Báo cáo lọc dữ liệu theo ngày nhỏ hơn hoặc bằng ngày hiện tại và thuộc các trạng thái open, book, normal, stock_in.

#### Vì sao số tổng khác nhau?
Dòng tổng được tính toán dựa trên tổng các giá trị chi tiết của tài sản trong năm tài chính được chọn.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
