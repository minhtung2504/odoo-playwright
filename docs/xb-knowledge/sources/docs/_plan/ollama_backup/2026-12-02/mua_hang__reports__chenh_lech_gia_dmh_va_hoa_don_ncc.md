---
title: Chênh lệch giá ĐMH và hóa đơn NCC
linh_vuc: Mua hàng
loai: bao_cao
bao_cao: -
report_id: xb_purchase_stock:purchase.bill.price.diff.report
do_tin_cay: Code
cap_nhat: 2026-11-29
nguon: ollama
---
# Chênh lệch giá ĐMH và hóa đơn NCC

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-29 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: [?]
- Ai mở được: [?]
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo Chênh lệch giá ĐM và hóa đơn NCC dùng để so sánh sự khác biệt giữa đơn giá trên Đơn mua hàng và giá trên Hóa đơn nhập kho. Bộ phận mua hàng và kế toán sử dụng báo cáo này để kiểm soát biến động giá mua và phát hiện các sai lệch trong quá trình nhập hàng. Dữ liệu báo cáo được lấy từ các dòng của Hóa đơn nhập kho có liên kết với Đơn mua hàng.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 3. Các cách xem và khác biệt
Báo cáo hiển thị dưới dạng bảng phân tích và cho phép xem theo kiểu cây. Người dùng có thể xuất báo cáo ra định dạng PDF và Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu được lấy từ các dòng của chứng từ hóa đơn (Account Move Line) có liên kết với đơn mua hàng (Purchase Order Line).
*   Hệ thống chỉ chọn các dòng hóa đơn có loại chứng từ là hóa đơn mua vào (in_invoice), hoàn tiền mua vào (in_refund) hoặc nhập kho (in_receipt).
*   Các dòng hóa đơn phải ở trạng thái không bị hủy (không phải là 'cancel') và có loại hiển thị là sản phẩm (product).
*   Dòng hóa đơn phải có thông tin liên kết với đơn mua hàng và có sản phẩm đi kèm.
*   Dữ liệu được kết hợp với thông tin đơn vị tính từ đơn vị đo lường (UoM) và số lượng thực nhập từ các phiếu nhập kho (Stock Move) có trạng thái hoàn tất (done) và loại phiếu là nhập kho (incoming).
*   Các dòng không có liên kết với đơn mua hàng hoặc không có sản phẩm sẽ bị loại bỏ khỏi báo cáo.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo hiển thị danh sách các dòng hóa đơn nhập hàng có sự chênh lệch giữa đơn giá trên đơn mua hàng và đơn giá trên hóa đơn.

Báo cáo được chia thành các nhóm dữ liệu dựa trên sản phẩm và đơn mua hàng. Các dòng dữ liệu được sắp xếp theo thứ tự thời gian của ngày hóa đơn.

Dòng tổng được hiển thị ở cuối mỗi nhóm sản phẩm hoặc đơn mua hàng tùy thuộc vào cách nhóm dữ liệu. [?]

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Hóa đơn NCC | Vendor Bill | `move_id` | Hóa đơn NCC | Lấy từ hóa đơn | ID của bút toán (move_id) | [Code] |
| Đơn mua hàng | Purchase Order | `purchase_order_id` | Đơn mua hàng | Lấy từ đơn mua hàng | ID của đơn mua hàng (purchase_order_id) | [Code] |
| Dòng đơn mua hàng | Purchase Order Line | `purchase_line_id` | Dòng đơn mua hàng | Lấy từ dòng đơn mua hàng | ID của dòng đơn mua hàng (purchase_line_id) | [Code] |
| Sản phẩm | Product | `product_id` | Sản phẩm | [?] | ID của sản phẩm (product_id) | [Code] |
| Nhà cung cấp | Vendor | `partner_id` | Nhà cung cấp | Lấy từ nhà cung cấp | ID của nhà cung cấp (partner_id) | [Code] |
| Công ty | Company | `company_id` | Công ty quản lý bút toán. | Lấy từ trường company_id trên account_move. | Mã công ty (company_id) | [Code] |
| Tiền tệ | Currency | `currency_id` | Tiền tệ của hóa đơn. | Lấy từ trường currency_id trên account_move. | Mã tiền tệ (currency_id) | [Code] |
| Ngày hóa đơn | Bill Date | `invoice_date` | Ngày hóa đơn. | Lấy từ trường invoice_date trên account_move. Nếu trống, lấy từ trường date trên account_move. | Ngày hóa đơn (invoice_date) | [Code] |
| Đơn giá ĐMH | PO Unit Price | `po_price_unit` | Đơn giá ĐMH quy đổi về tiền tệ hóa đơn. | Tính bằng cách lấy đơn giá trên purchase_order_line nhân với tỷ lệ quy đổi đơn vị tính (uom_pol.factor / uom_aml.factor) và nhân với tỷ giá quy đổi tiền tệ (bill_rate / po_rate). | Đơn giá ĐMH (po_price_unit) | [Code] |
| Đơn giá hóa đơn | Bill Unit Price | `bill_price_unit` | Đơn giá hóa đơn sau chiết khấu. | Tính bằng cách lấy đơn giá trên account_move_line nhân với (1 - chiết khấu / 100). Nếu loại bút toán là in_refund, giá trị sẽ được nhân với -1. | Đơn giá hóa đơn (bill_price_unit) | [Code] |
| Số lượng nhận | Receipt Qty | `picking_qty` | Số lượng hàng thực nhận từ kho. | Lấy tổng số lượng từ các phiếu nhập kho (stock_move) có trạng thái hoàn tất (done) và loại phiếu nhập (incoming). | Số lượng nhận (picking_qty) | [Code] |
| Số lượng hóa đơn | Bill Qty | `bill_qty` | Số lượng trên hóa đơn của nhà cung cấp. | Lấy từ trường số lượng (quantity) trên dòng hóa đơn. | Số lượng hóa đơn (bill_qty) | [Code] |
| Chênh lệch đơn giá | Unit Price Diff | `unit_price_diff` | Chênh lệch đơn giá giữa hóa đơn và đơn đặt hàng. | Lấy đơn giá hóa đơn (bill_price_unit) trừ đi đơn giá đơn đặt hàng (po_price_unit). | Chênh lệch đơn giá (unit_price_diff) | [Code] |
| Các lớp chênh lệch giá | Price Difference Layers | `price_diff_layer_ids` | Các lớp chênh lệch giá. | Chưa xác định [?] | Các lớp chênh lệch giá (price_diff_layer_ids) | [?] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Dòng tổng
Công thức tính: `bill_price_unit - po_price_unit`
*   `bill_price_unit`: Giá đơn vị trên hóa đơn, được tính bằng cách lấy đơn giá trên hóa đơn nhân với (1 - % chiết khấu) và nhân với -1 nếu loại bút toán là hoàn tiền (`in_refund`).
*   `po_price_unit`: Giá đơn vị trên đơn mua hàng, được tính bằng cách lấy đơn giá trên đơn mua hàng nhân với tỷ lệ chuyển đổi đơn vị tính (từ đơn vị của đơn mua hàng sang đơn vị của hóa đơn) và nhân với tỷ giá ngoại tệ (từ đơn vị tiền tệ của đơn mua hàng sang đơn vị tiền tệ của hóa đơn).
*   Quy tắc tính toán:
    *   Giá đơn vị trên hóa đơn lấy từ trường đơn giá trên hóa đơn (`aml.price_unit`) và chiết khấu (`aml.discount`).
    *   Giá đơn vị trên đơn mua hàng lấy từ trường đơn giá trên đơn mua hàng (`pol.price_unit`).
    *   Tỷ giá ngoại tệ được lấy dựa trên ngày hóa đơn (hoặc ngày bút toán nếu không có ngày hóa đơn).
    *   Tỷ lệ chuyển đổi đơn vị tính được lấy từ cấu hình đơn vị tính (`uom_uom`).
    *   Nếu đơn vị tính của đơn mua hàng và hóa đơn giống nhau, tỷ lệ chuyển đổi mặc định là 1.0.
    *   Nếu tỷ giá ngoại tệ bằng 0, giá đơn vị trên đơn mua hàng được coi là 0.
    *   Nếu đơn vị tính của hóa đơn có hệ số bằng 0, tỷ lệ chuyển đổi được coi là 0.

Số dư đầu kỳ
Không có dòng tổng riêng.

Số dư cuối kỳ
Không có dòng tổng riêng.

> **Lưu ý:** Hệ thống chỉ hiển thị các dòng có liên quan đến loại bút toán hóa đơn (`in_invoice`), hoàn tiền (`in_refund`) và nhập kho (`in_receipt`) mà không bị hủy và có liên kết với đơn mua hàng.

## 9. Ví dụ
| Hóa đơn NCC | Đơn mua hàng | Dòng đơn mua hàng | Sản phẩm | Nhà cung cấp | Công ty | Tiền tệ | Ngày hóa đơn | Đơn giá ĐMH | Đơn giá hóa đơn | Số lượng nhận | Số lượng hóa đơn | Chênh lệch đơn giá | Các lớp chênh lệch giá |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BILL/001 | PO/001 | Line/001 | Sản phẩm A | NCC 01 | Công ty A | VND | 01/01/2024 | 100.000 | 90.000 | 10 | 10 | -10.000 | Chưa xác định [?] |
| BILL/002 | PO/002 | Line/002 | Sản phẩm B | NCC 01 | Công ty A | USD | 02/01/2024 | 50.000 | 55.000 | 5 | 5 | 5.000 | Chưa xác định [?] |
| BILL/003 | PO/003 | Line/003 | Sản phẩm C | NCC 02 | Công ty A | VND | 03/01/2024 | 200.000 | 200.000 | 2 | 2 | 0 | Chưa xác định [?] |

Số liệu minh họa:
*   Dòng 1: Đơn giá ĐMH (100.000) - Đơn giá hóa đơn (90.000) = Chênh lệch đơn giá (-10.000).
*   Dòng 2: Đơn giá ĐMH (50.000) - Đơn giá hóa đơn (55.000) = Chênh lệch đơn giá (5.000).
*   Dòng 3: Đơn giá ĐMH (200.000) - Đơn giá hóa đơn (200.000) = Chênh lệch đơn giá (0).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| [?] Chưa tìm thấy menu mở báo cáo | - |

## 12. Hỏi đáp
#### Cột Đơn giá ĐMH lấy từ đâu?
Tính bằng cách lấy đơn giá trên purchase_order_line nhân với tỷ lệ quy đổi đơn vị tính (uom_pol.factor / uom_aml.factor) và nhân với tỷ giá quy đổi tiền tệ (bill_rate / po_rate). Nguồn: Đơn giá ĐMH. Xem mục 7.

#### Cột Đơn giá hóa đơn lấy từ đâu?
Tính bằng cách lấy đơn giá trên account_move_line nhân với (1 - chiết khấu / 100). Nếu loại bút toán là in_refund, giá trị sẽ được nhân với -1. Nguồn: Đơn giá hóa đơn. Xem mục 7.

#### Cột Số lượng nhận lấy từ đâu?
Lấy tổng số lượng từ các phiếu nhập kho (stock_move) có trạng thái hoàn tất (done) và loại phiếu nhập (incoming). Nguồn: Số lượng nhận. Xem mục 7.

#### Cột Số lượng hóa đơn lấy từ đâu?
Lấy từ trường số lượng (quantity) trên dòng hóa đơn. Nguồn: Số lượng hóa đơn. Xem mục 7.

#### Cột Chênh lệch đơn giá lấy từ đâu?
Lấy đơn giá hóa đơn (bill_price_unit) trừ đi đơn giá đơn đặt hàng (po_price_unit). Nguồn: Chênh lệch đơn giá. Xem mục 7.

#### Vì sao giá đơn vị trên hóa đơn được tính khác với giá đơn vị trên đơn mua hàng?
Giá đơn vị trên hóa đơn được tính bằng cách lấy đơn giá trên hóa đơn nhân với (1 - % chiết khấu) và nhân với -1 nếu loại bút toán là hoàn tiền. Giá đơn vị trên đơn mua hàng được tính bằng cách lấy đơn giá trên đơn mua hàng nhân với tỷ lệ chuyển đổi đơn vị tính và tỷ giá ngoại tệ.

#### Vì sao báo cáo thiếu dòng?
Báo cáo sử dụng các bộ lọc và nhóm theo các trường ở mục 7. Nếu dữ liệu không khớp với các điều kiện lọc này, dòng sẽ không hiển thị.

#### Vì sao báo cáo không hiển thị đầy đủ?
Bên cạnh việc sử dụng bộ lọc, báo cáo này mở dạng phân tích và không có màn hình chọn điều kiện riêng.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Mua hàng](../menus/mua_hang.md)
