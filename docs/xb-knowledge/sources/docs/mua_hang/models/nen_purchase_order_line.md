---
title: Chi tiết mua hàng
linh_vuc: Dự án & Thi công
loai: chung_tu
model: purchase.order.line
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Chi tiết mua hàng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chi tiết mua hàng không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chọn sản phẩm và số lượng, nhấn nút Clear Selected để xóa lựa chọn hiện tại, nhấn nút Choose khi số lượng nhỏ hơn hoặc bằng 0.0, nhấn nút Clear khi số lượng nhỏ hơn hoặc bằng 0.0 hoặc trạng thái thuộc cancel, purchase, done.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Clear Selected lọc các dòng không phải trạng thái cancel, purchase, done và cập nhật số lượng về 0. Nút Choose khi số lượng nhỏ hơn hoặc bằng 0.0 lấy danh sách dòng hàng từ đơn hàng hiện tại và đơn hàng thay thế để xóa số lượng của các dòng thỏa mãn.
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi Đơn giá, Đơn vị tính, Sản phẩm hoặc khi xóa dòng đơn mua hàng ở trạng thái không cho phép.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống tạo hoặc cập nhật Phiếu kho và Dịch chuyển kho khi thực hiện các thao tác trên Chi tiết mua hàng.

## Hỏi đáp nhanh

#### Chi tiết mua hàng: Nút Clear Selected có tác dụng gì?
Cách hỏi khác: Bấm nút Clear Selected thì sao; Chức năng của nút Clear Selected
Hệ thống lọc các dòng có trạng thái không phải là 'cancel', 'purchase', hoặc 'done' và cập nhật số lượng sản phẩm của các dòng này về 0. Nếu số lượng dòng sau khi lọc ít hơn số lượng dòng ban đầu, hệ thống hiển thị thông báo "Some quantities were not cleared because their status is not a RFQ status."
Xem mục Nút bấm và chức năng

#### Chi tiết mua hàng: Nút Choose hoạt động như thế nào?
Cách hỏi khác: Cách dùng nút Choose; Nút Choose làm gì
Hệ thống lấy danh sách dòng hàng từ đơn hàng hiện tại và các đơn hàng thay thế, sau đó lọc các dòng hàng có số lượng sản phẩm và thuộc về sản phẩm đang chọn nhưng không trùng với dòng hiện tại. Nếu có dòng hàng thỏa mãn, hệ thống thực hiện xóa số lượng của các dòng đó; nếu không có dòng hàng nào thỏa mãn, hệ thống hiển thị thông báo "There are no quantities to clear."
Xem mục Nút bấm và chức năng

#### Chi tiết mua hàng: Tại sao không thể thay đổi loại dòng sản phẩm?
Cách hỏi khác: Cách đổi loại dòng sản phẩm; Tại sao không cho đổi loại dòng sản phẩm
Hệ thống không cho phép thay đổi loại dòng sản phẩm. Nếu muốn thay đổi, người dùng phải xóa dòng hiện tại và tạo dòng mới với loại phù hợp.
Xem mục Sửa và xóa theo trạng thái

#### Chi tiết mua hàng: Tại sao không lưu được đơn hàng?
Cách hỏi khác: Lỗi không lưu được đơn hàng; Tại sao không lưu được?
Chưa đủ dữ liệu trong tài liệu [?].
Xem mục Quy tắc chặn

#### Chi tiết mua hàng: Tại sao không lưu được sản phẩm?
Cách hỏi khác: Lỗi lưu sản phẩm; Tại sao không lưu được sản phẩm?
Chưa đủ dữ liệu trong tài liệu [?].
Xem mục Quy tắc chặn

#### Chi tiết mua hàng: Hệ thống tự động điền những gì khi chọn sản phẩm?
Cách hỏi khác: Chọn sản phẩm thì hệ thống điền gì; Khi đổi sản phẩm hệ thống tự điền gì?
Hệ thống tự điền Đơn giá và Số lượng.
Xem mục Giá trị tự động điền

#### Chi tiết mua hàng: Hệ thống tự động điền gì khi đổi Số lượng đã nhận?
Cách hỏi khác: Đổi SL đã nhận thì hệ thống điền gì?
Hệ thống điền Số lượng đã nhận thủ công.
Xem mục Giá trị tự động điền

#### Chi tiết mua hàng: Các trường nào không thể sửa bằng tay?
Cách hỏi khác: Trường nào bị khóa?
Các trường như Công ty, Chi tiết hoá đơn, Đối tác, Tiền tệ, Ngày đặt hàng, Ngày xác nhận, Dự trữ, Chỉnh sửa thứ tự, Secondary UOM, Dòng đơn bán liên công ty và Procurement Type không cho phép sửa tay. Các trường này được tự tính hoặc tự lấy. Xem mục Sửa và xóa theo trạng thái.

#### Chi tiết mua hàng: Hệ thống tự động điền những gì khi chọn hoặc đổi trường?
Cách hỏi khác: Khi đổi Sản phẩm thì gì thay đổi?; Khi đổi SL đã nhận thì gì thay đổi?
Khi đổi Sản phẩm, hệ thống tự điền Đơn giá và Số lượng. Khi đổi SL đã nhận, hệ thống điền Số lượng đã nhận thủ công. Khi đổi Secondary Qty, hệ thống điền Số lượng. Xem mục Giá trị tự động điền.

#### Chi tiết mua hàng: Khi tạo mới dòng chi tiết mua hàng, hệ thống tự động điền những gì?
Cách hỏi khác: Các giá trị mặc định khi tạo mới là gì?
Hệ thống mặc định Trình tự là 10, Loại hiển thị là False, Huỷ thông báo là True và Chỉnh sửa thứ tự là 0. Xem mục Giá trị tự động điền.

#### Chi tiết mua hàng: Hệ thống thực hiện các hành động gì với Kho khi thực hiện thao tác?
Cách hỏi khác: Liên kết với kho như thế nào?
Hệ thống tạo hoặc cập nhật Phiếu kho và tạo Dịch chuyển kho. Chưa xác định [?] thời điểm phát sinh, loại chứng từ cụ thể hoặc trạng thái của các chứng từ liên quan đến kế toán, dự án và lương. Xem mục Liên kết phân hệ khác.

#### Chi tiết mua hàng: Ai có quyền thực hiện các thao tác trên dòng đơn mua hàng?
Cách hỏi khác: Phân quyền cho nhóm nào?
Nhóm quản lý mua hàng có quyền đọc, ghi, tạo và xóa dòng đơn mua hàng. Nhóm kế toán chỉ có quyền đọc và ghi tùy theo quyền hạn cụ thể. Người dùng cổng thông tin có quyền đọc dòng đơn mua hàng nhưng bị giới hạn bởi quy tắc lọc đối tác. Người dùng kho có quyền đọc dòng đơn mua hàng. Các quyền cụ thể của nhóm người dùng khác chưa xác định [?]. Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

không có.

không có.

không có.

## Quy trình

Chi tiết mua hàng không có trường trạng thái.

Các bước chính của chức năng:
1. Chọn sản phẩm và số lượng.
2. Nhấn nút Clear Selected để xóa lựa chọn hiện tại.
3. Nhấn nút Choose khi số lượng nhỏ hơn hoặc bằng 0.0.
4. Nhấn nút Clear khi số lượng nhỏ hơn hoặc bằng 0.0 hoặc trạng thái thuộc [cancel, purchase, done].

## Hướng dẫn thao tác

1. Chọn nút Clear Selected để xóa các lựa chọn hiện tại.
2. Nhập các thông tin bắt buộc:
   - Diễn giải
   - Số lượng
   - Đơn giá
   - Mã đơn hàng
3. Nhấn Choose nếu Số lượng ≤ 0.0.
4. Nhấn Clear nếu Số lượng ≤ 0.0 hoặc Trạng thái thuộc [cancel, purchase, done].

Kết quả: Hệ thống ghi nhận thông tin chi tiết mua hàng mới.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản chọn sản phẩm và xóa số lượng cũ

Kịch bản này mô tả việc chọn sản phẩm và xử lý số lượng khi người dùng muốn thay đổi lựa chọn trên đơn hàng.

1. Người dùng chọn sản phẩm và nhập số lượng.
2. Người dùng nhấn nút Clear Selected.
3. Hệ thống lọc các dòng hàng có trạng thái không phải là 'cancel', 'purchase', hoặc 'done'.
4. Hệ thống cập nhật số lượng sản phẩm của các dòng thỏa điều kiện về 0.
5. Nếu số lượng dòng sau khi lọc ít hơn số lượng dòng ban đầu, hệ thống hiển thị thông báo "Some quantities were not cleared because their status is not a RFQ status."
6. Hệ thống thực hiện bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Số lượng ban đầu: 10
- Số lượng sau khi lọc: 8
- Thông báo hệ thống: "Some quantities were not cleared because their status is not a RFQ status."

### Kịch bản chọn sản phẩm khi số lượng bằng 0

Kịch bản này mô tả việc chọn sản phẩm khi số lượng sản phẩm hiện tại bằng 0.0.

1. Người dùng chọn sản phẩm với số lượng bằng 0.0.
2. Người dùng nhấn nút Choose.
3. Hệ thống lấy danh sách dòng hàng từ đơn hàng hiện tại và các đơn hàng thay thế.
4. Hệ thống lọc các dòng hàng có số lượng sản phẩm và thuộc về sản phẩm đang chọn, nhưng không trùng với dòng hiện tại.
5. Nếu có dòng hàng thỏa mãn, hệ thống thực hiện xóa số lượng của các dòng đó.
6. Nếu không có dòng hàng nào thỏa mãn, hệ thống hiển thị thông báo "There are no quantities to clear."
7. Hệ thống thực hiện bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Số lượng sản phẩm: 0.0
- Thông báo hệ thống (nếu không có dòng thỏa mãn): "There are no quantities to clear."

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (54 trường); 20 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Diễn giải | Description | - | Chuẩn Odoo |
| Số lượng | Quantity | - | Chuẩn Odoo |
| Tổng số lượng | Total Quantity | - | Chuẩn Odoo |
| Ngày hàng về dự kiến | Expected Arrival | Delivery date expected from vendor. This date respectively defaults to vendor pricelist lead time then today's date. | Chuẩn Odoo |
| Thuế | Taxes | - | Chuẩn Odoo |
| Đơn vị tính | Unit of Measure | - | Chuẩn Odoo |
| Sản phẩm | Product | - | Chuẩn Odoo |
| Đơn giá | Unit Price | - | Chuẩn Odoo |
| Thành tiền trước thuế | Subtotal | - | Chuẩn bị ghi đè |
| Tổng | Total | - | Chuẩn bị ghi đè |
| Tiền thuế | Tax | - | Chuẩn bị ghi đè |
| Mã đơn hàng | Order Reference | - | Chuẩn Odoo |
| Công ty | Company | - | Chuẩn Odoo |
| Trạng thái | State | - | Chuẩn Odoo |
| Chi tiết hoá đơn | Bill Lines | - | Chuẩn Odoo |
| Đối tác | Partner | - | Chuẩn Odoo |
| Tiền tệ | Currency | - | Chuẩn Odoo |
| Ngày đặt hàng | Order Date | - | Chuẩn Odoo |
| Ngày xác nhận | Confirmation Date | - | Chuẩn Odoo |
| Bao bì | Packaging | - | Chuẩn bị ghi đè |
| Requisitions Line | Requisitions Line | - | Tùy chỉnh Xboss |
| Dự trữ | Reservation | - | Chuẩn Odoo |
| Analytic JSON | Analytic JSON | - | Tùy chỉnh Xboss |
| Is Above Budget | Is Above Budget | - | Tùy chỉnh Xboss |
| Is Above Threshold | Is Above Threshold | - | Tùy chỉnh Xboss |
| Budget Lines | Budget Lines | - | Tùy chỉnh Xboss |
| Use Product Packaging | Use Product Packaging | - | Tùy chỉnh Xboss |
| Chỉnh sửa thứ tự | Sequence Edit | The order lines in ascending order, always starting with 1. It does not apply to the Section and Note lines | Tùy chỉnh Xboss |
| Khoá đơn giá | Unit Price Lock | - | Tùy chỉnh Xboss |
| Job Cost Center | Job Cost Center | - | Tùy chỉnh Xboss |
| Job Cost Line | Job Cost Line | - | Tùy chỉnh Xboss |
| Is a down payment | Is a down payment | Down payments are made when creating Bills from a purchase order.They are not copied when duplicating a purchase order. | Tùy chỉnh Xboss |
| Product Manufacturer Ids | Product Manufacturer Ids | - | Tùy chỉnh Xboss |
| Barem | Barem | - | Tùy chỉnh Xboss |
| Section Total | Section Total | - | Tùy chỉnh Xboss |
| Secondary Qty | Secondary Qty | - | Tùy chỉnh Xboss |
| Secondary UOM | Secondary UOM | - | Tùy chỉnh Xboss |
| Use Secondary Unit | Use Secondary Unit | - | Tùy chỉnh Xboss |
| Dòng đơn bán liên công ty | Inter-Company Sale Order Line | - | Tùy chỉnh Xboss |
| Đơn mua gốc | Source Purchase Landed Costs | The source purchase landed cost from which this order line was generated. | Tùy chỉnh Xboss |
| Phí về kho cho đơn mua | Landed Cost for POs | Lưu trữ các đơn mua hàng gốc tạo ra dòng hàng này. | Tùy chỉnh Xboss |
| Chi tiết điều chỉnh phí về kho | Landed Cost Adjustment Lines | Lưu trữ các dòng chi tiết điều chỉnh phí về kho. | Tùy chỉnh Xboss |
| Đã hoàn thành | Completed | Ghi nhận số lượng đã hoàn thành. | Tùy chỉnh Xboss |
| Còn lại | Remaining | Lưu trữ số lượng còn lại. | Tùy chỉnh Xboss |
| Highlight Color | Highlight Color | Chọn màu sắc để làm nổi bật dòng hàng. | Tùy chỉnh Xboss |
| Các dòng IPC | IPC Lines | Lưu trữ các dòng chi tiết hạng mục BOQ. | Tùy chỉnh Xboss |
| Manufacturer | Manufacturer | Chọn nhà sản xuất sản phẩm. | Tùy chỉnh Xboss |
| Ratio (Barem) | Ratio (Barem) | Lưu trữ tỷ lệ Barem cho thương hiệu. | Tùy chỉnh Xboss |
| Ratio (Manufacturer) | Ratio (Manufacturer) | Lưu trữ tỷ lệ Manufacturer cho sản phẩm. | Tùy chỉnh Xboss |
| Barem Diff PO Line | Barem Diff PO Line | Purchase Order Line created to supplement qty difference | Tùy chỉnh Xboss |
| Các báo cáo sản lượng khác | Task Deliverables | Lưu trữ các báo cáo sản lượng khác. | Tùy chỉnh Xboss |
| Procurement Type | Procurement Type | Lưu trữ loại hình mua sắm. | Tùy chỉnh Xboss |
| Amendment Lines | Amendment Lines | Lưu trữ các dòng điều chỉnh mua hàng. | Tùy chỉnh Xboss |
| Serial Number | Serial Number | Lưu trữ số serial của sản phẩm. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Diễn giải | Tự tính | tự tính từ Số lượng, Đơn vị tính, Công ty, Đối tác (có lưu) | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Số lượng | Tự tính | điền khi đổi Sản phẩm; điền khi đổi Secondary Qty; tự tính từ Số lượng đóng gói (có lưu) | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Tổng số lượng | Tự tính | tự tính từ Đơn vị tính, Số lượng (có lưu) | - | Luôn sửa được |
| Ngày hàng về dự kiến | Tự tính | tự tính từ Số lượng, Đơn vị tính, Công ty, Đối tác (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Thuế | Người dùng nhập | - | - | Luôn sửa được |
| Đơn vị tính | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Sản phẩm | Người dùng nhập | điền khi đổi Sản phẩm | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Đơn giá | Tự tính | điền khi đổi Sản phẩm; tự tính từ Số lượng, Đơn vị tính, Công ty, Đối tác (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Thành tiền trước thuế | Tự tính | tự tính từ Số lượng, Đơn giá, Thuế, Chiết khấu (%) (có lưu) | - | Luôn sửa được |
| Tổng | Tự tính | tự tính từ Số lượng, Đơn giá, Thuế, Chiết khấu (%) (có lưu) | - | Luôn sửa được |
| Tiền thuế | Tự tính | tự tính từ Số lượng, Đơn giá, Thuế, Chiết khấu (%) (có lưu) | - | Luôn sửa được |
| Mã đơn hàng | Người dùng nhập | - | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Công ty | Tự lấy | lấy từ Mã đơn hàng | - | Không sửa tay (tự tính hoặc tự lấy) |
| Trạng thái | Tự lấy | lấy từ Mã đơn hàng | - | Luôn sửa được |
| Chi tiết hoá đơn | Hệ thống điền | - | - | Không sửa tay |
| Đối tác | Tự lấy | lấy từ Mã đơn hàng | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tiền tệ | Tự lấy | lấy từ Mã đơn hàng | - | Không sửa tay (tự tính hoặc tự lấy) |
| Ngày đặt hàng | Tự lấy | lấy từ Mã đơn hàng | - | Không sửa tay (tự tính hoặc tự lấy) |
| Ngày xác nhận | Tự lấy | lấy từ Mã đơn hàng | - | Không sửa tay (tự tính hoặc tự lấy) |
| Bao bì | Tự tính | tự tính từ Sản phẩm, Số lượng, Đơn vị tính, Sản phẩm (có lưu) | - | Luôn sửa được |
| Requisitions Line | Người dùng nhập | - | - | Luôn sửa được |
| Dự trữ | Hệ thống điền | - | - | Không sửa tay |
| Analytic JSON | Tự tính | tự tính từ Analytic distribution (có lưu) | - | Luôn sửa được |
| Is Above Budget | Tự tính | tự tính từ Budget Lines, Đơn giá, Số lượng, SL đã lập hoá đơn | - | Luôn sửa được |
| Is Above Threshold | Tự tính | tự tính từ Budget Lines, Đơn giá, Số lượng, SL đã lập hoá đơn | - | Luôn sửa được |
| Budget Lines | Tự tính | tự tính từ Analytic distribution | - | Luôn sửa được |
| Use Product Packaging | Tự tính | tự tính từ Sản phẩm | - | Luôn sửa được |
| Chỉnh sửa thứ tự | Hệ thống điền | mặc định 0 | - | Không sửa tay |
| Khoá đơn giá | Tự tính | tự tính từ Sản phẩm, Đối tác | - | Luôn sửa được |
| Job Cost Center | Người dùng nhập | - | - | Luôn sửa được |
| Job Cost Line | Người dùng nhập | - | - | Luôn sửa được |
| Is a down payment | Người dùng nhập | - | - | Luôn sửa được |
| Product Manufacturer Ids | Tự lấy | lấy từ Sản phẩm | - | Luôn sửa được |
| Barem | Người dùng nhập | - | - | Luôn sửa được |
| Section Total | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Secondary Qty | Tự tính | tự tính từ Secondary UOM, Đơn vị tính, Số lượng, Sản phẩm (có lưu) | - | Luôn sửa được |
| Secondary UOM | Hệ thống điền | - | - | Không sửa tay |
| Use Secondary Unit | Tự lấy | lấy từ Sản phẩm | - | Luôn sửa được |
| Dòng đơn bán liên công ty | Hệ thống điền | - | - | Không sửa tay |
| Đơn mua gốc | Người dùng nhập | - | - | Luôn sửa được |
| Phí về kho cho đơn mua | Tự tính | tự tính từ Đơn mua gốc (có lưu) | - | Luôn sửa được |
| Chi tiết điều chỉnh phí về kho | Người dùng nhập | - | - | Luôn sửa được |
| Đã hoàn thành | Tự tính | tự tính từ Các báo cáo sản lượng khác, SL đã nhận (có lưu) | - | Luôn sửa được |
| Còn lại | Người dùng nhập | - | - | Luôn sửa được |
| Highlight Color | Tự tính | tự tính từ Số lượng, Đã hoàn thành, Đơn giá, Thành tiền trước thuế (có lưu) | - | Luôn sửa được |
| Các dòng IPC | Người dùng nhập | - | - | Luôn sửa được |
| Manufacturer | Người dùng nhập | - | - | Luôn sửa được |
| Ratio (Barem) | Tự tính | tự tính từ Sản phẩm, Barem | - | Luôn sửa được |
| Ratio (Manufacturer) | Tự tính | tự tính từ Sản phẩm, Manufacturer | - | Luôn sửa được |
| Barem Diff PO Line | Người dùng nhập | - | - | Luôn sửa được |
| Các báo cáo sản lượng khác | Người dùng nhập | - | - | Luôn sửa được |
| Procurement Type | Tự lấy | lấy từ Mã đơn hàng | - | Không sửa tay (tự tính hoặc tự lấy) |
| Amendment Lines | Người dùng nhập | - | - | Luôn sửa được |
| Serial Number | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Highlight Color:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| None | - |
| Orange | - |
| Red | - |

## Giá trị tự động điền

Lúc tạo mới:
- Trình tự: mặc định 10
- Loại hiển thị: mặc định False
- Huỷ thông báo: mặc định True
- Chỉnh sửa thứ tự: mặc định 0

Khi chọn hoặc đổi trường trên form:
- Khi đổi SL đã nhận: hệ thống điền Số lượng đã nhận thủ công
- Khi đổi Sản phẩm: hệ thống điền Đơn giá, Số lượng
- Khi đổi Secondary Qty: hệ thống điền Số lượng

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Đơn giá, Số lượng, Diễn giải, Tổng số lượng, Ngày hàng về dự kiến, Chiết khấu (%), Thành tiền trước thuế, Tổng, Tiền thuế, SL đã lập hoá đơn, Cách thức số lượng đã nhận, SL đã nhận, Số lượng cần xuất hóa đơn, Bao bì, Số lượng đóng gói, Analytic JSON, Section Total, Secondary Qty, Phí về kho cho đơn mua, Đã hoàn thành, Highlight Color

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Clear Selected | luôn hiện | - | Chuẩn Odoo | có |
| Choose | ẩn khi Số lượng ≤ 0.0 | - | Chuẩn Odoo | có |
| Clear | ẩn khi Số lượng ≤ 0.0 hoặc Trạng thái thuộc [cancel, purchase, done] | - | Chuẩn Odoo | có |

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống xác định các trường bắt buộc dựa trên sản phẩm và bổ sung vào dữ liệu khởi tạo.
  2. Hệ thống tạo mới dòng chi tiết mua hàng.
  3. Hệ thống tính toán lại phân bổ phân tích.
  4. Hệ thống tạo hoặc cập nhật phiếu nhập kho cho các dòng có trạng thái đơn hàng là mua hàng.
  5. Hệ thống cập nhật tất cả chuỗi số nếu không có cấu hình bỏ qua cập nhật chuỗi.
  6. Hệ thống kiểm tra và xác thực các dòng nếu loại thu mua là công cụ tài sản.
  7. Hệ thống cập nhật tên lô cho dòng bán hàng nếu có tên lô trong dữ liệu khởi tạo.
- Dữ liệu tự lấy: không có
- Kết quả: tạo mới dòng chi tiết mua hàng; không có
- Tác động phụ: ghi chatter; cập nhật phiếu nhập kho; cập nhật chuỗi số; xác thực dòng công cụ tài sản; cập nhật tên lô bán hàng
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): không có

- Kích hoạt: nút Clear Selected trên Chi tiết mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lọc các dòng có trạng thái không phải là 'cancel', 'purchase', hoặc 'done'.
  2. Hệ thống cập nhật số lượng sản phẩm của các dòng này về 0.
  3. Nếu số lượng dòng sau khi lọc ít hơn số lượng dòng ban đầu, hệ thống hiển thị thông báo "Some quantities were not cleared because their status is not a RFQ status."
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: số lượng sản phẩm của các dòng thỏa điều kiện đổi giá trị thành 0; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Choose
- Kích hoạt: nút Choose trên Chi tiết mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số lượng ≤ 0.0.
- Các bước xử lý:
  1. Hệ thống lấy danh sách dòng hàng từ đơn hàng hiện tại và các đơn hàng thay thế.
  2. Hệ thống lọc các dòng hàng có số lượng sản phẩm và thuộc về sản phẩm đang chọn, nhưng không trùng với dòng hiện tại.
  3. Nếu có dòng hàng thỏa mãn, hệ thống thực hiện xóa số lượng của các dòng đó.
  4. Nếu không có dòng hàng nào thỏa mãn, hệ thống hiển thị thông báo "There are no quantities to clear."
- Dữ liệu tự lấy: không có
- Kết quả: xóa số lượng của các dòng hàng thỏa mãn; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Đơn giá, Đơn vị tính | "The pricelist for product '%s' from the vendor '%s' is currently locked against non purchase manager users. Please contact your Purchase Manager in case you want to update the vendor's pricelist" | [?] |
| Lưu thay đổi Sản phẩm | "Subcontract products cannot be used on commercial purchase orders. Product: %s" | [?] |
| Lưu | "Cannot delete a purchase order line which is in state %r." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Missing required fields on accountable purchase order line." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Forbidden values on non-accountable purchase order line" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Diễn giải | Khóa khi luôn khóa trên một số màn hình | Không |
| Số lượng | Khóa khi luôn khóa trên một số màn hình | Không |
| Ngày hàng về dự kiến | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình | Không |
| Đơn vị tính | Khóa khi luôn khóa trên một số màn hình | Không |
| Sản phẩm | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình | Không |
| Mã đơn hàng | Khóa khi luôn khóa trên một số màn hình | Không |
| Công ty | Không sửa tay (tự tính hoặc tự lấy) | Không |
| Chi tiết hoá đơn | Không sửa tay | Không |
| Đối tác | Không sửa tay (tự tính hoặc tự lấy) | Không |
| Tiền tệ | Không sửa tay (tự tính hoặc tự lấy) | Không |
| Ngày đặt hàng | Không sửa tay (tự tính hoặc tự lấy) | Không |
| Ngày xác nhận | Không sửa tay (tự tính hoặc tự lấy) | Không |
| Dự trữ | Không sửa tay | Không |
| Chỉnh sửa thứ tự | Không sửa tay | Không |
| Secondary UOM | Không sửa tay | Không |
| Dòng đơn bán liên công ty | Không sửa tay | Không |
| Procurement Type | Không sửa tay (tự tính hoặc tự lấy) | Không |

Chi tiết thêm/xóa:
*   Hệ thống cho phép xóa dòng sản phẩm khi có các dòng khác được tạo từ cùng một mã đơn hàng.
*   Hệ thống tự động hủy các dòng sản phẩm liên quan khi dòng sản phẩm bị xóa.
*   Hệ thống cập nhật lại số thứ tự của các dòng sản phẩm sau khi có hành động xóa.

Xóa chứng từ:
*   Hệ thống cho phép xóa dòng sản phẩm khi trạng thái đơn hàng là `purchase`.
*   Hệ thống thực hiện cập nhật lại các dòng sản phẩm sau khi xóa nếu không có cấu hình bỏ qua cập nhật số thứ tự.
*   Hệ thống thực hiện cập nhật số lượng đã nhận cho các dòng sản phẩm liên quan đến nhà thầu phụ khi có thay đổi số lượng đã nhận.
*   Hệ thống thực hiện kiểm tra lại các dòng sản phẩm nếu loại mua hàng là `assets_tools` sau khi cập nhật.
*   Hệ thống cập nhật tên lô hàng nếu có thay đổi trường tên lô hàng.

> **Lưu ý:** Hệ thống không cho phép thay đổi loại dòng sản phẩm. Nếu muốn thay đổi, người dùng phải xóa dòng hiện tại và tạo dòng mới với loại phù hợp.

> **Quan trọng:** Khi cập nhật số lượng sản phẩm ở trạng thái `purchase`, hệ thống sẽ gửi thông báo nội bộ để theo dõi sự thay đổi.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi thực hiện các thao tác trên Chi tiết mua hàng, hệ thống thực hiện các hành động sau:

Kho
- Hệ thống tạo hoặc cập nhật Phiếu kho [Code].
- Hệ thống tạo Dịch chuyển kho [Code].

Chưa xác định [?] thời điểm phát sinh, loại chứng từ cụ thể hoặc trạng thái của các chứng từ liên quan đến kế toán, dự án và lương.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| purchase user | có | có | có | có |
| purchase manager | có | có | có | có |
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | có | - | - |
| Portal | có | - | - | - |
| User | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn dựa trên quy tắc lọc đa công ty áp dụng cho mọi người. Quy tắc lọc nhóm chỉ áp dụng cho các nhóm cụ thể, trong khi quy tắc toàn cục yêu cầu thỏa mãn đồng thời các điều kiện. Hệ thống ẩn các trường, nút và menu dựa trên nhóm quyền của người dùng. Các chức năng hệ thống như tạo từ yêu cầu hoặc tính toán ngân sách được thực thi vượt phân quyền để đảm bảo tính toàn vẹn dữ liệu.

Nhóm quản lý mua hàng có quyền đọc, ghi, tạo và xóa dòng đơn mua hàng. Nhóm kế toán chỉ có quyền đọc và ghi tùy theo quyền hạn cụ thể. Người dùng cổng thông tin có quyền đọc dòng đơn mua hàng nhưng bị giới hạn bởi quy tắc lọc đối tác. Người dùng kho có quyền đọc dòng đơn mua hàng.

> **Lưu ý:** Các quyền cụ thể của nhóm người dùng khác chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Chi tiết hoá đơn | Danh sách dòng con của chứng từ | Hạch toán |
| Dự trữ | Danh sách dòng con của chứng từ | Dịch chuyển kho |
| Budget Lines | Danh sách dòng con của chứng từ | Hạng mục ngân sách |
| Chi tiết điều chỉnh phí về kho | Danh sách dòng con của chứng từ | Chi tiết Điều chỉnh Giá trị Kho |
| Các dòng IPC | Danh sách dòng con của chứng từ | Chi tiết hạng mục BOQ |
| Các báo cáo sản lượng khác | Danh sách dòng con của chứng từ | Báo cáo Sản Lượng |
| Amendment Lines | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-S-019 | Hệ thống có 5 tầng ghi đè chức năng ghi dữ liệu cho dòng hàng hóa, nhưng chỉ tầng cuối cùng và các tầng nó gọi super mới có hiệu lực. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/purchase_order_line.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là thay đổi hành vi chuẩn có ý đồ và có lý do rõ. |
| HT-S-021 | Hệ thống tự động tạo dòng sản phẩm trên đơn hàng mua khi phát hiện sự khác biệt về số lượng định mức và chưa có dòng sản phẩm nào cho sự khác biệt này trên đơn hàng mua. | Đảm bảo dữ liệu đơn hàng mua được cập nhật đầy đủ và chính xác theo yêu cầu nghiệp vụ. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/purchase_order_line.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là logic nghiệp vụ riêng biệt và không ảnh hưởng đến các chức năng chuẩn của Odoo. |
| HT-S-022 | Hệ thống sử dụng quyền hệ thống để truy vấn danh lịch sử dòng ngân sách khi tính toán các dòng ngân sách liên quan. | Hệ thống truy vấn toàn bộ dữ liệu ngân sách mà không phụ thuộc vào quyền truy cập của người dùng. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/purchase_order_line.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/mua_hang/purchase_order_line.md](../../_tech/mua_hang/purchase_order_line.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
