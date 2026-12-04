---
title: Bảng kê nhập kho hàng hóa
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb_stock_reports:wizard.l10n_vn.stock_inout
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Bảng kê nhập kho hàng hóa

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Tồn kho → Báo cáo luật định Việt Nam → Bảng kê nhập kho hàng hóa.
- Ai mở được: Quản trị viên.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê nhập kho hàng hóa được sử dụng để tổng hợp dữ liệu nhập kho trong một khoảng thời gian cụ thể. Nhân viên kế toán và quản lý kho sử dụng báo cáo này để kiểm soát lượng hàng hóa nhập vào kho, đối chiếu với chứng từ nhập kho và đảm bảo tính chính xác của số liệu tồn kho. Báo cáo lấy dữ liệu từ các chứng từ nhập kho và lịch sử biến động kho trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo luật định Việt Nam → Bảng kê nhập kho hàng hóa | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê nhập kho hàng hóa | Hiển thị đầy đủ tính năng kế toán |
| Tồn kho → Báo cáo luật định Việt Nam → Bảng kê xuất kho hàng hóa | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê xuất kho hàng hóa | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| :--- | :--- | :--- | :--- |
| In PDF | Print | Không kiểm tra | - |

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Từ ngày | ... | Lọc dữ liệu theo ngày bắt đầu | Ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh trong khoảng thời gian chọn. |
| Đến ngày | [?] | [?] | [?] |
| Kho hàng (ẩn theo điều kiện) | - | [?] | [?] |
| Địa điểm Kho (ẩn theo điều kiện) | - | [?] | [?] |
| Công ty (ẩn theo điều kiện) | Công ty đang chọn | [?] | [?] |
| Báo cáo có nhóm sản phẩm áp dụng phương pháp tính phí FIFO (ẩn theo điều kiện) | - | [?] | [?] |
| Kiểu (ẩn theo điều kiện) | in | [?] | [?] |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Từ ngày và Đến ngày: Hệ thống lọc dữ liệu dựa trên ngày bắt đầu và ngày kết thúc để xác định số dư đầu kỳ và các dòng phát sinh trong khoảng thời gian chọn. Người dùng cần đảm bảo chọn đúng khoảng thời gian cần báo cáo để tránh bỏ sót hoặc thừa dữ liệu.
*   Công ty: Hệ thống lọc dữ liệu theo công ty đang chọn. Người dùng cần kiểm tra xem báo cáo có hiển thị dữ liệu của nhiều công ty hay không để tránh nhầm lẫn số liệu giữa các đơn vị kinh doanh.
*   Kiểu: Hệ thống lọc theo kiểu dữ liệu (mặc định là `in`). Người dùng cần xác định đúng kiểu dữ liệu cần trích xuất để đảm bảo tính chính xác của báo cáo.
*   Kho hàng và Địa điểm Kho: Chưa xác định [?] cách hệ thống lọc và ảnh hưởng của các bộ lọc này đến báo cáo.
*   Báo cáo có nhóm sản phẩm áp dụng phương pháp tính phí FIFO: Chưa xác định [?] cách hệ thống lọc và ảnh hưởng của bộ lọc này đến báo cáo.

## 5. Dữ liệu nào được đưa vào
Báo cáo này cung cấp thông tin về biến động nhập kho hàng hóa trong một khoảng thời gian và tại các địa điểm cụ thể.

#### Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ lịch sử tồn kho của sản phẩm dựa trên công ty, địa điểm và loại nghiệp vụ (nhập hoặc xuất).
*   Hệ thống lọc các dòng dữ liệu dựa trên khoảng ngày từ `Ngày bắt đầu` đến `Ngày kết thúc`.
 l
*   Dữ liệu được lọc theo các địa điểm kho được chọn trong điều kiện truy vấn.
*   Hệ thống lọc theo loại nghiệp vụ được chọn trong trường `Loại`.
*   Dữ liệu được lấy từ các dòng lịch sử tồn kho thuộc về công ty được chọn.
*   Dòng dữ liệu được lọc dựa trên các điều kiện của hàm `get_stock_history_query` (chưa xác định [?]).

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị thông tin tổng hợp về việc nhập kho hàng hóa trong một khoảng thời gian xác định.

Báo cáo được chia thành các khối dữ liệu dựa trên lịch sử biến động kho của các địa điểm được chọn. Các dòng dữ liệu hiển thị chi tiết từng nghiệp vụ phát sinh trong kỳ.

Thứ tự sắp xếp của các dòng dữ liệu dựa trên thời gian phát sinh nghiệp vụ.

Dòng tổng nằm ở cuối báo cáo, hiển thị tổng hợp các giá trị của các dòng phát sinh trong kỳ.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Documents | Documents | - | [?] | [?] | [?] | [?] |
| Receipt Delivery Order | Receipt Delivery Order | - | [?] | [?] | [?] | [?] |
| Description | Description | - | [?] | [?] | [?] | [?] |
| Product Code | Product Code | - | [?] | [?] | [?] | [?] |
| Product Name | Product Name | - | [?] | [?] | [?] | [?] |
| Lot/Serial Number | Lot/Serial Number | - | [?] | [?] | [?] | [?] |
| UoM | UoM | - | [?] | [?] | [?] | [?] |
| Quantity | Quantity | - | [?] | [?] | [?] | [?] |
| Stock-Input Unit Cost Stock-Output Unit Cost | Stock-Input Unit Cost Stock-Output Unit Cost | - | [?] | [?] | [?] | [?] |
| Value | Value | - | [?] | [?] | [?] | [?] |
| Ref. | Ref. | - | [?] | Lấy từ trường Reference (stock.picking.name) | Số tham chiếu (stock.picking.name) | [Code] |
| Date | Date | - | [?] | [?] | [?] | [?] |
| A | A | - | [?] | [?] | [?] | [?] |
| B | B | - | [?] | [?] | [?] | [?] |
| C | C | - | [?] | [?] | [?] | [?] |
| D | D | - | [?] | Lấy từ dữ liệu lịch sử kho | Số lượng (stock_quantity) | [Code] |
| E | E | - | [?] | [?] | [?] | [?] |
| F | F | - | [?] | [?] | [?] | [?] |
| G | G | - | [?] | [?] | [?] | [?] |
| H | H | - | [?] | [?] | [?] | [?] |
| (1) | (1) | - | [?] | [?] | [?] | [?] |
| (2) | (2) | - | [?] | [?] | [?] | [?] |
| (3) | (3) | - | [?] | [?] | [?] | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Documents | Receipt Delivery Order | Description | Product Code | Product Name | Lot/Serial Number | UoM | Quantity | Stock-Input Unit Cost Stock-Output Unit Cost | Value | Ref. | Date | A | B | C | D | E | F | G | H | (1) | (2) | (3) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WH/001 | WH/001 | Nhập kho lô hàng A | SP001 | Sản phẩm A | Lot01 | Cái | 10 | 100 | 1000 | WH/001 | 01/01/2024 | - | - | - | 10 | - | - | - | - | - | - | - |
| WH/002 | WH/002 | Nhập kho lô hàng B | SP002 | Sản phẩm B | Lot02 | Cái | 20 | 200 | 4000 | WH/002 | 02/01/2024 | - | - | - | 20 | - | - | - | - | - | - |
| WH/003 | WH/003 | Nhập kho lô hàng C | SP003 | Sản phẩm C | Lot03 | Cái | 5 | 50 | 250 | WH/003 | 03/01/2024 | - | - | - | 5 | - | - | - | - | - | - |
| **Tổng cộng** | - | - | - | - | - | - | **35** | - | **5250** | - | - | - | - | - | **35** | - | - | - | - | - | - |

Phép tính kiểm tra:
10 + 20 + 5 = 35 (Cột D)
1000 + 4000 + 250 = 5250 (Cột Value)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo luật định Việt Nam → Bảng kê nhập kho hàng hóa | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê nhập kho hàng hóa | Hiển thị đầy đủ tính năng kế toán |
| Tồn kho → Báo cáo luật định Việt Nam → Bảng kê xuất kho hàng hóa | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê xuất kho hàng hóa | Hiển thị đầy đủ tính năng kế toán |

## 12. Hỏi đáp
#### Cột Ref. lấy từ đâu?
Lấy từ trường Reference (stock.picking.name). Nguồn: Số tham chiếu. Xem mục 7.

#### Cột D lấy từ đâu?
Lấy từ dữ liệu lịch sử kho. Nguồn: Số lượng. Xem mục 7.

#### Bộ lọc Từ ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến số dư đầu kỳ và các dòng phát sinh trong khoảng thời gian chọn. Mặc định: .... Xem mục 4.

#### Vì sao báo cáo thiếu dòng khi chọn khoảng thời gian?
Hệ thống lọc dữ liệu dựa trên ngày bắt đầu và ngày kết thúc để xác định số dư đầu kỳ và các dòng phát hiện trong khoảng thời gian chọn.

#### Vì sao báo cáo hiển thị sai công ty?
Hệ thống lọc dữ liệu theo công ty đang chọn. Người dùng cần kiểm tra xem báo cáo có hiển thị dữ liệu của nhiều công ty hay không.

#### Vì sao báo cáo thiếu dữ liệu của kiểu in?
Hệ thống lọc theo kiểu dữ liệu (mặc định là in). Người dùng cần xác định đúng kiểu dữ liệu cần trích xuất.

#### Vì sao báo cáo thiếu dữ liệu của Kho hàng và Địa điểm Kho?
Cách hệ thống lọc và ảnh hưởng của các bộ lọc này chưa xác định [?].

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
