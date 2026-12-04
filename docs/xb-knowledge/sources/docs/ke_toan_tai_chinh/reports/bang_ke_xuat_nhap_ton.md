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
Báo cáo Bảng kê Xuất-Nhập-Tồn được sử dụng để tổng hợp và theo dõi biến động hàng hóa trong kho theo thời kỳ. Báo cáo này phục vụ cho bộ phận Kho và Kế toán để kiểm soát số lượng tồn kho thực tế và giá trị hàng hóa. Dữ liệu được trích xuất từ các chứng từ nhập kho, xuất kho và số dư tồn kho hiện tại của sản phẩm.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Nút In trên chứng từ | Người xem được chứng từ |

## 3. Các cách xem và khác biệt
In từ nút In (menu In) trên danh sách hoặc form chứng từ. File tải về: PDF. Chọn nhiều chứng từ thì mỗi chứng từ ra một file/trang riêng. [Code]

## 4. Bộ lọc và ảnh hưởng
Không có bộ lọc. Báo cáo in theo chứng từ đang chọn.

## 5. Dữ liệu nào được đưa vào
*   Báo cáo được in từ dữ liệu của C200_S11D.
*   Vòng lặp `line in lines` sinh ra các dòng dữ liệu từ kết quả truy vấn lịch sử tồn kho.
*   Hệ thống kiểm tra và nhóm các dòng theo kho (`warehouse_id`) để hiển thị dòng tiêu đề phân đoạn.
*   Dòng tổng được thêm vào cuối mỗi nhóm sản phẩm hoặc cuối báo cáo dựa trên chỉ số dòng cuối cùng.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Bảng kê Xuất-Nhập-Tồn

Phần đầu của báo cáo bao gồm các hàng tiêu đề với 18 cột. Các cột này bao gồm: Số thứ tự, Mã sản phẩm, Sản phẩm, Số lô/Số series, Mô tả lô/Số series, Đơn vị tính, Số dư tồn kho đầu kỳ, Nhập kho, Xuất kho, Số dư tồn kho cuối kỳ, Số lượng, Giá trị, Số lượng, Giá trị, Số lượng, Giá trị, Số lượng, Giá trị, và các cột phụ trợ A, B, C, D, E cùng các cột đánh số từ (1) đến (8).

Phần thân của báo cáo hiển thị các dòng dữ liệu được lặp qua từ danh sách kết quả truy vấn. Mỗi dòng bao gồm:
- Số thứ tự
- Mã sản phẩm
- Tên sản phẩm
- Số lô/Số series
- Mô tả lô/Số series
- Đơn vị tính
- Số dư tồn kho đầu kỳ
- Nhập kho
- Xuất kho
- Số dư tồn kho cuối kỳ
- Số lượng
- Giá trị
- Số lượng
- Giá trị
- Số lượng
- Giá trị
- Số lượng
- Giá trị

Các dòng dữ liệu được sắp xếp theo thứ tự chứng từ được chọn. Hệ thống thực hiện nhóm dữ liệu theo kho hàng; mỗi khi thay đổi kho hàng, một dòng tiêu đề nhóm sẽ được chèn vào trước các dòng sản phẩm thuộc kho đó.

Phần cuối của báo cáo bao gồm dòng tổng cho các cột:
- Số dư tồn kho đầu kỳ
- Nhập kho
- Xuất kho
- Số dư tồn kho cuối kỳ

> **Lưu ý:** Các dòng tổng chỉ hiển thị cho các cột giá trị tương ứng.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| No. | No. | `t-esc=ordinal_number ; t-value=ordinal_number + 1` | Số thứ tự của dòng trong báo cáo. | Lấy giá trị từ biến ordinal_number cộng thêm 1. | Số thứ tự (ordinal_number) | [Code] |
| Product Ref. | Product Ref. | `t-esc=line['product_code']` | Mã sản phẩm. | Lấy từ trường product_code. | Mã sản phẩm (product_code) | [Code] |
| Product | Product | `t-esc=line['product_name']` | Tên sản phẩm. | Lấy từ trường product_name. | Tên sản phẩm (product_name) | [Code] |
| Lot/Serial Number | Lot/Serial Number | `t-esc=line['serial_number']` | Số lô/số series | Lấy từ trường Số lô/số series trên bản ghi | Số lô/số series (serial_number) | [Code] |
| Lot/Serial Description | Lot/Serial Description | `t-esc=line['invoice_description']` | Mô tả lô/số series của sản phẩm. | Lấy từ trường mô tả lô/số series. | Mô tả lô/số series (invoice_description) | [Code] |
| UoM | UoM | `t-esc=line['product_uom']` | Đơn vị tính của sản phẩm. | Lấy từ trường đơn vị tính. | Đơn vị tính (product_uom) | [Code] |
| Opening Balance | Opening Balance | `t-out=formatLang(line['last_invt_qty'], line['qty_dp'])` | Số dư tồn kho đầu kỳ. | Định dạng số lượng tồn kho cuối kỳ trước đó lấy từ trường last_invt_qty. | Số dư tồn kho đầu kỳ (last_invt_qty) | [Code] |
| Stock-In | Stock-In | `t-out=formatLang(line['last_invt_val'], line['decimal_places'])` | Giá trị nhập kho. | Định dạng giá trị nhập kho lấy từ trường last_invt_val. | Giá trị nhập kho (last_invt_val) | [Code] |
| Stock-Out | Stock-Out | `t-out=formatLang(line['stock_in_qty'], line['qty_dp'])` | Số lượng xuất kho. | Lấy từ trường stock_in_qty. | Số lượng xuất kho (stock_in_qty) | [Code] |
| Ending Balance | Ending Balance | `t-out=formatLang(line['stock_in_val'], line['decimal_places'])` | Số dư cuối kỳ. | Lấy từ trường stock_in_val. | Số dư cuối kỳ (stock_in_val) | [Code] |
| Quantity | Quantity | `t-out=formatLang(line['stock_out_qty'], line['qty_dp'])` | Số lượng. | Lấy từ trường stock_out_qty. | Số lượng (stock_out_qty) | [Code] |
| Value | Value | `t-out=formatLang(line['stock_out_val'], line['decimal_places'])` | Giá trị. | Lấy từ trường stock_out_val. | Giá trị (stock_out_val) | [Code] |
| Quantity | Quantity | `t-out=formatLang(line['cur_invt_qty'], line['qty_dp'])` | Số lượng tồn kho hiện tại. | Lấy từ trường cur_invt_qty và định dạng theo số thập phân của đơn vị tính. | Số lượng tồn kho hiện tại (cur_invt_qty) | [Code] |
| Value | Value | `t-out=formatLang(line['cur_invt_val'], line['decimal_places'])` | Giá trị tồn kho hiện tại. | Lấy từ trường cur_invt_val và định dạng theo số thập phân của đơn vị tiền tệ. | Giá trị tồn kho hiện tại (cur_invt_val) | [Code] |
| Quantity | Quantity | - | Số lượng tồn kho hiện tại. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Value | Value | - | Giá trị tồn kho hiện tại. | Chưa xác định [?] | Chưa xác định [?] | [?] |
| Quantity | Quantity | - | Số lượng tồn kho hiện tại. | Lấy từ trường last_invt_qty. | Số lượng tồn kho hiện tại (last_invt_qty) | [Code] |
| Value | Value | - | Giá trị tồn kho hiện tại. | Lấy từ trường last_invt_val. | Giá trị tồn kho hiện tại (last_invt_val) | [Code] |
| (cột 19) | - | - | Số lượng tồn kho hiện tại. | Lấy từ trường cur_invt_qty. | Số lượng tồn kho hiện tại (cur_invt_qty) | [Code] |
| A | A | - | Giá trị tồn kho hiện tại. | Lấy từ trường cur_invt_val. | Giá trị tồn kho hiện tại (cur_invt_val) | [Code] |
| B | B | - | Giá trị tồn kho cuối kỳ. | Lấy từ trường last_invt_val. | Giá trị tồn kho cuối kỳ (last_invt_val) | [Code] |
| C | C | - | Giá trị nhập kho. | Lấy từ trường stock_in_val. | Giá trị nhập kho (stock_in_val) | [Code] |
| D | D | - | Giá trị xuất kho. | [?] | Giá trị xuất kho (stock_out_val) | [Code] |
| E | E | - | Giá trị tồn kho hiện tại. | Lấy từ trường cur_invt_val. | Giá trị tồn kho hiện tại (cur_invt_val) | [Code] |
| (1) | (1) | - | Giá trị tồn kho cuối kỳ. | Lấy giá trị từ trường last_invt_val. | Giá trị tồn kho cuối kỳ (last_invt_val) | [Code] |
| (2) | (2) | - | Giá trị nhập kho. | Lấy giá trị từ trường stock_in_val. | Giá trị nhập kho (stock_in_val) | [Code] |
| (3) | (3) | - | Giá trị xuất kho. | Lấy giá trị từ trường stock_out_val. | Giá trị xuất kho (stock_out_val) | [Code] |
| (4) | (4) | - | [?] | Lấy giá trị từ trường cur_invt_val. | Giá trị tồn kho hiện tại (cur_invt_val) | [Code] |
| (5) | (5) | - | Cột này hiển thị giá trị của cột (5) | Lấy giá trị từ trường last_invt_val (line['last_invt_val']) | Giá trị tồn kho cuối kỳ (last_invt_val) | [Code] |
| (6) | (6) | - | Cột này hiển thị giá trị của cột (6) | Lấy giá trị từ trường stock_in_val (line['stock_in_val']) | Giá trị nhập kho (stock_in_val) | [Code] |
| (7) | (7) | - | Cột này hiển thị giá trị của cột (7) | Lấy giá trị từ trường stock_out_val (line['stock_out_val']) | Giá trị xuất kho (stock_out_val) | [Code] |
| (8) | (8) | - | Cột này hiển thị giá trị của cột (8) | Lấy giá trị từ trường cur_invt_val (line['cur_invt_val']) | Giá trị tồn kho hiện tại (cur_invt_val) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Báo cáo in không có số dư đầu/cuối kỳ.

Báo cáo in có dòng tổng riêng. Dòng tổng này hiển thị tại dòng cuối cùng của mỗi nhóm kho.

| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Số dư đầu kỳ | Opening Balance | `last_invt_val` | Giá trị tồn kho trước thời điểm báo cáo | Chưa xác định [?] | Chưa xác định [?] |
| Nhập | Stock-In | `stock_in_val` | Giá trị nhập trong kỳ | Chưa xác định [?] | Chưa xác định [?] |
| Xuất | Stock-Out | `stock_out_val` | Giá trị xuất trong kỳ | Chưa xác định [?] | Chưa xác định [?] |
| Số dư cuối kỳ | Ending Balance | `cur_invt_val` | Giá trị tồn kho tại thời điểm báo cáo | Chưa xác định [?] | Chưa xác định [?] |
| Tổng | Sum | `last_invt_val` | Tổng giá trị tồn kho trước thời điểm báo cáo | Chưa xác định [?] | Chưa xác định [?] |
| Tổng | Sum | `stock_in_val` | Tổng giá trị nhập trong kỳ | Chưa xác định [?] | Chưa xác định [?] |
| Tổng | Sum | `stock_out_val` | Tổng giá trị xuất trong kỳ | Chưa xác định [?] | Chưa xác định [?] |
| Tổng | Sum | `cur_invt_val` | Tổng giá trị tồn kho tại thời điểm báo cáo | Chưa xác định [?] | Chưa xác định [?] |

> **Lưu ý:** Dòng tổng được tính toán và hiển thị dựa trên dữ liệu của từng kho. Hệ thống thực hiện cộng dồn giá trị từ các dòng sản phẩm thuộc cùng một kho để tạo thành dòng tổng cho kho đó.

## 9. Ví dụ
| No. | Product Ref. | Product | Lot/Serial Number | Lot/Serial Description | UoM | Opening Balance | Stock-In | Stock-Out | Ending Balance | Quantity | Value | Quantity | Value |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P001 | Sản phẩm A | L001 | Lô hàng tháng 1 | Cái | 10 | 50 | 20 | 40 | 20 | 1000 | 40 | 2000 |
| 2 | P002 | Sản phẩm B | L002 | Lô hàng tháng 2 | Cái | 0 | 100 | 30 | 70 | 30 | 1500 | 70 | 3500 |
| 3 | P003 | Sản phẩm C | L003 | Lô hàng tháng 3 | Cái | 50 | 20 | 10 | 60 | 10 | 500 | 60 | 3000 |

Kiểm tra phép tính:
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
Lấy từ trường Số lô/số series trên bản ghi. Nguồn: Số lô/số series. Xem mục 7.

#### Cột Lot/Serial Description lấy từ đâu?
Lấy từ trường mô tả lô/số series. Nguồn: Mô tả lô/số series. Xem mục 7.

#### Vì sao báo cáo thiếu dòng Số dư đầu kỳ và Số dư cuối kỳ?
Báo cáo in không có số dư đầu/cuối kỳ.

#### Vì sao báo cáo có dòng Tổng riêng?
Báo cáo in có dòng Tổng riêng hiển thị tại dòng cuối cùng của mỗi nhóm kho.

#### Vì sao báo cáo không hiển thị kết quả lọc?
Báo cáo in theo chứng từ đang chọn vì không có bộ lọc.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kế toán & Tài chính](../menus/ke_toan_tai_chinh.md)
