---
title: Bảng phân bổ CCDC theo tháng
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_cc1_account_reports:ccdc_monthly_allocation_report
do_tin_cay: Code
cap_nhat: 2026-11-28
nguon: ollama
---
# Bảng phân bổ CCDC theo tháng

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-28 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng phân bổ CCDC theo tháng dùng để theo dõi và quản lý việc phân bổ chi phí tài sản cố định hàng tháng. Bộ phận kế toán sử dụng báo cáo này để kiểm soát số liệu phân bổ dựa trên dữ liệu từ danh mục tài sản cố định. Báo cáo lấy số liệu từ các tài sản có trạng thái đang hoạt động và thuộc loại chi phí.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo mở dưới dạng màn hình báo cáo. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | không |
| Mở rộng tất cả | có |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các tài sản cố định thuộc loại chi phí.
*   Hệ thống lọc các tài sản có trạng thái là Mở, Đã ghi sổ, Bình thường hoặc Nhập kho.
*   Dữ liệu chỉ bao gồm các tài sản thuộc công ty đang đăng nhập.
*   Hệ thống lọc các tài sản có ngày ghi nhận nhỏ hơn hoặc bằng ngày chọn trên báo cáo.
*   Dữ liệu được lọc theo loại tài sản và danh sách tài sản cụ thể nếu người dùng chọn trong bộ lọc.
*   Các tài sản không thuộc loại chi phí hoặc có trạng thái khác với các trạng thái quy định sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo bắt đầu bằng dòng tổng quát hiển thị tổng giá trị phân bổ của toàn bộ tài sản cố định trong kỳ.

Báo cáo được chia thành các nhóm dựa trên thông tin phòng ban và loại tài sản. Các dòng chi tiết hiển thị trong từng nhóm bao gồm thông tin tài sản và giá trị phân bổ tương ứng.

Thứ tự sắp xếp các nhóm dựa trên tên phòng ban và mã định danh nhóm.

Dòng tổng của từng nhóm nằm ngay sau các dòng chi tiết thuộc nhóm đó.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Stt | No. | `stt` | [?] | Tăng dần từ 1. | Số thứ tự (stt) | [Code] |
| Tên công cụ dụng cụ | Tool Name | `asset_name` | [?] | Lấy từ trường Tên công cụ dụng cụ (asset.name). | Tên công cụ dụng cụ (asset.name) | [Code] |
| Ngày hóa đơn | Invoice Date | `invoice_date` | [?] | Lấy từ trường Ngày hóa đơn (asset.date). | Ngày hóa đơn (asset.date) | [Code] |
| Số hóa đơn | Invoice Number | `invoice_number` | [?] | Lấy từ trường Số hóa đơn (asset.invoice_number). | Số hóa đơn (asset.invoice_number) | [?] |
| Đơn vị tính | Unit of Measure | `uom_name` | [?] | Lấy từ trường Đơn vị tính (asset.uom_name). | Đơn vị tính (asset.uom_name) | [?] |
| Số lượng | Quantity | `quantity` | Số lượng của tài sản. | Lấy từ trường quantity của model account.asset.asset. | Số lượng (quantity) | [Code] |
| Số thẻ CCDC | Tool Card No. | `card_number` | [?] | [?] | [?] | [?] |
| Ngày đưa vào sử dụng | Date in Use | `date_in_use` | Ngày bắt đầu đưa vào sử dụng. | Lấy từ trường date_in_use của model account.asset.asset. | Ngày đưa vào sử dụng (date_in_use) | [Code] |
| Giá trị | Original Value | `original_value` | Giá trị ban đầu của tài sản. | Lấy từ trường original_value của model account.asset.asset. | Giá trị (original_value) | [Code] |
| Tổng số tháng phân bổ | Total Allocation Months | `total_months` | Tổng số tháng phân bổ. | Lấy từ trường total_months của model account.asset.asset. | Tổng số tháng phân bổ (total_months) | [Code] |
| Giá trị phân bổ 01 tháng | Monthly Allocation Value | `monthly_value` | Giá trị phân bổ cho một tháng cụ thể. | Lấy từ trường giá trị phân bổ của tài sản. | Giá trị phân bổ (monthly_value) | [Code] |
| Số tháng phân bổ lũy kế đến cuối kỳ trước | Cumulative Allocation Months Before Period | `cum_months_prior` | Số tháng phân bổ lũy kế đến cuối kỳ trước. | Tính bằng cách cộng dồn số tháng phân bổ từ các kỳ trước. | Số tháng phân bổ lũy kế đến cuối kỳ trước (cum__months_prior) | [Code] |
| Giá trị đã phân bổ lũy kế đến cuối kỳ trước | Cumulative Allocated Value Before Period | `cum_value_prior` | Giá trị đã phân bổ lũy kế đến cuối kỳ trước. | Tính bằng cách cộng dồn giá trị phân bổ từ các kỳ trước. | Giá trị đã phân bổ lũy kế đến cuối kỳ trước (cum_value_prior) | [Code] |
| Giá trị phân bổ kỳ này | Current Period Allocation | `period_allocation` | Giá trị phân bổ của kỳ hiện tại. | Lấy từ trường giá trị phân bổ của tài sản cho kỳ hiện tại. | Giá trị phân bổ kỳ này (period_allocation) | [Code] |
| Giá trị đã phân bổ lũy kế đến cuối kỳ này | Cumulative Allocated Value at Period End | `cum_value_period_end` | Giá trị đã phân bổ lũy kế đến cuối kỳ này. | Tính bằng cách cộng dồn giá trị phân bổ của kỳ hiện tại vào giá trị lũy kế từ kỳ trước. | Giá trị đã phân bổ lũy kế đến cuối kỳ này (cum_value_period_end) | [Code] |
| Tổng giá trị đã phân bổ còn lại đến cuối kỳ này | Remaining Value at Period End | `remaining_value_period_end` | [?] | [?] | [?] | [?] |
| Số tháng phân bổ còn lại đến cuối kỳ này | Remaining Allocation Months at Period End | `rem_months_period_end` | [?] | [?] | [?] | [?] |
| Mã bộ phận | Department Code | `dept_code` | [?] | [?] | [?] | [?] |
| Mã vụ việc | Job Code | `job_code` | [?] | [?] | [?] | [?] |
| Mã phí | Expense Code | `expense_code` | [?] | [?] | [?] | [?] |
| TK phân bổ | Allocation Account | `alloc_account` | Số tài khoản dùng để phân bổ CCDC. | Lấy từ trường Tài khoản phân bổ (alloc_account). | Số tài khoản phân bổ (alloc_account) | [Code] |
| Tài khoản chi phí | Expense Account | `expense_account` | Số tài khoản chi phí. | Lấy từ trường Tài khoản chi phí (expense_account). | Số tài khoản chi phí (expense_account) | [Code] |
| Ghi chú | Note | `note` | [?] | Lấy từ trường Ghi chú (note). | Nội dung ghi chú (note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Hệ thống tính toán tổng cho từng nhóm bộ phận dựa trên các dòng chi tiết phát sinh trong tháng.
Công thức: Tổng = Tổng các dòng chi tiết thuộc cùng một nhóm bộ phận.
Quy tắc ngày: Dữ liệu được lọc theo ngày phát sinh nhỏ hơn hoặc bằng ngày chọn trên báo cáo (`date_to`).
Quy tắc làm tròn: Chưa xác định [?].

Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Stt | Tên công cụ dụng cụ | Ngày hóa đơn | Giá trị | Tổng số tháng phân bổ | Giá trị phân bổ kỳ này | Giá trị đã phân bổ lũy kế đến cuối kỳ này |
|---|---|---|---|---|---|---|
| 1 | Máy tính xách tay | 01/01/2023 | 20.000.000 | 20 | 1.000.000 | 1.000.000 |
| 2 | Bàn làm việc | 01/01/2023 | 10.000.000 | 10 | 1.000.000 | 2.000.000 |
| 3 | Ghế xoay | 01/01/2023 | 5.000.000 | 5 | 1.000.000 | 3.000.000 |

Kiểm tra phép tính:
Giá trị đã phân bổ lũy kế đến cuối kỳ này (Dòng 2) = Giá trị đã phân bổ lũy kế đến cuối kỳ trước (Dòng 2) + Giá trị phân bổ kỳ này (Dòng 2)
1.000.000 + 1.000.000 = 2.000.000

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Số lượng lấy từ đâu?
Lấy từ trường quantity của model account.asset.asset. Nguồn: Số lượng (quantity). Xem mục 7.

#### Cột Giá trị lấy từ đâu?
Lấy từ trường original_value của model account.asset.asset. Nguồn: Giá trị. Xem mục 7.

#### Cột Tổng số tháng phân bổ lấy từ đâu?
Lấy từ trường total_months của model account.asset.asset. Nguồn: Tổng số tháng phân bổ. Xem mục 7.

#### Cột Giá trị phân bổ 01 tháng lấy từ đâu?
Lấy từ trường giá trị phân bổ của tài sản. Nguồn: Giá trị phân bổ. Xem mục 7.

#### Cột Số tháng phân bổ lũy kế đến cuối kỳ trước lấy từ đâu?
Tính bằng cách cộng dồn số tháng phân bổ từ các kỳ trước. Nguồn: Số tháng phân bổ lũy kế đến cuối kỳ trước. Xem mục 7.

#### Vì sao báo cáo thiếu dòng?
Dữ liệu được lọc theo ngày phát sinh nhỏ hơn hoặc bằng ngày chọn trên báo cáo (date_to).

#### Vì sao số tổng cho từng nhóm bộ phận khác nhau?
Hệ thống tính toán tổng cho từng nhóm bộ phận dựa trên các dòng chi tiết phát sinh trong tháng.

#### Vì sao báo cáo không hiển thị dòng tổng cho số dư đầu kỳ?
Số dư đầu kỳ không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
