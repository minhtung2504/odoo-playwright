---
title: Hợp đồng nguyên tắc
linh_vuc: Bán hàng
loai: chung_tu
model: sale.blanket.order
do_tin_cay: Code+View
cap_nhat: 2026-11-23
---
# Hợp đồng nguyên tắc

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs) sinh ngày 2026-11-23 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ quản lý điều khoản và đơn giá cho đơn hàng số lượng lớn.
- [Ai thao tác](#phân-quyền): Nhân viên bán hàng, Quản lý bán hàng.
- [Quy trình](#quy-trình): Tạo mới -> Xác nhận -> Quản lý dòng sản phẩm.
- [Trường và công thức chính](#công-thức-tính): Trạng thái, Số lượng đơn hàng
- [Nút chính](#nút-bấm-và-chức-năng): Xem dòng sản phẩm.
- [Chặn chính](#quy-tắc-chặn): Không cho xóa khi đang mở hoặc có đơn hàng hoạt động
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Liên kết với đơn hàng bán

## Hỏi đáp nhanh

#### Hợp đồng nguyên tắc: Tại sao không xóa được khi có đơn hàng hoạt động?
Cách hỏi khác: Đơn hàng nào bị chặn xóa?
Hệ thống kiểm tra các đơn hàng liên kết với hợp đồng. Nếu bất kỳ đơn hàng nào không ở trạng thái Cancel, hệ thống sẽ báo lỗi.
Ví dụ: Đơn hàng đang ở trạng thái Draft hoặc Open sẽ khiến hợp đồng không thể xóa.
Xem mục Quy tắc chặn.

#### Hợp đồng nguyên tắc: Bấm nút Confirm thì hệ thống làm gì?
Cách hỏi khác: Xác nhận hợp đồng nguyên tắc như thế nào?
Hệ thống kiểm tra dữ liệu (Ngày hiệu lực phải là ngày trong tương lai, Khách hàng phải được chọn và phải có ít nhất một dòng sản phẩm), lấy số thứ tự mới và cập nhật trường Đã xác nhận thành True. Trạng thái chứng từ chuyển sang Open.
Xem mục Xác nhận.

#### Hợp đồng nguyên tắc: Bấm nút Cancel thì hệ thống làm gì?
Cách hỏi khác: Hủy hợp đồng nguyên tắc như thế nào?
Hệ thống kiểm tra các đơn bán hàng liên quan đến hợp đồng. Nếu có đơn bán hàng nào chưa ở trạng thái hủy, hệ thống sẽ dừng xử lý và báo lỗi. Nếu hợp lệ, hệ thống cập nhật trạng thái hợp đồng sang Expired.
Xem mục Cancel.

#### Hợp đồng nguyên tắc: Bấm nút Xem dòng sản phẩm thì hệ thống làm gì?
Cách hỏi khác: Xem danh sách sản phẩm trong hợp đồng như thế nào?
Hệ thống lấy danh sách các dòng sản phẩm liên kết với Hợp đồng nguyên tắc, lọc dựa trên ID của các dòng sản phẩm hiện có và mở giao diện danh sách với bộ lọc đã lọc.
Xem mục Xem dòng sản phẩm.

#### Hợp đồng nguyên tắc: Tại sao không xóa được khi trạng thái không phải Draft hoặc Expired?
Cách hỏi khác: Điều kiện để xóa hợp đồng là gì?
Hệ thống yêu cầu trạng thái phải là Draft hoặc Expired và không có đơn hàng hoạt động. Nếu không thỏa mãn, hệ thống báo lỗi "You can not delete an open blanket or with active sale orders! Try to cancel it before."
Xem mục Xóa.

#### Hợp đồng nguyên tắc: Số lượng còn lại tự lấy từ đâu? Sửa lại được không?
Cách hỏi khác: Số lượng còn lại tính thế nào
Số lượng còn lại được hệ thống tự tính dựa trên tổng (Số lượng còn lại của các dòng đơn hàng).
Số lượng này không thể sửa bằng tay.
Ví dụ: Đơn hàng có 2 dòng với số lượng còn lại lần lượt là 10.000 và 20.000 thì hệ thống tự tính là 30.000.
Xem mục Công thức tính.

#### Hợp đồng nguyên tắc: Sau khi xác nhận có sửa được trường nào không?
Cách hỏi khác: Trạng thái Open có sửa được gì không?
Sau khi xác nhận (trạng thái Open), các trường như Trạng thái, Dự án, Số hợp đồng, Ngày bắt đầu và Ngày ký đều bị khóa không thể sửa.
Trường Analytic Account cũng bị khóa nếu Số lượng bán khác 0.
Xem mục Sửa và xóa theo trạng thái.

#### Hợp đồng nguyên tắc: Chứng từ này có ghi sổ gì sang kế toán không?
Cách hỏi khác: Liên kết với phân hệ kế toán thế nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Hợp đồng nguyên tắc: Ai được quyền xóa chứng từ?
Cách hỏi khác: Nhân viên bán hàng có được xóa không?
Nhóm Quản lý bán hàng có đầy đủ quyền bao gồm cả xóa.
Nhân viên bán hàng và Nhân viên kế toán không được quyền xóa.
Xem mục Phân quyền.

#### Hợp đồng nguyên tắc: Số liệu trên báo cáo Hợp đồng nguyên tắc lấy từ đâu?
Cách hỏi khác: Báo cáo này lấy dữ liệu từ đâu?
Dữ liệu lấy từ Hợp đồng nguyên tắc.
Chưa đủ dữ liệu trong tài liệu.
Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Đường dẫn menu: Bán hàng ‣ Đơn hàng ‣ Hợp đồng nguyên tắc

Danh mục cần khai báo trước:
- Đối tác
- Sản phẩm
- Bảng giá
- Đơn vị tiền tệ
- Tài khoản phân tích
- Điều khoản thanh toán
- Nhân viên bán hàng
- Đội ngũ bán hàng
- Công ty
- Vị trí tài khoản thuế
- Dự án

Tham số cần bật: không có

Cách cấp số chứng từ: Hệ thống tự động cấp số theo quy ước BO (ví dụ: BO001).

## Quy trình

Draft -> Open -> Hoàn tất (tất toán) / Expired

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
|---|---|---|---|---|
| Draft | Open | Confirm | [?] | Trạng thái khác Draft |
| Open | Draft | To Draft | [?] | Trạng thái không thuộc [Expired, Hoàn tất (tất toán)] |
| Open | Draft | Cancel | [?] | Trạng thái khác Open |
| Draft | Open | Create Sale Order | [?] | Trạng thái khác Open |

## Hướng dẫn thao tác

1. Chọn nút Create Sale Order.
2. Nhập các thông tin bắt buộc gồm Bảng giá và Công ty.
3. Hệ thống cấp số chứng từ theo định dạng BO và cấp số tự động dựa trên ngày hiện tại.
4. Chứng từ được tạo ở trạng thái Dự thảo.

### Xác nhận
1. Chọn nút Confirm khi chứng từ ở trạng thái Dự thảo.
2. Hệ thống chuyển trạng thái chứng từ sang Đang mở.

### Hủy
1. Chọn nút Cancel khi chứng từ ở trạng thái khác Đang mở.
2. Hệ thống chuyển trạng thái chứng từ sang Đã hủy.

### To Draft
1. Chọn nút To Draft khi chứng từ không ở trạng thái Hết hạn hoặc Hoàn tất (tất toán).
2. Hệ thống chuyển trạng thái chứng từ về Dự thảo.

## Kịch bản minh họa

Kịch bản này mô tả quy trình từ lúc khởi tạo cho đến khi hợp đồng được phê duyệt để sẵn sàng cho việc đặt hàng.

1. Người dùng tạo mới Hợp đồng nguyên tắc ở trạng thái Dự thảo.
2. Người dùng nhập các dòng đơn hàng với số liệu minh họa:
   - Dòng 1: Giá chưa thuế 100.000 đ, Thuế 10.000 đ
   - Dòng 2: Giá chưa thuế 200.000 đ, Thuế 20.000 đ
3. Hệ thống tự động tính toán và điền các trường sau khi lưu:
   - Số tiền chưa thuế: 300.000 đ
   - Số tiền thuế: 30.000 đ
   - Tổng cộng: 330.000 đ
   - Số lượng gốc: 50.000
   - Số lượng đặt hàng: 40.000
   - Số lượng đã lập hóa đơn: 10.000
   - Số lượng đã giao: 10.000
   - Số lượng còn lại: 30.000
   - Hiển thị nhà sản xuất: Có (nếu có dòng đơn hàng có nhà sản xuất)
   - Hiển thị đơn vị tính phụ: Có (nếu có dòng đơn hàng có đơn vị tính phụ)
4. Người dùng bấm nút Xác nhận để chuyển trạng thái từ Dự thảo sang Mở.
5. Hệ thống cập nhật trạng thái thành Mở.

### Hủy hợp đồng nguyên tắc đã mở
Kịch bản này mô tả việc hủy bỏ một hợp đồng nguyên tắc khi không còn nhu cầu sử dụng và đảm bảo không có đơn hàng nào đang hoạt động liên quan.

1. Người dùng mở Hợp đồng nguyên tắc đang ở trạng thái Mở.
2. Người dùng bấm nút Hủy.
3. Hệ thống kiểm tra các đơn bán hàng liên quan đến hợp đồng:
   - Nếu có đơn bán hàng nào chưa ở trạng thái hủy, hệ thống báo lỗi: "You can not delete a blanket order with opened sale orders! Try to cancel them before."
   - Nếu tất cả đơn bán hàng liên quan đều đã hủy, hệ thống tiếp tục xử lý.
4. Hệ thống cập nhật trạng thái hợp đồng sang Hết hạn.
5. Hệ thống sinh chứng từ ở trạng thái Hết hạn và ghi nhận bút toán Nợ/Có theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (34 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Name | Name | Tên của đơn hàng. | Tùy chỉnh Xboss |
| Partner | Partner | Đối tác liên quan đến đơn hàng. | Tùy chỉnh Xboss |
| Order lines | Order lines | Danh sách các mặt hàng trong đơn hàng. | Tùy chỉnh Xboss |
| Sale Blanket Order Line count | Sale Blanket Order Line count | Số lượng dòng hàng trong đơn hàng. | Tùy chỉnh Xboss |
| Product | Product | Sản phẩm chính của đơn hàng. | Tùy chỉnh Xboss |
| Pricelist | Pricelist | Bảng giá áp dụng cho đơn hàng. | Tùy chỉnh Xboss |
| Currency Id | Currency Id | Đơn vị tiền tệ của đơn hàng. | Tùy chỉnh Xboss |
| Analytic Account | Analytic Account | - | Tùy chỉnh Xboss |
| Payment Terms | Payment Terms | names of payment terms. | Tùy chỉnh Xboss |
| Đã xác nhận | Confirmed | Trạng thái xác nhận đơn hàng. | Tùy chỉnh Xboss |
| State | State | Trạng thái hiện tại của đơn hàng. | Tùy chỉnh Xboss |
| Validity Date | Validity Date | Ngày hết hạn của đơn hàng. | Tùy chỉnh Xboss |
| Customer Reference | Customer Reference | Mã tham chiếu từ phía khách hàng. | Tùy chỉnh Xboss |
| Note | Note | Ghi chú bổ sung cho đơn hàng. | Tùy chỉnh Xboss |
| Salesperson | Salesperson | Nhân viên bán hàng phụ trách. | Tùy chỉnh Xboss |
| Đội ngũ bán hàng | Sales Team | Đội ngũ bán hàng phụ trách. | Tùy chỉnh Xboss |
| Tags | Tags | Các thẻ gắn cho đơn hàng. | Tùy chỉnh Xboss |
| Company Id | Company Id | Công ty quản lý đơn hàng. | Tùy chỉnh Xboss |
| Sale Count | Sale Count | Số lượng đơn hàng đã bán. | Tùy chỉnh Xboss |
| Vị trí tài khoản thuế | Fiscal Position | Vị trí tài khoản thuế cho đơn hàng. | Tùy chỉnh Xboss |
| Untaxed Amount | Untaxed Amount | Số tiền chưa bao gồm thuế. | Tùy chỉnh Xboss |
| Taxes | Taxes | Số tiền thuế. | Tùy chỉnh Xboss |
| Total | Total | Tổng số tiền. | Tùy chỉnh Xboss |
| Original quantity | Original quantity | Số lượng gốc. | Tùy chỉnh Xboss |
| Ordered quantity | Ordered quantity | Số lượng đặt hàng. | Tùy chỉnh Xboss |
| Invoiced quantity | Invoiced quantity | Số lượng đã xuất hóa đơn. | Tùy chỉnh Xboss |
| Remaining quantity | Remaining quantity | Số lượng còn lại. | Tùy chỉnh Xboss |
| Delivered quantity | Delivered quantity | Số lượng đã giao. | Tùy chỉnh Xboss |
| Dự án | Project | Dự án liên kết. | Tùy chỉnh Xboss |
| Số hợp đồng | Number | Số hợp đồng. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Start Date | Ngày bắt đầu. | Tùy chỉnh Xboss |
| Ngày ký | Signed Date | Ngày ký. | Tùy chỉnh Xboss |
| Display Manufacturer | Display Manufacturer | Hiển thị nhà sản xuất. | Tùy chỉnh Xboss |
| Display Secondary Uom | Display Secondary Uom | Hiển thị đơn vị tính phụ. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Name | Hệ thống điền | mặc định Draft | - | Không sửa tay |
| Partner | Người dùng nhập | - | Khi State là Draft | Luôn sửa được |
| Order lines | Người dùng nhập | - | - | Khóa khi State thuộc [Open, Hoàn tất (tất toán), Expired] hoặc State thuộc [Hoàn tất (tất toán), Expired] |
| Sale Blanket Order Line count | Tự tính | tự tính từ Order lines | - | Không sửa tay (tự tính hoặc tự lấy) |
| Product | Tự lấy | lấy từ Order lines | Khi theo điều kiện trên màn hình | Luôn sửa được |
| Pricelist | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Currency Id | Tự lấy | lấy từ Pricelist | - | Luôn sửa được |
| Analytic Account | Người dùng nhập | - | - | Khóa khi Sale Count khác 0 và State khác Draft |
| Payment Terms | Người dùng nhập | điền khi đổi Partner | - | Luôn sửa được |
| Đã xác nhận | Người dùng nhập | - | - | Luôn sửa được |
| State | Tự tính | tự tính từ Validity Date, Đã xác nhận (có lưu) | - | Luôn sửa được |
| Validity Date | Người dùng nhập | - | Khi State là Draft | Luôn sửa được |
| Customer Reference | Người dùng nhập | - | - | Luôn sửa được |
| Note | Người dùng nhập | mặc định _default_note | - | Luôn sửa được |
| Salesperson | Người dùng nhập | - | - | Luôn sửa được |
| Đội ngũ bán hàng | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tags | Người dùng nhập | - | - | Luôn sửa được |
| Company Id | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Sale Count | Tự tính | tự tính | - | Luôn sửa được |
| Vị trí tài khoản thuế | Người dùng nhập | điền khi đổi Partner | - | Luôn sửa được |
| Untaxed Amount | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Taxes | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Total | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Original quantity | Tự tính | mặc định 0.0; tự tính | Khi theo điều kiện trên màn hình | Luôn sửa được |
| Ordered quantity | Tự tính | mặc định 0.0; tự tính | - | Luôn sửa được |
| Invoiced quantity | Tự tính | mặc định 0.0; tự tính | - | Luôn sửa được |
| Remaining quantity | Tự tính | mặc định 0.0; tự tính | - | Luôn sửa được |
| Delivered quantity | Tự tính | mặc định 0.0; tự tính | - | Luôn sửa được |
| Dự án | Người dùng nhập | - | - | Khóa khi State thuộc [Open, Hoàn tất (tất toán), Expired] |
| Số hợp đồng | Người dùng nhập | - | Khi State là Draft | Khóa khi State thuộc [Open, Hoàn tất (tất toán), Expired] |
| Ngày bắt đầu | Người dùng nhập | - | Khi State là Draft | Khóa khi State thuộc [Open, Hoàn tất (tất toán), Expired] |
| Ngày ký | Người dùng nhập | - | Khi State là Draft | Khóa khi State thuộc [Open, Hoàn tất (tất toán), Expired] |
| Display Manufacturer | Tự tính | tự tính từ Order lines | - | Luôn sửa được |
| Display Secondary Uom | Tự tính | tự tính từ Order lines | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của State:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Draft | Nháp |
| Open | Đang mở |
| Hoàn tất (tất toán) | Đã hoàn tất và đã tất toán |
| Expired | Expired |

## Giá trị tự động điền

Lúc tạo mới:
- Name: mặc định Draft
- Note: mặc định _default_note
- Đội ngũ bán hàng: mặc định tính lúc tạo mới [Code]
- Company Id: mặc định tính lúc tạo mới [Code]
- Original quantity: mặc định 0.0; tự tính
- Ordered quantity: mặc định 0.0; tự tính
- Invoiced quantity: mặc định 0.0; tự tính
- Remaining quantity: mặc định 0.0; tự tính
- Delivered quantity: mặc định 0.0; tự tính

Khi chọn hoặc đổi trường trên form:
- Khi đổi Partner: hệ thống điền Vị trí tài khoản thuế, Payment Terms

Khi lưu (trường tính có lưu và giá trị gán thêm):
- State, Untaxed Amount, Taxes, Total

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Create Sale Order | ẩn khi State khác Open | - | - | có |
| To Draft | ẩn khi State không thuộc [Expired, Hoàn tất (tất toán)] | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi State khác Open | - | Tùy chỉnh Xboss | có |
| Confirm | ẩn khi State khác Draft | - | Tùy chỉnh Xboss | có |
| action_view_sale_orders | luôn hiện | - | Tùy chỉnh Xboss | có |
| action_view_sale_blanket_order_line | ẩn khi không Sale Blanket Order Line count | - | Tùy chỉnh Xboss | có |

#### Cancel
- Kích hoạt: nút Cancel trên Hợp đồng nguyên tắc
- Ai được chạy: Không xác định [?]
- Điều kiện trước: Trạng thái khác Open. Thiếu thì hệ thống báo "You can not delete a blanket order with opened sale orders! Try to cancel them before."
- Các bước xử lý:
  1. Kiểm tra các đơn bán hàng liên quan đến hợp đồng. Nếu có đơn bán hàng nào chưa ở trạng thái hủy, hệ thống sẽ dừng xử lý và báo lỗi.
  2. Cập nhật trạng thái hợp đồng sang Expired.
- Dữ liệu tự lấy: Không có
- Kết quả: Trạng thái đổi thành Expired; sinh chứng từ ở trạng thái Expired; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được



- Kích hoạt: nút Xem đơn hàng từ hợp đồng nguyên tắc trên Hợp đồng nguyên tắc
- Ai được chạy: không xác định [?]
- Điều kiện trước: không xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy danh sách các đơn hàng có liên kết với các dòng của hợp đồng nguyên tắc hiện tại.
  2. Nếu có đơn hàng, hệ thống mở cửa sổ danh sách đơn hàng và lọc theo danh sách đơn hàng tìm được.
  3. Nếu không có đơn hàng, hệ thống đóng cửa sổ hiện tại.
- Dữ liệu tự lấy: danh sách đơn hàng lấy từ các dòng của hợp đồng nguyên tắc
- Kết quả: mở cửa sổ danh sách đơn hàng; không có thay đổi trạng thái; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Mức tin cậy: [Code]

Hợp đồng nguyên tắc là chứng từ dùng để quản lý các điều khoản và đơn giá áp dụng cho các đơn hàng định kỳ hoặc số lượng lớn. Chứng từ này cho phép quản lý danh sách các dòng sản phẩm kèm theo các quy định riêng biệt.

Tra cứu nhanh
Là gì: Chứng từ quản lý điều khoản và đơn giá cho đơn hàng số lượng lớn.
Ai thao tác: Nhân viên bán hàng, Quản lý bán hàng.
Quy trình: Tạo mới -> Xác nhận -> Quản lý dòng sản phẩm.
Trường và công thức chính: Không có.
Nút chính: Xem dòng sản phẩm.
Chặn chính: Không có.
Sang phân hệ khác: Không có.

Cấu hình trước khi dùng
Không có.

Quy trình
Không có.

Hướng dẫn thao tác
#### Xem dòng sản phẩm
- Kích hoạt: nút Xem dòng sản phẩm trên Hợp đồng nguyên tắc
- Ai được chạy: Không có.
- Điều kiện trước: Không có.
- Các bước xử lý:
  1. Hệ thống lấy danh sách các dòng sản phẩm liên kết với Hợp đồng nguyên tắc.
  2. Hệ thống lọc danh sách dòng sản phẩm dựa trên ID của các dòng sản phẩm hiện có.
  3. Hệ thống mở giao diện danh sách dòng sản phẩm với bộ lọc đã lọc.
- Dữ liệu tự lấy: Không có.
- Kết quả: Mở giao diện danh sách dòng sản phẩm; không có thay đổi giá trị trường; không có sinh chứng từ mới; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản.
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Nhấp nút Xem dòng sản phẩm khi có dòng sản phẩm liên kết -> Hệ thống hiển thị danh sách các dòng sản phẩm thuộc hợp đồng này.

Các trường
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Trạng thái | Status | Hiển thị trạng thái của hợp đồng | Chuẩn Odoo |
| Draft | Draft | Trạng thái dự thảo | Chuẩn Odoo |
| Open | Open | Trạng thái đang mở | Chuẩn Odoo |
| Hoàn tất (tất toán) | Done | Trạng thái đã hoàn tất | Chuẩn Odoo |
| Expired | Expired | Trạng thái hết hạn | Chuẩn Odoo |

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Trạng thái | Hệ thống | Draft | Không | Không |

Giá trị tự động điền
- Lúc tạo mới: Trạng thái lấy giá trị mặc định Draft.

Nút bấm và chức năng
#### Xem dòng sản phẩm
- Kích hoạt: nút Xem dòng sản phẩm trên Hợp đồng nguyên tắc
- Ai được chạy: Không có.
- Điều kiện trước: Không có.
- Các bước xử lý:
  1. Hệ thống lấy danh sách các dòng sản phẩm liên kết với Hợp đồng nguyên tắc.
  2. Hệ thống lọc danh sách dòng sản phẩm dựa trên ID của các dòng sản phẩm hiện có.
  3. Hệ thống mở giao diện danh sách dòng sản phẩm với bộ lọc đã lọc.
- Dữ liệu tự lấy: Không có.
- Kết quả: Mở giao diện danh sách dòng sản phẩm; không có thay đổi giá trị trường; không có sinh chứng từ mới; bút toán Nợ/Có theo ghi theo trường cấu hình, không tự điền số tài khoản.
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-SALE-01 | Nút Xem dòng sản phẩm không hiển thị khi số lượng dòng sản phẩm bằng 0 | Không có | Thấp | [Code] | Không có | Giữ nguyên |

#### Confirm
- Kích hoạt: nút Confirm trên Hợp đồng nguyên tắc
- Ai được chạy: Không xác định [?]
- Điều kiện trước: Trạng thái khác Draft. Các trường bắt buộc: Ngày hiệu lực, Khách hàng, Dòng sản phẩm. Thiếu thì hệ thống báo "Validity date is mandatory", "Validity date must be in the future", "Partner is mandatory", "Must have some lines"
- Các bước xử lý:
  1. Kiểm tra dữ liệu: Hệ thống kiểm tra Ngày hiệu lực phải là ngày trong tương lai, Khách hàng phải được chọn và phải có ít nhất một dòng sản phẩm.
  2. Lấy số thứ tự: Hệ thống lấy số thứ tự mới cho Hợp đồng nguyên tắc.
  3. Cập nhật trạng thái: Hệ thống cập nhật trường Đã xác nhận thành True và cập nhật Số hợp đồng.
- Dữ liệu tự lấy: Số hợp đồng lấy từ chuỗi số của loại chứng từ Hợp đồng nguyên tắc
- Kết quả: Trạng thái chuyển sang Open; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Mức tin cậy: [Code]

Hợp đồng nguyên tắc là chứng từ dùng để thiết lập các điều khoản chung cho việc mua bán hoặc cung cấp dịch vụ giữa hai bên. Chứng từ này được sử dụng khi cần quy định các quy tắc chung như giá cả, điều khoản thanh toán, và các cam kết khác trước khi phát sinh các đơn hàng cụ thể.

Tra cứu nhanh
Là gì: Hợp đồng nguyên tắc
Ai thao tác: Nhân viên mua hàng/bán hàng
Quy trình: Tạo mới -> Xác nhận -> Lưu trữ
Trường và công thức chính: Trạng thái, Số lượng đơn hàng
Nút chính: Xóa
Chặn chính: Không cho xóa khi đang mở hoặc có đơn hàng hoạt động
Sang phân hệ khác: Liên kết với đơn hàng bán

Hỏi đáp nhanh
#### Hợp đồng nguyên tắc: Tại sao không xóa được khi đang ở trạng thái Open?
Cách hỏi khác: Vì sao không xóa được khi có đơn hàng?
Hệ thống không cho phép xóa hợp đồng nguyên tắc nếu đang ở trạng thái Open hoặc có các đơn hàng đang hoạt động.
Ví dụ: Hợp đồng đang ở trạng thái Open hoặc có đơn hàng đang ở trạng thái khác ngoài Cancel sẽ bị chặn.
Xem mục Quy tắc chặn.

#### Hợp đồng nguyên tắc: Tại sao không xóa được khi có đơn hàng hoạt động?
Cách hỏi khác: Đơn hàng nào bị chặn xóa?
Hệ thống kiểm tra các đơn hàng liên kết với hợp đồng. Nếu bất kỳ đơn hàng nào không ở trạng thái Cancel, hệ thống sẽ báo lỗi.
Ví dụ: Đơn hàng đang ở trạng thái Draft hoặc Open sẽ khiến hợp đồng không thể xóa.
Xem mục Quy tắc chặn.

Cấu hình trước khi dùng
Không có.

Quy trình
1. Tạo mới hợp đồng nguyên tắc.
2. Xác nhận và lưu trữ.
3. Xóa khi không còn sử dụng (chỉ khi hợp đồng không còn hoạt động).

Hướng dẫn thao tác
#### Xóa
- Kích hoạt: tự động khi xóa
- Ai được chạy: Nhóm quyền có quyền xóa. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái phải là Draft hoặc Expired và không có đơn hàng hoạt động. Thiếu thì hệ thống báo "You can not delete an open blanket or with active sale orders! Try to cancel it before."
- Các bước xử lý:
  1. Kiểm tra trạng thái của hợp đồng. Nếu không thuộc trạng thái Draft hoặc Expired thì báo lỗi.
  2. Kiểm tra các đơn hàng liên kết. Nếu có đơn hàng nào không ở trạng thái Cancel thì báo lỗi.
  3. Thực hiện xóa nếu thỏa mãn các điều kiện trên.
- Dữ liệu tự lấy: Không có
- Kết quả: Chứng từ bị xóa; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các trường
| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Trạng thái | State | Xác định trạng thái hiện tại của hợp đồng | Chuẩn Odoo |
| Draft | Draft | Trạng thái dự thảo | Chuẩn Odoo |
| Open | Open | Trạng thái đang mở | Chuẩn Odoo |
| Hoàn tất (tất toán) | Done | Trạng thái đã hoàn tất | Chuẩn Odoo |
| Expired | Expired | Trạng thái hết hạn | Chuẩn Odoo |

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Trạng thái | Người dùng | Draft | Luôn luôn | Trước khi xác nhận |

Giá trị tự động điền
- Lúc tạo mới: Trạng thái mặc định là Draft.

Nút bấm và chức năng
#### Xóa
- Kích hoạt: tự động khi xóa
- Ai được chạy: Nhóm quyền có quyền xóa. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái phải là Draft hoặc Expired và không có đơn hàng hoạt động. Thiếu thì hệ thống báo "You can not delete an open blanket or with active sale orders! Try to cancel it before."
- Các bước xử lý:
  1. Kiểm tra trạng thái của hợp đồng. Nếu không thuộc trạng thái Draft hoặc Expired thì báo lỗi.
  2. Kiểm tra các đơn hàng liên kết. Nếu có đơn hàng nào không ở trạng thái Cancel thì báo lỗi.
  3. Thực hiện xóa nếu thỏa mãn các điều kiện trên.
- Dữ liệu tự lấy: Không có
- Kết quả: Chứng từ bị xóa; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Quy tắc chặn
| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Xóa khi trạng thái không phải Draft hoặc Expired | You can not delete an open blanket or with active sale orders! Try to cancel it before. | Chuyển trạng thái hợp đồng về Draft hoặc Expired trước khi xóa |
| Xóa khi có đơn hàng hoạt động (không phải Cancel) | You can not delete an open blanket or with active sale orders! Try to cancel it before. | Hủy hoặc xóa các đơn hàng liên kết trước khi xóa hợp đồng |

Sửa và xóa theo trạng thái
| Nhóm trường | Trạng thái | Dòng chi tiết | Xóa được ở trạng thái nào |
|---|---|---|---|
| Trạng thái | Draft | Có thể sửa | Draft, Expired |
| Trạng thái | Open | Không thể sửa | Draft, Expired |
| Trạng thái | Hoàn tất (tất toán) | Không thể sửa | Draft, Expired |
| Trạng thái | Expired | Có thể sửa | Draft, Expired |

Tự động chạy và thông báo
không có

Liên kết phân hệ khác
không có

Đánh giá hiện trạng
| Mã | Phát hiện (lời nghiệp vụ) | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-Mua-01 | Hệ thống chặn xóa hợp đồng nếu có đơn hàng hoạt động | Trung bình | Trung bình | [Code] | Mục Xóa | Giữ nguyên |

## Công thức tính

Số tiền chưa thuế = Tổng (Giá trị chưa thuế của các dòng đơn hàng)
Số tiền thuế = Tổng (Số tiền thuế của các dòng đơn hàng)
Tổng cộng = Số tiền chưa thuế + Số tiền thuế
*Làm tròn: Hệ thống thực hiện làm tròn theo đơn vị tiền tệ của loại tiền tệ được chọn.*

Số lượng gốc = Tổng (Số lượng gốc của các dòng đơn hàng)
Số lượng đặt hàng = Tổng (Số lượng đặt hàng của các dòng đơn hàng)
Số lượng đã lập hóa đơn = Tổng (Số lượng đã lập hóa đơn của các dòng đơn hàng)
Số lượng đã giao = Tổng (Số lượng đã giao của các dòng đơn hàng)
Số lượng còn lại = Tổng (Số lượng còn lại của các dòng đơn hàng)

Hiển thị nhà sản xuất = Có nếu bất kỳ dòng đơn hàng nào có nhà sản xuất.
Hiển thị đơn vị tính phụ = Có nếu bất kỳ dòng đơn hàng nào có sử dụng đơn vị tính phụ.
Số dòng đơn hàng = Số lượng dòng đơn hàng.
Số lượng bán = Số lượng dòng đơn bán hàng được tạo từ đơn hàng khung này.

> **Ví dụ:** Số liệu minh họa
> Đơn hàng có 2 dòng:
> - Dòng 1: Giá chưa thuế 100.000 đ, Thuế 10.000 đ
> - Dòng 2: Giá chưa thuế 200.000 đ, Thuế 20.000 đ
>
> Số tiền chưa thuế = 100.000 + 200.000 = 300.000 đ
> Số tiền thuế = 10.000 + 20.000 = 30.000 đ
> Tổng cộng = 300.000 + 30.000 = 330.000 đ
>
> Số lượng gốc = 50.000 (Tổng của các dòng)
> Số lượng đặt hàng = 40.000 (Tổng của các dòng)
> Số lượng đã lập hóa đơn = 10.000 (Tổng của các dòng)
> Số lượng đã giao = 10.000 (Tổng của các dòng)
> Số lượng còn lại = 30.000 (Tổng của các dòng)

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Cancel | "You can not delete a blanket order with opened sale orders! Try to cancel them before." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
|---|---|---|
| Name | Tất cả trạng thái | Không sửa tay |
| Order lines | Open, Hoàn tất (tất toán), Expired | Khóa |
| Sale Blanket Order Line count | Tất cả trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Analytic Account | Draft | Cho phép sửa |
| Analytic Account | Khác Draft và Sale Count khác 0 | Khóa |
| Company Id | Một số màn hình | Khóa |
| Untaxed Amount | Tất cả trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Taxes | Tất cả trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Total | Tất cả trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Dự án | Open, Hoàn tất (tất toán), Expired | Khóa |
| Số hợp đồng | Open, Hoàn tất (tất toán), Expired | Khóa |
| Ngày bắt đầu | Open, Hoàn tất (tất toán), Expired | Khóa |
| Ngày ký | Open, Hoàn tất (tất toán), Expired | Khóa |

Chi tiết thêm/xóa:
- Thêm: Cho phép thêm mới ở mọi trạng thái.
- Xóa: Chỉ cho phép xóa khi chứng từ ở trạng thái Draft hoặc Expired. Nếu chứng từ đang ở trạng thái khác hoặc có đơn hàng bán đang hoạt động, hệ thống báo lỗi "You can not delete an open blanket or with active sale orders! Try to cancel it before." [Code]

Xóa chứng từ:
- Chỉ được xóa khi trạng thái là Draft hoặc Expired.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Không có dữ liệu về liên kết phân hệ khác trong tài liệu.

## Báo cáo liên quan

Hợp đồng nguyên tắc
- Nơi mở: Trong menu Hợp đồng nguyên tắc, tại nút In (không có dữ kiện về nút cụ thể).
- Người xem: Chưa xác định [?].
- Tham số lọc: Chưa xác định [?].
- Nguồn dữ liệu: Dữ liệu từ Hợp đồng nguyên tắc.
- Điều kiện chọn dòng: Chưa xác định [?].
- Định dạng: PDF.
- Khổ giấy: Chưa xác định [?].
- In nhiều bản ghi: Chưa xác định [?].
- Ngôn ngữ in: Chưa xác định [?].
- Lưu bản in thành tệp đính kèm: Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User: Own Documents Only | có | có | có | - |
| Administrator | có | có | có | có |
| Show Full Accounting Features | có | có | - | - |

Hệ thống áp dụng quyền truy cập dựa trên vai trò và quy tắc lọc dữ liệu để đảm bảo tính bảo mật. Người dùng thuộc nhóm Nhân viên bán hàng có quyền xem, tạo và chỉnh sửa đơn hàng khung nhưng không được xóa. Quản lý bán hàng có đầy đủ quyền bao gồm cả xóa. Nhân viên kế toán có quyền xem, tạo và chỉnh sửa nhưng không được xóa hoặc thực hiện các thao tác quản trị khác.

Quy tắc lọc dữ liệu áp dụng cho mọi người thuộc các nhóm trên cho phép xem dữ liệu của công ty đang chọn hoặc dữ liệu không thuộc về công ty nào. Đơn hàng khung có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu thuộc quyền quản lý. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm quyền của người dùng. Một số chức năng như Ghi chú mặc định được thực hiện vượt phân quyền.

Vai trò cụ thể của từng nhóm:
- Nhân viên bán hàng: [?]
- Quản lý bán hàng: [?]
- Nhân viên kế toán: [?]

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Order lines | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-S-001 | Nút To Draft trên giao diện không có giới hạn nhóm quyền truy cập. | Người dùng không được phân quyền có thể nhìn thấy và bấm được nút To Draft. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/sale_blanket_order.md#nút-trên-view) | cần hỏi khách |
| HT-S-002 | Hệ thống sử dụng quyền hệ thống để truy cập cấu hình hệ thống và lấy thông tin điều khoản thanh toán. | Việc sử dụng quyền hệ thống để đọc cấu hình là hành vi chuẩn của Odoo. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/sale_blanket_order.md#chuỗi-hàm-và-ghi-đè) | giữ nguyên |
| HT-S-003 | Trường Xác nhận không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/sale_blanket_order.md#trường) | Sửa hoặc bổ sung vào giao diện nếu cần thiết cho nghiệp vụ. |
| HT-S-004 | Trường Vị trí tài chính không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc chọn Vị trí tài chính trên các màn hình hiện có. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/sale_blanket_order.md#trường) | Sửa hoặc bổ sung vào giao diện nếu cần thiết cho nghiệp vụ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/SCM/sale_blanket_order.md](../../_tech/SCM/sale_blanket_order.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
