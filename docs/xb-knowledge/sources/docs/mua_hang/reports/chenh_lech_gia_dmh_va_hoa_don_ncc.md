---
title: Chênh lệch giá ĐMH và hóa đơn NCC
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: xb_purchase_stock:purchase.bill.price.diff.report
do_tin_cay: Code
cap_nhat: 2026-12-02
nguon: ollama
---
# Chênh lệch giá ĐMH và hóa đơn NCC

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-12-02 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Chênh lệch giá ĐMH và hóa đơn NCC được sử dụng để đối soát sự khác biệt giữa đơn giá trên đơn mua hàng và đơn giá thực tế trên hóa đơn nhập kho. Bộ phận mua hàng và kế toán sử dụng báo cáo này để kiểm soát biến động giá và đảm bảo tính chính xác của dữ liệu nhập hàng. Hệ thống lấy dữ liệu từ các dòng hóa đơn nhập kho có liên kết với đơn mua hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và dạng cây. Hệ thống hỗ trợ xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
Dữ liệu được đưa vào báo cáo bao gồm:
- Dữ liệu từ các dòng bút toán hóa đơn mua hàng (`account_move_line`) có liên kết với đơn mua hàng (`purchase_line_id`) và đơn mua hàng (`purchase_order`).
- Các dòng bút toán phải thuộc loại `in_invoice` (Hóa đơn mua), `in_refund` (Hoàn tiền mua), hoặc `in_receipt` (Nhận hàng) và có trạng thái khác `cancel` (Đã hủy).
- Chỉ lấy các dòng có loại hiển thị là sản phẩm (`product`) và có thông tin sản phẩm (`product_id`) cũng như dòng đơn mua hàng (`purchase_line_id`).
- Dữ liệu được kết hợp với thông tin đơn vị tính từ các đơn vị đo lường (`uom_uom`) để quy đổi đơn giá và số lượng.
- Dữ liệu nhập kho được lấy từ các chuyển động kho (`stock_move`) có trạng thái `done` thuộc loại nhập kho (`incoming`) và có liên kết với dòng đơn mua hàng.
- Các dòng không có liên kết với đơn mua hàng hoặc không có sản phẩm sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các dòng hóa đơn nhập hàng có liên kết với đơn mua hàng. Dữ liệu được nhóm theo đơn hàng và sản phẩm để so sánh giá giữa đơn mua và hóa đơn thực tế.

Báo cáo được sắp xếp theo thứ tự:
1. Ngày hóa đơn: Sắp xếp theo thời gian phát sinh hóa đơn.
2. Đơn mua hàng: Nhóm các dòng thuộc cùng một đơn mua.
3. Sản phẩm: Sắp xếp các sản phẩm trong cùng đơn mua.

Dòng tổng được hiển thị ở cuối mỗi nhóm sản phẩm để tổng hợp chênh lệch giá của sản phẩm đó.

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Hóa đơn NCC | Vendor Bill | `move_id` | Số của bút toán kế toán (account.move.name) [?] | Lấy từ trường move_id | Số của bút toán (move_id) | [Code] |
| Đơn mua hàng | Purchase Order | `purchase_order_id` | Số của đơn mua hàng (purchase.order.name) [?] | Lấy từ trường purchase_order_id | Số của đơn mua hàng (purchase_order_id) | [Code] |
| Dòng đơn mua hàng | Purchase Order Line | `purchase_line_id` | Số của dòng đơn mua hàng (purchase.order.line.name) [?] | Lấy từ trường purchase_line_id | [?] | [Code] |
| Sản phẩm | Product | `product_id` | Số của sản phẩm (product.product.name) [?] | Lấy từ trường product_id | Số của sản phẩm (product_id) | [Code] |
| Nhà cung cấp | Vendor | `partner_id` | Cho biết nhà cung cấp của hóa đơn. | Lấy từ trường partner_id trên hóa đơn. | Nhà cung cấp (partner_id) | [Code] |
| Công ty | Company | `company_id` | Cho biết công ty quản lý hóa đơn. | Lấy từ trường company_id trên hóa đơn. | Công ty (company_id) | [Code] |
| Tiền tệ | Currency | `currency_id` | Cho biết loại tiền tệ của hóa đơn. | Lấy từ trường currency_id trên hóa đơn. | Tiền tệ (currency_id) | [Code] |
| Ngày hóa đơn | Bill Date | `invoice_date` | Cho biết ngày lập hóa đơn. | Lấy từ trường invoice_date trên hóa đơn, nếu trống lấy từ trường date. | Ngày hóa đơn (invoice_date) | [Code] |
| Đơn giá ĐMH | PO Unit Price | `po_price_unit` | Đơn giá của dòng đơn mua hàng. | Lấy giá đơn vị của dòng đơn mua hàng nhân với tỷ lệ quy đổi đơn vị tính (UoM) và tỷ lệ quy đổi ngoại tệ (tỷ giá). | Đơn giá đơn mua hàng (pol.price_unit) | [Code] |
| Đơn giá hóa đơn | Bill Unit Price | `bill_price_unit` | Đơn giá của dòng hóa đơn. | Lấy giá đơn vị của dòng hóa đơn nhân với (1 trừ đi phần trăm chiết khấu) và nhân với 1 nếu loại giao dịch là hóa đơn nhập hoặc -1 nếu là hoàn tiền. | Đơn giá hóa đơn (aml.price_unit) | [Code] |
| Số lượng nhận | Receipt Qty | `picking_qty` | Số lượng hàng hóa đã nhận thực tế. | Lấy tổng số lượng nhận từ các phiếu nhập kho có trạng thái hoàn tất chia cho tỷ lệ quy đổi đơn vị tính của dòng hóa đơn. | Số lượng nhận (receipt.picking_qty_factor) | [Code] |
| Số lượng hóa đơn | Bill Qty | `bill_qty` | Số lượng của dòng hóa đơn. | Lấy số lượng của dòng hóa đơn. | Số lượng hóa đơn (aml.quantity) | [Code] |
| Chênh lệch đơn giá | Unit Price Diff | `unit_price_diff` | Cho biết sự chênh lệch giữa đơn giá hóa đơn và đơn giá đơn mua hàng. | Lấy đơn giá hóa đơn trừ đơn giá đơn mua hàng. Đơn giá hóa đơn được tính bằng đơn giá sản phẩm trên hóa đơn nhân với (1 - chiết khấu/100) và nhân với hệ số loại đơn vị tính. | Chênh lệch đơn giá (unit_price_diff) | [Code] |
| Các lớp chênh lệch giá | Price Difference Layers | `price_diff_layer_ids` | Cho biết các lớp chênh lệch giá của sản phẩm. | Chưa xác định [?] | Các lớp chênh lệch giá (price_diff_layer_ids) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Công thức tính:
`Giá đơn vị hóa đơn` - `Giá đơn vị đơn mua hàng`
Trong đó:
- Giá đơn vị hóa đơn: `Giá đơn vị` của dòng hóa đơn nhân với `(1.0 - Chiết khấu / 100.0)` và nhân với `-1` nếu loại bút toán là `Hoàn tiền`.
- Giá đơn vị đơn mua hàng: `Giá đơn vị` của dòng đơn mua hàng nhân với `(Hệ số đơn vị tính đơn mua hàng / Hệ số đơn vị tính hóa đơn)` và nhân với `(Tỷ giá hóa đơn / Tỷ giá đơn mua hàng)`.
- Tỷ giá hóa đơn: Tỷ giá của loại tiền tệ trên hóa đơn tại ngày hóa đơn (hoặc ngày bút toán nếu không có ngày hóa đơn).
- Tỷ giá đơn mua hàng: Tỷ giá của loại tiền tệ trên đơn mua hàng tại ngày hóa đơn (hoặc ngày bút toán nếu không có ngày hóa đơn).

Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

Quy tắc làm tròn
Chưa xác định [?].

Quy tắc ngày
Hệ thống lấy ngày hóa đơn, nếu không có ngày hóa đơn thì lấy ngày bút toán.

## 9. Ví dụ
| Hóa đơn NCC | Đơn mua hàng | Dòng đơn mua hàng | Sản phẩm | Nhà cung cấp | Công ty | Tiền tệ | Ngày hóa đơn | Đơn giá ĐMH | Đơn giá hóa đơn | Số lượng nhận | Số lượng hóa đơn | Chênh lệch đơn giá | Các lớp chênh lệch giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INV/2023/001 | PO/2023/001 | PO/2023/001/0001 | Sản phẩm A | NCC 01 | Công ty A | VND | 01/01/2023 | 100 | 90 | 10 | 10 | -10 | 1 |
| INV/2023/002 | PO/2023/002 | PO/2023/002/0001 | Sản phẩm B | NCC 01 | Công ty A | VND | 02/01/2023 | 200 | 200 | 5 | 5 | 0 | 1 |
| INV/2023/003 | PO/2023/003 | PO/2023/003/0001 | Sản phẩm C | NCC 02 | Công ty A | USD | 03/01/2023 | 500 | 450 | 10 | 10 | -50 | 1 |

Phép tính kiểm tra:
100 (Đơn giá ĐMH) - 90 (Đơn giá hóa đơn) = -10 (Chênh lệch đơn giá)
200 (Đơn giá ĐMH) - 200 (Đơn giá hóa đơn) = 0 (Chênh lệch đơn giá)
500 (Đơn giá ĐMH) - 450 (Đơn giá hóa đơn) = -50 (Chênh lệch đơn giá)

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Đơn giá ĐMH lấy từ đâu?
Lấy giá đơn vị của dòng đơn mua hàng nhân với tỷ lệ quy đổi đơn vị tính (UoM) và tỷ lệ quy đổi ngoại tệ (tỷ giá). Nguồn: Đơn giá đơn mua hàng. Xem mục 7.

#### Cột Đơn giá hóa đơn lấy từ đâu?
Lấy giá đơn vị của dòng hóa đơn nhân với (1 trừ đi phần trăm chiết khấu) và nhân với 1 nếu loại giao dịch là hóa đơn nhập hoặc -1 nếu là hoàn tiền. Nguồn: Đơn giá hóa đơn. Xem mục 7.

#### Cột Số lượng nhận lấy từ đâu?
Lấy tổng số lượng nhận từ các phiếu nhập kho có trạng thái hoàn tất chia cho tỷ lệ quy đổi đơn vị tính của dòng hóa đơn. Nguồn: Số lượng nhận. Xem mục 7.

#### Cột Số lượng hóa đơn lấy từ đâu?
Lấy số lượng của dòng hóa đơn. Nguồn: Số lượng hóa đơn. Xem mục 7.

#### Cột Chênh lệch đơn giá lấy từ đâu?
Lấy đơn giá hóa đơn trừ đơn giá đơn mua hàng. Đơn giá hóa đơn được tính bằng đơn giá sản phẩm trên hóa đơn nhân với (1 - chiết khấu/100) và nhân với hệ số loại đơn vị tính. Nguồn: Chênh lệch đơn giá. Xem mục 7.

#### Vì sao số tổng của báo cáo khác với tổng giá trị hóa đơn?
Số tổng được tính bằng cách lấy Giá đơn vị hóa đơn trừ đi Giá đơn vị đơn mua hàng. Giá đơn vị hóa đơn được tính từ Giá đơn vị của dòng hóa đơn nhân với (1.0 - Chiết khấu / 100.0) và nhân với -1 nếu loại bút toán là Hoàn tiền.

#### Vì sao báo cáo lấy ngày hóa đơn làm chuẩn?
Hệ thống lấy ngày hóa đơn làm chuẩn, nếu không có ngày hóa đơn thì lấy ngày bút toán.

#### Vì sao báo đơn vị đơn mua hàng được tính toán khác với giá trị hóa đơn?
Vì sao báo cáo tính Giá đơn vị đơn mua hàng dựa trên (Hệ số đơn vị tính đơn mua hàng / Hệ số đơn vị tính hóa đơn) và (Tỷ giá hóa đơn / Tỷ giá đơn mua hàng).

#### Vì sao báo cáo thiếu dòng?
Người dùng cần sử dụng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7 để lọc dữ liệu báo cáo.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
