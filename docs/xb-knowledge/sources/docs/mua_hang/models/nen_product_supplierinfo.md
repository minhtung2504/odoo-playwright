---
title: Bảng giá nhà cung cấp
linh_vuc: Tồn kho & Sản xuất
loai: chung_tu
model: product.supplierinfo
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Bảng giá nhà cung cấp

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Bảng giá nhà cung cấp
- [Ai thao tác](#phân-quyền): Administrator
- [Quy trình](#quy-trình): Tạo mới, chỉnh sửa, cập nhật và khóa hoặc mở khóa bảng giá nhà cung cấp
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Unlock, Lock, Lưu thay đổi, Tạo mới
- [Chặn chính](#quy-tắc-chặn): Không được xóa bảng giá nhà cung cấp khi ở trạng thái khóa
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Cách mở khóa bảng giá nhà cung cấp; Làm sao để mở khóa?
Cách hỏi khác: -
Chọn chứng từ có Trạng thái là confirmed và nhấn nút Unlock. Hệ thống thực hiện mở khóa chứng từ.
Xem mục Mở khóa chứng từ.

#### Bảng giá nhà cung cấp: Tại sao không thể lưu thay đổi trên bảng giá đang bị khóa?
Cách hỏi khác: Lỗi không lưu được bảng giá bị khóa; Tại sao không lưu được?
Hệ thống chỉ cho phép nhóm quản lý mua hàng chỉnh sửa bảng giá khi ở trạng thái bị khóa. Nếu người dùng không thuộc nhóm này, hệ thống báo lỗi "Only Purchase Manager can edit locked vendor pricelist".
Xem mục Lưu thay đổi.

#### Bảng giá nhà cung cấp: Tại sao hệ thống không cho tạo mới bảng giá khi đã có bản ghi bị khóa?
Cách hỏi khác: Lỗi tạo mới bảng giá bị khóa; Tại sao không tạo được?
Hệ thống kiểm tra nếu tồn tại Bảng giá nhà cung cấp đang ở trạng thái Đã khóa cho cùng sản phẩm và nhà cung cấp. Nếu tồn tại, hệ thống báo lỗi "Creating a new vendor pricelist for product '[Tên sản phẩm]' from the vendor '[Tên nhà cung cấp]' is forbidden while such an existing record is locked...".
Xem mục Lưu thay đổi.

#### Bảng giá nhà cung cấp: Nút Unlock có tác dụng gì?
Cách hỏi khác: Nút Unlock làm gì?; Chức năng nút Unlock
Nút này cập nhật trạng thái thành confirmed. Điều kiện trước khi bấm là trạng thái phải là confirmed.
Xem mục nút bấm và chức năng.

#### Bảng giá nhà cung cấp: Nút Lock có tác dụng gì?
Cách hỏi khác: Nút Lock làm gì?; Chức năng nút Lock
Nút này cập nhật trạng thái của Bảng giá nhà cung cấp thành locked. Điều kiện trước khi bấm là trạng thái phải là locked.
Xem mục nút bấm và chức năng.

#### Bảng giá nhà cung cấp: Tại sao không thể xóa bảng giá đang bị khóa?
Cách hỏi khác: Lỗi xóa bảng giá bị khóa; Tại sao không xóa được?
Hệ thống báo "You are not allowed to delete a pricelist which is in locked state. Here are some information for the pricelist that cannot be deleted: Vendor: %s Product: %s ". Cách xử lý chưa xác định [?].
Xem mục Quy tắc chặn.

#### Bảng giá nhà cung cấp: hệ thống tự động điền những trường nào khi tạo mới?
Cách hỏi khác: tự động điền khi tạo mới; các trường mặc định
Hệ thống tự điền các trường sau: Trình tự mặc định là 1, Số lượng mặc định là 0.0, Giá mặc định là 0.0, Công ty và Tiền tệ được tính lúc tạo mới, Biến thể sản phẩm mặc định là sản phẩm mặc định, Thời gian giao hàng mặc định là 1, Có thể Sửa Giá được tính từ Uid và Trạng thái mặc định là confirmed.
Xem mục Giá trị tự động điền.

#### Bảng giá nhà cung cấp: khi đổi nhà cung cấp hệ thống tự điền gì?
Cách hỏi khác: đổi nhà cung cấp tự điền gì; đổi nhà cung cấp thì gì tự nhảy
Hệ thống tự điền Tiền tệ khi người dùng đổi Nhà cung cấp.
Xem mục Giá trị tự động điền.

#### Bảng giá nhà cung cấp: khi đổi mẫu sản phẩm hệ thống tự điền gì?
Cách hỏi khác: đổi mẫu sản phẩm tự điền gì; đổi mẫu sản phẩm thì gì tự nhảy
Hệ thống tự điền Biến thể sản phẩm khi người dùng đổi Mẫu sản phẩm.
Xem mục Giá trị tự động điền.

#### Bảng giá nhà cung cấp: làm thế nào để khóa hoặc mở khóa bảng giá?
Cách hỏi khác: cách khóa bảng giá; cách mở khóa
Người dùng chọn chứng từ có trạng thái tương ứng và nhấn nút Lock hoặc Unlock. Cụ thể, nút Lock dùng cho chứng từ có trạng thái locked và nút Unlock dùng cho chứng từ có trạng thái confirmed.
Xem mục Khóa chứng từ và Mở khóa chứng từ.

#### Bảng giá nhà cung cấp: hệ thống báo lỗi gì khi tạo mới khi có bản ghi bị khóa?
Cách hỏi khác: lỗi khi tạo mới bản ghi bị khóa; báo lỗi gì khi tạo mới
Hệ thống báo lỗi: "Creating a new vendor pricelist for product '[Tên sản phẩm]' from the vendor '[Tên nhà cung cấp]' is forbidden while such an existing record is locked. Please contact your Purchase Manager to ask him to unlock all records corresponding to the product and the vendor before you can create a new one. Or just ask him to do the job for you!".
Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Mua hàng ‣ Cấu hình ‣ Bảng giá nhà cung cấp.

Các danh mục cần khai báo trước bao gồm:
* Nhà cung cấp
* Đơn vị tính
* Công ty
* Tiền tệ
* Biến thể sản phẩm
* Mẫu sản phẩm

Hệ thống không có tham số cần bật trước khi sử dụng.
Hệ thống không có quy tắc cấp số chứng từ tự động.

## Quy trình

Bảng giá nhà cung cấp không có trường trạng thái.

### Quy trình thực hiện
Các bước chính của chức năng:
1. Tạo mới Bảng giá nhà cung cấp.
2. Thực hiện các thao tác chỉnh sửa hoặc cập nhật thông tin trên Bảng giá nhà cung cấp.
3. Khóa hoặc Mở khóa Bảng giá nhà cung cấp dựa trên quyền hạn của người dùng.

### Chuyển đổi trạng thái
| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| locked | - | Lock | Administrator | - |
| confirmed | - | Unlock | Administrator | - |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn Nhà cung cấp.
2. Nhập Số lượng.
3. Nhập Giá.
4. Chọn Tiền tệ.
5. Nhập Thời gian giao hàng.
6. Hệ thống yêu cầu nhập các trường bắt buộc: Nhà cung cấp, Số lượng, Giá, Tiền tệ, Thời gian giao hàng, Trạng thái.
7. Nhấn nút lưu để tạo mới chứng từ.

### Khóa chứng từ
1. Chọn chứng từ có Trạng thái là locked.
2. Nhấn nút Lock.
3. Hệ thống thực hiện khóa chứng từ.

### Mở khóa chứng từ
1. Chọn chứng từ có Trạng thái là confirmed.
2. Nhấn nút Unlock.
3. Hệ thống thực hiện mở khóa chứng từ.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản khóa Bảng giá nhà cung cấp

Người dùng thực hiện các bước sau để khóa Bảng giá nhà cung cấp:
1. Truy cập Bảng giá nhà cung cấp đang ở trạng thái locked.
2. Nhấn nút Lock.
3. Hệ thống cập nhật trạng thái của Bảng giá nhà cung cấp thành locked.

Kết quả: Trạng thái thay đổi thành locked. Hệ thống không sinh chứng từ. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Kịch bản mở khóa Bảng giá nhà cung cấp

Người dùng thực hiện các bước sau để mở khóa Bảng giá nhà cung cấp:
1. Truy cập Bảng giá nhà cung cấp đang ở trạng thái confirmed.
2. Nhấn nút Unlock.
3. Hệ thống cập nhật trạng thái thành confirmed.

Kết quả: Trạng thái thay đổi thành confirmed. Hệ thống không sinh chứng từ. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

### Kịch bản cập nhật thông tin trên Bảng giá nhà cung cấp đã khóa

Người dùng thực hiện các bước sau để cập nhật thông tin trên Bảng giá nhà cung cấp đã khóa:
1. Truy cập Bảng giá nhà cung cấp có trạng thái Đã khóa.
2. Thực hiện thay đổi thông tin trên Bảng giá nhà cung cấp.
3. Hệ thống kiểm tra quyền của người dùng hiện tại.
4. Nếu người dùng không thuộc nhóm quản lý mua hàng, hệ thống báo lỗi "Only Purchase Manager can edit locked vendor pricelist".
5. Nếu người dùng thuộc nhóm quản lý mua hàng, hệ thống cập nhật dữ liệu và thay đổi trường Giá đơn vị.

> **Lưu ý:** Dữ liệu tự lấy trong quá trình cập nhật chưa xác định [?].

Kết quả: Trường Giá đơn vị thay đổi. Hệ thống không sinh chứng từ. Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (18 trường); 1 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Nhà cung cấp | Vendor | Chọn nhà cung cấp cho sản phẩm. | Chuẩn bị ghi đè |
| Tên sản phẩm phía nhà cung cấp | Vendor Product Name | Tên sản phẩm của nhà cung cấp. | Chuẩn bị ghi đè |
| Mã sản phẩm phía nhà cung cấp | Vendor Product Code | Mã sản phẩm của nhà cung cấp. | Chuẩn bị ghi đè |
| Trình tự | Sequence | Xác định thứ tự ưu tiên của nhà cung cấp. | Chuẩn bị ghi đè |
| Đơn vị tính | Unit of Measure | Chọn đơn vị tính của sản phẩm. | Chuẩn bị ghi đè |
| Số lượng | Quantity | Số lượng tối thiểu để hưởng mức giá này. | Chuẩn bị ghi đè |
| Giá | Price | Giá mua sản phẩm từ nhà cung cấp. | Chuẩn bị ghi đè |
| Công ty | Company | Chọn công ty quản lý. | Chuẩn Odoo |
| Tiền tệ | Currency | : | Chuẩn bị ghi đè |
| Ngày bắt đầu | Start Date | Ngày bắt dụng đầu của mức giá. | Chuẩn bị ghi đè |
| Ngày kết thúc | End Date | Ngày kết thúc của mức giá. | Chuẩn bị ghi đè |
| Biến thể sản phẩm | Product Variant | Chọn biến thể sản phẩm áp dụng cho mức giá. | Chuẩn bị ghi đè |
| Mẫu sản phẩm | Product Template | Chọn mẫu sản phẩm áp dụng. | Chuẩn bị ghi đè |
| Số biến thể | Variant Count | - | Chuẩn Odoo |
| Thời gian giao hàng | Delivery Lead Time | Thời gian giao hàng dự kiến tính bằng ngày. | Chuẩn bị ghi đè |
| Chiết khấu (%) | Discount (%) | Chiết khấu phần trăm cho sản phẩm. | Chuẩn Odoo |
| Có thể Sửa Giá | Is Price editable | Cho phép chỉnh sửa giá chuẩn. | Tùy chỉnh Xboss |
| Trạng thái | Status | Trạng thái hoạt động của bảng giá. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Nhà cung cấp | Người dùng nhập | - | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Tên sản phẩm phía nhà cung cấp | Người dùng nhập | - | - | Luôn sửa được |
| Mã sản phẩm phía nhà cung cấp | Người dùng nhập | - | - | Luôn sửa được |
| Trình tự | Người dùng nhập | mặc định 1 | - | Luôn sửa được |
| Đơn vị tính | Tự lấy | lấy từ Mẫu sản phẩm | - | Luôn sửa được |
| Số lượng | Người dùng nhập | mặc định 0.0 | Luôn bắt buộc | Luôn sửa được |
| Giá | Người dùng nhập | mặc định 0.0 | Luôn bắt buộc | Khóa khi không Có thể Sửa Giá |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi luôn khóa trên một số màn hình |
| Tiền tệ | Người dùng nhập | mặc định tính lúc tạo mới [Code]; điền khi đổi Nhà cung cấp | Luôn bắt buộc | Luôn sửa được |
| Ngày bắt đầu | Người dùng nhập | - | - | Luôn sửa được |
| Ngày kết thúc | Người dùng nhập | - | - | Luôn sửa được |
| Biến thể sản phẩm | Người dùng nhập | mặc định _default_product_id; điền khi đổi Mẫu sản phẩm | - | Khóa khi luôn khóa trên một số màn hình |
| Mẫu sản phẩm | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Số biến thể | Tự lấy | lấy từ Mẫu sản phẩm | - | Luôn sửa được |
| Thời gian giao hàng | Người dùng nhập | mặc định 1 | Luôn bắt buộc | Luôn sửa được |
| Chiết khấu (%) | Người dùng nhập | - | - | Luôn sửa được |
| Có thể Sửa Giá | Tự tính | mặc định tính lúc tạo mới [Code]; tự tính từ Uid | - | Luôn sửa được |
| Trạng thái | Hệ thống điền | mặc định confirmed | Luôn bắt buộc | Không sửa tay |



## Giá trị tự động điền

Lúc tạo mới:
- Trình tự: mặc định 1
- Số lượng: mặc định 0.0
- Giá: mặc định 0.0
- Công ty: mặc định tính lúc tạo mới [Code]
- Tiền tệ: mặc định tính lúc tạo mới [Code]; điền khi đổi Nhà cung cấp
- Biến thể sản phẩm: mặc định _default_product_id; điền khi đổi Mẫu sản phẩm
- Thời gian giao hàng: mặc định 1
- Có thể Sửa Giá: mặc định tính lúc tạo mới [Code]; tự tính từ Uid
- Trạng thái: mặc định confirmed

Khi chọn hoặc đổi trường trên form:
- Khi đổi Nhà cung cấp: hệ thống điền Tiền tệ
- Khi đổi Mẫu sản phẩm: hệ thống điền Biến thể sản phẩm

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Lock | ẩn khi Trạng thái là locked | Administrator | Tùy chỉnh Xboss | có |
| Unlock | ẩn khi Trạng thái là confirmed | Administrator | Tùy chỉnh Xboss | có |

#### Unlock
- Kích hoạt: nút Unlock trên Bảng giá nhà cung cấp
- Ai được chạy: Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái là confirmed
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái thành confirmed
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái đổi giá trị; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Lock
- Kích hoạt: nút Lock trên Bảng giá nhà cung cấp
- Ai được chạy: Administrator. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Trạng thái là locked.
- Các bước xử lý:
  1. Hệ thống cập nhật trạng thái của Bảng giá nhà cung cấp thành locked.
- Dữ liệu tự lấy: -
- Kết quả: Trạng thái đổi thành locked; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Lưu thay đổi
- Kích hoạt: tự động khi lưu thay đổi
- Ai được chạy: nhóm quyền quản lý mua hàng. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: trạng thái Bảng giá nhà cung cấp là Đã khóa. Thiếu thì hệ thống báo "Only Purchase Manager can edit locked vendor pricelist"
- Các bước xử lý:
  1. Kiểm tra trạng thái của Bảng giá nhà cung cấp.
  2. Kiểm tra quyền của người dùng hiện tại.
  3. Nếu trạng thái là Đã khóa và người dùng không thuộc nhóm quản lý mua hàng, hệ thống dừng xử lý và báo lỗi "Only Purchase Manager can edit locked vendor pricelist".
  4. Nếu điều kiện cho phép, hệ thống thực hiện cập nhật dữ liệu.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường Giá đơn vị thay đổi; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: tự động khi tạo mới
- Ai được chạy: Quản lý mua hàng. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Nếu người dùng không thuộc nhóm Quản lý mua hàng, hệ thống kiểm tra sự tồn tại của Bảng giá nhà cung cấp đang ở trạng thái Đã khóa cho cùng sản phẩm và nhà cung cấp. Nếu tồn tại, hệ thống báo "Creating a new vendor pricelist for product '[Tên sản phẩm]' from the vendor '[Tên nhà cung cấp]' is forbidden while such an existing record is locked. Please contact your Purchase Manager to ask him to unlock all records corresponding to the product and the vendor before you can create a new one. Or just ask him to do the job for you!"
- Các bước xử lý:
  1. Hệ thống kiểm tra và làm sạch dữ liệu sản phẩm để đồng bộ biến thể và mẫu sản phẩm.
  2. Hệ thống kiểm tra quyền và trạng thái khóa của Bảng giá nhà cung cấp hiện tại.
  3. Hệ thống tạo mới Bảng giá nhà cung cấp.
- Dữ liệu tự lấy: sản phẩm lấy từ sản phẩm
- Kết quả: tạo mới Bảng giá nhà cung cấp ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "You are not allowed to delete a pricelist which is in locked state. Here are some information for the pricelist that cannot be deleted: Vendor: %s Product: %s " | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Nhà cung cấp | Khóa khi luôn khóa trên một số màn hình |
| Giá | Khóa khi không Có thể Sửa Giá |
| Công ty | Khóa khi luôn khóa trên một số màn hình |
| Biến thể sản phẩm | Khóa khi luôn khóa trên một số màn hình |
| Mẫu sản phẩm | Khóa khi luôn khóa trên một số màn hình |
| Trạng thái | Không sửa tay |

Thêm và xóa
Chưa xác định [?].

Xóa chứng từ
Chưa xác định [?].

> **Quan trọng:** Chỉ người quản lý mua hàng mới có quyền chỉnh sửa bảng giá nhà cung cấp khi ở trạng thái bị khóa.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| Settings | có | có | có | có |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn dựa trên quy tắc lọc công ty áp dụng cho mọi người. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một. Các mẫu dữ liệu có trường công ty và áp dụng quy tắc lọc theo công ty. Hệ thống ẩn các nút Khóa và Mở khóa dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép vượt phân quyền. Người dùng thuộc nhóm Quản trị hệ thống có quyền Đọc, Ghi, Tạo, Xóa trên Thông tin nhà cung cấp [Code]. Người dùng thuộc nhóm Quản lý mua hàng có quyền Đọc, Ghi, Tạo, Xóa trên Thông tin nhà cung cấp [Code]. Người dùng thuộc nhóm Người dùng có quyền Đọc trên Thông tin nhà cung cấp [Code].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/mua_hang/product_supplierinfo.md](../../_tech/mua_hang/product_supplierinfo.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
