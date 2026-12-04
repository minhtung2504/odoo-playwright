---
title: Nhà cung cấp dịch vụ Thanh toán
linh_vuc: -
loai: chung_tu
model: payment.provider
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Nhà cung cấp dịch vụ Thanh toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Nhà cung cấp dịch vụ Thanh toán là thực thể cung cấp dịch vụ thanh toán.
- [Ai thao tác](#phân-quyền): chưa xác định [?]
- [Quy trình](#quy-trình): Nhà cung cấp dịch vụ Thanh toán chưa có trạng thái.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): nút Đã hiển thị và nút Install
- [Chặn chính](#quy-tắc-chặn): không thể xóa nhà cung cấp thanh toán khi chưa vô hiệu hóa hoặc gỡ cài đặt
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Nhà cung cấp dịch vụ Thanh toán: Làm thế nào để cài đặt Nhà cung cấp dịch vụ Thanh toán?
Cách hỏi khác: Cách cài đặt nhà cung cấp; Làm sao để cài đặt ngay?
Nhấn nút Install hoặc nút Cài đặt ngay trên giao diện. Hệ thống sẽ thực hiện cài đặt và tải lại trang. Xem mục Quy trình.

#### Nhà cung cấp dịch vụ Thanh toán: Làm thế nào để tạo mới Nhà cung cấp dịch vụ Thanh toán?
Cách hỏi khác: Cách tạo mới nhà cung cấp; Các bước tạo mới nhà cung cấp?
Chọn menu Nhà cung cấp dịch vụ Thanh toán, nhấn nút tạo mới và nhập các thông tin bắt buộc gồm Tên, Mã, Trạng thái, Công ty. Nhấn nút lưu để hoàn tất tạo bản ghi. Xem mục Tạo mới Nhà cung cấp dịch vụ Thanh toán.

#### Nhà cung cấp dịch vụ Thanh toán: Làm thế nào để cập nhật trạng thái Đã hiển thị?
Cách hỏi khác: Cách đổi trạng thái hiển thị; Cập nhật trạng thái hiển thị?
Mở bản ghi Nhà cung cấp dịch vụ Thanh toán cần cập nhật và nhấn nút Đã hiển thị. Hệ thống sẽ cập nhật trường Đã hiển thị cho bản ghi đó. Xem mục Cập nhật trạng thái Đã hiển thị.

#### Nhà cung cấp dịch vụ Thanh toán: Tại sao hệ thống báo lỗi khi lưu thay đổi Ánh xạ tiền tệ được hỗ trợ?
Cách hỏi khác: Lỗi tiền tệ chuyển đổi mặc định; Tại sao không lưu được tiền tệ?
Hệ thống báo lỗi nếu Tiền tệ chuyển đổi mặc định không nằm trong danh sách Tiền tệ được hỗ trợ của nhà cung cấp đó. Hệ thống báo "The default currency '%s' does not in the list of supported currencies of the provider '%s'. Please consult the payment provider to have its full list of the supported currencies." Xem mục Quy tắc chặn.

#### Nhà cung cấp dịch vụ Thanh toán: Làm thế nào để xóa Nhà cung cấp dịch vụ Thanh toán?
Cách hỏi khác: Tại sao không xóa được nhà cung cấp?
Hệ thống báo lỗi "You cannot delete the payment provider %s; disable it or uninstall it instead." khi cố gắng xóa nhà cung cấp. Cần vô hiệu hóa hoặc gỡ cài đặt nhà cung cấp trước khi thực hiện. Xem mục Quy tắc chặn.

#### Nhà cung cấp dịch vụ Thanh toán: Trạng thái mặc định khi tạo mới là gì?
Cách hỏi khác: Trạng thái mặc định khi tạo mới; Trạng thái mặc định là gì?
Trạng thái mặc định khi tạo mới là Đã vô hiệu. Xem mục Giá trị tự động điền.

#### Nhà cung cấp dịch vụ Thanh toán: Trường Công ty có tự động điền không?
Cách hỏi khác: Trường Công ty tự động điền không; Công ty có tự động điền không?
Trường Công ty mặc định tính lúc tạo mới. Xem mục Giá trị tự động điền.

#### Nhà cung cấp dịch vụ Thanh toán: Khi đổi Trạng thái hệ thống điền gì?
Cách hỏi khác: Đổi Trạng thái hệ thống điền gì; Khi đổi Trạng thái điền gì?
Khi đổi Trạng thái hệ thống điền Đã hiển thị. Xem mục Giá trị tự động điền.

#### Nhà cung cấp dịch vụ Thanh toán: Ai có quyền Đọc, Ghi, Tạo và Xóa đối với Nhà cung cấp thanh toán?
Cách hỏi khác: Ai có quyền Đọc, Ghi, Tạo và Xóa; Ai được quyền quản trị?
Nhóm Quản trị hệ thống có quyền Đọc, Ghi, Tạo và Xóa đối với Nhà cung cấp thanh toán. Xem mục Phân quyền.

#### Nhà cung cấp dịch vụ Thanh toán: Hệ thống có liên kết sang kế toán hay kho không?
Cách hỏi khác: Có liên kết sang kế toán không; Có liên kết sang kho không?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Invoicing ‣ Configuration ‣ Online Payments.

Các danh mục cần khai báo trước:
*   Công ty
*   Tiền tệ
*   Phân hệ tương ứng
*   Sổ nhật ký thanh toán
*   Tiền tệ chuyển đổi mặc định

Cách cấp số chứng từ: không có.

## Quy trình

Nhà cung cấp dịch vụ Thanh toán chưa có trạng thái.

Các bước chính của chức năng:
1. Nhấn nút Install để thực hiện cài đặt.
2. Nhấn nút Cài đặt ngay để thực hiện cài đặt ngay lập tức.
3. Nhấn nút Công bố khi trạng thái không Đã hiển thị để chuyển sang trạng thái Đã hiển thị.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới Nhà cung cấp dịch vụ Thanh toán

1. Chọn menu Nhà cung cấp dịch vụ Thanh toán.
2. Nhấn nút tạo mới.
3. Nhập các thông tin bắt buộc:
   - Tên
   - Mã
   - Trạng thái
   - Công ty
4. Nhấn nút lưu để hoàn tất.

Kết quả: Hệ thống tạo mới bản ghi Nhà cung cấp dịch vụ Thanh toán với các thông tin đã nhập.

### Cập nhật trạng thái Đã hiển thị

1. Mở bản ghi Nhà cung cấp dịch vụ Thanh toán cần cập nhật.
2. Nhấn nút Đã hiển thị.
3. Hệ thống cập nhật trường Đã hiển thị.

Kết quả: Trạng thái hiển thị của Nhà cung cấp dịch vụ Thanh toán được thay đổi.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản công bố Nhà cung cấp dịch vụ Thanh toán

Nhà cung cấp dịch vụ Thanh toán hiện tại đang ở trạng thái khác Đã hiển thị. Người dùng thực hiện các bước sau:

1. Nhấn nút Công bố.
2. Hệ thống kiểm tra trạng thái của Nhà cung cấp dịch vụ Thanh toán.
3. Hệ thống xác nhận trạng thái không phải là Đã vô hiệu.
4. Hệ thống đảo ngược giá trị của trường Đã hiển thị.
5. Trạng thái của Nhà cung cấp dịch vụ Thanh toán chuyển sang Đã hiển thị.

Kết quả:
- Trường Đã hiển thị thay đổi giá trị.
- Hệ thống không sinh chứng từ mới.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

> **Lưu ý:** Hệ thống báo lỗi "You cannot publish a disabled provider." nếu Nhà cung cấp dịch vụ Thanh toán đang ở trạng thái Đã vô hiệu.

### Kịch bản cài đặt Nhà cung cấp dịch vụ Thanh toán

Nhà cung cấp dịch vụ Thanh toán chưa được cài đặt. Người dùng thực hiện các bước sau:

1. Nhấn nút Install.
2. Hệ thống thực hiện cài đặt module và tải lại trang.

Kết quả:
- Trạng thái cài đặt của Nhà cung cấp dịch vụ Thanh toán thay đổi.
- Hệ thống sinh chứng từ chưa xác định [?].
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (40 trường); 5 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên của nhà cung cấp thanh toán. | Chuẩn Odoo |
| Trình tự | Sequence | Thứ tự hiển thị của nhà cung cấp. | Chuẩn Odoo |
| Mã | Code | Mã định danh của nhà cung cấp. | Chuẩn Odoo |
| Trạng thái | State | Trạng thái hoạt động của nhà cung cấp. | Chuẩn Odoo |
| Đã hiển thị | Published | Xác định nhà cung cấp có hiển thị trên website không. | Chuẩn Odoo |
| Công ty | Company | Công ty quản lý nhà cung cấp. | Chuẩn Odoo |
| Tiền tệ | Main Currency Id | Tiền tệ chính của công ty. | Chuẩn Odoo |
| Phương thức thanh toán được hỗ trợ | Supported Payment Methods | Các phương thức thanh toán được hỗ trợ. | Chuẩn Odoo |
| Cho phép lưu phương thức thanh toán | Allow Saving Payment Methods | Cho phép khách hàng lưu phương thức thanh toán. | Chuẩn Odoo |
| Ghi số tiền theo cách thủ công | Capture Amount Manually | Cho phép ghi số tiền theo cách thủ công. | Chuẩn Odoo |
| Cho phép thanh toán nhanh | Allow Express Checkout | Cho phép khách hàng sử dụng thanh toán nhanh. | Chuẩn Odoo |
| Quốc gia | Countries | Các quốc gia được hỗ trợ thanh toán. | Chuẩn Odoo |
| Tiền tệ | Currencies | Các loại tiền tệ được hỗ trợ. | Chuẩn Odoo |
| Số tiền tối đa | Maximum Amount | Số tiền tối đa cho mỗi giao dịch. | Chuẩn Odoo |
| Thông điệp trợ giúp | Help Message | Thông điệp hướng dẫn quá trình thanh toán. | Chuẩn Odoo |
| Thông báo treo | Pending Message | Thông báo khi đơn hàng đang chờ xử lý. | Chuẩn Odoo |
| Authorize Message | Authorize Message | Thông báo khi thanh toán được ủy quyền. | Chuẩn Odoo |
| Hoàn tất tin nhắn | Done Message | Thông báo khi thanh toán hoàn tất. | Chuẩn Odoo |
| Tin nhắn đã hủy | Canceled Message | Thông báo khi thanh toán bị hủy. | Chuẩn Odoo |
| Hỗ trợ token hoá | Tokenization Supported | Xác định nhà cung cấp có hỗ trợ token hóa không. | Chuẩn Odoo |
| Hỗ trợ thu hồi thủ công | Manual Capture Supported | Xác định nhà cung cấp có hỗ trợ thu hồi thủ công không. | Chuẩn Odoo |
| Hỗ trợ thanh toán nhanh | Express Checkout Supported | Xác định nhà cung cấp có hỗ trợ thanh toán nhanh không. | Chuẩn Odoo |
| Hình ảnh | Image | Hình ảnh đại diện của nhà cung cấp. | Chuẩn Odoo |
| Màu sắc | Color | Màu sắc hiển thị trên giao diện. | Chuẩn Odoo |
| Phân hệ tương ứng | Corresponding Module | Phân hệ liên quan đến nhà cung cấp. | Chuẩn Odoo |
| Trạng thái cài đặt | Installation State | Trạng thái cài đặt của phân hệ. | Chuẩn Odoo |
| Phân hệ Odoo Enterprise | Odoo Enterprise Module | Xác định nhà cung cấp thuộc gói Enterprise. | Chuẩn Odoo |
| Hiển thị Trang thông tin đăng nhập | Show Credentials Page | Hiển thị trang thông tin đăng nhập. | Chuẩn Odoo |
| Hiển thị Cho phép token hoá | Show Allow Tokenization | Hiển thị tùy chọn cho phép token hóa. | Chuẩn Odoo |
| Hiển thị Cho phép thanh toán nhanh | Show Allow Express Checkout | Hiển thị tùy chọn cho phép thanh toán nhanh. | Chuẩn Odoo |
| Hiển thị Thông báo hỗ trợ | Show Pre Msg | Hiển thị thông báo hướng dẫn. | Chuẩn Odoo |
| Hiển thị Thông báo treo | Show Pending Msg | Hiển thị thông báo chờ xử lý. | Chuẩn Odoo |
| Hiển thị Thông báo uỷ quyền | Show Auth Msg | Hiển thị thông báo ủy quyền. | Chuẩn Odoo |
| Hiển thị Thông báo hoàn tất | Show Done Msg | Hiển thị thông báo hoàn tất. | Chuẩn Odoo |
| Hiển thị Thông báo huỷ | Show Cancel Msg | Hiển thị thông báo hủy. | Chuẩn Odoo |
| Yêu cầu tiền tệ | Require Currency | Yêu cầu chọn loại tiền tệ. | Chuẩn Odoo |
| Sổ nhật ký thanh toán | Payment Journal | Sổ nhật ký ghi nhận giao dịch. | Chuẩn Odoo |
| Ánh xạ tiền tệ được hỗ trợ | Supported Currency Map | Ánh xạ các loại tiền tệ được hỗ trợ. | Tùy chỉnh Xboss |
| Tiền tệ được hỗ trợ | Supported Currencies | Danh sách tiền tệ được hỗ trợ. | Tùy chỉnh Xboss |
| Tiền tệ chuyển đổi mặc định | Default Converted Currency | Tiền tệ mặc định dùng để chuyển đổi. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Trình tự | Người dùng nhập | - | - | Luôn sửa được |
| Mã | Người dùng nhập | mặc định Không có nhà cung cấp được đặt | Luôn bắt buộc | Khóa khi theo điều kiện trên màn hình |
| Trạng thái | Người dùng nhập | mặc định Đã vô hiệu | Luôn bắt buộc | Luôn sửa được |
| Đã hiển thị | Người dùng nhập | điền khi đổi Trạng thái | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Phương thức thanh toán được hỗ trợ | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Cho phép lưu phương thức thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| Ghi số tiền theo cách thủ công | Người dùng nhập | - | - | Luôn sửa được |
| Cho phép thanh toán nhanh | Người dùng nhập | - | - | Luôn sửa được |
| Quốc gia | Người dùng nhập | - | - | Luôn sửa được |
| Tiền tệ | Tự tính | tự tính từ Mã (có lưu) | Khi Yêu cầu tiền tệ và Trạng thái khác Đã vô hiệu | Luôn sửa được |
| Số tiền tối đa | Người dùng nhập | - | - | Luôn sửa được |
| Thông điệp trợ giúp | Người dùng nhập | - | - | Luôn sửa được |
| Thông báo treo | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Authorize Message | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Hoàn tất tin nhắn | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tin nhắn đã hủy | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Hỗ trợ token hoá | Tự tính | tự tính từ Mã | - | Luôn sửa được |
| Hỗ trợ thu hồi thủ công | Tự tính | tự tính từ Mã | - | Luôn sửa được |
| Hỗ trợ thanh toán nhanh | Tự tính | tự tính từ Mã | - | Luôn sửa được |
| Hình ảnh | Người dùng nhập | - | - | Khóa khi Trạng thái cài đặt khác installed |
| Màu sắc | Tự tính | tự tính từ Trạng thái, Trạng thái cài đặt (có lưu) | - | Luôn sửa được |
| Phân hệ tương ứng | Người dùng nhập | - | - | Luôn sửa được |
| Trạng thái cài đặt | Tự lấy | lấy từ Phân hệ tương ứng | - | Luôn sửa được |
| Phân hệ Odoo Enterprise | Tự lấy | lấy từ Phân hệ tương ứng | - | Luôn sửa được |
| Hiển thị Trang thông tin đăng nhập | Tự tính | tự tính từ Mã | - | Luôn sửa được |
| Hiển thị Cho phép token hoá | Tự tính | tự tính từ Mã | - | Luôn sửa được |
| Hiển thị Cho phép thanh toán nhanh | Tự tính | tự tính từ Mã | - | Luôn sửa được |
| Hiển thị Thông báo hỗ trợ | Tự tính | tự tính từ Mã | - | Luôn sửa được |
| Hiển thị Thông báo treo | Tự tính | tự tính từ Mã | - | Luôn sửa được |
| Hiển thị Thông báo uỷ quyền | Tự tính | tự tính từ Mã | - | Luôn sửa được |
| Hiển thị Thông báo hoàn tất | Tự tính | tự tính từ Mã | - | Luôn sửa được |
| Hiển thị Thông báo huỷ | Tự tính | tự tính từ Mã | - | Luôn sửa được |
| Yêu cầu tiền tệ | Tự tính | tự tính từ Mã | - | Luôn sửa được |
| Sổ nhật ký thanh toán | Tự tính | tự tính từ Mã, Trạng thái, Công ty | Khi Trạng thái khác Đã vô hiệu và Mã không thuộc [Không có nhà cung cấp được đặt, custom] | Luôn sửa được |
| Ánh xạ tiền tệ được hỗ trợ | Người dùng nhập | - | - | Luôn sửa được |
| Tiền tệ được hỗ trợ | Tự tính | tự tính | - | Luôn sửa được |
| Tiền tệ chuyển đổi mặc định | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Mã:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không có nhà cung cấp được đặt | - |

Giá trị của Trạng thái:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đã vô hiệu | - |
| Enabled | - |
| Chế độ kiểm thử | - |

Giá trị của Hỗ trợ thu hồi thủ công:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Full Only | - |
| Một phần | - |

## Giá trị tự động điền

Lúc tạo mới:
- Mã: mặc định Không có nhà cung cấp được đặt
- Trạng thái: mặc định Đã vô hiệu
- Công ty: mặc định tính lúc tạo mới [Code]
- Thông báo treo: mặc định tính lúc tạo mới [Code]
- Authorize Message: mặc định tính lúc tạo mới [Code]
- Hoàn tất tin nhắn: mặc định tính lúc tạo mới [Code]
- Tin nhắn đã hủy: mặc định tính lúc tạo mới [Code]
- Tiền tệ chuyển đổi mặc định: mặc định tính lúc tạo mới [Code]

Khi chọn hoặc đổi trường trên form:
- Khi đổi Trạng thái: hệ thống điền Đã hiển thị

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tiền tệ, Màu sắc

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| action_toggle_is_published | ẩn khi không Đã hiển thị | - | Chuẩn Odoo | có |
| Install | ẩn khi Phân hệ Odoo Enterprise | - | Chuẩn Odoo | có |
| button_immediate_install | luôn hiện | - | Chuẩn Odoo | có |

- Kích hoạt: nút Đã hiển thị trên Nhà cung cấp dịch vụ Thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Nhà cung cấp dịch vụ Thanh toán phải ở trạng thái khác Đã vô hiệu. Nếu không, hệ thống báo "You cannot publish a disabled provider."
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của Nhà cung cấp dịch vụ Thanh toán.
  2. Nếu trạng thái không phải là Đã vô hiệu, hệ thống đảo ngược giá trị của trường Đã hiển thị.
- Dữ liệu tự lấy: không có
- Kết quả: trường Đã hiển thị thay đổi giá trị; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Install
- Kích hoạt: nút Install trên Nhà cung cấp dịch vụ Thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện cài đặt module và tải lại trang.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; sinh chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Ánh xạ tiền tệ được hỗ trợ, Tiền tệ chuyển đổi mặc định | "The default currency '%s' does not in the list of supported currencies of the provider '%s'. Please consult the payment provider to have its full list of the supported currencies." | [?] |
| Lưu | "You cannot delete the payment provider %s; disable it or uninstall it instead." | [?] |
| Bấm nút action_toggle_is_published | "You cannot publish a disabled provider." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mã | Khóa khi theo điều kiện trên màn hình | Chưa xác định [?] |
| Phương thức thanh toán được hỗ trợ | Khóa khi luôn khóa trên một số màn hình | Chưa xác định [?] |
| Hình ảnh | Khóa khi Trạng thái cài đặt khác installed | Chưa xác định [?] |

Chi tiết điều kiện:
*   Thêm/Xóa: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống thực hiện các hành động sau khi tạo hoặc ghi dữ liệu cho Mã thanh toán:
- Thực hiện lưu trữ các mã thông báo liên kết.
- Đảm bảo dữ liệu dòng của Phương thức thanh toán.

Hệ thống thực hiện các hành động sau khi tạo hoặc ghi dữ liệu cho Phương thức thanh toán:
- Thiết lập cấu hình Phương thức thanh toán.
- Đảm bảo dữ liệu dòng của Phương thức thanh toán.

Chưa xác định [?] các hành động liên kết sang kế toán, kho, dự án hoặc lương khi thực hiện chứng từ Nhà cung cấp dịch vụ Thanh toán.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Settings | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì mẫu dữ liệu có trường Công ty và áp dụng quy tắc lọc theo công ty. Quyền truy cập được gộp từ nhóm người dùng; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ các chức năng chạy vượt phân quyền cho các tác vụ hệ thống như bật/tắt tiến trình chạy định kỳ và thiết lập phương thức thanh toán. Nhóm Quản trị hệ thống có quyền Đọc, Ghi, Tạo và Xóa đối với Nhà cung cấp thanh toán. Các vai trò khác chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Ánh xạ tiền tệ được hỗ trợ | Danh sách dòng con của chứng từ | Ánh xạ tiền tệ hỗ trợ bởi NCC dịch vụ thanh toán |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/payment_provider.md](../../_tech/ke_toan_tai_chinh/payment_provider.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
