---
title: Bảng kê Xuất-Nhập-Tồn
linh_vuc: Kế toán & Tài chính
loai: bao_cao
bao_cao: -
report_id: l10n_vn_xb_stock_reports:act_report_c200_s11dn
do_tin_cay: Code
cap_nhat: 2026-12-01
nguon: ollama
---
# Bảng kê Xuất-Nhập-Tồn

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-01 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.
> Phiên bản: hệ thống đang cài 17.0.2.0.10, source đọc được 17.0.2.0.8; số liệu và cảnh báo có thể khác, cần đối chiếu source mới.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: In chứng từ.

## 1. Báo cáo dùng để làm gì
Báo cáo Bảng kê Xuất-Nhập-Tồn được sử dụng để tổng hợp và theo dõi biến động hàng hóa trong kho theo thời kỳ. Nhân viên kho và kế toán sử dụng báo cáo này để kiểm tra số dư tồn kho, lượng nhập và xuất của từng sản phẩm. Dữ liệu báo cáo được lấy từ các chứng từ nhập kho và xuất kho trong khoảng thời gian được chọn.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
Báo cáo này được in từ dữ liệu của mẫu C200-S11D.
Hệ thống thực hiện vòng lặp qua danh sách các dòng dữ liệu để sinh ra các dòng hiển thị trên báo cáo.
Hệ thống kiểm tra điều kiện `warehouse_id` để phân tách các dòng theo kho và hiển thị dòng tiêu đề cho từng kho.
Dòng tổng được thêm vào báo cáo khi hệ thống xác định đến dòng cuối cùng của danh sách dữ liệu.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo Bảng kê Xuất-Nhập-Tồn được cấu trúc với các thành phần chính như sau:

#### Phần đầu
Phần đầu của báo cáo hiển thị các thông tin chung bao gồm:
- Các thông tin định danh: Ngày bắt đầu, Ngày kết thúc, Đơn vị tiền tệ.
- Các hàng tiêu đề cột: Bao gồm 18 cột với các nhóm tiêu đề gộp.
- Các nhóm tiêu đề gộp bao gồm:
    - Nhóm số lượng và giá trị cho các cột: Số dư tồn kho đầu kỳ, Nhập kho, Xuất kho, Số dư tồn kho cuối kỳ.
    - Nhóm các cột thông tin sản phẩm: Mã sản phẩm, Tên sản phẩm, Số lô/Số series, Mô tả lô/Số series, Đơn vị tính.

#### Phần thân
Phần thân của báo cáo hiển thị danh sách các dòng dữ liệu dựa trên kết quả truy vấn lịch sử tồn kho.
- Thứ tự dòng được sắp xếp theo thứ tự chứng từ được chọn.
- Mỗi dòng dữ liệu bao gồm các thông tin: Mã sản phẩm, Tên sản phẩm, Số lô/Số series, Mô tả lô/Số series, Đơn vị tính, Số lượng tồn kho đầu kỳ, Giá trị tồn kho đầu kỳ, Số lượng nhập kho, Giá trị nhập kho, Số lượng xuất kho, Giá trị xuất kho, Số lượng tồn kho cuối kỳ, Giá trị tồn kho cuối kỳ.
- Hệ thống tự động nhóm các dòng dữ liệu theo Kho. Mỗi khi thay đổi Kho, một dòng tiêu đề nhóm Kho sẽ được chèn vào trước các dòng dữ liệu của kho đó.

#### Phần cuối
Báo cáo hiển thị dòng tổng cho mỗi nhóm dữ liệu:
- Dòng tổng hiển thị các giá trị: Giá trị tồn kho đầu kỳ, Giá trị nhập kho, Giá trị xuất kho, Giá trị tồn kho cuối kỳ.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| No. | No. | `t-esc=ordinal_number ; t-value=ordinal_number + 1` | Số thứ tự của dòng trong báo cáo. | Lấy giá trị từ biến ordinal_number cộng thêm 1. | Số thứ tự (ordinal_number) | [Code] |
| Product Ref. | Product Ref. | `t-esc=line['product_code']` | Mã sản phẩm. | Lấy từ trường product_code. | Mã sản phẩm (product_code) | [Code] |
| Product | Product | `t-esc=line['product_name']` | Tên sản phẩm. | Lấy từ trường product_name. | Tên sản phẩm (product_name) | [Code] |
| Lot/Serial Number | Lot/Serial Number | `t-esc=line['serial_number']` | Số lô/số series | Lấy từ trường Số lô/số series của dòng sản phẩm. | Số lô/số series (serial_number) | [Code] |
| Lot/Serial Description | Lot/Serial Description | `t-esc=line['invoice_description']` | Mô tả lô/số series của sản phẩm. | Lấy từ trường mô tả lô/số series. | Mô tả lô/số series (invoice_description) | [Code] |
| UoM | UoM | `t-esc=line['product_uom']` | Đơn vị tính của sản phẩm. | Lấy từ trường đơn vị tính. | Đơn vị tính (product_uom) | [Code] |
| Opening Balance | Opening Balance | `t-out=formatLang(line['last_invt_qty'], line['qty_dp'])` | Số dư tồn kho đầu kỳ. | Định dạng giá trị tồn kho cuối kỳ trước đó (last_invt_qty) với số thập phân của loại tiền tệ. | Số dư tồn kho đầu kỳ (last_invt_qty) | [Code] |
| Stock-In | Stock-In | `t-out=formatLang(line['last_invt_val'], line['decimal_places'])` | Số lượng nhập kho. | Định dạng giá trị nhập kho (last_invt_val) với số thập phân của loại tiền tệ. | Số lượng nhập kho (last_invt_val) | [Code] |
| Stock-Out | Stock-Out | `t-out=formatLang(line['stock_in_qty'], line['qty_dp'])` | Số lượng xuất kho. | Lấy giá trị từ trường stock_in_qty. | Số lượng xuất kho (stock_in_qty) | [Code] |
| Ending Balance | Ending Balance | `t-out=formatLang(line['stock_in_val'], line['decimal_places'])` | Số dư cuối kỳ. | Lấy giá trị từ trường stock_in_val. | Số dư cuối kỳ (stock_in_val) | [Code] |
| Quantity | Quantity | `t-out=formatLang(line['stock_out_qty'], line['qty_dp'])` | Số lượng. | Lấy giá trị từ trường stock_out_qty. | Số lượng (stock_out_qty) | [Code] |
| Value | Value | `t-out=formatLang(line['stock_out_val'], line['decimal_places'])` | Giá trị. | Lấy giá trị từ trường stock_out_val. | Giá trị (stock_out_val) | [Code] |
| Quantity | Quantity | `t-out=formatLang(line['cur_invt_qty'], line['qty_dp'])` | Số lượng tồn kho hiện tại. | Lấy từ trường cur_invt_qty và định dạng theo số thập phân của đơn vị tính. | Số lượng tồn hiện tại (cur_invt_qty) | [Code] |
| Value | Value | `t-out=formatLang(line['cur_invt_val'], line['decimal_places'])` | Giá trị tồn kho hiện tại. | Lấy từ trường cur_invt_val và định dạng theo số thập phân của đơn vị tiền tệ. | Giá trị tồn hiện tại (cur_invt_val) | [Code] |
| Quantity | Quantity | - | Số lượng tồn kho hiện tại. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Value | Value | - | Giá trị tồn kho hiện tại. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Quantity | Quantity | - | Số lượng tồn kho hiện tại. | Lấy từ trường last_invt_qty. | Số lượng tồn kho hiện tại (last_invt_qty) | [Code] |
| Value | Value | - | Giá trị tồn kho hiện tại. | Lấy từ trường last_invt_val. | Giá trị tồn kho hiện tại (last_invt_val) | [Code] |
| (cột 19) | - | - | Số lượng tồn kho hiện tại. | Lấy từ trường cur_invt_qty. | Số lượng tồn kho hiện tại (cur_invt_qty) | [Code] |
| A | A | - | Giá trị tồn kho hiện tại. | Lấy từ trường cur_invt_val. | Giá trị tồn kho hiện tại (cur_invt_val) | [Code] |
| B | B | - | Giá trị tồn kho cuối kỳ. | Lấy giá trị từ trường last_invt_val. | Giá trị tồn kho cuối kỳ (last_invt_val) | [Code] |
| C | C | - | Giá trị nhập kho. | Lấy giá trị từ trường stock_in_val. | Giá trị nhập kho (stock_in_val) | [Code] |
| D | D | - | Giá trị xuất kho. | Lấy giá trị từ trường stock_out_val. | Giá trị xuất kho (stock_out_val) | [Code] |
| E | E | - | Giá trị tồn kho hiện tại. | Lấy giá trị từ trường cur_invt_val. | Giá trị tồn kho hiện tại (cur_invt_val) | [Code] |
| (1) | (1) | - | Giá trị tồn kho cuối kỳ. | Lấy giá trị từ trường last_invt_val. | Giá trị tồn kho cuối kỳ (last_invt_val) | [Code] |
| (2) | (2) | - | Giá trị nhập kho. | Lấy giá trị từ trường stock_in_val. | Giá trị nhập kho (stock_in_val) | [Code] |
| (3) | (3) | - | Giá trị xuất kho. | Lấy giá trị từ trường stock_out_val. | Giá trị xuất kho (stock_out_val) | [Code] |
| (4) | (4) | - | Giá trị tồn kho hiện tại. | Lấy giá trị từ trường cur_invt_val. | Giá trị tồn kho hiện tại (cur_invt_val) | [Code] |
| (5) | (5) | - | Cột này hiển thị giá trị của cột (5) | Lấy giá trị từ trường last_invt_val. | Giá trị của cột (5) (last_invt_val) | [Code] |
| (6) | (6) | - | Cột này hiển thị giá trị của cột (6) | Lấy giá trị từ trường stock_in_val. | Giá trị của cột (6) (stock_in_val) | [Code] |
| (7) | (7) | - | Cột này hiển thị giá trị của cột (7) | Lấy giá trị từ trường stock_out_val. | Giá trị của cột (7) (stock_out_val) | [Code] |
| (8) | (8) | - | [?] | Lấy giá trị từ trường cur_invt_val. | Giá trị của cột (8) (cur_invt_val) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo in không có số dư đầu/cuối kỳ.

Báo cáo in có dòng tổng riêng. Dòng tổng này hiển thị tại dòng cuối cùng của mỗi nhóm sản phẩm hoặc kho (tùy thuộc vào cách phân loại dữ liệu trong báo cáo).

Bảng cột

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Số | No. | `ordinal_number` | Số thứ tự của dòng | Số thứ tự tăng dần | Số của dòng |
| Mã sản phẩm | Product Ref. | `product_code` | Mã định danh của sản phẩm | Lấy từ dữ liệu sản phẩm | Mã sản phẩm (`product_code`) |
| Sản phẩm | Product | `product_name` | Tên của sản phẩm | Lấy từ dữ liệu sản phẩm | Tên sản phẩm (`product_name`) |
| Số lô/Số series | Lot/Serial Number | `serial_number` | Số định danh lô hoặc số series | Lấy từ dữ liệu sản phẩm | Số lô/Số series (`serial_number`) |
| Mô tả lô | Lot/Serial Description | `invoice_description` | Mô tả chi tiết của lô | Lấy từ dữ liệu sản phẩm | Mô tả lô (`invoice_description`) |
| Đơn vị tính | UoM | `product_uom` | Đơn vị đo lường của sản phẩm | Lấy từ dữ liệu sản phẩm | Đơn vị tính (`product_uom`) |
| Số dư tồn kho | Opening Balance | `last_invt_val` | Giá trị tồn kho tại thời điểm bắt đầu | Lấy từ dữ liệu tồn kho | Giá trị tồn kho (`last_invt_val`) |
| Nhập kho | Stock-In | `stock_in_val` | Giá trị nhập kho trong kỳ | Lấy từ dữ liệu nhập kho | Giá trị nhập kho (`stock_in_val`) |
| Xuất kho | Stock-Out | `stock_out_val` | Giá trị xuất kho trong kỳ | Lấy từ dữ liệu xuất kho | Giá trị xuất kho (`stock_out_val`) |
| Tồn kho hiện tại | Ending Balance | `cur_invt_val` | Giá trị tồn kho tại thời điểm kết thúc | Lấy từ dữ liệu tồn kho | Giá trị tồn kho hiện tại (`cur_invt_val`) |
| Số lượng | Quantity | `stock_in_qty` | Số lượng nhập kho | Lấy từ dữ liệu nhập kho | Số lượng nhập kho (`stock_in_qty`) |
| Giá trị | Value | `stock_in_val` | Giá trị nhập kho | Lấy từ dữ liệu nhập kho | Giá trị nhập kho (`stock_in_val`) |
| Số lượng | Quantity | `stock_out_qty` | Số lượng xuất kho | Lấy từ dữ liệu xuất kho | Số lượng xuất kho (`stock_out_qty`) |
| Giá trị | Value | `stock_out_val` | Giá trị xuất kho | Lấy từ dữ liệu xuất kho | Giá trị xuất kho (`stock_out_val`) |
| Số lượng | Quantity | `cur_invt_qty` | Số lượng tồn kho hiện tại | Lấy từ dữ liệu tồn kho | Số lượng tồn kho hiện tại (`cur_invt_qty`) |
| Giá trị | Value | `cur_invt_val` | Giá trị tồn kho hiện tại | Lấy từ dữ liệu tồn kho | Giá trị tồn kho hiện tại (`cur_invt_val`) |

So sánh các cách xuất

*   Xem trực tiếp trên màn hình: Hiển thị các cột dữ liệu tương tự như báo cáo in nhưng không có định dạng mẫu in cố định.
*   In PDF: Hiển thị đầy đủ các cột theo mẫu in `report_c200_s11dn`. Dòng tổng được hiển thị ở cuối mỗi nhóm.
*   Xuất Excel: Hiện tại chưa có dữ kiện về cách xuất Excel cho báo cáo này [?].

## 9. Ví dụ
| No. | Product Ref. | Product | Lot/Serial Number | Lot/Serial Description | UoM | Opening Balance | Stock-In | Stock-Out | Ending Balance | Quantity | Value | Quantity | Value |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P001 | Sản phẩm A | L001 | Lô hàng tháng 1 | Cái | 10 | 50 | 20 | 40 | 20 | 2000 | 40 | 4000 |
| 2 | P002 | Sản phẩm B | L002 | Lô hàng tháng 2 | Cái | 0 | 100 | 30 | 70 | 30 | 3000 | 70 | 7000 |
| 3 | P003 | Sản phẩm C | L003 | Lô hàng tháng 3 | Cái | 5 | 10 | 5 | 10 | 5 | 500 | 10 | 1000 |

Phép tính kiểm tra:
10 (Opening Balance) + 50 (Stock-In) - 20 (Stock-Out) = 40 (Ending Balance)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 12. Hỏi đáp
#### Cột No. lấy từ đâu?
Lấy giá trị từ biến ordinal_number cộng thêm 1. Nguồn: Số thứ tự. Xem mục 7.

#### Cột Product Ref. lấy từ đâu?
Lấy từ trường product_code. Nguồn: Mã sản phẩm. Xem mục 7.

#### Cột Product lấy từ đâu?
Lấy từ trường product_name. Nguồn: Tên sản phẩm. Xem mục 7.

#### Cột Lot/Serial Number lấy từ đâu?
Lấy từ trường Số lô/số series của dòng sản phẩm. Nguồn: Số lô/số series. Xem mục 7.

#### Cột Lot/Serial Description lấy từ đâu?
Lấy từ trường mô tả lô/số series. Nguồn: Mô tả lô/số series. Xem mục 7.

#### Vì sao báo cáo không có số dư đầu/cuối kỳ?
Báo cáo in không bao gồm số dư đầu kỳ và số dư cuối kỳ.

#### Vì sao báo cáo có dòng tổng riêng?
Báo cáo in có dòng tổng riêng tại dòng cuối cùng của mỗi nhóm sản phẩm hoặc kho.

#### Vì sao báo cáo in theo chứng từ đang chọn?
Khi không có bộ lọc, báo cáo in theo chứng từ đang chọn.

#### Vì sao báo cáo thiếu dòng?
Báo cáo in theo chứng từ đang chọn khi không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
