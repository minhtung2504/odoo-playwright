---
title: Kiểu giao nhận
linh_vuc: Tồn kho & Sản xuất
loai: chung_tu
model: stock.picking.type
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Kiểu giao nhận

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Kiểu giao nhận là loại hoạt động với các thông tin cấu hình cơ bản.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Xem danh sách kiểu giao nhận và thực hiện các hành động liên quan qua các nút chức năng.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Danh sách phiếu chuẩn bị giao và Lấy danh sách phiếu chuẩn bị sẵn
- [Chặn chính](#quy-tắc-chặn): Không cho phép thiết lập vị trí loại bỏ làm vị trí đích cho loại hoạt động sản xuất.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Kiểu giao nhận: Khi tạo mới loại hoạt động, hệ thống tự động điền những thông tin nào?
Cách hỏi khác: Các trường nào được điền mặc định khi tạo mới?; Hệ thống tự điền gì khi tạo mới?
Hệ thống tự điền các thông tin sau: Kiểu giao nhận mặc định là Phiếu nhập kho; Đang hoạt động mặc định là True; Tạo số lô/ sê-ri mới mặc định là True; Sử dụng số lô/sê-ri hiện có mặc định là True; Hiển thị hoạt động chi tiết mặc định là False; Điền trước hoạt động chi tiết mặc định là True; Phương thức dự trữ mặc định là Khi xác nhận; Định dạng nhãn sản phẩm để tự động in mặc định là 2 x 7 kèm giá; Định dạng nhãn lô để tự động in mặc định là 4 x 12 - Một trên mỗi số lô/sê-ri; Nhãn kiện hàng cần in mặc định là PDF; Công ty mặc định tính lúc tạo mới; Tạo đơn hàng tách kiện mặc định là Hỏi; Yêu cầu lý do trả hàng mặc định là False. Xem mục Giá trị tự động điền.

#### Kiểu giao nhận: Khi đổi trường Kiểu giao nhận, hệ thống tự động cập nhật những gì?
Cách hỏi khác: Đổi kiểu giao nhận thì hệ thống điền gì?; Khi thay đổi kiểu giao nhận có gì tự động?
Hệ thống tự điền các trường: Tạo số lô/ sê-ri mới, Sử dụng số lô/ sê-ri hiện có, Auto Create Lot. Xem mục Giá trị tự động điền.

#### Kiểu giao nhận: Bấm nút Lấy danh sách phiếu chuẩn bị sẵn thì hệ thống làm gì?
Cách hỏi khác: Nút Lấy danh sách phiếu chuẩn bị sẵn có tác dụng gì?; Nút này làm gì?
Hệ thống lấy hành động từ định danh XML `stock.action_picking_tree_ready`. Hệ thống thiết lập bộ lọc mặc định cho loại giao nhận và công ty hiện tại. Hệ thống cập nhật ngữ cảnh hành động. Nếu kho hàng có định danh giao hàng và định danh giao hàng trùng với ID của loại giao nhận, hệ thống cập nhật thuộc tính tạo mới là đúng. Xem mục Nút bấm và chức năng.

#### Kiểu giao nhận: Tại sao không thể chỉnh sửa trường Kiểu giao nhận và Kho hàng?
Cách hỏi khác: Tại sao không sửa được kiểu giao nhận?; Tại sao không sửa được kho hàng?
Các trường này bị khóa khi luôn khóa trên một số màn hình. Xem mục Sửa và xóa theo trạng thái.

#### Kiểu giao nhận: Khi lưu thay đổi Vị trí đích mặc định cho loại hoạt động sản xuất, hệ thống báo lỗi gì?
Cách hỏi khác: Lưu vị trí đích cho loại sản xuất bị báo lỗi gì?; Hệ thống báo gì khi lưu vị trí đích cho loại sản xuất?
Hệ thống báo: "You cannot set a scrap location as the destination location for a manufacturing type operation." Xem mục Quy tắc chặn.

#### Kiểu giao nhận: Khi thay đổi Kiểu giao nhận, hệ thống tự động cập nhật những gì?
Cách hỏi khác: Đổi kiểu giao nhận thì trường nào thay đổi?; Thay đổi kiểu giao nhận có tự điền gì không?
Khi đổi Kiểu giao nhận, hệ thống tự điền các trường: Tạo số lô/sê-ri mới, Sử dụng số lô/sê-ri hiện có, Auto Create Lot. Xem mục Giá trị tự động điền.

#### Kiểu giao nhận: Trường nào không thể chỉnh sửa sau khi đã tạo?
Cách hỏi khác: Có trường nào bị khóa không?; Những trường nào không cho sửa?
Trường Kiểu giao nhận và Kho hàng không thể sửa vì bị khóa khi luôn khóa trên một số màn hình. Xem mục Sửa và xóa theo trạng thái.

#### Kiểu giao nhận: Ai có quyền Xem loại phiếu kho?
Cách hỏi khác: Ai được xem loại phiếu kho?; Quyền xem loại phiếu kho của ai?
Vai trò Quản trị kho, Người dùng dự án, Người dùng kho và Người dùng cơ bản đều có quyền Xem loại phiếu kho. Các quyền khác chưa xác định [?]. Xem mục Phân quyền.

#### Kiểu giao nhận: Hệ thống có tạo chứng từ nào khác khi tạo Kiểu giao nhận không?
Cách hỏi khác: Tạo kiểu giao nhận có liên quan đến phân hệ nào?; Có tạo chứng từ khác không?
Khi tạo Kiểu giao nhận, hệ thống thực hiện tạo chứng từ khác dựa trên cấu hình của Số thứ tự. Chưa xác định [?] loại chứng từ nào được tạo, trạng thái nào của chứng từ được tạo và các bút toán liên quan đến kế toán, kho, dự án hay lương. Xem mục Liên kết phân hệ khác.

#### Kiểu giao nhận: Dữ liệu trên báo cáo Operation type (PDF) lấy từ đâu?
Cách hỏi khác: Nguồn dữ liệu báo cáo PDF là gì?; Báo cáo PDF lấy dữ liệu từ đâu?
Nguồn dữ liệu của báo cáo là Loại giao nhận. Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Inventory ‣ Configuration ‣ Warehouse Management ‣ Operations Types.

Các danh mục cần khai báo trước:
- Trình tự mã tham chiếu
- Vị trí nguồn mặc định
- Vị trí đích mặc định
- Vị trí trả hàng mặc định
- Loại hoạt động trả hàng
- Kho hàng
- Công ty
- Cơ quan hải quan
- Mẫu phiếu nhập
- Mẫu phiếu xuất
- Dự án

Cách cấp số chứng từ: không có.

## Quy trình

Kiểu giao nhận không có trường trạng thái.

Các bước chính của chức năng:
1. Xem danh sách kiểu giao nhận.
2. Thực hiện các hành động liên quan đến kiểu giao nhận thông qua các nút chức năng trên giao diện.

Các nút chức năng:
- Xem danh sách đơn hàng: Luôn hiển thị.
- Xem danh sách đơn hàng đã sẵn sàng: Luôn hiển thị.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Operations Types.
2. Chọn nút Overview.
3. Nhập các thông tin bắt buộc:
   - Loại hoạt động
   - Tiền tố trình tự
   - Kiểu giao nhận
   - Phương thức dự trữ
   - Công ty
   - Tạo đơn hàng tách kiện
4. Hệ thống hiển thị danh sách các loại hoạt động.

Kết quả: Tạo mới thành công loại hoạt động với các thông tin cấu hình cơ bản.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản lấy danh sách phiếu chuẩn bị sẵn

Người dùng thực hiện các bước sau để xem danh sách phiếu chuẩn bị sẵn cho một Kiểu giao nhận:

1. Truy cập danh sách Kiểu giao nhận.
2. Chọn một Kiểu giao nhận cụ thể.
3. Nhấn nút Lấy danh sách phiếu chuẩn bị sẵn.
4. Hệ thống hiển thị danh sách phiếu chuẩn bị sẵn dựa trên bộ lọc mặc định cho loại giao nhận và công ty hiện tại.

Lưu ý: Nếu kho hàng có định danh giao hàng và định danh giao hàng trùng với ID của loại giao nhận, hệ thống cập nhật thuộc tính tạo mới là đúng.

Thông tin hệ thống:
- Chứng từ được sinh: chưa xác định [?]
- Bút toán: chưa xác định [?]
- Trạng thái: chưa xác định [?]

### Kịch bản xem danh sách phiếu chuẩn bị giao

Người dùng thực hiện các bước sau để xem danh sách phiếu chuẩn bị giao:

1. Truy cập danh sách Kiểu giao nhận.
2. Chọn một Kiểu giao nhận cụ thể.
3. Nhấn nút Danh sách phiếu chuẩn bị giao.
4. Hệ thống mở cửa sổ hiển thị danh sách phiếu chuẩn bị giao dưới dạng thẻ (Kanban).

Thông tin hệ thống:
- Chứng từ được sinh: chưa xác định [?]
- Bút toán: chưa xác định [?]
- Trạng thái: chưa xác định [?]

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (54 trường); 6 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Loại hoạt động | Operation Type | - | Chuẩn Odoo |
| Màu sắc | Color | - | Chuẩn Odoo |
| Trình tự | Sequence | Used to order the 'All Operations' kanban view | Chuẩn Odoo |
| Trình tự mã tham chiếu | Reference Sequence | - | Chuẩn Odoo |
| Tiền tố trình tự | Sequence Prefix | - | Chuẩn Odoo |
| Vị trí nguồn mặc định | Default Source Location | This is the default source location when you create a picking manually with this operation type. It is possible however to change it or that the routes put another location. If it is empty, it will check for the supplier location on the partner. | Chuẩn Odoo |
| Vị trí đích mặc định | Default Destination Location | This is the default destination location when you create a picking manually with this operation type. It is possible however to change it or that the routes put another location. If it is empty, it will check for the customer location on the partner. | Chuẩn Odoo |
| Vị trí trả hàng mặc định | Default returns location | This is the default location for returns created from a picking with this operation type. | Chuẩn Odoo |
| Kiểu giao nhận | Type of Operation | - | Chuẩn bị ghi đè |
| Loại hoạt động trả hàng | Operation Type for Returns | - | Chuẩn Odoo |
| Dịch chuyển toàn bộ kiện hàng | Move Entire Packages | If ticked, you will be able to select entire packages to move | Chuẩn Odoo |
| Kho hàng | Warehouse | - | Chuẩn Odoo |
| Đang hoạt động | Active | - | Chuẩn Odoo |
| Tạo số lô/ sê-ri mới | Create New Lots/Serial Numbers | If this is checked only, it will suppose you want to create new Lots/Serial Numbers, so you can provide them in a text field. | Chuẩn Odoo |
| Sử dụng số lô/sê-ri hiện có | Use Existing Lots/Serial Numbers | If this is checked, you will be able to choose the Lots/Serial Numbers. You can also decide to not put lots in this operation type.  This means it will create stock with no lot or not put a restriction on the lot taken. | Chuẩn Odoo |
| Phương thức dự trữ | Reservation Method | How products in transfers of this operation type should be reserved. | Chuẩn Odoo |
| Ngày | Days | Maximum number of days before scheduled date that products should be reserved. | Chuẩn Odoo |
| Ngày đã gắn sao | Days when starred | Maximum number of days before scheduled date that priority picking products should be reserved. | Chuẩn Odoo |
| Hiển thị báo cáo nhập kho khi xác nhận | Show Reception Report at Validation | If this checkbox is ticked, Odoo will automatically show the reception report (if there are moves to allocate to) when validating. | Chuẩn Odoo |
| Tự động in phiếu giao hàng | Auto Print Delivery Slip | If this checkbox is ticked, Odoo will automatically print the delivery slip of a picking when it is validated. | Chuẩn Odoo |
| Tự động in phiếu trả hàng | Auto Print Return Slip | If this checkbox is ticked, Odoo will automatically print the return slip of a picking when it is validated. | Chuẩn Odoo |
| Tự động in nhãn sản phẩm | Auto Print Product Labels | If this checkbox is ticked, Odoo will automatically print the product labels of a picking when it is validated. | Chuẩn Odoo |
| Định dạng nhãn sản phẩm để tự động in | Product Label Format to auto-print | - | Chuẩn Odoo |
| Tự động in nhãn số lô/sê-ri | Auto Print Lot/SN Labels | If this checkbox is ticked, Odoo will automatically print the lot/SN labels of a picking when it is validated. | Chuẩn Odoo |
| Định dạng nhãn lô để tự động in | Lot Label Format to auto-print | - | Chuẩn Odoo |
| Tự động in báo cáo nhập kho | Auto Print Reception Report | If this checkbox is ticked, Odoo will automatically print the reception report of a picking when it is validated and has assigned moves. | Chuẩn Odoo |
| Tự động in nhãn báo cáo nhập kho | Auto Print Reception Report Labels | If this checkbox is ticked, Odoo will automatically print the reception report labels of a picking when it is validated. | Chuẩn Odoo |
| Tự động in kiện hàng | Auto Print Packages | If this checkbox is ticked, Odoo will automatically print the packages and their contents of a picking when it is validated. | Chuẩn Odoo |
| Tự động in nhãn kiện hàng | Auto Print Package Label | If this checkbox is ticked, Odoo will automatically print the package label when "Put in Pack" button is used. | Chuẩn Odoo |
| Nhãn kiện hàng cần in | Package Label to Print | - | Chuẩn Odoo |
| Số phiếu xuất kho nháp | Count Picking Draft | - | Chuẩn Odoo |
| Số phiếu xuất kho sẵn sàng | Count Picking Ready | - | Chuẩn Odoo |
| Số phiếu xuất kho đang chờ | Count Picking Waiting | - | Chuẩn Odoo |
| Số phiếu xuất kho trễ | Count Picking Late | - | Chuẩn Odoo |
| Số phiếu xuất kho trong đơn hàng tách kiện | Count Picking Backorders | - | Chuẩn Odoo |
| Ẩn phương thức dự trữ | Hide Reservation Method | - | Chuẩn Odoo |
| Công ty | Company | - | Chuẩn Odoo |
| Tạo đơn hàng tách kiện | Create Backorder | When validating a transfer:  * Ask: users are asked to choose if they want to make a backorder for remaining products  * Always: a backorder is automatically created for the remaining products  * Never: remaining products are cancelled | Chuẩn Odoo |
| Hiển thị kiểu lấy hàng | Show Picking Type | - | Chuẩn Odoo |
| Auto Create Lot | Auto Create Lot | - | Tùy chỉnh Xboss |
| Yêu cầu lý do trả hàng | Return Reason Required | Bắt buộc nhập lý do khi trả hàng. | Tùy chỉnh Xboss |
| Có thể tạo thiết bị | Can create equipment | - | Tùy chỉnh Xboss |
| Manual Inventory Sequence | Manual Inventory Sequence | - | Tùy chỉnh Xboss |
| Xuất nhập khẩu | Foreign Trade | Xác định loại giao nhận dành cho xuất nhập khẩu. | Tùy chỉnh Xboss |
| Kiểu thông quan hải quan | Customs Clearance Type | - | Tùy chỉnh Xboss |
| Là một địa điểm thông quan | Is Clearance Location | - | Tùy chỉnh Xboss |
| Cơ quan hải quan | Customs Authority | Chọn cơ quan hải quan mặc định cho tờ khai. | Tùy chỉnh Xboss |
| Mẫu in khác | Template Reports | - | Tùy chỉnh Xboss |
| Mẫu phiếu nhập | Template for Picking | - | Tùy chỉnh Xboss |
| Mẫu phiếu xuất | Template for Delivery | - | Tùy chỉnh Xboss |
| Two Step Transfer Use | Two Step Transfer Use | - | Tùy chỉnh Xboss |
| Auto Second Transfer | Auto Second Transfer | Tự động tạo phiếu chuyển kho lần hai khi xác nhận phiếu đầu. | Tùy chỉnh Xboss |
| Dự án | Project | - | Tùy chỉnh Xboss |
| Dự án | Project | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Loại hoạt động | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Màu sắc | Người dùng nhập | - | - | Luôn sửa được |
| Trình tự | Người dùng nhập | - | - | Luôn sửa được |
| Trình tự mã tham chiếu | Người dùng nhập | gán thêm khi lưu mới | - | Luôn sửa được |
| Tiền tố trình tự | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Vị trí nguồn mặc định | Tự tính | tự tính từ Kiểu giao nhận (có lưu) | Khi Kiểu giao nhận thuộc (Lệnh chuyển hàng nội bộ, Giao hàng) | Luôn sửa được |
| Vị trí đích mặc định | Tự tính | tự tính từ Kiểu giao nhận (có lưu) | Khi Kiểu giao nhận thuộc (Lệnh chuyển hàng nội bộ, Phiếu nhập kho) | Luôn sửa được |
| Vị trí trả hàng mặc định | Người dùng nhập | - | - | Luôn sửa được |
| Kiểu giao nhận | Người dùng nhập | mặc định Phiếu nhập kho | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Loại hoạt động trả hàng | Người dùng nhập | - | - | Luôn sửa được |
| Dịch chuyển toàn bộ kiện hàng | Người dùng nhập | - | - | Luôn sửa được |
| Kho hàng | Tự tính | tự tính từ Công ty (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Tạo số lô/ sê-ri mới | Tự tính | mặc định True; điền khi đổi Kiểu giao nhận; tự tính từ Kiểu giao nhận (có lưu) | - | Luôn sửa được |
| Sử dụng số lô/sê-ri hiện có | Tự tính | mặc định True; điền khi đổi Kiểu giao nhận; tự tính từ Kiểu giao nhận (có lưu) | - | Luôn sửa được |
| Phương thức dự trữ | Người dùng nhập | mặc định Khi xác nhận | Luôn bắt buộc | Luôn sửa được |
| Ngày | Người dùng nhập | - | - | Luôn sửa được |
| Ngày đã gắn sao | Người dùng nhập | - | - | Luôn sửa được |
| Hiển thị báo cáo nhập kho khi xác nhận | Người dùng nhập | - | - | Luôn sửa được |
| Tự động in phiếu giao hàng | Người dùng nhập | - | - | Luôn sửa được |
| Tự động in phiếu trả hàng | Người dùng nhập | - | - | Luôn sửa được |
| Tự động in nhãn sản phẩm | Người dùng nhập | - | - | Luôn sửa được |
| Định dạng nhãn sản phẩm để tự động in | Người dùng nhập | mặc định 2 x 7 kèm giá | - | Luôn sửa được |
| Tự động in nhãn số lô/sê-ri | Người dùng nhập | - | - | Luôn sửa được |
| Định dạng nhãn lô để tự động in | Người dùng nhập | mặc định 4 x 12 - Một trên mỗi số lô/sê-ri | - | Luôn sửa được |
| Tự động in báo cáo nhập kho | Người dùng nhập | - | - | Luôn sửa được |
| Tự động in nhãn báo cáo nhập kho | Người dùng nhập | - | - | Luôn sửa được |
| Tự động in kiện hàng | Người dùng nhập | - | - | Luôn sửa được |
| Tự động in nhãn kiện hàng | Người dùng nhập | - | - | Luôn sửa được |
| Nhãn kiện hàng cần in | Người dùng nhập | mặc định PDF | - | Luôn sửa được |
| Số phiếu xuất kho nháp | Tự tính | tự tính | - | Luôn sửa được |
| Số phiếu xuất kho sẵn sàng | Tự tính | tự tính | - | Luôn sửa được |
| Số phiếu xuất kho đang chờ | Tự tính | tự tính | - | Luôn sửa được |
| Số phiếu xuất kho trễ | Tự tính | tự tính | - | Luôn sửa được |
| Số phiếu xuất kho trong đơn hàng tách kiện | Tự tính | tự tính | - | Luôn sửa được |
| Ẩn phương thức dự trữ | Tự tính | tự tính từ Kiểu giao nhận | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Tạo đơn hàng tách kiện | Người dùng nhập | mặc định Hỏi | Luôn bắt buộc | Luôn sửa được |
| Hiển thị kiểu lấy hàng | Tự tính | tự tính từ Kiểu giao nhận, Kiểu giao nhận | - | Luôn sửa được |
| Auto Create Lot | Người dùng nhập | điền khi đổi Kiểu giao nhận | - | Luôn sửa được |
| Yêu cầu lý do trả hàng | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Có thể tạo thiết bị | Người dùng nhập | - | - | Luôn sửa được |
| Manual Inventory Sequence | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Xuất nhập khẩu | Tự tính | tự tính từ Kiểu giao nhận (có lưu) | - | Luôn sửa được |
| Kiểu thông quan hải quan | Người dùng nhập | - | Khi Là một địa điểm thông quan | Luôn sửa được |
| Là một địa điểm thông quan | Tự lấy | lấy từ Vị trí đích mặc định | - | Luôn sửa được |
| Cơ quan hải quan | Tự tính | tự tính từ Kiểu thông quan hải quan (có lưu) | Khi Là một địa điểm thông quan | Luôn sửa được |
| Mẫu in khác | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu phiếu nhập | Người dùng nhập | - | - | Luôn sửa được |
| Mẫu phiếu xuất | Người dùng nhập | - | - | Luôn sửa được |
| Two Step Transfer Use | Người dùng nhập | - | - | Luôn sửa được |
| Auto Second Transfer | Người dùng nhập | - | - | Luôn sửa được |
| Dự án | Người dùng nhập | - | - | Luôn sửa được |
| Dự án | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Kiểu giao nhận:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Phiếu nhập kho | Nhập hàng vào kho |
| Giao hàng | Xuất hàng cho khách hàng |
| Lệnh chuyển hàng nội bộ | Chuyển hàng giữa các kho |
| Phân bổ tài sản | Phân bổ tài sản cho các bộ phận |

Giá trị của Phương thức dự trữ:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Khi xác nhận | Dự trữ hàng hóa khi xác nhận đơn hàng |
| Thủ công | Thần công dự trữ hàng hóa |
| Trước ngày đã lên lịch | Dập dự trữ hàng hóa trước ngày đã lên lịch |

Giá trị của Định dạng nhãn sản phẩm để tự động in:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Dymo | Đập định dạng nhãn sản phẩm Dymo |
| 2 x 7 kèm giá | - |
| 4 x 7 kèm giá | - |
| 4 x 12 | Đọn định dạng nhãn sản phẩm 4 x 12 |
| 4 x 12 kèm giá | Đọn định dạng nh12 kèm giá |
| Nhãn ZPL | Đọn định dạng nhãn sản phẩm Nhãn ZPL |
| Nhãn ZPL có giá | Đọn định dạng nhãn sản phẩm Nhãn ZPL có giá |

Giá trị của Định dạng nhãn lô để tự động in:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| 4 x 12 - Một trên mỗi số lô/sê-ri | Đập định dạng nhãn lô 4 x 12 - Một trên mỗi số lô/sê-ri |
| 4 x 12 - Một trên mỗi đơn vị | Đọn định dạng nhãn lô 4 x 12 - Một trên mỗi đơn vị |
| Nhãn ZPL - Một trên mỗi số lô/sê-ri | Đọn định dạng nhãn lô Nhãn ZPL - Một trên mỗi số lô/sê-ri |
| Nhãn ZPL - Một trên mỗi đơn vị | - |

Giá trị của Nhãn kiện hàng cần in:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| PDF | In nhãn kiện hàng định dạng PDF |
| ZPL | In nhãn kiện hàng định dạng ZPL |

Giá trị của Tạo đơn hàng tách kiện:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Hỏi | Hỏi trước khi tạo đơn hàng tách kiện |
| Luôn luôn | Luôn luôn tạo đơn hàng tách kiện |
| Không bao giờ | Không bao giờ tạo đơn hàng tách kiện |

Giá trị của Kiểu thông quan hải quan:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nhập khẩu | Nhập khẩu |
| Xuất khẩu | - |

Giá trị của Two Step Transfer Use:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Reception | Nhận hàng |
| Delivery | Giao hàng |

## Giá trị tự động điền

Lúc tạo mới:
- Kiểu giao nhận: mặc định Phiếu nhập kho
- Đang hoạt động: mặc định True
- Tạo số lô/ sê-ri mới: mặc định True; điền khi đổi Kiểu giao nhận; tự tính từ Kiểu giao nhận (có lưu)
- Sử dụng số lô/sê-ri hiện có: mặc định True; điền khi đổi Kiểu giao nhận; tự tính từ Kiểu giao nhận (có lưu)
- Hiển thị hoạt động chi tiết: mặc định False
- Điền trước hoạt động chi tiết: mặc định True; tự tính từ Kiểu giao nhận (có lưu)
- Phương thức dự trữ: mặc định Khi xác nhận
- Định dạng nhãn sản phẩm để tự động in: mặc định 2 x 7 kèm giá
- Định dạng nhãn lô để tự động in: mặc định 4 x 12 - Một trên mỗi số lô/sê-ri
- Nhãn kiện hàng cần in: mặc định PDF
- Công ty: mặc định tính lúc tạo mới [Code]
- Tạo đơn hàng tách kiện: mặc định Hỏi
- Yêu cầu lý do trả hàng: mặc định False

Khi chọn hoặc đổi trường trên form:
- Khi đổi Kiểu giao nhận: hệ thống điền Tạo số lô/ sê-ri mới, Sử dụng số lô/sê-ri hiện có, Auto Create Lot

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tạo số lô/ sê-ri mới, Sử dụng số lô/sê-ri hiện có, Điền trước hoạt động chi tiết, Trình tự mã tham chiếu (gán thêm khi lưu mới), Vị trí nguồn mặc định, Vị trí đích mặc định, Kho hàng, In mã vạch, Xuất nhập khẩu, Cơ quan hải quan

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| get_action_picking_tree_ready | luôn hiện | - | Chuẩn Odoo | có |
| get_action_ready_picking_tree | luôn hiện | - | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Danh sách phiếu chuẩn bị giao trên Kiểu giao nhận
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị danh sách phiếu chuẩn bị giao dưới dạng thẻ (Kanban)
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Lấy danh sách phiếu chuẩn bị sẵn trên Kiểu giao nhận
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy hành động từ định danh XML `stock.action_picking_tree_ready`
  2. Hệ thống thiết lập bộ lọc mặc định cho loại giao nhận và công ty hiện tại
  3. Hệ thống cập nhật ngữ cảnh hành động
  4. Nếu kho hàng có định danh giao hàng và định danh giao hàng trùng với ID của loại giao nhận, hệ thống cập nhật thuộc tính tạo mới là đúng
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: hiển thị danh sách phiếu chuẩn bị sẵn; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Vị trí đích mặc định | "You cannot set a scrap location as the destination location for a manufacturing type operation." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Kiểu giao nhận | Khóa khi luôn khóa trên một số màn hình | Không thể sửa |
| Kho hàng | Khóa khi luôn khóa trên một số màn hình | Không thể sửa |

Chi tiết điều kiện:
- Thêm mới: Chưa xác định [?].
- Xóa: Chưa xác định [?].
- Xóa chứng từ: Chưa xác định [?].

> **Lưu ý:** Hệ thống không cho phép thiết lập vị trí loại bỏ làm vị trí đích cho loại hoạt động sản xuất.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi tạo Kiểu giao nhận, hệ thống thực hiện tạo chứng từ khác dựa trên cấu hình của Số thứ tự.

Chưa xác định [?] loại chứng từ nào được tạo, trạng thái nào của chứng từ được tạo và các bút toán liên quan đến kế toán, kho, dự án hay lương.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Operation type (PDF)
Người dùng mở báo cáo từ danh sách Loại giao nhận.
Quyền xem: chưa xác định [?].
Tham số lọc: chưa xác định [?].
Nguồn dữ liệu: Loại giao nhận.
Điều kiện chọn dòng: chưa xác định [?].
Định dạng: PDF.
Khổ giấy: sản phẩm mẫu nhãn tờ (product.paperformat_label_sheet).
In nhiều bản ghi: chưa xác định [?].
Ngôn ngữ in: chưa xác định [?].
Lưu bản in thành tệp đính kèm: chưa xác định [?].

### Operation type (ZPL)
Người dùng mở báo cáo từ danh sách Loại giao nhận.
Quyền xem: chưa xác định [?].
Tham số lọc: chưa xác định [?].
Nguồn dữ liệu: Loại giao nhận.
Điều kiện chọn dòng: chưa xác định [?].
Định dạng: văn bản (qweb-text).
Khổ giấy: không có.
In nhiều bản ghi: chưa xác định [?].
Ngôn ngữ in: chưa xác định [?].
Lưu bản in thành tệp đính kèm: chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| User | có | - | - | - |
| Administrator | có | có | có | có |
| User | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì mẫu dữ liệu có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống cho phép thực hiện các hành động vượt phân quyền đối với chức năng Tạo và Cập nhật.

Vai trò Quản trị kho có quyền Xem, Tạo, Chỉnh sửa và Xóa loại phiếu kho. Vai trò Người dùng dự án có quyền Xem loại phiếu kho. Vai trò Người dùng kho có quyền Xem loại phiếu kho. Vai trò Người dùng cơ bản có quyền Xem loại phiếu kho. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KHO-013 | Trường Dự án không xuất hiện trên giao diện người dùng vì trường này chỉ được định nghĩa trong mã nguồn. | Việc thiếu trường trên giao diện không ảnh hưởng đến tính năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_picking_type.md#trường) | Giữ nguyên vì trường này vẫn được sử dụng trong logic xử lý nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/kho_san_xuat/stock_picking_type.md](../../_tech/kho_san_xuat/stock_picking_type.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
