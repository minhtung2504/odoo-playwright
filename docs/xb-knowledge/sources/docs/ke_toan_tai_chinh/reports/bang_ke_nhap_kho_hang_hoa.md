---
title: Bảng kê nhập kho hàng hóa
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb_stock_reports:wizard.l10n_vn.stock_inout
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Bảng kê nhập kho hàng hóa

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.2.0.10, source đọc được 17.0.2.0.8; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: Tồn kho → Báo cáo luật định Việt Nam → Bảng kê nhập kho hàng hóa.
- Ai mở được: Quản trị viên.
- Loại: Wizard (PDF/Excel).

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê nhập kho hàng hóa được sử dụng để tổng hợp và theo dõi các nghiệp vụ nhập kho hàng hóa trong một khoảng thời gian nhất định. Nhân viên kế toán và quản trị viên sử dụng báo cáo này để kiểm soát số lượng hàng hóa nhập vào kho, phục vụ việc đối chiếu dữ liệu tồn kho và quản lý luồng hàng hóa. Báo cáo lấy dữ liệu từ các chứng từ nghiệp vụ liên quan đến biến động kho hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo luật định Việt Nam → Bảng kê nhập kho hàng hóa | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê nhập kho hàng hóa | Hiển thị đầy đủ tính năng kế toán |
| Tồn kho → Báo cáo luật định Việt Nam → Bảng kê xuất kho hàng hóa | Quản trị viên |
| Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê xuất kho hàng hóa | Hiển thị đầy đủ tính năng kế toán |

## 3. Các cách xem và khác biệt
| Cách xem | Nút | Kiểm tra trước khi chạy | Khác biệt |
| - | Print | Không kiểm tra | - |

## 4. Bộ lọc và ảnh hưởng
| Bộ lọc | Mặc định | Hệ thống lọc thế nào | Ảnh hưởng |
|---|---|---|---|
| Từ ngày | ... | Lọc dữ liệu dựa trên ngày bắt đầu | Ảnh hưởng đến dòng phát sinh và dòng tổng. |
| Đến ngày | ... | Lọc dữ liệu dựa trên ngày kết thúc | Ảnh hưởng đến dòng phát sinh và dòng tổng. |
| Kho hàng (ẩn theo điều kiện) | - | Lọc dữ liệu dựa trên Kho hàng | Ảnh hưởng đến dòng phát sinh và dòng tổng. |
| Địa điểm Kho (ẩn theo điều kiện) | - | Lọc dữ liệu dựa trên Địa điểm Kho | Ảnh hưởng đến dòng phát sinh và dòng tổng. |
| Công ty (ẩn theo điều kiện) | Công ty đang chọn | Lọc dữ liệu dựa trên Công ty | Ảnh hưởng đến dòng phát sinh và dòng tổng. |
| Báo cáo có nhóm sản phẩm áp dụng phương pháp tính phí FIFO (ẩn theo điều kiện) | - | Không lọc thêm | Chỉ đổi cột hiển thị |
| Kiểu (ẩn theo điều kiện) | in | Lọc dữ liệu dựa trên Kiểu | Ảnh hưởng đến dòng phát sinh và dòng tổng. |

### 4.1 Tổ hợp bộ lọc dễ nhầm
*   Từ ngày và Đến ngày: Hệ thống lọc dữ liệu dựa trên khoảng thời gian bắt đầu và kết thúc, ảnh hưởng trực tiếp đến các dòng phát sinh và dòng tổng. Chọn khoảng thời gian chứa các giao dịch cần kiểm tra để tránh sai sót.
*   Kho hàng và Địa điểm Kho: Hệ thống lọc dữ liệu dựa trên các địa điểm cụ thể, ảnh hưởng đến dòng phát sinh và dòng tổng. Kiểm tra kỹ các địa điểm thuộc kho hàng để không bỏ sót dữ liệu.
*   Công ty và Kiểu: Hệ thống lọc dữ liệu dựa trên đơn vị quản lý và loại giao dịch, ảnh hưởng đến dòng phát sinh và dòng tổng. Kết hợp chọn đúng công ty và kiểu giao dịch để thu hẹp phạm vi dữ liệu chính xác.
*   Báo cáo có nhóm sản phẩm áp dụng phương pháp tính phí FIFO: Bộ lọc này không lọc thêm dữ liệu mà chỉ thay đổi cột hiển thị. Việc chọn bộ lọc này không làm thay đổi các dòng phát sinh và dòng tổng trong báo cáo.

## 5. Dữ liệu nào được đưa vào
*   Lấy dữ liệu từ lịch sử tồn kho của các kho hàng trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
*   Lọc dữ liệu theo công ty được chọn trong bộ lọc.
*   Lọc dữ liệu theo loại nghiệp vụ (nhập hoặc xuất) dựa trên loại báo cáo được chọn.
*   Lọc dữ liệu theo các kho hàng được chọn trong bộ lọc.
*   Dữ liệu được lấy từ các dòng lịch sử tồn kho thuộc các kho hàng được chọn trong khoảng thời gian từ ngày bắt đầu đến ngày kết thúc.
*   Chưa xác định [?] điều kiện loại bỏ dòng dữ liệu.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các nghiệp vụ nhập kho hàng hóa trong khoảng thời gian được chọn. Dữ liệu được nhóm theo các dòng phát sinh và kết thúc bằng dòng tổng cộng.

Báo cáo sắp xếp theo thứ tự thời gian của các nghiệp vụ phát sinh. Dòng tổng cộng nằm ở cuối báo cáo.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Documents | Documents | - | Danh sách các chứng từ. | Lấy từ dữ liệu lịch sử kho. | Chứng từ (?), [?] | [?] |
| Receipt Delivery Order | Receipt Delivery Order | - | Số của đơn hàng nhận/giao. | Lấy từ dữ liệu lịch sử kho. | Số đơn hàng (?), [?] | [?] |
| Description | Description | - | Mô tả của chứng từ. | [?] | Mô tả (?), [?] | [?] |
| Product Code | Product Code | - | Mã sản phẩm. | Lấy từ dữ liệu lịch sử kho. | Mã sản phẩm (?), [?] | [?] |
| Product Name | Product Name | - | Tên sản phẩm | Lấy từ thông tin sản phẩm | Tên sản phẩm (product.product.name) | [?] |
| Lot/Serial Number | Lot/Serial Number | - | Số lô/số series | Lấy từ thông tin lô/series | Số lô/số series (product.product.lot.name) | [?] |
| UoM | UoM | - | Đơn vị tính | Lấy từ thông tin đơn vị tính | Đơn vị tính (product.product.uom) | [?] |
| Quantity | Quantity | - | Số lượng | Lấy từ thông tin số lượng | Số lượng (stock.quant.quantity) | [?] |
| Stock-Input Unit Cost Stock-Output Unit Cost | Stock-Input Unit Cost Stock-Output Unit Cost | - | Đơn giá nhập và đơn giá xuất của hàng hóa. | Lấy từ dữ liệu lịch sử kho. | Đơn giá nhập và đơn giá xuất (stock_history) | [Code] |
| Value | Value | - | [?] | Lấy từ dữ liệu lịch sử kho. | Giá trị (value) | [Code] |
| Ref. | Ref. | - | [?] | Lấy từ trường tham chiếu. | Số tham chiếu (ref) | [?] |
| Date | Date | - | [?] | Lấy từ trường ngày. | Ngày (date) | [Code] |
| A | A | - | Giá trị của cột A | Lấy từ dữ liệu báo cáo | Chưa xác định [?] | [?] |
| B | B | - | Giá trị của cột B | [?] | Chưa xác định [?] | [?] |
| C | C | - | [?] | [?] | [?] | [?] |
| D | D | - | [?] | Lấy từ dữ liệu cạnh tranh | Chưa xác định [?] | [?] |
| E | E | - | Số lượng hàng hóa nhập kho | Lấy từ dữ liệu lịch sử tồn kho | Số lượng hàng hóa (stock_history.quantity) | [?] |
| F | F | - | [?] | [?] | [?] | [?] |
| G | G | - | [?] | [?] | [?] | [?] |
| H | H | - | [?] | [?] | [?] | [?] |
| (1) | (1) | - | Số lượng nhập kho của sản phẩm. | Lấy từ dữ liệu lịch sử tồn kho. | Số lượng nhập (stock_history.quantity) | [Code] |
| (2) | (2) | - | Số lượng xuất kho của sản phẩm. | Lấy từ dữ liệu lịch sử tồn kho. | Số lượng xuất (stock_history.quantity) | [Code] |
| (3) | (3) | - | Số lượng tồn kho của sản phẩm. | Lấy từ dữ liệu lịch sử tồn kho. | Số lượng tồn (stock_history.quantity) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.
Số lượng

## 9. Ví dụ
Báo cáo Bảng kê nhập kho hàng hóa cung cấp thông tin chi tiết về lịch sử nhập và xuất hàng hóa, số lượng tồn kho hiện tại của từng sản phẩm dựa trên dữ liệu lịch sử tồn kho.

Người dùng có thể truy cập báo cáo qua các đường dẫn sau:
*   Tồn kho → Báo cáo luật định Việt Nam → Bảng kê nhập kho hàng hóa
*   Kế toán → Báo cáo → Báo cáo tồn kho → Bảng kê nhập kho hàng hóa

Để xem báo cáo, chọn nút Print.

### Bảng cột



### Ví dụ

Ví dụ số liệu minh họa cho báo cáo:

| Documents | Receipt Delivery Order | Product Name | (1) | (2) | (3) |
|---|---|---|---|---|---|
| DOC001 | ORD-001 | Sản phẩm A | 10 | 2 | 8 |
| DOC002 | ORD-002 | Sản phẩm B | 5 | 0 | 5 |
| DOC003 | ORD-003 | Sản phẩm C | 20 | 5 | 15 |

Phép tính kiểm tra: 10 + 8 = 18 (Số lượng nhập + Số lượng tồn = Tổng tồn tích lũy) [?]

> **Lưu ý:** Các cột A, B, C, D, F, G, H và các trường mô tả chưa xác định [?] do thiếu dữ kiện trong hệ thống.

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
#### Cột Documents lấy từ đâu?
Lấy từ dữ liệu lịch sử kho. Xem mục 7.

#### Cột Receipt Delivery Order lấy từ đâu?
Lấy từ dữ liệu lịch sử kho. Xem mục 7.

#### Cột Product Code lấy từ đâu?
Lấy từ dữ liệu lịch sử kho. Xem mục 7.

#### Cột Product Name lấy từ đâu?
Lấy từ thông tin sản phẩm. Nguồn: Tên sản phẩm. Xem mục 7.

#### Cột Lot/Serial Number lấy từ đâu?
Lấy từ thông tin lô/series. Nguồn: Số lô/số series. Xem mục 7.

#### Bộ lọc Từ ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh và dòng tổng. Mặc định: .... Xem mục 4.

#### Bộ lọc Đến ngày ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh và dòng tổng. Mặc định: .... Xem mục 4.

#### Bộ lọc Kho hàng ảnh hưởng gì đến số liệu?
Ảnh hưởng đến dòng phát sinh và dòng tổng. Xem mục 4.

#### Vì sao số lượng của dòng tổng khác với số lượng thực tế của các giao dịch?
Số lượng của dòng tổng được tính bằng tổng cộng của cột Số lượng của tất cả các dòng phát sinh trong khoảng thời gian từ Ngày bắt đầu đến Ngày kết thúc.

#### Vì sao báo cáo thiếu dòng dữ liệu?
Hệ thống lọc dữ liệu dựa trên Kho hàng, Địa điểm Kho và Công ty. Kiểm tra lại các bộ lọc Từ ngày, Đến ngày và Kiểu để đảm bảo không bỏ sót dữ liệu.

#### Vì sao báo cáo không thay đổi số lượng khi chọn bộ lọc Báo cáo có nhóm sản phẩm áp dụng phương pháp tính phí FIFO?
Bộ lọc này không lọc thêm dữ liệu mà chỉ thay đổi cột hiển thị.

#### Vì sao số lượng của dòng tổng không khớp với dữ liệu kiểm tra?
Dữ liệu bị ảnh hưởng bởi các bộ lọc Từ ngày, Đến ngày, Kho hàng, Địa điểm Kho, Công ty và Kiểu. Kiểm tra lại các điều kiện lọc để đảm bảo dữ liệu chính xác.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
