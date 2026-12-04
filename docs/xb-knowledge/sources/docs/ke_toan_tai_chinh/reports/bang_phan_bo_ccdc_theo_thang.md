---
title: Bảng phân bổ CCDC theo tháng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_cc1_account_reports:ccdc_monthly_allocation_report
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Bảng phân bổ CCDC theo tháng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.2.0.18, source đọc được 17.0.2.0.16; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng phân bổ CCDC theo tháng được sử dụng để theo dõi và quản lý việc phân bổ chi phí công cụ dụng cụ hàng tháng của doanh nghiệp. Kế toán sử dụng báo cáo này để kiểm soát số liệu phân bổ dựa trên dữ liệu từ các tài sản thuộc loại chi phí trong hệ thống.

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
*   Dữ liệu được lọc theo ngày lập trước hoặc bằng ngày chọn trên hệ thống.
*   Dữ liệu được lọc theo loại tài sản và danh sách tài sản cụ thể nếu người dùng chọn trong bộ lọc.
*   Các tài sản không thuộc loại chi phí hoặc không nằm trong các trạng thái cho phép sẽ bị loại bỏ khỏi báo cáo.
*   Nếu tài sản có trường loại (`type_id`), hệ thống chỉ lấy các tài sản không có loại (`type_id` là `False`).

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách tài sản cố định dựa trên các điều kiện lọc về năm tài chính, tháng và loại tài sản. Dữ liệu được nhóm và sắp xếp theo đơn vị phòng ban.

Báo cáo chia thành các nhóm dựa trên đơn vị phòng ban. Thứ tự sắp xếp ưu tiên theo tên phòng ban (không phân biệt chữ hoa chữ thường), sau đó đến mã định danh của nhóm.

Dòng tổng được hiển thị ở cuối mỗi nhóm phòng ban.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Stt | No. | `stt` | Số thứ tự của dòng dữ liệu. | Tăng dần từ 1. | Số thứ tự (stt) | [Code] |
| Tên công cụ dụng cụ | Tool Name | `asset_name` | Tên của công cụ dụng cụ. | Lấy từ trường Tên công cụ dụng cụ (asset_name). | Tên công cụ dụng cụ (asset_name) | [Code] |
| Ngày hóa đơn | Invoice Date | `invoice_date` | Ngày của hóa đơn. | Lấy từ trường Ngày hóa đơn (invoice_date). | Ngày hóa đơn (invoice_date) | [Code] |
| Số hóa đơn | Invoice Number | `invoice_number` | Số của hóa đơn. | Lấy từ trường Số hóa đơn (invoice_number) | Số hóa đơn (invoice_number) | [Code] |
| Đơn vị tính | Unit of Measure | `uom_name` | Đơn vị tính của tài sản. | Lấy từ trường đơn vị tính của tài sản. | Đơn vị tính của tài sản (uom_name) | [Code] |
| Số lượng | Quantity | `quantity` | Số lượng của tài sản. | Lấy từ trường số lượng của tài sản. | Số lượng của tài sản (quantity) | [Code] |
| Số thẻ CCDC | Tool Card No. | `card_number` | Số thẻ của công cụ dụng cụ. | Lấy từ trường số thẻ CCDC của tài sản. | Số thẻ CCDC của tài sản (card_number) | [Code] |
| Ngày đưa vào sử dụng | Date in Use | `date_in_use` | Ngày tài sản được đưa vào sử dụng. | Lấy từ trường ngày đưa vào sử dụng của tài sản. | Ngày đưa vào sử dụng của tài sản (date_in_use) | [Code] |
| Giá trị | Original Value | `original_value` | Giá trị gốc của tài sản. | Lấy từ trường original_value của tài sản. | Giá trị gốc (original_value) | [Code] |
| Tổng số tháng phân bổ | Total Allocation Months | `total_months` | Tổng số tháng cần phân bổ của tài sản. | Lấy từ trường total_months của tài sản. | Tổng số tháng phân bổ (total_months) | [Code] |
| Giá trị phân bổ 01 tháng | Monthly Allocation Value | `monthly_value` | Giá trị phân bổ cho một tháng. | Tính bằng cách lấy Giá trị gốc chia cho Tổng số tháng phân bổ. | Giá trị phân bổ 01 tháng (monthly_value) | [Code] |
| Số tháng phân bổ lũy kế đến cuối kỳ trước | Cumulative Allocation Months Before Period | `cum_months_prior` | Số tháng đã phân bổ lũy kế đến hết kỳ trước. | Lấy từ trường cum_months_prior của tài sản. | Số tháng phân bổ lũỉ kế đến cuối kỳ trước (cum_months_prior) | [Code] |
| Giá trị đã phân bổ lũy kế đến cuối kỳ trước | Cumulative Allocated Value Before Period | `cum_value_prior` | Giá trị tích lũy của việc phân bổ CCDC đến thời điểm kết thúc kỳ trước. | Lấy giá trị từ trường Giá trị đã phân bổ lũy kế đến cuối kỳ trước (cum_value_prior). | Giá trị đã phân bổ lũy kế đến cuối kỳ trước (cum_value_prior) | [Code] |
| Giá trị phân bổ kỳ này | Current Period Allocation | `period_allocation` | Giá trị phân bổ của CCDC trong kỳ báo cáo. | Lấy giá trị từ trường Giá trị phân bổ kỳ này (period_allocation). | Giá trị phân bổ kỳ này (period_allocation) | [Code] |
| Giá trị đã phân bổ lũy kế đến cuối kỳ này | Cumulative Allocated Value at Period End | `cum_value_period_end` | Giá trị tích lũy của việc phân bổ CCDC đến thời điểm kết thúc kỳ này. | Lấy giá trị từ trường Giá trị đã phân bổ lũy kế đến cuối kỳ này (cum_sum_value_period_end). | Giá trị đã phân bổ lũy kế đến cuối kỳ này (cum_sum_value_period_end) | [Code] |
| Tổng giá trị đã phân bổ còn lại đến cuối kỳ này | Remaining Value at Period End | `remaining_value_period_end` | Giá trị còn lại của CCDC sau khi trừ đi giá trị đã phân bổ lũy kế đến cuối kỳ này. | Lấy giá trị từ trường Tổng giá trị đã phân bổ còn lại đến cuối kỳ này (remaining_value_period_end). | Tổng giá trị đã phân bổ còn lại đến cuối kỳ này (remaining_value_period_end) | [Code] |
| Số tháng phân bổ còn lại đến cuối kỳ này | Remaining Allocation Months at Period End | `rem_months_period_end` | Số tháng còn lại để phân bổ tài sản. | Lấy từ trường Số tháng phân bổ còn lại đến cuối kỳ này (rem_months_period_end). | Số tháng phân bổ còn lại đến cuối kỳ này (rem_months_period_end) | [Code] |
| Mã bộ phận | Department Code | `dept_code` | Mã của bộ phận quản lý tài sản. | Lấy từ trường Mã bộ phận (dept_code). | Mã bộ phận (dept_code) | [Code] |
| Mã vụ việc | Job Code | `job_code` | Mã của vụ việc liên quan. | Lấy từ trường Mã vụ việc (job_code). | Mã vụ việc (job_code) | [Code] |
| Mã phí | Expense Code | `expense_code` | Mã của loại phí. | Lấy từ trường Mã phí (expense_code). | Mã phí (expense_code) | [Code] |
| TK phân bổ | Allocation Account | `alloc_account` | Số tài khoản dùng cho việc phân bổ. | Lấy từ trường alloc_account. | Số tài khoản phân bổ (alloc_account) | [Code] |
| Tài khoản chi phí | Expense Account | `expense_account` | Số tài khoản chi phí. | Lấy từ trường expense_account. | Số tài khoản chi phí (expense_account) | [Code] |
| Ghi chú | Note | `note` | Nội dung ghi chú. | Lấy từ trường note. | Ghi chú (note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Stt | Tên công cụ dụng cụ | Ngày hóa đơn | Số hóa đơn | Đơn vị tính | Số lượng | Số thẻ CCDC | Ngày đưa vào sử dụng | Giá trị | Tổng số tháng phân bổ | Giá trị phân bổ 01 tháng | Số tháng phân bổ lũy kế đến cuối kỳ trước | Giá trị đã phân bổ lũy kế đến cuối kỳ trước | Giá trị phân bổ kỳ này | Giá trị đã phân bổ lũy kế đến cuối kỳ này | Tổng giá trị đã phân bổ còn lại đến cuối kỳ này | Số tháng phân bổ còn lại đến cuối kỳ này | Mã bộ phận |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Laptop Dell | 01/01/2023 | HD001 | Cái | 1 | CCDC001 | 01/01/2023 | 12,000,000 | 12 | 1,000,000 | 0 | 0 | 1,000,000 | 1,000,000 | 11,000,000 | 11 | DEP01 |
| 2 | Bàn làm việc | 05/01/2023 | HD002 | Cái | 1 | CCDC002 | 05/01/2023 | 6,000,000 | 6 | 1,000,000 | 0 | 0 | 1,000,000 | 1,000,000 | 5,000,000 | 5 | DEP01 |
| 3 | Ghế xoay | 10/01/2023 | HD003 | Cái | 1 | CCDC003 | 10/01/2023 | 3,000,000 | 3 | 1,000,000 | 0 | 0 | 1,000,000 | 1,000,000 | 2,000,000 | 2 | DEP02 |

Kiểm tra phép tính:
1,000,000 + 0 = 1,000,000 (Giá trị phân bổ kỳ này + Giá trị đã phân bổ lũy kế đến cuối kỳ trước = Giá trị đã phân bổ lũy kế đến cuối kỳ này)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Số lượng lấy từ đâu?
Lấy từ trường số lượng của tài sản. Nguồn: Số lượng của tài sản (quantity). Xem mục 7.

#### Cột Giá trị lấy từ đâu?
Lấy từ trường original_value của tài sản. Nguồn: Giá trị gốc. Xem mục 7.

#### Cột Tổng số tháng phân bổ lấy từ đâu?
Lấy từ trường total_months của tài sản. Nguồn: Tổng số tháng phân bổ. Xem mục 7.

#### Cột Giá trị phân bổ 01 tháng lấy từ đâu?
Tính bằng cách lấy Giá trị gốc chia cho Tổng số tháng phân bổ. Nguồn: Giá trị phân bổ 01 tháng. Xem mục 7.

#### Cột Số tháng phân bổ lũy kế đến cuối kỳ trước lấy từ đâu?
Lấy từ trường cum_months_prior của tài sản. Nguồn: Số tháng phân bổ lũỉ kế đến cuối kỳ trước. Xem mục 7.

#### Vì sao báo cáo thiếu dòng?
Do bộ lọc Mở rộng tất cả đang bật và bộ lọc So sánh kỳ đang tắt.

#### Vì sao báo cáo thiếu dòng?
Khoảng ngày và Sổ nhật ký được sử dụng để lọc dữ liệu báo cáo.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
