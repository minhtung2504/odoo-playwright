---
title: Chi tiết bán hàng
linh_vuc: Bán hàng
loai: chung_tu
model: sale.order.line
do_tin_cay: Code+View
cap_nhat: 2026-11-24
---
# Chi tiết bán hàng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs) sinh ngày 2026-11-24 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chi tiết bán hàng dùng để ghi nhận thông tin chi tiết của đơn hàng.
- [Ai thao tác](#phân-quyền): Nhóm Nhân viên bán hàng, Nhóm Quản lý dự án, Nhóm Cổng thông tin, Nhóm Kế toán.
- [Quy trình](#quy-trình): Tạo mới bản ghi, xác nhận thông tin cần thiết, lưu và quản lý dữ liệu bán hàng.
- [Trường và công thức chính](#công-thức-tính): Số tiền đã thanh toán = Tổng số tiền từ các hóa đơn liên kết (đã quy đổi về đơn vị tiền tệ của dòng). Số tiền chưa thanh thanh toán = Tổng - Số tiền đã thanh toán. Đã hoàn thành = Tổng số lượng của các tác vụ giao hàng có trạng thái được phê duyệt. Là dòng thuê bao = (Đơn hàng có tính năng đăng ký AND Sản phẩm cho phép đăng ký).
- [Nút chính](#nút-bấm-và-chức-năng): Tạo mới dòng sản phẩm; cập nhật số lượng sản phẩm, đóng gói, quy tắc tồn kho, số giờ phân bổ và MRR.
- [Chặn chính](#quy-tắc-chặn): Lưu thay đổi Sản phẩm, Lưu thay đổi Tiền tệ, Lưu thay đổi Sản phẩm và Là dòng thuê bao, Lưu thay đổi Sản phẩm, Lưu khi đã xác nhận, Lưu khi thiếu trường bắt buộc.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Tạo đơn mua, Chi tiết mua hàng, Nhóm cung ứng, Dự án, công việc dự án, Mốc thời gian dự án.

## Hỏi đáp nhanh

#### Chi tiết bán hàng: Bấm nút Tạo mới có tác dụng gì?
Cách hỏi khác: nút Tạo mới làm gì
Hệ thống sẽ rút gọn URL của tên dòng sản phẩm nếu có tên và đơn bán. Hệ thống kiểm tra và xử lý các dòng sản phẩm mới, kiểm tra và cập nhật thông tin đăng ký, kiểm tra và liên kết dự án, sau đó gửi thông báo nếu có dòng sản phẩm mới hoặc nhiệm vụ được tạo mới.
Xem mục Nút bấm và chức năng.

#### Chi tiết bán hàng: Tại sao không thể xóa hoặc sửa khi đơn hàng bị khóa?
Cách hỏi khác: tại sao không sửa được đơn hàng bị khóa
Hệ thống không cho phép xóa hoặc sửa khi đơn hàng bị khóa (Locked).
Xem mục Sửa và xóa theo trạng thái.

#### Chi tiết bán hàng: Lỡ thao tác sai khi đơn hàng đã xác nhận thì xử lý thế nào?
Cách hỏi khác: đơn hàng đã xác nhận không xóa được thì làm sao
Khi đơn hàng đã xác nhận, bạn không thể xóa dòng sản phẩm. Bạn nên đặt Số lượng về 0 thay vì xóa.
Xem mục Quy tắc chặn.

#### Chi tiết bán hàng: Số tiền chưa thanh toán được tính thế nào?
Cách hỏi khác: tính số tiền chưa thanh toán ra sao
Số tiền chưa thanh toán = Tổng - Số tiền đã thanh toán.
Ví dụ: Tổng = 1.000.000 đ, Số tiền đã thanh toán = 400.000 đ thì Số tiền chưa thanh toán = 600.000 đ.
Xem mục Công thức tính.

#### Chi tiết bán hàng: Số lượng đã giao tự lấy từ đâu?
Cách hỏi khác: Số lượng đã giao tự điền từ đâu? Sửa lại được không?
Số lượng đã giao mặc định là 0.0 và tự tính từ Phương thức cập nhật số lượng đã giao, Phương thức cập nhật số lượng đã giao, Số lượng, Các dòng IPC.
Xem mục Giá trị tự động điền.

#### Chi tiết bán hàng: Đã hoàn thành được tính thế nào?
Cách hỏi khác: tính toán Đã hoàn thành ra sao
Đã hoàn thành = Tổng số lượng của các tác vụ giao hàng có trạng thái được phê duyệt (approved).
Ví dụ: Có 3 tác vụ giao hàng, trong đó 2 tác vụ có trạng thái được phê duyệt thì Đã hoàn thành = 2.
Xem mục Công thức tính.

#### Chi tiết bán hàng: Là dòng thuê bao tự lấy từ đâu?
Cách hỏi khác: Là dòng thuê bao tự điền từ đâu? Sửa lại được không?
Là dòng thuê bao được xác định dựa trên việc Đơn hàng có tính năng đăng ký và Sản phẩm cho phép đăng ký.
Ví dụ: Đơn hàng có tính năng đăng ký, Sản phẩm cho phép đăng ký => Là dòng thuê bao = Đúng.
Xem mục Công thức tính.

#### Chi tiết bán hàng: Đã hoàn thành được tính thế nào?
Cách hỏi khác: tính trạng thái hoàn thành ra sao
Đã hoàn thành = Tổng số lượng của các tác vụ giao hàng có trạng thái được phê duyệt (approved).
Ví dụ: Có 3 tác vụ giao hàng, trong đó 2 tác vụ có trạng thái được phê duyệt thì Đã hoàn thành = 2.
Xem mục Công thức tính.

#### Chi tiết bán hàng: Là dòng thuê bao được xác định thế nào?
Cách hỏi khác: dòng thuê bao tự lấy từ đâu; kiểm tra điều kiện thuê bao
Là dòng thuê bao = (Đơn hàng có tính năng đăng ký AND Sản phẩm cho phép đăng ký).
Ví dụ: Đơn hàng có tính năng đăng ký, Sản phẩm cho phép đăng ký => Là dòng thuê bao = Đúng.
Xem mục Công thức tính.

#### Chi tiết bán hàng: Số lượng được tự động điền như thế nào?
Cách hỏi khác: trường Số lượng tự lấy từ đâu; sửa lại được không
Lúc tạo mới, Số lượng mặc định là 1.0; hệ thống gán thêm khi lưu mới; tự tính khi đổi Secondary Qty; tự tính từ Loại hiển thị, Sản phẩm, Số lượng đóng gói (có lưu).
Xem mục Giá trị tự động điền.

#### Chi tiết bán hàng: Số lượng đã giao được tự động điền như thế nào?
Cách hỏi khác: Số lượng đã giao tự lấy từ đâu; sửa lại được không
Lúc tạo mới, Số lượng đã giao mặc định là 0.0; tự tính từ Phương thức cập nhật số lượng đã giao, Phương thức cập nhật số lượng đã giao, Số lượng, Các dòng IPC (có lưu).
Xem mục Giá trị tự động điền.

#### Chi tiết bán hàng: Sau khi xác nhận có sửa được các trường không?
Cách hỏi khác: trạng thái đã xác nhận có cho sửa không
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Chi tiết bán hàng: Chứng từ này có ghi sổ gì sang kế toán hoặc kho không?
Cách hỏi khác: liên kết sang phân hệ khác như thế nào
Khi tạo hoặc cập nhật Chi tiết bán hàng, hệ thống có thể tạo mới đơn mua, Chi tiết mua hàng, Nhóm cung ứng, Dự án, chứng từ khác, công việc dự án, Mốc thời gian dự án.
Xem mục Liên kết phân hệ khác.

#### Chi tiết bán hàng: Ai được quyền xem và chỉnh sửa dòng đơn hàng?
Cách hỏi khác: quyền truy cập của nhóm Nhân viên bán hàng và Kế toán
Nhóm Nhân viên bán hàng có quyền xem, tạo, chỉnh sửa và xóa dòng đơn hàng. Nhóm Kế toán có quyền xem và chỉnh sửa dòng đơn hàng.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

không có.

## Quy trình

Chi tiết bán hàng không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Tạo mới bản ghi để ghi nhận thông tin chi tiết của đơn hàng.
2. Xác nhận các thông tin cần thiết để hoàn tất việc lập chi tiết bán hàng.
3. Lưu và quản lý dữ liệu bán hàng trong hệ thống.

## Hướng dẫn thao tác

1. Chọn chứng từ và điền các thông tin bắt buộc gồm Mã đơn hàng, Diễn giải, Số lượng và Đơn giá.
2. Hệ thống lưu bản ghi mới.
Kết quả: Chứng từ được tạo ở trạng thái chưa xác định [?].

### Xác nhận
Chưa có dữ kiện về nút hoặc quy trình xác nhận cho chứng từ này.

### Hủy
Chưa có dữ kiện về quy trình hủy cho chứng từ này.

### Đảo hoặc điều chỉnh
Chưa có dữ kiện về quy trình đảo hoặc điều chỉnh cho chứng từ này.

## Kịch bản minh họa

Kịch bản này mô tả việc tạo mới một Chi tiết bán hàng cho sản phẩm có trạng thái bán.

Các bước thực hiện:
1. Người dùng tạo mới bản ghi Chi tiết bán hàng.
2. Hệ thống tự động lấy thông tin đơn bán, đối tác và công ty từ các trường liên kết.
3. Hệ thống kiểm tra và xử lý các dòng sản phẩm mới:
   - Nếu dòng sản phẩm có trạng thái là bán và không phải là sản phẩm chi phí, hệ thống sẽ kiểm tra và tạo nhiệm vụ (task) nếu có thông tin liên kết dự án.
   - Hệ thống kiểm tra và tạo tài khoản phân tích (analytic account) nếu chưa có.
4. Hệ thống gửi thông báo "Extra line with [Tên sản phẩm]" nếu có dòng sản phẩm mới với sản phẩm cụ thể.
5. Hệ thống lưu bản ghi và tạo mới dòng sản phẩm.

Kết quả:
- Hệ thống tạo mới dòng sản phẩm.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.
- Hệ thống ghi chatter và gửi thông báo.

Số liệu minh họa:
- Đơn bán có thông tin liên kết dự án.
- Sản phẩm có trạng thái là bán.
- Kết quả: Hệ thống tự động tạo nhiệm vụ và tài khoản phân tích liên quan.

### Kịch bản cập nhật số lượng sản phẩm
Kịch bản này mô tả việc cập nhật số lượng cho một Chi tiết bán hàng đã tồn tại.

Các bước thực hiện:
1. Người dùng thực hiện Lưu thay đổi trên bản ghi Chi tiết bán hàng.
2. Hệ thống kiểm tra và ngăn chặn thay đổi loại dòng đơn hàng hoặc sản phẩm nếu sản phẩm không cho phép cập nhật.
3. Hệ thống kiểm tra và ngăn chặn thay đổi các trường bị khóa trên đơn hàng đã khóa (locked).
4. Nếu người dùng thay đổi số lượng sản phẩm:
   - Hệ thống cập nhật số lượng trên dòng đơn hàng dựa trên độ chính xác của đơn vị đo lường.
   - Hệ thống kiểm tra và cập nhật số lượng đặt hàng cho các sản phẩm dịch vụ (service_to_purchase) nếu có sự thay đổi tăng hoặc giảm.
   - Hệ thống kiểm tra và cập nhật đóng gói sản phẩm cho các dòng đơn hàng liên quan.
   - Hệ thống kích hoạt quy tắc tồn kho (stock rule) nếu dòng đơn hàng không phải là chi phí.
   - Hệ thống cập nhật số giờ phân bổ (allocated_hours) trên tác vụ (task) nếu sản phẩm là dịch vụ.
   - Hệ thống kiểm tra và cập nhật MRR cho các đơn hàng đăng ký (subscription) nếu là đơn hàng bán thêm (upselling). Nếu đơn hàng đã được xuất hóa đơn đầy đủ, hệ thống sẽ báo lỗi.
5. Hệ thống cập nhật tên dòng đơn hàng nếu có yêu cầu rút gọn URL.

Kết quả:
- Các trường thay đổi được cập nhật.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Số liệu minh họa:
- Sản phẩm là dịch vụ.
- Người dùng thay đổi số lượng từ 10 sang 20.
- Kết quả: Hệ thống cập nhật số lượng, cập nhật số giờ phân bổ trên tác vụ và kích hoạt quy tắc tồn kho.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (49 trường); 39 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mã đơn hàng | Order Reference | Mã đơn hàng dùng để định danh đơn bán hàng. | Chuẩn Odoo |
| Công ty | Company Id | Công ty quản lý đơn hàng này. | Chuẩn Odoo |
| Tiền tệ | Currency Id | Đơn vị tiền tệ sử dụng cho đơn hàng. | Chuẩn Odoo |
| Khách hàng | Customer | Khách hàng đặt mua đơn hàng này. | Chuẩn Odoo |
| Nhân viên kinh doanh | Salesperson | Nhân viên phụ trách bán hàng. | Chuẩn Odoo |
| Trạng thái đơn hàng | Order Status | Trạng thái hiện tại của đơn hàng. | Chuẩn Odoo |
| Quốc gia tính thuế | Tax Country Id | Quốc gia áp dụng quy định tính thuế. | Chuẩn Odoo |
| Loại hiển thị | Display Type | Loại hiển thị của dòng sản phẩm. | Chuẩn Odoo |
| Sản phẩm | Product | Sản phẩm được bán trong đơn hàng. | Chuẩn bị ghi đè |
| Danh mục | Product Uom Category Id | - | Chuẩn Odoo |
| Diễn giải | Description | Diễn giải chi tiết cho dòng sản phẩm. | Chuẩn Odoo |
| Số lượng | Quantity | Số lượng sản phẩm cần đặt mua. | Chuẩn Odoo |
| Đơn vị tính | Unit of Measure | Đơn vị tính của sản phẩm. | Chuẩn Odoo |
| Thuế | Taxes | Các loại thuế áp dụng cho sản phẩm. | Chuẩn Odoo |
| Đơn giá | Unit Price | Đơn giá của sản phẩm. | Chuẩn Odoo |
| Chiết khấu (%) | Discount (%) | Mức chiết khấu phần trăm cho sản phẩm. | Chuẩn Odoo |
| Thành tiền trước thuế | Subtotal | Thành tiền trước thuế của sản phẩm. | Chuẩn bị ghi đè |
| Tổng tiền thuế | Total Tax | Tổng tiền thuế của sản phẩm. | Chuẩn bị ghi đè |
| Tổng | Total | Tổng tiền cuối cùng của sản phẩm. | Chuẩn bị ghi đè |
| Bao bì | Packaging | Bao bì của sản phẩm được bán. | Chuẩn bị ghi đè |
| Phương thức cập nhật số lượng đã giao | Method to update delivered qty | Chọn cách thức cập nhật số lượng đã giao. | Chuẩn Odoo |
| Số lượng đã giao | Delivery Quantity | Số lượng sản phẩm đã giao. | Chuẩn bị ghi đè |
| Số lượng đã lập hoá đơn | Invoiced Quantity | Số lượng sản phẩm đã lập hóa đơn. | Chuẩn Odoo |
| Số lượng cần xuất hóa đơn | Quantity To Invoice | Số lượng sản phẩm cần xuất hóa đơn. | Chuẩn Odoo |
| Có thể sửa sản phẩm | Can Edit Product | Xác định sản phẩm có thể chỉnh sửa hay không. | Chuẩn Odoo |
| Đơn vị tính sản phẩm chỉ đọc | Product Uom Readonly | Xác định đơn vị tính sản phẩm có thể chỉnh sửa hay không. | Chuẩn Odoo |
| Đã hoàn thành | Completed | - | Tùy chỉnh Xboss |
| Remaining | Remaining | Số lượng còn lại. | Tùy chỉnh Xboss |
| Tuyến cung ứng | Route | Chọn tuyến cung ứng hàng tồn kho. | Chuẩn Odoo |
| Product Manufacturer Ids | Product Manufacturer Ids | - | Tùy chỉnh Xboss |
| Barem | Barem | - | Tùy chỉnh Xboss |
| Số tiền đã thanh toán | Amount Paid | Số tiền đã thanh toán. | Tùy chỉnh Xboss |
| Số tiền chưa thanh toán | Amount Unpaid | Số tiền còn chưa thanh toán. | Tùy chỉnh Xboss |
| Use Product Packaging | Use Product Packaging | - | Tùy chỉnh Xboss |
| Section Total | Section Total | - | Tùy chỉnh Xboss |
| Secondary Qty | Secondary Qty | Số lượng phụ. | Tùy chỉnh Xboss |
| Secondary UOM | Secondary UOM | Chọn đơn vị tính phụ. | Tùy chỉnh Xboss |
| Use Secondary Unit | Use Secondary Unit | Xác định có sử dụng đơn vị tính phụ hay không. | Tùy chỉnh Xboss |
| Blanket Order line | Blanket Order line | - | Tùy chỉnh Xboss |
| Dòng đơn mua liên công ty | Inter-Company Purchase Order Line | Chọn dòng đơn mua liên công ty. | Tùy chỉnh Xboss |
| Doanh thu định kỳ hàng tháng | Monthly Recurring Revenue | Doanh thu định kỳ hàng tháng dùng để xác định dòng thuê bao. | Tùy chỉnh Xboss |
| Là dòng thuê bao | Is Subscription Line | Là dòng thuê bao dùng để xác định sản phẩm. | Tùy chỉnh Xboss |
| Blanket Uom Id | Blanket Uom Id | - | Tùy chỉnh Xboss |
| Technical Price Unit | Technical Price Unit | - | Tùy chỉnh Xboss |
| Các dòng IPC | IPC Lines | Các dòng IPC dùng để liên kết với Chi tiết hạng mục BOQ. | Tùy chỉnh Xboss |
| Manufacturer | Manufacturer | Manufacturer dùng để liên kết với Nhà sản xuất sản phẩm. | Tùy chỉnh Xboss |
| Các báo cáo sản lượng khác | Task Deliverables | Các báo cáo sản lượng khác dùng để liên kết với Báo cáo Sản Lượng. | Tùy chỉnh Xboss |
| Amendment Lines | Amendment Lines | - | Tùy chỉnh Xboss |
| Serial Number | Serial Number | Serial Number dùng để quản lý số lô/số series. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mã đơn hàng | Người dùng nhập | - | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Công ty | Tự lấy | lấy từ Mã đơn hàng | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Mã đơn hàng | - | Luôn sửa được |
| Khách hàng | Tự lấy | lấy từ Mã đơn hàng | - | Luôn sửa được |
| Nhân viên kinh doanh | Tự lấy | lấy từ Mã đơn hàng | - | Luôn sửa được |
| Trạng thái đơn hàng | Tự lấy | lấy từ Mã đơn hàng | - | Luôn sửa được |
| Quốc gia tính thuế | Tự lấy | lấy từ Mã đơn hàng | - | Luôn sửa được |
| Loại hiển thị | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Sản phẩm | Người dùng nhập | điền khi đổi Sản phẩm; điền khi đổi Blanket Order line | Khi không Loại hiển thị | Khóa khi theo điều kiện trên màn hình |
| Danh mục | Tự lấy | lấy từ Sản phẩm | - | Luôn sửa được |
| Diễn giải | Tự tính | gán thêm khi lưu mới; tự tính từ Sản phẩm, Sản phẩm (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Số lượng | Tự tính | mặc định 1.0; gán thêm khi lưu mới; điền khi đổi Secondary Qty; tự tính từ Loại hiển thị, Sản phẩm, Số lượng đóng gói (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Đơn vị tính | Tự tính | tự tính từ Sản phẩm (có lưu) | Khi không Loại hiển thị | Khóa khi Đơn vị tính sản phẩm chỉ đọc |
| Thuế | Tự tính | điền khi đổi Blanket Order line; tự tính từ Sản phẩm, Công ty (có lưu) | - | Khóa khi Số lượng đã lập hoá đơn > 0 |
| Đơn giá | Tự tính | điền khi đổi Đơn vị tính, Số lượng; điền khi đổi Blanket Order line; tự tính từ Sản phẩm, Đơn vị tính, Số lượng, Sản phẩm (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Chiết khấu (%) | Tự tính | tự tính từ Sản phẩm, Đơn vị tính, Số lượng (có lưu) | - | Luôn sửa được |
| Thành tiền trước thuế | Tự tính | tự tính từ Số lượng, Chiết khấu (%), Đơn giá, Thuế (có lưu) | - | Luôn sửa được |
| Tổng tiền thuế | Tự tính | tự tính từ Số lượng, Chiết khấu (%), Đơn giá, Thuế (có lưu) | - | Luôn sửa được |
| Tổng | Tự tính | tự tính từ Số lượng, Chiết khấu (%), Đơn giá, Thuế (có lưu) | - | Luôn sửa được |
| Bao bì | Tự tính | tự tính từ Sản phẩm, Số lượng, Đơn vị tính, Sản phẩm (có lưu) | - | Luôn sửa được |
| Phương thức cập nhật số lượng đã giao | Tự tính | tự tính từ Là chi phí, Sản phẩm, Sản phẩm, Sản phẩm (có lưu) | - | Luôn sửa được |
| Số lượng đã giao | Tự tính | mặc định 0.0; tự tính từ Phương thức cập nhật số lượng đã giao, Phương thức cập nhật số lượng đã giao, Số lượng, Các dòng IPC (có lưu) | - | Khóa khi Phương thức cập nhật số lượng đã giao khác Thủ công |
| Số lượng đã lập hoá đơn | Tự tính | tự tính từ Các dòng IPC (có lưu) | - | Luôn sửa được |
| Số lượng cần xuất hóa đơn | Tự tính | tự tính từ Số lượng đã lập hoá đơn, Số lượng đã giao, Số lượng, Trạng thái đơn hàng (có lưu) | - | Luôn sửa được |
| Có thể sửa sản phẩm | Tự tính | tự tính từ Sản phẩm, Trạng thái đơn hàng, Số lượng đã lập hoá đơn, Số lượng đã giao | - | Luôn sửa được |
| Đơn vị tính sản phẩm chỉ đọc | Tự tính | tự tính từ Trạng thái đơn hàng, Trạng thái đơn hàng | - | Luôn sửa được |
| Đã hoàn thành | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Remaining | Tự tính | tự tính từ Đã hoàn thành, Số lượng đã giao (có lưu) | - | Luôn sửa được |
| Tuyến cung ứng | Người dùng nhập | - | - | Luôn sửa được |
| Product Manufacturer Ids | Tự lấy | lấy từ Sản phẩm | - | Luôn sửa được |
| Barem | Người dùng nhập | - | - | Luôn sửa được |
| Số tiền đã thanh toán | Tự tính | tự tính từ Chi tiết hóa đơn (có lưu) | - | Luôn sửa được |
| Số tiền chưa thanh toán | Tự tính | tự tính từ Số tiền đã thanh toán, Tổng (có lưu) | - | Luôn sửa được |
| Use Product Packaging | Tự tính | tự tính từ Sản phẩm | - | Luôn sửa được |
| Section Total | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Secondary Qty | Tự tính | tự tính từ Đơn vị tính, Số lượng, Secondary Qty, Sản phẩm (có lưu) | - | Luôn sửa được |
| Secondary UOM | Hệ thống điền | - | - | Không sửa tay |
| Use Secondary Unit | Tự lấy | lấy từ Sản phẩm | - | Luôn sửa được |
| Blanket Order line | Người dùng nhập | - | - | Luôn sửa được |
| Dòng đơn mua liên công ty | Hệ thống điền | - | - | Không sửa tay |
| Doanh thu định kỳ hàng tháng | Tự tính | tự tính từ Là dòng thuê bao, Subscr date start, Subscr date end, Thành tiền trước thuế (có lưu) | - | Luôn sửa được |
| Là dòng thuê bao | Tự tính | tự tính từ Sản phẩm (có lưu) | - | Luôn sửa được |
| Blanket Uom Id | Tự lấy | lấy từ Blanket Order line | - | Không sửa tay (tự tính hoặc tự lấy) |
| Technical Price Unit | Người dùng nhập | điền khi đổi Đơn vị tính, Số lượng; điền khi đổi Blanket Order line | - | Luôn sửa được |
| Các dòng IPC | Người dùng nhập | - | - | Luôn sửa được |
| Manufacturer | Người dùng nhập | - | - | Luôn sửa được |
| Các báo cáo sản lượng khác | Người dùng nhập | - | - | Luôn sửa được |
| Amendment Lines | Người dùng nhập | - | - | Luôn sửa được |
| Serial Number | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại hiển thị:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Phần | Phần nội dung |
| Ghi chú | Ghi chú nội dung |

Giá trị của Phương thức cập nhật số lượng đã giao:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Thủ công | Cập nhật thủ công |
| Phân tích từ chi phí | - |
| Bảng chấm công | Bảng chấm công |

## Giá trị tự động điền

Lúc tạo mới:
- Trình tự: mặc định 10
- Loại hiển thị: mặc định False
- Số lượng: mặc định 1.0; gán thêm khi lưu mới; điền khi đổi Secondary Qty; tự tính từ Loại hiển thị, Sản phẩm, Số lượng đóng gói (có lưu)
- Số lượng đã giao: mặc định 0.0; tự tính từ Phương thức cập nhật số lượng đã giao, Phương thức cập nhật số lượng đã giao, Số lượng, Các dòng IPC (có lưu)

Khi chọn hoặc đổi trường trên form:
- Khi đổi Secondary Qty: hệ thống điền Số lượng
- Khi đổi Blanket Order line: hệ thống điền Sản phẩm, Đơn giá, Technical Price Unit, Thuế
- Khi đổi Đơn vị tính, Số lượng: hệ thống điền Đơn giá, Technical Price Unit

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Số lượng (gán thêm khi lưu mới), Số lượng, Số lượng đã giao, Diễn giải (gán thêm khi lưu mới), Diễn giải, Đơn giá, Thuế, Giá trị tùy chỉnh, Giá trị bổ sung, Đơn vị tính, Chiết khấu (%), Thành tiền trước thuế, Tổng tiền thuế, Tổng, Giá giảm chưa bao gồm thuế, Giá giảm gồm thuế, Bao bì, Số lượng đóng gói, Thời gian hoàn thành, Phương thức cập nhật số lượng đã giao, Số lượng đã lập hoá đơn, Số lượng cần xuất hóa đơn, Trạng thái hóa đơn, Số tiền đã xuất hóa đơn trước thuế, Số tiền trước thuế cần xuất hóa đơn, Đã hoàn thành, Remaining, Số tiền đã thanh toán, Số tiền chưa thanh toán, Section Total, Secondary Qty, Is a Service, Doanh thu định kỳ hàng tháng, Là dòng thuê bao, Giờ còn lại cho đơn bán hàng

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|

- Kích hoạt: ghi đè thao tác Tạo mới (tự động khi tạo mới)
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Nếu có tên và đơn bán, hệ thống sẽ rút gọn URL của tên dòng sản phẩm.
  2. Hệ thống kiểm tra và xử lý các dòng sản phẩm mới:
    - Nếu là dòng sản phẩm hiển thị, số lượng sẽ được gán bằng 0.0.
    - Nếu dòng sản phẩm có trạng thái là bán, hệ thống sẽ kích hoạt quy tắc kho và tạo dịch vụ mua hàng (nếu không phải là sản phẩm chi phí).
    - Nếu dòng sản phẩm có trạng thái là bán và không phải là sản phẩm chi phí, hệ thống sẽ tạo dịch vụ thời gian (timesheet).
    - Nếu dòng sản phẩm có trạng thái là bán và không phải là sản phẩm chi phí, hệ thống sẽ kiểm tra và tạo nhiệm vụ (task) nếu có thông tin liên kết dự án.
    - Nếu dòng sản phẩm có trạng thái là bán và không phải là sản phẩm chi phí, hệ thống sẽ kiểm tra và tạo tài khoản phân tích (analytic account) nếu chưa có.
  3. Hệ thống kiểm tra và cập nhật các thông tin liên quan đến đăng ký (subscription):
    - Nếu đơn bán là loại đăng ký và đang trong quá trình bán thêm (upselling), hệ thống kiểm tra ngày hóa đơn tiếp theo.
    - Nếu đơn bán đã được hóa đơn đầy đủ, hệ thống sẽ báo lỗi: "This upsell order is fully invoiced and cannot be edited anymore. You should create a new upsell order instead."
    - Nếu đơn bán chưa có ngày đến hạn thanh toán, hệ thống sẽ cập nhật các dòng sản phẩm được bán thêm.
  4. Hệ thống kiểm tra và liên kết dự án:
    - Nếu có thông tin liên kết dự án trong ngữ cảnh, hệ thống sẽ gán dòng dịch vụ vào dự án đó.
  5. Hệ thống gửi thông báo:
    - Nếu có dòng sản phẩm mới với sản phẩm cụ thể, hệ thống gửi thông báo "Extra line with [Tên sản phẩm]".
    - Nếu có nhiệm vụ được tạo mới, hệ thống gửi thông báo "Task Created ([Tên sản phẩm]): [Liên kết nhiệm vụ]".
- Dữ liệu tự lấy: đơn bán lấy từ đơn bán, đối tác lấy từ đối tác, công ty lấy từ công ty
- Kết quả: tạo mới dòng sản phẩm; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter, gửi thông báo
- Hoàn tác: không hoàn tác được

- Kích hoạt: ghi đè thao tác Lưu thay đổi (tự động khi lưu thay đổi)
- Ai được chạy: Không có dữ kiện.
- Điều kiện trước: Không có dữ kiện.
- Các bước xử lý:
  1. Kiểm tra và ngăn chặn thay đổi loại dòng đơn hàng hoặc sản phẩm nếu sản phẩm không cho phép cập nhật.
  2. Kiểm tra và ngăn chặn thay đổi các trường bị khóa trên đơn hàng đã khóa (locked).
  3. Nếu thay đổi số lượng sản phẩm:
     - Cập nhật số lượng trên dòng đơn hàng dựa trên độ chính xác của đơn vị đo lường.
     - Kiểm tra và cập nhật số lượng đặt hàng cho các sản phẩm dịch vụ (service_to_purchase) nếu có sự thay đổi tăng hoặc giảm.
     - Kiểm tra và cập nhật đóng gói sản phẩm cho các dòng đơn hàng liên quan.
     - Kích hoạt quy tắc tồn kho (stock rule) nếu dòng đơn hàng không phải là chi phí.
     - Cập nhật số giờ phân bổ (allocated_hours) trên tác vụ (task) nếu sản phẩm là dịch vụ.
     - Kiểm tra và cập nhật MRR cho các đơn hàng đăng ký (subscription) nếu là đơn hàng bán thêm (upselling). Nếu đơn hàng đã được xuất hóa đơn đầy đủ, hệ thống sẽ báo lỗi.
  4. Cập nhật tên dòng đơn hàng nếu có yêu cầu rút gọn URL.
- Dữ liệu tự lấy: Không có dữ kiện.
- Kết quả: Các trường thay đổi được cập nhật; bút toán Nợ/Có theo trường cấu hình.
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

- Công thức: Số tiền đã thanh toán = Tổng số tiền từ các hóa đơn liên kết (đã quy đổi về đơn vị tiền tệ của dòng)
- Chi tiết:
    - Hệ thống lấy danh sách các dòng hóa đơn liên kết với dòng này.
    - Nếu một dòng hóa đơn liên kết với nhiều dòng đơn hàng, hệ thống tính toán tỷ lệ thanh toán dựa trên tổng giá trị của các dòng đơn hàng đó.
    - Ví dụ: Dòng hóa đơn có Số tiền đã thanh toán = 100, liên kết với 2 dòng đơn hàng (Dòng 1 có Tổng = 150, Dòng 2 có Tổng = 50).
        - Tỷ lệ thanh toán của Dòng 1 là 150 / (150 + 50) = 0.75.
        - Tỷ lệ thanh toán của Dòng 2 là 0.25.
        - Số tiền đã thanh toán của Dòng 1 = 0.75 * 100 = 75.
        - Số tiền đã thanh toán của Dòng 2 = 0.25 * 100 = 25.
    - Hệ thống cộng dồn giá trị từ các hóa đơn có loại là Hóa đơn bán hàng (out_invoice) và trừ đi giá trị từ các hóa đơn hoàn lại (out_refund).
    - Tỷ giá: Lấy theo ngày của hóa đơn (nếu không có ngày hóa đơn, lấy ngày hiện tại).
    - Trường hợp biên: Nếu tổng giá trị các dòng đơn hàng bằng 0, hệ thống không tính toán tỷ lệ thanh toán [Code].

#### Số tiền chưa thanh toán
- Công thức: Số tiền chưa thanh toán = Tổng - Số tiền đã thanh toán
- Ví dụ (số liệu minh họa): Tổng = 1.000.000 đ, Số tiền đã thanh toán = 400.000 đ thì Số tiền chưa thanh toán = 600.000 đ.

#### Đã hoàn thành
- Công thức: Đã hoàn thành = Tổng số lượng của các tác vụ giao hàng có trạng thái được phê duyệt (approved)
- Ví dụ (số liệu minh họa): Có 3 tác vụ giao hàng, trong đó 2 tác vụ có trạng thái được phê duyệt thì Đã hoàn thành = 2.

#### Là dòng thuê bao
- Công thức: Là dòng thuê bao = (Đơn hàng có tính năng đăng ký AND Sản phẩm cho phép đăng ký)
- Ví dụ (số liệu minh họa): Đơn hàng có tính năng đăng ký, Sản phẩm cho phép đăng ký => Là dòng thuê bao = Đúng.
- Trường hợp biên: Nếu một trong hai điều kiện không thỏa mãn, Là dòng thuê bao = Sai.
- Xác nhận: Đã kiểm tra qua test [Test].

#### Doanh thu định kỳ hàng tháng
- Công thức: Doanh thu định kỳ hàng tháng = Tính toán dựa trên các trường: Là dòng thuê bao, Ngày bắt đầu đăng ký, Ngày kết thúc đăng ký, Thành tiền trước thuế, Trạng thái đơn hàng.
- Chi tiết: Chưa xác định [?].

#### Đơn giá
- Công thức: Đơn giá = Tính toán dựa trên Sản phẩm, Đơn vị tính, Số lượng.
- Chi tiết: Chưa xác định [?].

#### Bao bì
- Công thức: Bao bì = Tính toán dựa trên Sản phẩm, Số lượng, Đơn vị tính, Barem.
- Chi tiết: Chưa xác định [?].

#### Đơn vị tính sản phẩm chỉ đọc
- Công thức: Đơn vị tính sản phẩm chỉ đọc = Xác định dựa trên Trạng thái đơn hàng.
- Chi tiết: Chưa xác định [?].

#### Số lượng đã giao
- Công thức: Số lượng đã giao = Tính toán dựa trên Phương thức cập nhật số lượng đã giao, Số lượng, Các dòng IPC.
- Chi tiết: Chưa xác định [?].

#### Số lượng đã lập hoá đơn
- Công thức: Số lượng đã lập hoá đơn = Tính toán dựa trên Các dòng IPC.
- Chi tiết: Chưa xác định [?].

#### Số lượng cần xuất hóa đơn
- Công thức: Số lượng cần xuất hóa đơn = Số lượng đã lập hoá đơn + Số lượng đã giao - Số lượng (dựa trên Trạng thái đơn hàng).
- Chi tiết: Chưa xác định [?].

#### Remaining
- Công thức: Remaining = Số lượng đã giao - Đã hoàn thành
- Chi tiết: Chưa xác định [?].

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Sản phẩm | "The product in the blanket order and in the sales order must match category and unit of measure" | [?] |
| Lưu thay đổi Tiền tệ | "The currency of the blanket order must match with that of the sale order." | [?] |
| Lưu thay đổi Sản phẩm, Là dòng thuê bao | "You cannot add a subscription product into a non-subscription order. Please check the "Is Subscription" box on the order and try again." | [?] |
| Lưu thay đổi Sản phẩm | "Subcontract products cannot be used on commercial sales orders. Product: %s" | [?] |
| Lưu | "Once a sales order is confirmed, you can't remove one of its lines (we need to track if something gets invoiced or delivered).                 Set the quantity to 0 instead." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Missing required fields on accountable sale order line." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Forbidden values on non-accountable sale order line" | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
|---|---|
| Mã đơn hàng | Khóa khi luôn khóa trên một số màn hình |
| Sản phẩm | Khóa khi theo điều kiện trên màn hình |
| Đơn vị tính | Khóa khi Đơn vị tính sản phẩm chỉ đọc |
| Thuế | Khóa khi Số lượng đã lập hoá đơn > 0 |
| Số lượng đã giao | Khóa khi Phương thức cập nhật số lượng đã giao khác Thủ công |
| Đã hoàn thành | Không sửa tay (tự tính hoặc tự lấy) |
| Secondary UOM | Không sửa tay |
| Dòng đơn mua liên công ty | Không sửa tay |
| Blanket Uom Id | Không sửa tay (tự tính hoặc tự lấy) |

Chi tiết thêm/xóa:
- Hệ thống kiểm tra loại sản phẩm khi thêm vào đơn hàng: Không cho phép thêm sản phẩm đăng ký vào đơn hàng không phải đăng ký.
- Không cho phép thay đổi loại dòng đơn hàng.
- Không cho phép sửa đổi sản phẩm của dòng đơn hàng nếu sản phẩm không cho phép cập nhật.
- Khi cập nhật Số lượng đã giao, hệ thống sẽ tự động cập nhật số giờ phân bổ trên tác vụ nếu dòng đó là dịch vụ và có liên kết với tác vụ.
- Khi cập nhật Số lượng đã giao, hệ thống sẽ tự động cập nhật số lượng đặt hàng và giảm số lượng đặt hàng cho các dòng sản phẩm dịch vụ liên quan.
- Khi cập nhật Số lượng đã giao, hệ thống sẽ tự động cập nhật số lượng sản phẩm trên các dòng đơn hàng có sử dụng bao bì sản phẩm.
- Khi cập nhật Số lượng đã giao, hệ thống sẽ tự động cập nhật số lượng sản phẩm trên các dòng đơn hàng không phải là chi phí.
- Khi cập nhật Số lượng đã giao, nếu đơn hàng là đơn hàng nâng cấp đăng ký và đã được thanh toán đầy đủ, hệ thống sẽ báo lỗi và không cho phép chỉnh sửa.
- Khi cập nhật Số lượng đã giao, hệ thống sẽ tự động cập nhật số giờ phân bổ trên tác vụ (bất kể trạng thái đơn hàng) nếu dòng đó là dịch vụ và có liên kết với tác vụ.
- Khi cập nhật tên dòng đơn hàng, hệ thống sẽ tự động rút ngắn đường dẫn nếu có cấu hình.

Xóa chứng từ:
- Không cho phép xóa hoặc sửa khi đơn hàng bị khóa (Locked).

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Khi tạo hoặc cập nhật Chi tiết bán hàng, hệ thống có thể thực hiện các hành động sau:

- Tạo đơn mua: Hệ thống tạo mới đơn mua khi thực hiện hành động liên quan đến Chi tiết bán hàng.
- Tạo Chi tiết mua hàng: Hệ thống tạo mới Chi tiết mua hàng.
- Tạo Nhóm cung ứng: Hệ thống tạo mới Nhóm cung ứng.
- Tạo Dự án: Hệ thống tạo mới Dự án.
- Tạo chứng từ khác: Hệ thống tạo mới chứng từ khác.
- Tạo công việc dự án: Hệ thống tạo mới công việc dự án.
- Tạo Mốc thời gian dự án: Hệ thống tạo mới Mốc thời gian dự án.

Các hành động này diễn ra khi thực hiện các thao tác trên Chi tiết bán hàng. Chưa xác định [?] trạng thái cụ thể của chứng từ và thời điểm chính xác phát sinh các chứng từ này trong quy trình nghiệp vụ.

## Báo cáo liên quan

không có

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Portal | có | - | - | - |
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | có | - | - |
| Show Full Accounting Features | có | có | - | - |
| User: Own Documents Only | có | có | có | có |
| User | có | có | - | - |
| Administrator | có | - | - | - |

Hệ thống áp dụng quy tắc lọc bản ghi để đảm bảo người dùng chỉ thấy dữ liệu thuộc quyền hạn của mình. Quy tắc này áp dụng cho mọi người dùng dựa trên nhóm quyền và các quy tắc toàn cục. Trong môi trường đa công ty, hệ thống có trường Công ty và áp dụng quy tắc lọc để người dùng chỉ thấy dữ liệu của công ty đang chọn.

Quyền truy cập được gộp từ quyền trên model và các quy tắc nhóm. Các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn.

Các quyền cụ thể như sau:
- Nhóm Nhân viên bán hàng: Có quyền xem, tạo, chỉnh sửa và xóa dòng đơn hàng.
- Nhóm Quản lý dự án: Chỉ có quyền xem các dòng đơn hàng ở trạng thái Bán, là dịch vụ và có liên kết với dự án hoặc công việc.
- Nhóm Cổng thông tin: Chỉ xem được các dòng đơn hàng thuộc quyền sở hữu của họ.
- Nhóm Kế toán: Có quyền xem và chỉnh sửa dòng đơn hàng.

Các chức năng sau đây chạy vượt phân quyền:
- Tạo, chỉnh sửa, tính toán số lượng đã giao, hiển thị tên hiển thị, tính toán số lượng mua, chuẩn bị giá trị đơn hàng dịch vụ, lấy giá đơn vị và thuế, tạo công việc và tính toán lại số lượng để xuất hóa đơn.

Các trường và nút bị ẩn theo nhóm: chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Giá trị tùy chỉnh | Danh sách dòng con của chứng từ | Giá trị tùy chỉnh của thuộc tính sản phẩm |
| Chi tiết phân tích | Danh sách dòng con của chứng từ | Dòng phân tích |
| Chi tiết sản phẩm tuỳ chọn | Danh sách dòng con của chứng từ | Tùy chọn bán |
| Chi tiết mua hàng đã tạo | Danh sách dòng con của chứng từ | Chi tiết mua hàng |
| Điều chuyển tồn kho | Danh sách dòng con của chứng từ | Điều chuyển tồn kho |
| Mốc thời gian đã đạt | Danh sách dòng con của chứng từ | Mốc thời gian dự án |
| Bảng chấm công | Danh sách dòng con của chứng từ | Dòng phân tích |
| Các dòng IPC | Danh sách dòng con của chứng từ | Chi tiết hạng mục BOQ |
| Các báo cáo sản lượng khác | Danh sách dòng con của chứng từ | Báo cáo Sản Lượng |
| Amendment Lines | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-S-030 | Hệ thống sử dụng phương pháp gán hàm trực tiếp thay vì kế thừa chuẩn của Odoo. Việc gán hàm này không tuân thủ thứ tự kế thừa, có thể dẫn đến việc bỏ qua các logic nghiệp vụ từ các module khác. | Có thể gây lỗi logic nghiệp vụ hoặc làm mất dữ liệu khi tích hợp với các module khác. | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/sale_order_line.md#gán-thay-hàm-ở-cấp-module-monkey-patch) | Sửa thành sử dụng cơ chế kế thừa chuẩn của Odoo. |
| HT-S-031 | Hệ thống bỏ qua logic kiểm tra điều kiện của các tầng trước khi xác định dòng sản phẩm có chiết khấu, dẫn đến việc bỏ qua các ràng buộc nghiệp vụ của Odoo chuẩn. | Có thể gây ra sai lệch trong việc kiểm tra điều kiện sản hiện tại. | Cao | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/sale_order_line.md#chuỗi-hàm-và-ghi-đè) | Sửa hoặc thay bằng chức năng chuẩn Odoo 17. |
| HT-S-029 | Hệ thống thay thế hoàn toàn hàm phân bổ phân tích của Odoo bằng cách gán trực tiếp vào thuộc tính lớp. Việc này làm thay đổi hành vi chuẩn của Odoo và có thể gây xung đột nếu các module khác cũng can thiệp vào cùng hàm này. | Có thể gây lỗi hệ thống hoặc không dự báo được nếu các module khác cũng ghi đè hoặc kế thừa hàm này. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/sale_order_line.md#gán-thay-hàm-ở-cấp-module-monkey-patch) | Sửa thành kế thừa và ghi đè phương thức để đảm bảo tính tương thích với các module khác. |
| HT-S-038 | Hệ thống chưa hoàn thiện việc tính toán doanh thu định kỳ (MRR) dựa trên giá sau chiết khấu và chưa xử lý việc chuyển đổi chiết khấu khi nâng cấp gói đăng ký. | Người dùng có thể thấy sai lệch về doanh thu định kỳ nếu có chiết khấu hoặc khi thực hiện nâng cấp gói. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/sale_order_line.md#chuỗi-hàm-và-ghi-đè) | Sửa hoặc bổ sung logic tính toán dựa trên giá sau chiết khấu và xử lý việc chuyển đổi chiết khấu khi nâng cấp gói đăng ký. |
| HT-S-032 | Trường Nhà sản xuất sản phẩm không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc chọn Nhà sản xuất sản phẩm trên đơn hàng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/sale_order_line.md#trường) | Sửa để bổ sung trường này vào giao diện đơn hàng. |
| HT-S-033 | Trường Nhà sản xuất không xuất hiện trên bất kỳ giao diện nào. | Ảnh hưởng đến hiển thị và trải nghiệm người dùng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/sale_order_line.md#trường) | Sửa hoặc giữ nguyên tùy thuộc vào yêu cầu nghiệp vụ của khách hàng. |
| HT-S-034 | Trường Số tiền đã thanh toán không xuất hiện trên bất kỳ giao diện nào. | Người dùng không thể nhìn thấy hoặc kiểm tra số liệu thanh toán trực tiếp trên dòng hàng. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/sale_order_line.md#trường) | giữ nguyên |
| HT-S-035 | Trường Số tiền chưa thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể quan sát được số liệu này trên các màn hình hiện tại. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/sale_order_line.md#trường) | Sửa để hiển thị trường này trên giao diện phù hợp. |
| HT-S-036 | Hệ thống còn tồn tại các dòng chú thích TODO/FIXME và lệnh print trong mã nguồn của đơn hàng bán hàng. | Ảnh hưởng đến độ sạch của mã nguồn và có thể chứa các đoạn mã chưa hoàn thiện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/sale_order_line.md#chuỗi-hàm-và-ghi-đè) | Sửa để làm sạch mã nguồn. |
| HT-S-037 | Hệ thống còn tồn tại các dòng chú thích TODO/FIXME và lệnh print trong mã nguồn của đơn hàng bán hàng. | Không ảnh hưởng đến nghiệp vụ nhưng làm giảm độ sạch của mã nguồn. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/SCM/sale_order_line.md#chuỗi-hàm-và-ghi-đè) | Sửa để loại bỏ các dòng chú thư chú thích và lệnh print. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/SCM/sale_order_line.md](../../_tech/SCM/sale_order_line.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
