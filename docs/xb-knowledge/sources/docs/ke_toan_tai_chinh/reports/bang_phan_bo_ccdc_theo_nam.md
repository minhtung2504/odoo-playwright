---
title: Bảng phân bổ CCDC theo năm
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_cc1_account_reports:ccdc_yearly_allocation_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Bảng phân bổ CCDC theo năm

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.2.0.18, source đọc được 17.0.2.0.16; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng phân bổ CCDC theo năm được sử dụng để theo dõi và quản lý việc phân bổ tài sản cố định hàng năm theo từng phòng ban. Kế toán sử dụng báo cáo này để kiểm soát giá trị phân bổ và đảm bảo tính chính xác của dữ liệu tài sản trong kỳ. Dữ liệu báo cáo được lấy từ các tài sản có trạng thái hoạt động (mở, ghi sổ, bình thường, nhập kho) thuộc loại chi phí.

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
*   Dữ liệu được lấy từ các tài sản cố định thuộc loại chi phí (`category_id.type` là `expense`).
*   Hệ thống chỉ lấy các tài sản có trạng thái là `mở`, `đã ghi sổ`, `bình thường` hoặc `nhập kho`.
*   Dữ liệu được lọc theo công ty hiện tại của người dùng.
*   Hệ thống lọc theo khoảng ngày từ ngày bắt đầu đến ngày kết thúc (`date_to`) và chỉ lấy các tài sản có ngày ghi nhận trong khoảng này.
*   Dữ liệu được lọc theo danh mục tài sản và danh sách tài sản cụ thể nếu người dùng chọn trong bộ lọc.
*   Các tài sản không thuộc loại chi phí hoặc không nằm trong trạng thái cho phép sẽ bị loại bỏ khỏi báo cáo.
*   Nếu tài sản có trường loại (`type_id`), hệ thống mặc định lọc các tài sản không có loại (`type_id` là `False`).

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bảng phân bổ CCDC theo năm hiển thị dữ liệu tài sản cố định dựa trên năm tài chính được chọn.

#### Nhóm và thứ tự sắp xếp
Dữ liệu được nhóm theo đơn vị hành chính và sắp xếp theo thứ tự:
1. Nhóm đơn vị: Hệ thống nhóm các tài sản theo đơn vị quản lý.
2. Thứ tự sắp xếp: Các nhóm được sắp xếp theo thứ tự bảng chữ cái của tên đơn vị.
3. Thứ tự tài sản: Trong cùng một nhóm đơn vị, các tài sản được sắp xếp theo ngày và ID.

#### Cấu trúc dòng
Báo cáo hiển thị các cấp độ sau:
* Dòng tổng: Hiển thị tổng giá trị của các tài sản trong nhóm.
* Dòng đơn vị: Hiển thị tên đơn vị quản lý.
* Dòng chi tiết: Hiển thị thông tin chi tiết của từng tài sản.

Dòng tổng nằm ở cấp độ 2, các dòng đơn vị và chi tiết nằm ở cấp độ 3.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Stt | No. | `stt` | Số thứ tự của dòng báo cáo. | Tăng dần từ 1. | Số thứ tự (stt) | [Code] |
| Tên công cụ dụng cụ | Tool Name | `asset_name` | Tên của công cụ dụng cụ. | Lấy từ trường Tên công cụ dụng cụ (asset_name). | Tên công cụ dụng cụ (asset_name) | [Code] |
| Số lượng | Quantity | `quantity` | Số lượng của công cụ dụng cụ. | Lấy từ trường Số lượng (quantity). | Số lượng (quantity) | [Code] |
| Số thẻ CCDC | Tool Card No. | `card_number` | Số thẻ của công cụ dụng cụ. | Lấy từ trường Số thẻ CCDC (card_number). | Số thẻ CCDC (card_number) | [?] |
| Ngày đưa vào sử dụng | Date in Use | `date_in_use` | Ngày bắt đầu sử dụng tài sản. | Lấy từ trường date của tài sản. | Ngày đưa vào sử dụng (date) | [Code] |
| Giá trị | Original Value | `original_value` | Giá trị gốc của tài sản. | Lấy từ trường original_value của tài sản. | Giá trị (original_value) | [Code] |
| Tổng số tháng phân bổ | Total Allocation Months | `total_months` | Tổng thời gian phân bổ tài sản tính bằng tháng. | Tính toán dựa trên dữ liệu tài sản. | Tổng số tháng phân bổ (total_months) | [?] |
| Giá trị phân bổ 01 tháng | Monthly Allocation Value | `monthly_value` | Giá trị phân bổ hàng tháng của tài sản. | Tính toán dựa trên dữ liệu tài sản. | Giá trị phân bổ 01 tháng (monthly_value) | [?] |
| Số tháng phân bổ lũy kế đến cuối kỳ (Năm N-1) | Cumulative Months Prior Year | `cum_months_prior` | Số tháng phân bổ lũy kế đến cuối kỳ của năm trước. | Lấy từ trường dữ liệu của tài sản. | Số tháng phân bổ lũy kế đến cuối kỳ (cum_months_prior) [?] | [?] |
| Giá trị lũy kế đã phân bổ đến cuối kỳ | Cumulative Value Prior Year | `cum_value_prior` | Giá trị lũy kế đã phân bổ đến cuối kỳ của tài sản. | Lấy từ trường dữ liệu của tài sản. | Giá trị lũy kế đã phân bổ đến cuối kỳ (cum_value_prior) [?] | [?] |
| Giá trị phân bổ tháng 1 | Allocation Month 1 | `alloc_m01` | Giá trị phân bổ của tháng 1. | Lấy từ trường dữ liệu của tài sản. | Giá trị phân bổ tháng 1 (alloc_m01) [?] | [?] |
| Giá trị phân bổ tháng 2 | Allocation Month 2 | `alloc_m02` | Giá trị phân bổ của tháng 2. | Lấy từ trị trường dữ liệu của tài sản. | Giá trị phân bổ tháng 2 (alloc_m02) [?] | [?] |
| Giá trị phân bổ tháng 3 | Allocation Month 3 | `alloc_m03` | Giá trị phân bổ của tài sản cố định cho tháng 3. | Lấy từ trường giá trị phân bổ tháng 3 (alloc_m03) của tài sản. | Giá trị phân bổ tháng 3 (alloc_m03) | [Code] |
| Giá trị phân bổ tháng 4 | Allocation Month 4 | `alloc_m04` | Giá trị phân bổ của tài sản cố định cho tháng 4. | Lấy từ trường giá trị phân bổ tháng 4 (alloc_m04) của tài sản. | Giá trị phân bổ tháng 4 (alloc_m04) | [Code] |
| Giá trị phân bổ tháng 5 | Allocation Month 5 | `alloc_m05` | Giá trị phân bổ của tài sản cố định cho tháng 5. | Lấy từ trường giá trị phân bổ tháng 5 (alloc_m05) của tài sản. | Giá trị phân bổ tháng 5 (alloc_m05) | [Code] |
| Giá trị phân bổ tháng 6 | Allocation Month 6 | `alloc_m06` | Giá trị phân bổ của tài sản lình cho tháng 6. | Lấy từ trường giá trị phân bổ tháng 6 (alloc_m06) của tài sản. | Giá trị phân bổ tháng 6 (alloc_m06) | [Code] |
| Giá trị phân bổ tháng 7 | Allocation Month 7 | `alloc_m07` | Giá trị phân bổ của tài sản cố định cho tháng 7. | Lấy từ trường giá trị phân bổ tháng 7 (alloc_m07). | Giá trị phân bổ tháng 7 (alloc_m07) | [Code] |
| Giá trị phân bổ tháng 8 | Allocation Month 8 | `alloc_m08` | Giá trị phân bổ của tài sản cố định cho tháng 8. | Lấy từ trường giá trị phân bổ tháng 8 (alloc_m08). | Giá trị phân bổ tháng 8 (alloc_m08) | [Code] |
| Giá trị phân bổ tháng 9 | Allocation Month 9 | `alloc_m09` | Giá trị phân bổ của tài sản cố định cho tháng 9. | Lấy từ trường giá trị phân bổ tháng 9 (alloc_m09). | Giá trị phân bổ tháng 9 (alloc_m09) | [Code] |
| Giá trị phân bổ tháng 10 | Allocation Month 10 | `alloc_m10` | Giá trị phân bổ của tài sản cố định cho tháng 10. | Lấy từ trường giá trị phân bổ tháng 10 (alloc_m010). | Giá trị phân bổ tháng 10 (alloc_m10) | [Code] |
| Giá trị phân bổ tháng 11 | Allocation Month 11 | `alloc_m11` | Giá trị phân bổ của tài sản trong tháng 11. | Lấy từ trường giá trị phân bổ của tài sản. | Giá trị phân bổ tháng 11 (alloc_m11) | [Code] |
| Giá trị phân bổ tháng 12 | Allocation Month 12 | `alloc_m12` | Giá trị phân bổ của tài sản trong tháng 11. | Lấy từ trường giá trị phân bổ của sử dụng trong tháng 12. | Giá trị phân bổ tháng 12 (alloc_m12) | [Code] |
| Tổng giá trị phân bổ trong kỳ (năm) | Year Total Allocation | `year_total` | Tổng giá trị phân bổ của tài sản trong năm. | Tính tổng giá trị phân bổ của tài sản trong năm. | Tổng giá trị phân bổ trong kỳ (năm) (year_total) | [Code] |
| Giá trị còn lại đầu năm N | Remaining Value Year Start | `rem_value_year_start` | Giá trị còn lại của tài sản tại thời điểm đầu năm. | Lấy từ trường giá trị còn lại đầu năm. | Giá trị còn lại đầu năm N (rem_value_year_start) | [Code] |
| Số tháng phân bổ còn lại đến cuối năm | Remaining Months Year End | `rem_months_year_end` | Số tháng còn lại của tài sản cố định để phân bổ đến hết năm tài chính. | Lấy từ trường Số tháng phân bổ còn lại đến cuối năm (rem_months_year_end). | Số tháng phân bổ còn lại đến cuối năm (rem_months_year_end) | [Code] |
| Mã bộ phận | Department Code | `dept_code` | [?] | Lấy từ trường Mã bộ phận (dept_code). | Mã bộ phận (dept_ies_code) | [Code] |
| Mã vụ việc | Job Code | `job_code` | [?] | Lấy từ trường Mã vụ việc (job_code). | Mã vụ việc (job_code) | [?] |
| Mã phí | Expense Code | `expense_code` | [?] | Lấy từ trường Mã phí (expense_code). | Mã phí (expense_code) | [?] |
| TK phân bổ | Allocation Account | `alloc_account` | Số tài khoản dùng để ghi nhận phân bổ. | Lấy từ trường tài khoản phân bổ (alloc_account). | Số tài khoản phân bổ (alloc_account) | [Code] |
| Tài khoản chi phí | Expense Account | `expense_account` | Số tài khoản chi phí của tài sản. | Lấy từ trường tài khoản chi phí (expense_account). | Số tài khoản chi phí (expense_account) | [Code] |
| Ghi chú | Note | `note` | Nội dung ghi chú cho tài sản. | Lấy từ trường ghi chú (note). | Nội dung ghi chú (note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Dòng tổng được tính bằng tổng các giá trị của các dòng chi tiết thuộc cùng một nhóm bộ phận.
Công thức: `Tổng = Σ(Giá trị dòng chi tiết)`
Quy tắc ngày: Hệ thống lọc các tài sản có ngày lập trước hoặc bằng ngày chọn trên báo cáo (`date_to`).
Quy tắc làm tròn: Chưa xác định [?].

Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Stt | Tên công cụ dụng cụ | Số lượng | Số thẻ CCDC | Ngày đưa vào sử dụng | Giá trị | Tổng số tháng phân bổ | Giá trị phân bổ 01 tháng | Số tháng phân bổ lũy kế đến cuối kỳ (Năm N-1) | Giá trị lũy kế đã phân bổ đến cuối kỳ | Giá trị phân bổ tháng 1 | Giá trị phân bổ tháng 2 | Giá trị phân bổ tháng 3 | Giá trị phân bổ tháng 4 | Giá trị phân bổ tháng 5 | Giá trị phân bổ tháng 6 | Giá trị phân bổ tháng 7 | Giá trị phân bổ tháng 8 | Giá trị phân bổ tháng 9 | Giá trị phân bổ tháng 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Máy tính xách tay | 1 | CC001 | 01/01/2023 | 10,000,000 | 12 | 833,333 | 0 | 0 | 833,333 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | Bàn làm việc | 1 | CC002 | 01/01/2023 | 2,400,000 | 12 | 200,000 | 0 | 0 | 0 | 0 | 200,000 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | Ghế xoay | 2 | CC003 | 01/01/2023 | 4,000,000 | 10 | 400,000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Kiểm tra phép tính:
833,333 + 0 = 833,333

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
Lấy từ trường original_value của tài sản. Nguồn: Giá trị. Xem mục 7.

#### Cột Tổng số tháng phân bổ lấy từ đâu?
Tính toán dựa trên dữ liệu tài sản. Nguồn: Tổng số tháng phân bổ. Xem mục 7.

#### Cột Giá trị phân bổ 01 tháng lấy từ đâu?
Tính toán dựa trên dữ liệu tài sản. Nguồn: Giá trị phân bổ 01 tháng. Xem mục 7.

#### Cột Số tháng phân bổ lũy kế đến cuối kỳ (Năm N-1) lấy từ đâu?
Lấy từ trường dữ liệu của tài sản. Xem mục 7.

#### Vì sao báo cáo thiếu dòng tổng cho Số dư đầu kỳ và Số dư cuối kỳ?
Hệ thống không thiết lập dòng tổng riêng cho các dòng số dư này.

#### Vì sao số Tổng của các dòng chi tiết thuộc cùng một nhóm bộ phận được hiển thị khác nhau?
Hệ thống lọc các tài sản có ngày lập trước hoặc bằng ngày chọn trên báo cáo (date_to).

#### Vì sao báo cáo thiếu dòng tổng cho các dòng chi tiết?
Dòng tổng được tính bằng tổng các giá trị của các dòng chi tiết thuộc cùng một nhóm bộ phận.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
