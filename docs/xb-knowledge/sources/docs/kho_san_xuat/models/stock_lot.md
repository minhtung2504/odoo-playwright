---
title: Lô/sê-ri
linh_vuc: Tồn kho & Sản xuất
loai: chung_tu
model: stock.lot
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Lô/sê-ri

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý và thiết lập dữ liệu lô và sê-ri sản phẩm
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Xem danh sách lô và sê-ri hiện có và thực hiện các hành động quản lý thông qua các nút chức năng
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Xem lịch sử bảo trì, Xem đơn mua hàng, Mở lệnh giao hàng, Xem số lượng tồn kho
- [Chặn chính](#quy-tắc-chặn): Thông báo trùng lặp khi lưu thay đổi Số lô/sê-ri, Sản phẩm, Công ty
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Lô/sê-ri: Bấm nút Mở lệnh giao hàng thì hệ thống làm gì?
Cách hỏi khác: Xem lệnh giao hàng từ phiếu chuyển kho
Hệ thống kiểm tra số lượng lệnh giao hàng liên quan. Nếu có duy nhất 1 lệnh giao hàng, hệ thống mở giao diện biểu mẫu của lệnh giao hàng đó. Nếu có nhiều hơn 1 lệnh giao hàng, hệ thống mở danh sách các lệnh giao hàng thuộc đơn hàng hiện tại. Xem mục Nút bấm và chức năng.

#### Lô/sê-ri: Tại sao không thể thay đổi sản phẩm khi đã có chuyển động kho?
Cách hỏi khác: Lỗi đổi sản phẩm liên kết
Hệ thống ngăn chặn để tránh gây ra sự không nhất quán trong tồn kho. Việc thay đổi sản phẩm liên kết với số sê-ri hoặc lô không được phép nếu một số chuyển động kho đã được tạo với số đó. Xem mục Sửa và xóa theo trạng thái.

#### Lô/sê-ri: Bấm nút Xem lịch sử bảo trì thì hệ thống làm gì?
Cách hỏi khác: Xem lịch sử bảo trì của lô
Hệ thống lấy danh sách các bản ghi liên quan đến lịch sử bảo trì và mở cửa sổ hiển thị danh sách các bản ghi này. Điều kiện thực hiện là Số lượng lịch sử bảo trì phải bằng 0. Xem mục Nút bấm và chức năng.

#### Lô/sê-ri: Bấm nút Xem đơn mua hàng thì hệ thống làm gì?
Cách hỏi khác: Xem đơn mua hàng liên quan
Hệ thống xác định danh sách các đơn mua hàng liên quan đến đơn hiện tại và mở giao diện đơn mua hàng với bộ lọc danh sách đơn mua hàng đã xác định. Hệ thống thiết lập chế độ chỉ cho phép xem, không cho phép tạo mới. Điều kiện thực hiện là Số đơn mua hàng là 0 hoặc không Hiển thị hoàn thành. Xem mục Nút bấm và chức năng.

#### Lô/sê-ri: Hệ thống tự động cấp số cho Lô/sê-ri như thế nào?
Cách hỏi khác: Cách lấy số định danh cho lô
Hệ thống tự động cấp số định danh cho Lô/sê-ri dựa trên cấu hình dãy số. Hệ thống xác định chính sách đánh số dựa trên cấu hình hệ thống để lấy số tiếp theo từ cấu hình sản phẩm hoặc chuỗi số định danh chung của hệ thống. Xem mục Tạo mới.

#### Số lô/sê-ri được tự động điền khi nào?
Cách hỏi khác: Khi nào hệ thống tự điền số lô/sê-ri?; Trường Số lô/sê-ri tự điền lúc nào?
Hệ thống điền Số lô/sê-ri mặc định tính lúc tạo mới và khi người dùng đổi Sản phẩm. Xem mục Giá trị tự động điền.

#### Lô/sê-ri: Trường Công ty được lấy từ đâu?
Cách hỏi khác: Công ty tự lấy từ đâu?; Trường Công ty có tự động điền không?
Trường Công ty mặc định tính lúc tạo mới và mặc định theo màn hình hoặc nút mở chứng từ. Xem mục Giá trị tự động điền.

#### Lô/sê-ri: Số đơn mua hàng có thể sửa bằng tay không?
Cách hỏi khác: Trường Đơn mua hàng có cho phép sửa không?
Không. Trường Đơn mua hàng không sửa tay vì hệ thống tự tính hoặc tự lấy. Xem mục Sửa và xóa theo trạng thái.

#### Lô/sê-ri: Ai có quyền thực hiện các thao tác trên lô hàng?
Cách hỏi khác: Quyền thực hiện thao tác trên lô hàng thuộc về ai?
Người dùng thuộc nhóm Người dùng kho có quyền Đọc, Ghi, Tạo và Xóa đối với lô hàng. Các quyền này được gộp từ các nhóm mà người dùng tham gia. Xem mục Phân quyền.

#### Lô/sê-ri: Số liệu trên báo cáo Lot/Serial Number (PDF) lấy từ đâu?
Cách hỏi khác: Nguồn dữ liệu của báo cáo Lot/Serial Number là gì?
Dữ liệu được lấy từ Lô/Số sê-ri. Xem mục Lot/Serial Number (PDF).

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Inventory ‣ Products ‣ Lots / Serial Numbers để quản lý và thiết lập dữ liệu.

Các danh mục cần khai báo trước khi sử dụng:
*   Sản phẩm
*   Đơn vị tính
*   Công ty
*   Đối tác giao hàng cuối cùng
*   Vị trí
*   Thiết bị

Hệ thống tự động cấp số cho chứng từ dựa trên cấu hình mặc định với độ dài 7 ký tự.

Không có tham số cần bật trước khi dùng.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Xem danh sách các lô và sê-ri hiện có.
2. Thực hiện các hành động quản lý lô/sê-ri thông qua các nút chức năng:
- Mở lệnh giao hàng: Thực hiện khi Số lệnh giao hàng là 0.
- Mở số lượng tồn kho: Thực hiện luôn.
- Xem báo cáo kho: Thực hiện luôn.
- Xem lịch sử bảo trì: Thực hiện khi Số lượng lịch sử bảo trì là 0.
- Xem đơn mua hàng: Thực hiện khi Số đơn mua hàng là 0 hoặc không Hiển thị hoàn thành.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới Lô/sê-ri

1. Chọn sản phẩm và công ty cần quản lý.
2. Nhập Số lô/sê-ri cho sản phẩm.
3. Hệ thống tự động cấp số định danh cho Lô/sê-ri dựa trên cấu hình dãy số.
4. Nhấn nút Số lệnh giao hàng là 0 để thực hiện các thao tác liên quan đến lệnh giao hàng.
5. Nhấn nút luôn để thực hiện các thao tác liên quan đến số lượng tồn kho.
6. Nhấn nút Số đơn mua hàng là 0 hoặc không Hiển thị hoàn thành để xem các đơn mua hàng liên quan.
7. Nhấn nút Số lượng lịch sử bảo trì là 0 để xem lịch sử bảo trì.
8. Nhấn nút Số báo cáo kho để xem báo cáo kho.

Kết quả: Hệ thống tạo mới bản ghi Lô/sê-ri với các thông tin bắt buộc gồm Số lô/sê-ri, Sản phẩm và Công ty.

> **Lưu ý:** Các nút chức năng như **Số lệnh giao hàng là 0**, **luôn**, **Số đơn mua hàng là 0 hoặc không Hiển thị hoàn thành**, **Số lượng lịch sử bảo trì là 0** và **Số báo cáo kho** xuất hiện dựa trên điều kiện hiển thị của hệ thống.

## Kịch bản minh họa

Hệ thống tự động tạo mới bản ghi Lô/sê-ri khi người dùng tạo mới. Hệ thống xác định chính sách đánh số dựa trên cấu hình hệ thống. Nếu chính sách là theo sản phẩm, hệ thống kiểm tra sản phẩm liên quan có cấu hình đánh số hay không. Nếu có cấu hình đánh số cho sản phẩm, hệ thống lấy số tiếp theo từ cấu hình của sản phẩm đó để gán vào trường Tên. Nếu chính sách là toàn cục, hệ thống lấy số tiếp theo từ chuỗi số định danh chung của hệ thống để gán vào trường Tên. Hệ thống thực hiện tạo mới bản ghi với tên đã được tự động tạo.

Số liệu minh họa:
- Sản phẩm: Máy in A
- Chính sách đánh số: Theo sản phẩm
- Số tiếp theo từ cấu hình sản phẩm: LS-001
- Tên: LS-001
- Trạng thái: chưa xác định [?]

Chứng từ được sinh:
- Bản ghi Lô/sê-ri mới với tên LS-001.

Bút toán Nợ/Có:
- Hệ thống ghi nhận bút toán theo trường cấu hình.

> **Lưu ý:** Hệ thống không cho phép hoàn tác sau khi tạo mới.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (19 trường); 2 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Số lô/sê-ri | Lot/Serial Number | Dùng để định danh số lô hoặc số sê-ri của sản phẩm. | Chuẩn bị ghi đè |
| Mã tham chiếu nội bộ | Internal Reference | Dùng để ghi nhận mã tham chiếu nội bộ. | Chuẩn Odoo |
| Sản phẩm | Product | Chọn sản phẩm hoặc biến thể sản phẩm. | Chuẩn Odoo |
| Đơn vị tính | Unit of Measure | Chọn đơn vị tính của sản phẩm. | Chuẩn Odoo |
| Số lượng hiện có | On Hand Quantity | Ghi nhận số lượng hiện có của sản phẩm. | Chuẩn Odoo |
| Mô tả | Description | Dùng để ghi chú hoặc mô tả thông tin. | Chuẩn Odoo |
| Hiển thị hoàn thành | Display Complete | Xác định trạng thái hiển thị hoàn thành. | Chuẩn Odoo |
| Công ty | Company | Chọn công ty quản lý. | Chuẩn Odoo |
| Số lệnh giao hàng | Delivery order count | Ghi nhận số lượng lệnh giao hàng. | Chuẩn Odoo |
| Đối tác giao hàng cuối cùng | Last Delivery Partner Id | Đối tác giao hàng cuối cùng được ghi nhận. | Chuẩn Odoo |
| Thuộc tính | Properties | - | Chuẩn Odoo |
| Vị trí | Location | Chọn vị trí lưu trữ sản phẩm. | Chuẩn Odoo |
| Thiết bị | Equipments | Danh sách thiết bị liên quan đến lô hàng này. | Tùy chỉnh Xboss |
| Thiết bị | Equipment | Chọn thiết bị để theo dõi di chuyển. | Tùy chỉnh Xboss |
| Bảo trì | Maintenances | - | Tùy chỉnh Xboss |
| Số lượng lịch sử bảo trì | Maintenance History Count | Ghi nhận số lượng lịch sử bảo trì. | Tùy chỉnh Xboss |
| Đơn mua hàng | Purchase Orders | - | Chuẩn Odoo |
| Số đơn mua hàng | Purchase order count | Ghi nhận số lượng đơn mua hàng. | Chuẩn Odoo |
| Invoice Description | Invoice Description | Dùng để mô tả nội dung hóa đơn. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Số lô/sê-ri | Người dùng nhập | mặc định tính lúc tạo mới [Code]; điền khi đổi Sản phẩm | Luôn bắt buộc | Luôn sửa được |
| Mã tham chiếu nội bộ | Người dùng nhập | - | - | Luôn sửa được |
| Sản phẩm | Người dùng nhập | - | Luôn bắt buộc | Khóa khi theo điều kiện trên màn hình hoặc luôn khóa trên một số màn hình |
| Đơn vị tính | Tự lấy | lấy từ Sản phẩm | - | Luôn sửa được |
| Số lượng hiện có | Tự tính | tự tính từ Quant | - | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Hiển thị hoàn thành | Tự tính | tự tính từ Số lô/sê-ri | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code]; mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Luôn sửa được |
| Số lệnh giao hàng | Tự tính | tự tính | - | Luôn sửa được |
| Đối tác giao hàng cuối cùng | Tự tính | tự tính | - | Luôn sửa được |
| Thuộc tính | Người dùng nhập | - | - | Luôn sửa được |
| Vị trí | Tự tính | tự tính từ Quant (có lưu) | - | Luôn sửa được |
| Thiết bị | Người dùng nhập | - | - | Luôn sửa được |
| Thiết bị | Tự tính | tự tính từ Thiết bị (có lưu) | - | Luôn sửa được |
| Bảo trì | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng lịch sử bảo trì | Tự tính | tự tính từ Bảo trì | - | Luôn sửa được |
| Đơn mua hàng | Tự tính | tự tính từ Số lô/sê-ri | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số đơn mua hàng | Tự tính | tự tính từ Số lô/sê-ri | - | Luôn sửa được |
| Invoice Description | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Số lô/sê-ri: mặc định tính lúc tạo mới [Code]; điền khi đổi Sản phẩm
- Công ty: mặc định tính lúc tạo mới [Code]; mặc định theo màn hình hoặc nút mở chứng từ

Khi chọn hoặc đổi trường trên form:
- Khi đổi Sản phẩm: hệ thống điền Số lô/sê-ri

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Vị trí, Thiết bị

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| action_lot_open_transfers | ẩn khi Số lệnh giao hàng là 0 | - | Chuẩn Odoo | có |
| action_lot_open_quants | luôn hiện | - | Chuẩn Odoo | có |
| %(action_stock_report)d | luôn hiện | - | - | có |
| action_view_maintenances_history | ẩn khi Số lượng lịch sử bảo trì là 0 | - | Tùy chỉnh Xboss | có |
| action_view_po | ẩn khi Số đơn mua hàng là 0 hoặc không Hiển thị hoàn thành | - | Chuẩn Odoo | có |

- Kích hoạt: nút Xem lịch sử bảo trì trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số lượng lịch sử bảo trì là 0
- Các bước xử lý:
  1. Hệ thống lấy danh sách các bản ghi liên quan đến lịch sử bảo trì.
  2. Hệ thống mở cửa sổ hiển thị danh sách các bản ghi này.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống xác định chính sách đánh số dựa trên cấu hình hệ thống.
  2. Nếu chính sách là theo sản phẩm (product), hệ thống kiểm tra sản phẩm liên quan có cấu hình đánh số hay không.
  3. Nếu có cấu hình đánh số cho sản phẩm, hệ thống lấy số tiếp theo từ cấu hình của sản phẩm đó để gán vào trường Tên.
  4. Nếu chính sách là toàn cục (global), hệ thống lấy số tiếp theo từ chuỗi số định danh chung của hệ thống để gán vào trường Tên.
  5. Hệ thống thực hiện tạo mới bản ghi với tên đã được tự động tạo.
- Dữ liệu tự lấy: Tên lấy từ cấu hình đánh số của sản phẩm hoặc chuỗi số hệ thống
- Kết quả: Tên được cập nhật giá trị mới; sinh Lô/sê-ri ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem đơn mua hàng trên Đơn mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số đơn mua hàng là 0 hoặc không Hiển thị hoàn thành
- Các bước xử lý:
  1. Hệ thống xác định danh sách các đơn mua hàng liên quan đến đơn hiện tại.
  2. Hệ thống mở giao diện đơn mua hàng với bộ lọc danh sách đơn mua hàng đã xác định.
  3. Hệ thống thiết lập chế độ chỉ cho phép xem, không cho phép tạo mới.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Mở lệnh giao hàng trên phiếu chuyển kho
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Số lệnh giao hàng là 0
- Các bước xử lý:
  1. Hệ thống kiểm tra số lượng lệnh giao hàng liên quan
  2. Nếu có duy nhất 1 lệnh giao hàng, hệ thống mở giao diện biểu mẫu của lệnh giao hàng đó
  3. Nếu có nhiều hơn 1 lệnh giao hàng, hệ thống mở danh sách các lệnh giao hàng thuộc đơn hàng hiện tại
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở giao diện xem lệnh giao hàng; không sinh chứng từ mới; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem số lượng tồn kho trên phiếu
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thiết lập ngữ cảnh tìm kiếm mặc định cho lô là ID của phiếu hiện tại
  2. Hệ thống kiểm tra quyền quản lý kho của người dùng
  3. Nếu người dùng có quyền quản lý kho, hệ thống thiết lập chế độ kiểm kê
  4. Hệ thống thực thi hành động xem số lượng tồn kho
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Số lô/sê-ri, Sản phẩm, Công ty | "The combination of serial number and product must be unique across a company. Following combination contains duplicates: " | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Sản phẩm | Khóa khi theo điều kiện trên màn hình hoặc luôn khóa trên một số màn hình [?] |
| Đơn mua hàng | Không sửa tay (tự tính hoặc tự lấy) |

Chi tiết điều kiện chỉnh sửa và xóa:

*   Sản phẩm: Khóa khi theo điều kiện trên màn hình hoặc luôn khóa trên một số màn hình [?].
*   Đơn mua hàng: Không sửa tay (tự tính hoặc tự lấy).
*   Xóa chứng từ: Chưa xác định [?].

Quy định về tính duy nhất:

Hệ thống kiểm tra sự kết hợp giữa số sê-ri và sản phẩm. Sự kết hợp này phải là duy nhất trong phạm vi một công ty. Nếu phát hiện sự kết hợp trùng lặp, hệ thống hiển thị thông báo: "The combination of serial number and product must be unique across a company. Following combination contains duplicates:".

Ràng buộc khi chỉnh sửa:

*   Công ty: Không được thay đổi công ty của bản ghi tại thời điểm này. Người dùng phải lưu trữ bản ghi cũ và tạo bản ghi mới.
*   Sản phẩm: Không được thay đổi sản phẩm liên kết với số sê-ri hoặc lô nếu một số chuyển động kho đã được tạo với số đó. Việc thay đổi này gây ra sự không nhất quán trong tồn kho.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Lot/Serial Number (PDF)
Mở tại: Danh sách Lô/Số sê-ri.
Người xem: Không có.
Tham số lọc: Không có.
Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ Lô/Số sê-ri.
Định dạng: PDF.
Khổ giấy: product.paperformat_label_sheet.
In nhiều bản ghi: Không có.
Ngôn ngữ in: Không có.
Lưu bản in thành tệp đính kèm: Không có.

### Lot/Serial Number (ZPL)
Mở tại: Danh sách Lô/Số sê-ri.
Người xem: Không có.
Tham số lọc: Không có.
Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu từ Lô/Số sê-ri.
Định dạng: Văn bản (qweb-text).
Khổ giấy: Không có.
In nhiều bản ghi: Không có.
Ngôn ngữ in: Không có.
Lưu bản in thành tệp đính kèm: Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng kho có quyền Đọc, Ghi, Tạo và Xóa đối với lô hàng. Quyền truy cập được gộp từ các nhóm mà người dùng tham gia; trong đó quy tắc toàn cục phải thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các nhóm.

Hệ thống hỗ trợ đa công ty với trường Công ty trên mẫu dữ liệu lô hàng và áp dụng quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng được thực thi vượt phân quyền để đảm bảo vận hành hệ thống.

Vai trò Người dùng kho có quyền thực hiện các thao tác trên lô hàng [?]. Các quy tắc lọc bản ghi cụ thể chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Quant | Danh sách dòng con của chứng từ | Quant |
| Thiết bị | Danh sách dòng con của chứng từ | Thiết bị bảo trì |
| Bảo trì | Danh sách dòng con của chứng từ | Yêu cầu Bảo trì |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KHO-008 | Hệ thống sử dụng quyền hệ thống để truy cập cấu hình chính sách tuần tự của lô hàng. | Việc sử dụng quyền hệ thống tại đây là cần thiết để đảm bảo quyền truy cập cấu hình hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_lot.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-KHO-009 | Trường Thiết bị liên quan không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_lot.md#trường) | Giữ nguyên. |
| HT-KHO-010 | Trường Thiết bị không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_lot.md#trường) | Giữ nguyên. |
| HT-KHO-011 | Trường Bảo trì được định nghĩa nhưng không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_lot.md#trường) | cần hỏi khách |
| HT-KHO-012 | Trường Mô tả hóa đơn không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/kho_san_xuat/stock_lot.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/kho_san_xuat/stock_lot.md](../../_tech/kho_san_xuat/stock_lot.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
