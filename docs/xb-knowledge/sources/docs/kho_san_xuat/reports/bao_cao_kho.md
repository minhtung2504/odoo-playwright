---
title: Báo cáo kho
linh_vuc: Kho & Sản xuất
loai: bao_cao
bao_cao: -
report_id: xb_stock:stock.report
do_tin_cay: Code
cap_nhat: 2026-11-30
nguon: ollama
---
# Báo cáo kho

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim) sinh ngày 2026-11-30 từ mã nguồn, gồm các lớp ghi đè đang cài. Cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh
- Mở ở: Tồn kho → Báo cáo → Phân tích kho.
- Ai mở được: theo quyền xem mục cha.
- Loại: Phân tích (SQL view).

## 1. Báo cáo dùng để làm gì
Báo cáo kho được sử dụng để phân tích hiệu suất vận hành và tình trạng đơn hàng trong kho. Nhân viên quản lý kho và quản lý sản xuất sử dụng báo cáo này để theo dõi tiến độ xử lý đơn hàng, thời gian hoàn thành và các đơn hàng bị chậm trễ. Dữ liệu báo cáo được lấy từ các chứng từ chuyển kho và đơn hàng trong hệ thống.

## 2. Mở báo cáo ở đâu, ai xem được
| Mở từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo → Phân tích kho | Không gắn nhóm riêng, theo quyền xem mục cha |

## 3. Các cách xem và khác biệt
Báo cáo kho hiển thị dưới dạng bảng phân tích và đồ thị. Người dùng có thể xem trực tiếp trên màn hình và xuất báo cáo ra định dạng PDF hoặc Excel.

## 4. Bộ lọc và ảnh hưởng
Báo cáo mở dạng phân tích: dùng ô tìm kiếm, bộ lọc và nhóm theo các trường ở mục 7. Không có màn hình chọn điều kiện riêng.

## 5. Dữ liệu nào được đưa vào
*   Dữ liệu lấy từ các dòng chuyển kho (`stock_move`) và phiếu chuyển kho (`stock_picking`).
*   Hệ thống kết hợp dữ liệu từ loại phiếu chuyển kho (`stock_picking_type`), vị trí kho (`stock_location`), kho (`stock_warehouse`), sản phẩm (`product_product`, `product_template`) và danh mục sản phẩm (`product_category`).
*   Các dòng dữ liệu được lọc dựa trên mối quan hệ giữa vị trí kho và kho quản lý thông qua đường dẫn phân cấp của vị trí.
*   Hệ thống xác định kho quản lý dựa trên điều kiện: nếu vị trí xuất hàng thuộc về một kho và không thuộc về vị trí chuyển tiếp, hoặc nếu vị trí nhập hàng thuộc về một kho và không thuộc về vị trí chuyển tiếp, hệ thống sẽ lấy ID của kho đó.
*   Dữ liệu bao gồm các thông tin về trạng thái, số lượng sản phẩm, ngày hoàn thành, ngày tạo, ngày dự kiến, đối tác và mã loại phiếu chuyển kho.
*   Các dòng dữ liệu được tính toán bổ sung bao gồm thời gian trễ (số ngày từ ngày dự kiến đến ngày hoàn thành) và thời gian chu kỳ (số ngày từ ngày tạo đến ngày hoàn thành).
*   Dữ liệu được lấy từ các phiếu chuyển kho có ID khớp với các dòng chuyển kho thông qua trường liên kết phiếu chuyển kho.

## 6. Cấu trúc báo cáo và thứ tự sắp xếp
Báo cáo kho hiển thị danh sách các chuyển động kho dựa trên dữ liệu từ các phiếu nhập, xuất và điều chuyển. Báo cáo được chia thành các nhóm thông tin chính bao gồm: thông tin định danh phiếu (Số tham chiếu, Loại phiếu), thông tin sản phẩm (Sản phẩm, Số lượng), và thông tin thời gian/địa điểm (Ngày hoàn thành, Kho lưu trữ).

Các dòng dữ liệu được sắp xếp theo thứ tự mặc định từ mã định danh của chuyển động kho. Các dòng tổng không được xác định [?].

## 7. Các cột
| Cột (nhãn tiếng Việt) | Nhãn tiếng Anh | Tên kỹ thuật | Ý nghĩa | Cách tính | Nguồn | Mức tin cậy |
|---|---|---|---|---|---|---|
| Kiểu hoạt động | Operation Type | `picking_type_id` | Kiểu hoạt động của lô hàng | Lấy từ trường picking_type_id của model stock_move | Kiểu hoạt động (picking_type_id) | [Code] |
| Tham chiếu | Reference | `reference` | Số tham chiếu của bút toán | Lấy từ trường reference của model stock_move | Tham chiếu (reference) | [Code] |
| Tên lô hàng | Picking Name | `picking_name` | Tên của lô hàng | Lấy từ trường name của model stock_picking | Tên lô hàng (picking_name) | [Code] |
| Tham chiếu giao nhận | Transfer Reference | `picking_id` | Tham chiếu đến lô hàng | Lấy từ trường picking_id của model stock_move | Tham chiếu giao nhận (picking_id) | [Code] |
| Ngày giao nhận | Transfer Date | `date_done` | Ngày hoàn tất giao nhận | Lấy từ trường date_done của model stock_picking | Ngày giao nhận (date_done) | [Code] |
| Ngày tạo | Creation Date | `creation_date` | Ngày tạo của phiếu nhập xuất kho. | Lấy từ trường ngày của phiếu nhập xuất kho. | Ngày tạo (creation_date) | [Code] |
| Ngày mong đợi | Expected Date | `scheduled_date` | Ngày mong đợi của phiếu nhập xuất kho. | Lấy từ trường ngày mong đợi của phiếu nhập xuất kho. | Ngày mong đợi (scheduled_date) | [Code] |
| Độ trễ (Ngày) | Delay (Days) | `delay` | Số ngày trễ hạn của phiếu nhập xuất kho. | Tính bằng cách lấy ngày hoàn thành trừ đi ngày mong đợi, sau đó chia cho số giây trong một ngày. | Độ trễ (Ngày) (delay) | [Code] |
| Chu kỳ (Ngày) | Cycle Time (Days) | `cycle_time` | Số ngày chu kỳ của phiếu nhập xuất kho. | Tính bằng cách lấy ngày hoàn thành trừ đi ngày tạo, sau đó chia cho số giây trong gộp trong một ngày. | Chu kỳ (Ngày) (cycle_time) | [Code] |
| Trạng thái | Status | `state` | Trạng thái của phiếu nhập xuất kho. | Lấy từ trường trạng thái của phiếu nhập xuất kho. | Trạng thái (state) | [Code] |
| Đối tác | Partner | `partner_id` | Đối tác liên quan đến giao dịch kho | Lấy từ trường partner_id của phiếu nhập xuất | Đối tác (partner_id) | [Code] |
| Kiểu hoạt động | Picking Type Code | `picking_type_code` | Mã loại hoạt động kho | Lấy từ trường code của loại phiếu nhập xuất | Kiểu hoạt động (picking_type_code) | [Code] |
| Sản phẩm | Product | `product_id` | Sản phẩm trong giao dịch | Lấy từ trường product_id của phiếu nhập xuất | Sản phẩm (product_id) | [Code] |
| Số lượng sản phẩm | Product Quantity | `product_qty` | Số lượng sản phẩm giao dịch | Lấy từ trường product_qty của phiếu nhập xuất | Số lượng sản phẩm (product_qty) | [Code] |
| Kho hàng | Warehourse | `warehouse_id` | Kho hàng thực hiện giao dịch | Lấy từ trường warehouse_id của phiếu nhập xuất. Tính toán dựa trên điều kiện loại kho là transit hoặc thuộc về kho hàng. | Kho hàng (warehouse_id) | [Code] |
| Nhóm sản phẩm | Product Category | `categ_id` | Nhóm sản phẩm của mặt hàng. | Lấy từ trường category_id của product_template. | Nhóm sản phẩm (categ_id) | [Code] |
| Công ty | Company | `company_id` | Công ty quản lý đơn hàng. | Lấy từ trường company_id của stock_move. | Công ty (company_id) | [Code] |
| Bị muộn | Is Late | `is_late` | Trạng thái chậm trễ của đơn hàng. | Tính bằng cách so sánh delay > 0. | Bị muộn (is_late) | [Code] |
| Dở dang | Is a Backorder | `is_backorder` | Trạng thái đơn hàng tồn đọng. | Lấy từ trường backorder_id IS NOT NULL của stock_picking. | Dở dang (is_backorder) | [Code] |

## 8. Dòng tổng, số dư đầu kỳ và cuối kỳ
Không có dòng tổng riêng.

## 9. Ví dụ
| Kiểu hoạt động | Tham chiếu | Tên lô hàng | Ngày giao nhận | Sản phẩm | Số lượng sản phẩm | Kho hàng | Bị muộn |
|---|---|---|---|---|---|---|---|
| Nhập kho | WH/001 | Nhập hàng A | 2023-10-01 | Sản phẩm A | 100 | Kho chính | Không |
| Xuất kho | WH/002 | Xuất hàng B | 2023-10-02 | Sản phẩm B | 50 | Không |
| Nhập kho | WH/003 | Nhập hàng C | 2023-10-05 | Sản phẩm C | 200 | Có |

Phép tính kiểm tra:
Số lượng sản phẩm (100) + Số lượng sản phẩm (50) = 150 (Tổng số lượng sản phẩm trong ví dụ).

## 10. Mở từ báo cáo khác và mở chứng từ từ báo cáo
Không có.

## 11. Phân quyền
| Việc: mở báo cáo từ | Nhóm quyền |
|---|---|
| Tồn kho → Báo cáo → Phân tích kho | Không gắn nhóm riêng, theo quyền xem mục cha |

Báo cáo đọc dữ liệu bằng truy vấn trực tiếp; quyền xem từng bản ghi không được kiểm tra lại. [Code]

## 12. Hỏi đáp
#### Cột Độ trễ (Ngày) lấy từ đâu?
Tính bằng cách lấy ngày hoàn thành trừ đi ngày mong đợi, sau đó chia cho số giây trong một ngày. Nguồn: Độ trễ (Ngày) (delay). Xem mục 7.

#### Cột Chu kỳ (Ngày) lấy từ đâu?
Tính bằng cách lấy ngày hoàn thành trừ đi ngày tạo, sau đó chia cho số giây trong gộp trong một ngày. Nguồn: Chu kỳ (Ngày). Xem mục 7.

#### Cột Số lượng sản phẩm lấy từ đâu?
Lấy từ trường product_qty của phiếu nhập xuất. Nguồn: Số lượng sản phẩm. Xem mục 7.

#### Cột Kiểu hoạt động lấy từ đâu?
Lấy từ trường picking_type_id của model stock_move. Nguồn: Kiểu hoạt động. Xem mục 7.

#### Cột Tham chiếu lấy từ đâu?
Lấy từ trường reference của model stock_move. Nguồn: Tham chiếu (reference). Xem mục 7.

#### Vì sao báo cáo thiếu dòng?
Báo cáo mở dạng phân tích sử dụng ô tìm kiếm và bộ lọc để lọc dữ liệu. Dữ liệu hiển thị phụ thuộc vào các điều kiện lọc được chọn tại mục 7.

## 13. Đánh giá hiện trạng
Chưa phát hiện vấn đề qua các kiểm tra tự động.

## 14. Xem thêm
- [Menu: Kho & Sản xuất](../menus/kho_san_xuat.md)
