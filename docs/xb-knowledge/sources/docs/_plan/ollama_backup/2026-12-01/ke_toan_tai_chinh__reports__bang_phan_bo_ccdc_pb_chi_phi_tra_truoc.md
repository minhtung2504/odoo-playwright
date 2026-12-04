---
title: Bảng phân bổ CCDC/ PB chi phí trả trước
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb_account_reports_tt200:ccdc_allocation_report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bảng phân bổ CCDC/ PB chi phí trả trước

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Bảng phân bổ CCDC/ PB chi phí trả trước.
- Ai mở được: Hiển thị đầy đủ tính năng kế toán.
- Loại: Báo cáo kế toán (dòng tùy biến).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng phân bổ CCDC/ PB chi phí trả trước giúp kế toán theo dõi tiến độ phân bổ giá trị của công cụ dụng cụ và chi phí trả trước trong kỳ. Báo cáo này dành cho bộ phận kế toán tài sản và kế toán tổng hợp để kiểm soát việc phân bổ định kỳ. Dữ liệu báo cáo được lấy từ các chứng từ tài sản cố định và công cụ dụng cụ có loại hình là chi phí.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Bảng phân bổ CCDC/ PB chi phí trả trước | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc trên màn hình | Bật |
|---|---|
| Khoảng ngày | có |
| Sổ nhật ký | không |
| Mở rộng tất cả | không |
| So sánh kỳ | không |

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ danh mục tài sản cố định (CCDC) và chi phí trả trước.
*   Hệ thống lọc các tài sản có loại là chi phí (expense), thuộc công ty đang đăng nhập, có trạng thái không phải là dự thảo hoặc đã hủy.
*   Dữ liệu được lọc trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc của kỳ báo cáo.
*   Hệ thống lọc theo loại tài sản (nếu có trường loại tài sản), danh mục tài sản và mã tài sản cụ thể nếu người dùng chọn trong bộ lọc.
*   Chỉ bao gồm các tài sản vẫn đang trong quá trình phân bổ trong kỳ báo cáo.
*   Các tài sản không thuộc loại chi phí hoặc đã kết thúc phân bổ sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các tài sản cố định (CCDC) đang trong quá trình phân bổ. Dữ liệu được nhóm theo từng tài sản dựa trên thông tin từ danh mục tài sản và các bút toán gốc.

Báo cáo sắp xếp theo thứ tự thời gian của ngày bắt đầu phương pháp phân bổ và mã tài sản.

Dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Tên công cụ dụng cụ | Tool Name | `name` | Tên công cụ dụng cụ | Lấy từ trường tên của tài sản | Tên của tài sản (name) | [Code] |
| Mã công cụ | Tool Code | `code` | Mã công cụ | Lấy từ trường mã của tài sản | Mã của tài sản (code) | [Code] |
| Tài khoản | Account | `asset_account` | Tài khoản | Lấy từ tài khoản tài sản của loại tài sản nếu có | Tên hiển thị của tài khoản tài sản thuộc loại tài sản (category_id.asset_account_id.display_name) | [Code] |
| Ngày tính phân bổ | Allocation Start Date | `allocation_date` | Ngày tính phân bổ | Lấy từ ngày bắt đầu phương pháp nếu có, nếu không có thì lấy từ ngày tài sản | Ngày bắt đầu phương pháp (method_start) hoặc ngày tài sản (date) | [Code] |
| ĐVT | Unit of Measure | `uom_name` | ĐVT | Để trống | Giá trị trống | [Code] |
| Số lượng | Quantity | `quantity` | Số lượng của tài sản. | Lấy tổng số lượng từ các dòng bút toán gốc nếu có, nếu không có thì mặc định là 1.0. | Tổng số lượng từ original_move_line_ids (original_move_line_ids.quantity) | [Code] |
| Giá trị CCDC | Original Value | `original_value` | Giá trị của tài sản. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Số kỳ phân bổ | Total Allocation Periods | `number_of_periods` | Số kỳ phân bổ của tài sản. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Số kỳ phân bổ lũy kế đến cuối kỳ trước | Cumulative Allocation Periods Before Period | `periods_before` | Số kỳ phân bổ lũy kế đến cuối kỳ trước. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Lũy kế phân bổ đến cuối kỳ trước | Cumulative Allocated Value Before Period | `accumulated_before` | Lũy kế phân bổ đến cuối kỳ trước. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Số kỳ phân bổ trong kỳ | Current Period Allocation Periods | `periods_in_period` | Số kỳ phân bổ trong khoảng thời gian báo cáo. | Lấy từ dữ liệu phân bổ của tài sản. | Số kỳ phân bổ trong kỳ (periods_in_period) | [Code] |
| Giá trị phân bổ trong kỳ | Current Period Allocation | `allocation_in_period` | Giá trị phân bổ trong kỳ báo cáo. | Lấy từ dữ liệu phân bổ của tài sản. | Giá trị phân bổ trong kỳ (allocation_in_period) | [Code] |
| Tổng giá trị đã phân bổ | Total Allocated Value | `total_allocated` | Tổng giá trị đã phân bổ từ trước đến hiện tại. | Lấy từ dữ liệu phân bổ của tài sản. | Tổng giá trị đã phân bổ (total_allocated) | [Code] |
| Số kỳ phân bổ còn lại | Remaining Allocation Periods | `remaining_periods` | [?] | Lấy từ dữ liệu phân bổ của tài sản. | Số kỳ phân bổ còn lại (remaining_periods) | [Code] |
| Giá trị còn lại | Remaining Value | `remaining_value` | Giá trị còn lại của tài sản sau khi phân bổ. | Lấy từ dữ liệu phân bổ của tài sản. | Giá trị còn lại (remaining_value) | [Code] |
| Mã vụ việc | Job Code | `analytic_case` | Mã vụ việc | Lấy từ trường Mã vụ việc (analytic_case) | Mã vụ việc (analytic_case) | [Code] |
| Mã bộ phận | Department Code | `department` | Mã bộ phận | Lấy từ trường Mã bộ phận (department) | Mã bộ phận (department) | [Code] |
| Ghi chú | Note | `note` | Ghi chú | Lấy từ trường Ghi chú (note) | Ghi chú (note) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo này hiển thị thông tin phân bổ cho các tài sản cố định (CCDC) và chi phí trả trước trong một khoảng thời gian xác định. Hệ thống lọc các tài sản thuộc loại chi phí, thuộc công ty hiện tại và đang ở trạng thái hoạt động.

#### Dòng tổng, số dư đầu kỳ và cuối kỳ

Không có dòng tổng riêng.

Số dư đầu kỳ
Số dư đầu kỳ của mỗi tài sản được xác định dựa trên ngày bắt đầu phương pháp phân bổ.
- Cách tính: Lấy giá trị tại ngày bắt đầu phương pháp phân bổ (`method_start`) nếu có, nếu không có thì lấy ngày ghi nhận tài sản (`date`).
- Quy tắc ngày: Dữ liệu được lọc trong khoảng từ `date_from` đến `date_to`.
- Quy tắc làm tròn: Chưa xác định [?].

Số dư cuối kỳ
Số dư cuối kỳ được tính toán dựa trên dữ liệu phân bổ trong kỳ.
- Cách tính: Hệ thống tính toán dựa trên dữ liệu phân bổ của tài sản trong khoảng thời gian từ `date_from` đến `date_to`.
- Quy tắc ngày: Dữ liệu được lọc trong khoảng từ `date_from` đến `date_to`.
- Quy tắc làm tròn: Chưa xác định [?].

Dòng phát sinh
Dòng phát sinh hiển thị giá trị phân bổ của tài sản trong kỳ.
- Cách tính: Hệ thống tính toán dựa trên dữ liệu phân bổ của tài sản trong khoảng thời gian từ `date_from` đến `date_to`.
- Quy tắc ngày: Dữ liệu được lọc trong khoảng từ `date_from` đến `date_to`.
- Quy tắc làm tròn: Chưa xác định [?].

## 9. Ví dụ
| Tên công cụ dụng cụ | Mã công cụ | Tài khoản | Ngày tính phân bổ | ĐVT | Số lượng | Giá trị CCDC | Số kỳ phân bổ | Lũy kế phân bổ đến cuối kỳ trước | Số kỳ phân bổ trong kỳ | Giá trị phân bổ trong kỳ | Tổng giá trị đã phân bổ | Giá trị còn lại | Mã vụ việc | Mã bộ phận | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Máy tính xách tay | MT-001 | 1521 | 01/01/2023 | Cái | 1.0 | 10,000,000 | 10 | 5,000,000 | 1,000,000 | 6,000,000 | 4,000,000 | VC-01 | BP-01 | Đã nhập kho |
| Bàn làm việc | BW-002 | 1521 | 01/01/2023 | Cái | 1.0 | 2,000,000 | 4 | 1,000,000 | 500,000 | 1,500,000 | 500,000 | VC-01 | BP-01 | Mới |
| Ghế xoay | GX-003 | 1521 | 01/01/2023 | Cái | 1.0 | 1,000,000 | 2 | 500,000 | 500,000 | 1,000,000 | 0 | VC-02 | BP-02 | Đã hết hạn |

Kiểm tra phép tính:
5,000,000 (Lũy kế phân bổ đến cuối kỳ trước) + 1,000,000 (Giá trị phân bổ trong kỳ) = 6,000,000 (Tổng giá trị đã phân bổ)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Kế toán → Báo cáo → Báo cáo TSCĐ và CCCD → Bảng phân bổ CCDC/ PB chi phí trả trước | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Số lượng lấy từ đâu?
Lấy tổng số lượng từ các dòng bút toán gốc nếu có, nếu không có thì mặc định là 1.0. Nguồn: Tổng số lượng từ original_move_line_ids. Xem mục 7.

#### Cột Số kỳ phân bổ trong kỳ lấy từ đâu?
Lấy từ dữ liệu phân bổ của tài sản. Nguồn: Số kỳ phân bổ trong kỳ. Xem mục 7.

#### Cột Giá trị phân bổ trong kỳ lấy từ đâu?
Lấy từ dữ liệu phân bổ của tài sản. Nguồn: Giá trị phân bổ trong kỳ. Xem mục 7.

#### Cột Tổng giá trị đã phân bổ lấy từ đâu?
Lấy từ dữ liệu phân bổ của tài sản. Nguồn: Tổng giá trị đã phân bổ. Xem mục 7.

#### Cột Số kỳ phân bổ còn lại lấy từ đâu?
Lấy từ dữ liệu phân bổ của tài sản. Nguồn: Số kỳ phân bổ còn lại. Xem mục 7.

#### Vì sao số dư đầu kỳ của mỗi tài sản khác với giá trị tại ngày ghi nhận tài sản?
Số dư đầu kỳ được xác định dựa trên ngày bắt đầu phương pháp phân bổ nếu có, nếu không có thì mới lấy ngày ghi nhận tài sản.

#### Vì sao báo cáo thiếu dòng tài sản nào đó?
Hệ thống lọc các tài sản thuộc loại chi phí, thuộc công ty hiện tại và đang ở trạng thái hoạt động.

#### Vì sao số phát sinh trong kỳ khác với số dư cuối kỳ?
Số phát sinh hiển thị giá trị phân bổ của tài sản trong khoảng thời gian từ date_from đến date_to, còn số dư cuối kỳ được tính toán dựa trên dữ liệu phân bổ của tài sản trong khoảng thời gian đó.

#### Vì sao báo cáo không hiển thị dòng tổng?
Báo cáo này không có dòng tổng riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
