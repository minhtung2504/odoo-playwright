---
title: Mô hình
linh_vuc: -
loai: chung_tu
model: ir.model
do_tin_cay: Code+View
cap_nhat: 2026-11-30
---
# Mô hình

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-30 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Mô hình quản lý dữ liệu và cấu hình hệ thống
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo Menu, điền thông tin, cập nhật và kiểm soát chỉnh sửa dữ liệu
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Enable Check Modify Data, Update, Fill, Empty, Disable Check Modify Data
- [Chặn chính](#quy-tắc-chặn): Lưu thay đổi tên mô hình, lưu thay đổi đơn hàng và trường, lưu dữ liệu module, lưu với tên trùng
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Mô hình: Nút Enable Check Modify Data có tác dụng gì?
Cách hỏi khác: Nút Enable Check Modify Data làm gì?; Chức năng của nút Enable Check Modify Data là gì?
Nút này kích hoạt kiểm tra chỉnh sửa dữ liệu. Hệ thống lấy các quan hệ khóa ngoại từ mô hình liên quan, tạo danh sách các dòng chỉnh sửa mới và cập nhật trường Cho phép Chỉnh sửa Dữ liệu Chính thành True. Xem mục Nút bấm và chức năng.

#### Mô hình: Tại sao không thể nhấn nút Enable Check Modify Data?
Cách hỏi khác: Tại sao nút Enable Check Modify Data không hoạt động?; Điều kiện để dùng nút Enable Check Modify Data là gì?
Hệ thống yêu cầu trạng thái của mô hình phải là Đối tượng Tùy chỉnh. Nếu không thỏa mãn, hệ thống báo lỗi "Only custom models can be modified." Xem mục Nút bấm và chức năng.

#### Mô hình: Nút Update có chức năng gì?
Cách hỏi khác: Nút Update làm gì?; Chức năng của nút Update là gì?
Nút này cập nhật trạng thái theo dõi tùy chỉnh cho các trường thỏa mãn điều kiện. Hệ thống lọc các trường có khả năng theo dõi dựa trên miền điều kiện từ cấu hình Theo dõi Tùy chỉnh Tự động. Xem mục Nút bấm và chức năng.

#### Mô hình: Nút Fill và Empty có tác dụng gì?
Cách hỏi khác: Nút Fill và Empty làm gì?; Chức năng của nút Fill và Empty là gì?
Chưa xác định [?].
Xem mục Các trường.

#### Mô hình: Làm thế nào để tắt kiểm tra chỉnh sửa dữ liệu?
Cách hỏi khác: Cách tắt kiểm tra chỉnh sửa dữ liệu?; Làm sao để Disable Check Modify Data?
Nhấn nút Disable Check Modify Data khi trạng thái là Đối tượng Tùy chỉnh. Hệ thống thiết lập trường cho phép chỉnh sửa dữ liệu gốc thành False. Xem mục Nút bấm và chức năng.

#### Mô hình: Có thể xóa mô hình khi nào?
Cách hỏi khác: Làm sao để xóa mô hình?; Điều kiện xóa mô hình là gì?
Hệ thống cho phép xóa chứng từ ở trạng thái Đối tượng Tùy chỉnh. Lưu ý rằng việc xóa thực hiện xóa dữ liệu liên quan bao gồm người theo dõi, tin nhắn và tệp đính kèm liên quan đến mô hình bị xóa. Xem mục Sửa và xóa theo trạng thái.

#### Mô hình: Nút Enable Check Modify Data có tác dụng gì?
Cách hỏi khác: Nút Enable Check Modify Data dùng để làm gì?; Chức năng của nút Enable Check Modify Data là gì?
Hệ thống kiểm tra các quan hệ khóa ngoại từ mô hình liên quan, tạo danh sách các dòng chỉnh sửa mới và cập nhật trường Cho phép Chỉnh sửa Dữ liệu Chính thành True. Nút này chỉ hoạt động khi trạng thái là Đối tượng Tùy chỉnh. Nếu không đủ điều kiện, hệ thống báo "Only custom models can be modified.". Xem mục Nút bấm và chức năng.

#### Mô hình: Nút Update có tác dụng gì?
Cách hỏi khác: Nút Update dùng để làm gì?; Chức năng của nút Update là gì?
Hệ thống lọc các trường có khả năng theo dõi dựa trên miền điều kiện từ cấu hình Theo dõi Tùy chỉnh Tự động và cập nhật trạng thái theo dõi tùy chỉnh cho các trường thỏa mãn điều kiện. Nút này hoạt động trên Đối tượng Tùy chỉnh. Xem mục Nút bấm và chức năng.

#### Mô hình: Nút Fill và Empty có chức năng gì?
Cách hỏi khác: Nút Fill và Empty dùng để làm gì?; Chức năng của nút Fill và Empty là gì?
Nút Fill thực hiện lệnh lấp đầy thông tin dựa trên cấu hình tùy chỉnh của Xboss. Nút Empty thực hiện hành vi chưa xác định [?]. Xem mục Nút bấm và chức năng.

#### Mô hình: Nút Disable Check Modify Data có tác dụng gì?
Cách hỏi khác: Nút Disable Check Modify Data dùng để làm gì?; Chức năng của nút Disable Check Modify Data là gì?
Hệ thống thiết lập trường cho phép chỉnh sửa dữ liệu gốc thành False. Nút này hoạt động trên Đối tượng Tùy chỉnh và yêu cầu trạng thái Đối tượng Cơ sở. Xem mục Nút bấm và chức năng.

#### Mô hình: Ai có quyền thực hiện các thao tác trên mẫu dữ liệu?
Cách hỏi khác: Ai được phép thao tác mẫu dữ liệu?; Quyền truy cập mẫu dữ liệu như thế nào?
Người dùng thuộc nhóm Quản trị ERP có quyền Đọc, Ghi, Tạo và Xóa trên mẫu dữ liệu. Người dùng cơ bản không có quyền truy cập. Xem mục Phân quyền.

#### Mô hình: Hệ thống có liên kết với các phân hệ khác như kế toán hay kho không?
Cách hỏi khác: Có ghi sổ sang kế toán hay kho không?; Liên kết phân hệ khác là gì?
Hệ thống thực hiện tạo hành động cửa sổ cho chứng từ khác khi thực hiện các thao tác liên quan đến việc tạo hoặc ghi dữ liệu. Chưa xác định [?] các chứng từ cụ thể, trạng thái hoặc bút toán Nợ/Có phát sinh sang kế toán, kho, dự án, lương từ dữ kiện được cung cấp. Xem mục Liên kết phân hệ khác.

#### Mô hình: Báo cáo Model Overview lấy dữ liệu từ đâu?
Cách hỏi khác: Nguồn dữ liệu của báo cáo Model Overview là gì?; Báo cáo Model Overview lấy dữ liệu từ đâu?
Dữ liệu lấy từ Mô hình. Báo cáo này có định dạng PDF. Xem mục Báo cáo liên quan.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

### Cấu hình trước khi dùng

Không có danh mục cần khai báo trước.
Không có tham số cần bật.
Không có cách cấp số chứng từ.

Đường dẫn menu để mở chứng từ: Settings ‣ Technical ‣ Database Structure ‣ Models.

## Quy trình

Mô hình không có trạng thái.

Các bước chính của chức năng:
1. Tạo Menu
2. Điền
3. Trống
4. Bật Kiểm tra Chỉnh sửa Dữ liệu
5. Tắt Kiểm tra Chỉnh sửa Dữ liệu
6. Cập nhật
7. Thực hiện hành động dựa trên trường dữ liệu (chưa xác định [?])

## Hướng dẫn thao tác

Mức tin cậy: [Code]

### Tạo mới
1. Chọn Create a Menu.
2. Nhập thông tin vào các trường: Mô tả đối tượng, Mô hình, Đơn hàng, Trường.
3. Nhấn Fill để hoàn tất việc nhập liệu.
Kết quả: Hệ thống tạo mới bản ghi với các thông tin đã nhập.

### Cập nhật
1. Nhấn Update để lưu thay đổi.
2. Hệ thống cho phép cập nhật khi không bật Theo dõi Tùy chỉnh Tự động.
3. Nhấn Action khi không Kích hoạt Theo dõi Tùy chỉnh.
Kết quả: Bản ghi được cập nhật với dữ liệu mới.

### Kiểm soát chỉnh sửa dữ liệu
1. Nhấn Enable Check Modify Data khi trạng thái là Allow Check Modify Master Data.
2. Nhấn Disable Check Modify Data khi trạng thái là không Allow Check Modify Master Data.
Kết quả: Hệ thống thay đổi quyền hoặc trạng thái kiểm soát chỉnh sửa dữ liệu.

> **Lưu ý:** Các thao tác liên quan đến việc cập nhật và kiểm tra dữ liệu phụ thuộc vào trạng thái của các trường cấu hình hệ thống.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản cập nhật và kiểm tra dữ liệu tùy chỉnh

Kịch bản này mô tả quy trình cập nhật trạng thái theo dõi và kích hoạt quyền chỉnh sửa dữ liệu cho một đối tượng tùy chỉnh.

1. Người dùng chọn đối tượng và nhấn nút Update.
2. Hệ thống lọc các trường có khả năng theo dõi dựa trên miền điều kiện từ cấu hình Theo dõi Tùy chỉnh Tự động.
3. Hệ thống cập nhật trạng thái theo dõi tùy chỉnh cho các trường thỏa mãn điều kiện và cập nhật trạng thái không theo dõi tùy chỉnh cho các trường không thỏa mãn điều kiện.
4. Người dùng nhấn nút Enable Check Modify Data.
5. Hệ thống kiểm tra nếu không có dòng chỉnh sửa nào được chọn.
6. Hệ thống lấy các quan hệ khóa ngoại từ mô hình liên quan và tạo danh sách các dòng chỉnh sửa mới.
7. Hệ thống cập nhật trường Cho phép Chỉnh sửa Dữ liệu Chính thành True và cập nhật danh sách dòng chỉnh sửa.

Kết quả:
- Trường Theo dõi Tùy chỉnh thay đổi giá trị.
- Trường Cho phép Chỉnh sửa Dữ liệu Chính thay đổi giá trị.
- Hệ thống không sinh chứng từ.
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình.

Số liệu minh họa:
- Đối tượng: Đối tượng Tùy chỉnh.
- Trạng thái trước khi thực hiện: Chưa xác định [?].
- Trạng thái sau khi thực hiện: Chưa xác định [?].

> **Lưu ý:** Các thao tác này không thể hoàn tác.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (27 trường); 2 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mô tả đối tượng | Model Description | Mô tả đối tượng | Chuẩn Odoo |
| Mô hình | Model | Mô hình | Chuẩn Odoo |
| Đơn hàng | Order | Sắp xếp danh sách bản ghi. | Chuẩn Odoo |
| Thông tin | Information | Thông tin bổ sung. | Chuẩn Odoo |
| Trường | Fields | Trường | Chuẩn Odoo |
| Loại | Type | Loại | Chuẩn Odoo |
| Truy cập | Access | Truy cập mô hình | Chuẩn Odoo |
| Quy tắc truy cập | Record Rules | Quy tắc truy cập | Chuẩn Odoo |
| Đối tượng tạm thời | Transient Model | Đối tượng tạm thời | Chuẩn Odoo |
| Trong Ứng dụng | In Apps | Trong Ứng dụng | Chuẩn Odoo |
| Lượt xem | Views | Chế độ xem | Chuẩn Odoo |
| M2X Create Edit Option Ids | M2X Create Edit Option Ids | - | Tùy chỉnh Xboss |
| Allow Check Modify Master Data | Allow Check Modify Master Data | - | Tùy chỉnh Xboss |
| Not Allow Modify Fields | Not Allow Modify Fields | Trường | Tùy chỉnh Xboss |
| Modify Lines | Modify Lines | - | Tùy chỉnh Xboss |
| Hạn chế xóa tệp đính kèm | Restrict Attachment Deletion | - | Tùy chỉnh Xboss |
| Miền xóa tệp đính kèm | Attachment Deletion Domain | - | Tùy chỉnh Xboss |
| Nhóm được xóa tệp đính kèm | Attachment Deletion Groups | Nhóm truy cập | Tùy chỉnh Xboss |
| Người dùng được xóa tệp đính kèm | Attachment Deletion Users | Người dùng | Tùy chỉnh Xboss |
| Có luồng email | Has Mail Thread | - | Chuẩn Odoo |
| Có hoạt động email | Has Mail Activity | - | Chuẩn Odoo |
| Có danh sách hạn chế email | Has Mail Blacklist | - | Chuẩn Odoo |
| Abstract | Abstract | - | Tùy chỉnh Xboss |
| Kích hoạt Theo dõi Tùy chỉnh | Active Custom Tracking | - | Tùy chỉnh Xboss |
| Số lượng Trường Theo dõi | Tracked Field Count | - | Tùy chỉnh Xboss |
| Theo dõi Tùy chỉnh Tự động | Automatic Custom Tracking | - | Tùy chỉnh Xboss |
| Miền | Domain | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mô tả đối tượng | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mô hình | Người dùng nhập | mặc định x_ | Luôn bắt buộc | Khóa khi theo điều kiện trên màn hình |
| Đơn hàng | Người dùng nhập | mặc định id | Luôn bắt buộc | Luôn sửa được |
| Thông tin | Người dùng nhập | - | - | Luôn sửa được |
| Trường | Người dùng nhập | mặc định _default_field_id | Luôn bắt buộc | Luôn sửa được |
| Loại | Hệ thống điền | mặc định Đối tượng Tùy chỉnh | - | Không sửa tay |
| Truy cập | Người dùng nhập | - | - | Luôn sửa được |
| Quy tắc truy cập | Người dùng nhập | - | - | Luôn sửa được |
| Đối tượng tạm thời | Người dùng nhập | - | - | Khóa khi theo điều kiện trên màn hình |
| Trong Ứng dụng | Tự tính | tự tính | - | Luôn sửa được |
| Lượt xem | Tự tính | tự tính | - | Luôn sửa được |
| M2X Create Edit Option Ids | Người dùng nhập | - | - | Luôn sửa được |
| Allow Check Modify Master Data | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Not Allow Modify Fields | Người dùng nhập | - | Khi Allow Check Modify Master Data là đúng | Luôn sửa được |
| Modify Lines | Người dùng nhập | - | - | Luôn sửa được |
| Hạn chế xóa tệp đính kèm | Người dùng nhập | mặc định default | - | Luôn sửa được |
| Miền xóa tệp đính kèm | Người dùng nhập | - | - | Luôn sửa được |
| Nhóm được xóa tệp đính kèm | Người dùng nhập | - | - | Luôn sửa được |
| Người dùng được xóa tệp đính kèm | Người dùng nhập | - | - | Luôn sửa được |
| Có luồng email | Người dùng nhập | mặc định False | - | Khóa khi Loại khác Đối tượng Tùy chỉnh |
| Có hoạt động email | Người dùng nhập | mặc định False | - | Khóa khi Loại khác Đối tượng Tùy chỉnh |
| Có danh sách hạn chế email | Người dùng nhập | mặc định False | - | Khóa khi Loại khác Đối tượng Tùy chỉnh |
| Abstract | Hệ thống điền | - | - | Không sửa tay |
| Kích hoạt Theo dõi Tùy chỉnh | Người dùng nhập | - | - | Luôn sửa được |
| Số lượng Trường Theo dõi | Tự tính | tự tính | - | Luôn sửa được |
| Theo dõi Tùy chỉnh Tự động | Tự tính | tự tính từ Kích hoạt Theo dõi Tùy chỉnh (có lưu) | - | Luôn sửa được |
| Miền | Tự tính | tự tính từ Theo dõi Tùy chỉnh Tự động (có lưu) | Khi Theo dõi Tùy chỉnh Tự động | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đối tượng Tùy chỉnh | Đối tượng tùy chỉnh |
| Đối tượng Cơ sở | Đối tượng cơ sở |

## Giá trị tự động điền

Lúc tạo mới:
- Mô hình: mặc định x_
- Đơn hàng: mặc định id
- Trường : mặc định _default_field_id
- Loại: mặc định Đối tượng Tùy chỉnh
- Allow Check Modify Master Data: mặc định False
- Hạn chế xóa tệp đính kèm: mặc định default
- Có luồng email: mặc định False
- Có hoạt động email: mặc định False
- Có danh sách hạn chế email: mặc định False

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Theo dõi Tùy chỉnh Tự động, Miền

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Create a Menu | luôn hiện | no one | - | có |
| Fill | luôn hiện | - | Tùy chỉnh Xboss | có |
| Empty | luôn hiện | - | Tùy chỉnh Xboss | có |
| Enable Check Modify Data | ẩn khi Allow Check Modify Master Data | - | Tùy chỉnh Xboss | có |
| Disable Check Modify Data | ẩn khi không Allow Check Modify Master Data | - | Tùy chỉnh Xboss | có |
| Update | ẩn khi không Theo dõi Tùy chỉnh Tự động | - | Tùy chỉnh Xboss | có |
| %(ir_model_fields_action)d | ẩn khi không Kích hoạt Theo dõi Tùy chỉnh | - | - | có |

#### Enable Check Modify Data
- Kích hoạt: nút Enable Check Modify Data trên Đối tượng Cơ sở
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Đối tượng Tùy chỉnh. Thiếu thì hệ thống báo "Only custom models can be modified."
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu không có dòng chỉnh sửa nào được chọn.
  2. Hệ thống lấy các quan hệ khóa ngoại từ mô hình liên quan.
  3. Hệ thống tạo danh sách các dòng chỉnh sửa mới dựa trên các quan hệ tìm được.
  4. Hệ thống cập nhật trường Cho phép Chỉnh sửa Dữ liệu Chính thành True.
  5. Hệ thống cập nhật danh sách dòng chỉnh sửa.
- Dữ liệu tự lấy: các quan hệ từ mô hình liên quan
- Kết quả: trường Cho phép Chỉnh sửa Dữ liệu Chính đổi giá trị; không sinh chứng từ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Update
- Kích hoạt: nút Update trên Đối tượng Tùy chỉnh
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Đối tượng Cơ sở. Thiếu thì hệ thống báo chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lọc các trường có khả năng theo dõi dựa trên miền điều kiện từ cấu hình Theo dõi Tùy chỉnh Tự động.
  2. Hệ thống cập nhật trạng thái theo dõi tùy chỉnh cho các trường thỏa mãn điều kiện.
  3. Hệ thống cập nhật trạng thái không theo dõi tùy chỉnh cho các trường không thỏa mãn điều kiện.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường Theo dõi Tùy chỉnh đổi giá trị; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Fill
- Kích hoạt: nút Fill trên Đối tượng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện lệnh lấp đầy thông tin dựa trên cấu hình tùy chỉnh của Xboss [Code]
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Empty
- Kích hoạt: nút Empty trên Đối tượng Cơ sở
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện hành vi chưa xác định [?]
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Disable Check Modify Data
- Kích hoạt: nút Disable Check Modify Data trên Đối tượng Tùy chỉnh
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Đối tượng Cơ sở.
- Các bước xử lý:
  1. Hệ thống thiết lập trường cho phép chỉnh sửa dữ liệu gốc thành False.
- Dữ liệu tự lấy: không có
- Kết quả: trường cho phép chỉnh sửa dữ liệu gốc đổi giá trị; Đối tượng Tùy chỉnh ở trạng thái Đối tượng Tùy chỉnh; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Mô hình | "The model name can only contain lowercase characters, digits, underscores and dots." | [?] |
| Lưu thay đổi Đơn hàng, Trường | "Unable to order by %s: fields used for ordering must be present on the model and stored." | [?] |
| Lưu | "Model %r contains module data and cannot be removed." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Each model must have a unique name." | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mô hình | Đối tượng Tùy chỉnh | Khóa khi theo điều kiện trên màn hình |
| Loại | Đối tượng Cơ sở | Không sửa tay |
| Đối tượng tạm thời | Đối tượng Tùy chỉnh | Khóa khi theo điều kiện trên màn hình |
| Có luồng email | Đối tượng Tùy chỉnh | Khóa khi Loại khác Đối tượng Tùy chỉnh |
| Có hoạt động email | Đối tượng Tùy chỉnh | Khóa khi Loại khác Đối tượng Tùy chỉnh |
| Có danh sách hạn chế email | Đối tượng Tùy chỉnh | Khóa khi Loại khác Đối tượng Tùy chỉnh |
| Abstract | Đối tượng Cơ sở | Không sửa tay |

Chi tiết về việc thêm và xóa:
*   Thêm: Hệ thống kiểm tra tên mô hình chỉ được chứa chữ thường, chữ số, dấu gạch nối và dấu chấm.
*   Xóa: Hệ thống cho phép xóa chứng từ ở trạng thái Đối tượng Tùy chỉnh.

> **Lưu ý:** Việc xóa sẽ thực hiện xóa dữ liệu liên quan bao gồm người theo dõi, tin nhắn và tệp đính kèm liên quan đến mô hình bị xóa.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống thực hiện tạo hành động cửa sổ cho chứng từ khác khi thực hiện các thao tác liên quan đến việc tạo hoặc ghi dữ liệu.

Chưa xác định [?] các chứng từ cụ thể, trạng thái hoặc bút toán Nợ/Có phát sinh sang kế toán, kho, dự án, lương từ dữ kiện được cung cấp.

## Báo cáo liên quan

Mức tin cậy: [Code]

### Model Overview

Vị trí mở báo cáo
Truy cập từ menu Mô hình.

Quyền xem
Chưa xác định [?].

Tham số lọc
Chưa xác định [?].

Nguồn dữ liệu và điều kiện chọn dòng
Dữ liệu lấy từ Mô hình.

Định dạng
PDF.

Khổ giấy
Chưa xác định [?].

In nhiều bản ghi
Chưa xác định [?].

Ngôn ngữ in
Chưa xác định [?].

Lưu bản in thành tệp đính kèm
Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| erp manager | có | có | có | có |
| user | - | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị ERP có quyền Đọc, Ghi, Tạo và Xóa trên mẫu dữ liệu. Người dùng cơ bản không có quyền truy cập.

Quy tắc lọc bản ghi áp dụng cho mọi người và nhóm. Hệ thống kiểm tra các quy tắc toàn cục, yêu cầu tất cả quy tắc phải thỏa mãn đồng thời. Đối với quy tắc nhóm, chỉ cần một quy tắc thỏa mãn.

Mẫu dữ liệu không có trường Công ty và không có quy tắc lọc theo công ty. Các chức năng như Tạo Menu bị giới hạn theo nhóm. Một số chức năng chạy quyền hệ thống cho phép vượt phân quyền như lấy dữ liệu và hiển thị tên hiển thị.

Vai trò Quản trị ERP có quyền thực hiện các thao tác trên mẫu dữ liệu. Vai trò Người dùng cơ bản không có quyền thực hiện các thao tác trên mẫu dữ liệu. Vai trò Không ai có quyền thực hiện các thao tác trên mẫu dữ liệu [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Trường | Danh sách dòng con của chứng từ | Trường |
| Truy cập | Danh sách dòng con của chứng từ | Truy cập mô hình |
| Quy tắc truy cập | Danh sách dòng con của chứng từ | Quy tắc truy cập |
| Lượt xem | Danh sách dòng con của chứng từ | Chế độ xem |
| M2X Create Edit Option Ids | Danh sách dòng con của chứng từ | - |
| Modify Lines | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MD-013 | Hệ thống sử dụng quyền hệ thống để truy vấn danh sách các mô hình có cấu hình theo dõi tùy chỉnh và lấy danh sách các trường được chọn. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/ir_model.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là cấu hình hệ thống và việc truy vấn cần quyền hệ xác định [?]. |
| HT-MD-014 | Hệ thống sử dụng quyền hệ thống để truy vấn dữ liệu cấu hình của các trường được theo dõi, đảm bảo lấy được đầy đủ thông tin cấu hình mà không bị giới hạn bởi quyền truy cập của người dùng. | Việc sử dụng quyền hệ thống ở đây là cần thiết để truy vấn các bảng cấu hình hệ thống, tránh việc người dùng không thấy được các trường cần thiết. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/ir_model.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi chuẩn của Odoo khi xử lý cấu hình hệ thống. |
| HT-MD-015 | Trường Abstract không xuất hiện trên bất kỳ giao diện nào trong hệ thống. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/ir_model.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/master_data/ir_model.md](../../_tech/master_data/ir_model.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
