---
title: Quy tắc tồn kho
linh_vuc: Tồn kho & Sản xuất
loai: chung_tu
model: stock.rule
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Quy tắc tồn kho

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quy tắc tồn kho dùng để quản lý việc điều chuyển hàng hóa giữa các kho.
- [Ai thao tác](#phân-quyền): Nhóm Quản lý kho và Nhóm Quản lý bán hàng có quyền xem tạo sửa xóa quy tắc kho.
- [Quy trình](#quy-trình): Người dùng chọn Quy tắc tồn kho từ menu rồi nhấn nút Tạo để nhập thông tin và Lưu.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Lưu thay đổi Công ty báo Rule %s belongs to %s while the route belongs to %s.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống tự động tạo phiếu dịch chuyển kho khi phát sinh từ quy tắc tồn kho.

## Hỏi đáp nhanh

#### Quy tắc tồn kho: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: Các trường mặc định khi tạo mới; thông tin tự động điền
Hệ thống mặc định các giá trị sau: Đang hoạt động là True, Thông báo nhóm thu mua là Thông báo, Hành động là Kéo từ, Trình tự là 20, Phương thức cung ứng là Lấy từ tồn kho, Thời gian hoàn thành là 0, Huỷ dịch chuyển tiếp theo là False, Thông báo của đơn vị vận chuyển là False và Dịch chuyển tự động là Hoạt động thủ công. Trường Công ty được tự điền lúc tạo mới và khi đổi Tuyến cung ứng hoặc Công ty.
Xem mục Giá trị tự động điền.

#### Quy tắc tồn kho: Khi thay đổi Loại hoạt động thì hệ thống làm gì?
Cách hỏi khác: Đổi loại hoạt động thì sao; thay đổi loại hoạt động
Hệ thống tự động điền Vị trí đích và Vị trí nguồn khi thay đổi Loại hoạt động.
Xem mục Giá trị tự động điền.

#### Quy tắc tồn kho: Khi thay đổi Tuyến cung ứng hoặc Công ty thì hệ thống làm gì?
Cách hỏi khác: Đổi tuyến cung ứng thì sao; thay đổi công ty
Hệ thống tự động điền Loại hoạt động khi thay đổi Tuyến cung ứng hoặc Công ty.
Xem mục Giá trị tự động điền.

#### Quy tắc tồn kho: Quy tắc tồn kho có trường trạng thái không?
Cách hỏi khác: Trạng thái của quy tắc tồn kho; quy tắc tồn kho có trạng thái không
Quy tắc tồn kho không có trường trạng thái.
Xem mục Quy trình.

#### Quy tắc tồn kho: Hệ thống tự động tạo phiếu dịch chuyển kho khi nào?
Cách hỏi khác: Khi nào tạo phiếu dịch chuyển; tự động tạo phiếu dịch chuyển
Hệ thống tự động tạo phiếu dịch chuyển kho khi phát sinh từ quy tắc tồn kho.
Xem mục Liên kết phân hệ khác.

#### Quy tắc tồn kho: Khi đổi Loại hoạt động, hệ thống tự điền những trường nào?
Cách hỏi khác: Đổi Loại hoạt động thì hiện ra gì?; Thay đổi Loại hoạt động tự điền trường nào?
Hệ thống tự điền Vị trí đích và Vị trí nguồn khi đổi Loại hoạt động. Xem mục Giá trị tự động điền.

#### Quy tắc tồn kho: Khi đổi Tuyến cung ứng hoặc Công ty, hệ thống tự điền trường nào?
Cách hỏi khác: Thay đổi Tuyến cung ứng tự điền gì?; Đổi Công ty thì hệ thống điền gì?
Hệ thống tự điền Loại hoạt động khi đổi Tuyến cung ứng hoặc Công ty. Xem mục Giá trị tự động điền.

#### Quy tắc tồn kho: Các trường nào mặc định khi tạo mới quy tắc?
Cách hỏi khác: Giá trị mặc định của quy tắc tồn kho là gì?; Các trường mặc định khi tạo mới?
Hệ thống mặc định Đang hoạt động là True, Thông báo nhóm thu mua là Thông báo, Hành động là Kéo từ, Trình tự là 20, Phương thức cung ứng là Lấy từ tồn kho, Thời gian hoàn thành là 0, Huỷ dịch chuyển tiếp theo là False, Thông báo của đơn vị vận chuyển là False và Dịch chuyển tự động là Hoạt động thủ công. Xem mục Giá trị tự động điền.

#### Quy tắc tồn kho: Ai có quyền xem, tạo, sửa và xóa quy tắc kho?
Cách hỏi khác: Ai được quyền quản trị quy tắc kho?; Phân quyền cho quy tắc tồn kho như thế nào?
Nhóm Quản lý kho và Nhóm Quản lý bán hàng có quyền xem, tạo, sửa và xóa quy tắc kho. Nhóm Nhân viên bán hàng chỉ có quyền xem quy tắc kho. Xem mục Phân quyền.

#### Quy tắc tồn kho: Hệ thống có tạo phiếu dịch chuyển kho tự động không?
Cách hỏi khác: Quy tắc tồn kho có tạo phiếu dịch chuyển không?; Có tự động tạo phiếu dịch chuyển kho không?
Hệ thống tự động tạo phiếu dịch chuyển kho khi phát sinh từ quy tắc tồn kho. Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

Mở quy tắc tồn kho tại menu: Inventory ‣ Configuration ‣ Warehouse Management ‣ Rules.

Các danh mục cần khai báo trước gồm:
- Nhóm thu mua cố định
- Công ty
- Vị trí đích
- Vị trí nguồn
- Tuyến cung ứng
- Công ty của tuyến cung ứng
- Loại hoạt động
- Địa chỉ đối tác
- Kho hàng
- Kho hàng để thông báo

Các trường bắt buộc nhập khi tạo quy tắc:
- Tên
- Hành động
- Vị trí đích
- Tuyến cung ứng
- Phương thức cung ứng
- Loại hoạt động
- Dịch chuyển tự động

Không có tham số cần bật.
Không có cách cấp số chứng từ.

## Quy trình

Quy tắc tồn kho không có trường trạng thái.

Các bước chính của chức năng:
- Thiết lập quy tắc tồn kho để quản lý việc điều chuyển hàng hóa giữa các kho.
- Xác định các điều kiện về loại sản phẩm, kho nguồn và kho đích.
- Thiết lập các quy tắc về số lượng và phương thức điều chuyển.
- Hệ thống kiểm tra và áp dụng quy tắc khi thực hiện các nghiệp vụ liên quan đến tồn kho.

## Hướng dẫn thao tác

1. Chọn mục Quy tắc tồn kho từ menu.
2. Nhấn nút Tạo.
3. Nhập các thông tin bắt buộc:
   - Tên
   - Hành động
   - Vị trí đích
   - Tuyến cung ứng
   - Phương thức cung ứng
   - Loại hoạt động
   - Dịch chuyển tự động
4. Nhấn Lưu.
Kết quả: Hệ thống tạo mới bản ghi Quy tắc tồn kho với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản điều chuyển hàng hóa theo quy tắc tồn kho

Quy trình thực hiện:
1. Thiết lập quy tắc tồn kho để quản lý việc điều chuyển hàng hóa giữa các kho.
2. Xác định các điều kiện về loại sản phẩm, kho nguồn và kho đích.
3. Thiết lập các quy tắc về số lượng và phương thức điều chuyển.
4. Hệ thống kiểm tra và áp dụng quy tắc khi thực hiện các nghiệp vụ liên quan đến tồn kho.
5. Hệ thống tự động tạo phiếu dịch chuyển kho khi phát sinh từ quy tắc tồn kho.

Số liệu minh họa:
- Sản phẩm: Sản phẩm A
- Kho nguồn: Kho A
- Kho đích: Kho B
- Số lượng: 10
- Quy tắc: Áp dụng cho Sản phẩm A khi chuyển từ Kho A sang Kho B.

Trạng thái và loại phiếu dịch chuyển kho chưa xác định [?].
Bút toán Nợ/Có của phiếu dịch chuyển kho chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (21 trường); 2 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Điền tên cho hoạt động và nguồn gốc đóng gói. | Chuẩn Odoo |
| Đang hoạt động | Active | Ẩn quy tắc mà không xóa khỏi hệ thống. | Chuẩn Odoo |
| Thông báo nhóm thu mua | Propagation of Procurement Group | - | Chuẩn Odoo |
| Nhóm thu mua cố định | Fixed Procurement Group | - | Chuẩn Odoo |
| Hành động | Action | - | Chuẩn Odoo |
| Trình tự | Sequence | - | Chuẩn Odoo |
| Công ty | Company | - | Chuẩn Odoo |
| Vị trí đích | Destination Location | - | Chuẩn Odoo |
| Vị trí nguồn | Source Location | - | Chuẩn Odoo |
| Tuyến cung ứng | Route | - | Chuẩn Odoo |
| Công ty của tuyến cung ứng | Route Company | - | Chuẩn Odoo |
| Phương thức cung ứng | Supply Method | Chọn cách lấy hàng từ kho hoặc kích hoạt quy tắc khác. | Chuẩn Odoo |
| Loại hoạt động | Operation Type | - | Chuẩn Odoo |
| Miền mã kiểu lấy hàng | Picking Type Code Domain | - | Chuẩn Odoo |
| Thời gian hoàn thành | Lead Time | Tính toán ngày dự kiến hoàn thành dựa trên thời gian này. | Chuẩn Odoo |
| Địa chỉ đối tác | Partner Address | Địa chỉ giao hàng cho đối tác. | Chuẩn Odoo |
| Huỷ dịch chuyển tiếp theo | Cancel Next Move | Tự động hủy dịch chuyển tiếp theo khi quy tắc này bị hủy. | Chuẩn Odoo |
| Kho hàng | Warehouse | - | Chuẩn Odoo |
| Kho hàng để thông báo | Warehouse to Propagate | Kho hàng để gửi thông báo khi tạo dịch chuyển. | Chuẩn Odoo |
| Dịch chuyển tự động | Automatic Move | Xác định cách hệ thống xử lý dịch chuyển tự động. | Chuẩn Odoo |
| Thông báo quy tắc | Rule Message | - | Chuẩn Odoo |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Thông báo nhóm thu mua | Người dùng nhập | mặc định Thông báo | - | Luôn sửa được |
| Nhóm thu mua cố định | Người dùng nhập | - | Khi Thông báo nhóm thu mua là Cố định | Luôn sửa được |
| Hành động | Người dùng nhập | mặc định Kéo từ | Luôn bắt buộc | Luôn sửa được |
| Trình tự | Người dùng nhập | mặc định 20 | - | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code]; tự điền lúc tạo mới; điền khi đổi Tuyến cung ứng, Công ty | Khi Hành động là Đẩy tới | Luôn sửa được |
| Vị trí đích | Người dùng nhập | điền khi đổi Loại hoạt động | Luôn bắt buộc | Luôn sửa được |
| Vị trí nguồn | Người dùng nhập | điền khi đổi Loại hoạt động | Khi Hành động thuộc [Kéo từ, Đẩy tới, Kéo và đẩy] | Luôn sửa được |
| Tuyến cung ứng | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Công ty của tuyến cung ứng | Tự lấy | lấy từ Tuyến cung ứng | - | Luôn sửa được |
| Phương thức cung ứng | Người dùng nhập | mặc định Lấy từ tồn kho | Luôn bắt buộc | Luôn sửa được |
| Loại hoạt động | Người dùng nhập | điền khi đổi Tuyến cung ứng, Công ty | Luôn bắt buộc | Luôn sửa được |
| Miền mã kiểu lấy hàng | Tự tính | tự tính từ Hành động | - | Luôn sửa được |
| Thời gian hoàn thành | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Địa chỉ đối tác | Người dùng nhập | - | - | Luôn sửa được |
| Huỷ dịch chuyển tiếp theo | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Kho hàng | Người dùng nhập | - | - | Luôn sửa được |
| Kho hàng để thông báo | Người dùng nhập | - | - | Luôn sửa được |
| Dịch chuyển tự động | Người dùng nhập | mặc định Hoạt động thủ công | Luôn bắt buộc | Luôn sửa được |
| Thông báo quy tắc | Tự tính | tự tính từ Hành động, Vị trí đích, Vị trí nguồn, Loại hoạt động | - | Khóa khi luôn khóa trên một số màn hình |

### Trường lựa chọn

Giá trị của Thông báo nhóm thu mua:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Để trống | - |
| Thông báo | - |
| Cố định | - |

Giá trị của Hành động:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Kéo từ | - |
| Đẩy tới | - |
| Kéo và đẩy | - |

Giá trị của Phương thức cung ứng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Lấy từ tồn kho | - |
| Kích hoạt một quy tắc khác | - |
| Lấy từ tồn kho, nếu không có, kích hoạt quy tắc khác | - |

Giá trị của Dịch chuyển tự động:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Hoạt động thủ công | - |
| Không có bước nào được thêm tự động | - |

## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True
- Thông báo nhóm thu mua: mặc định Thông báo
- Hành động: mặc định Kéo từ
- Trình tự: mặc định 20
- Công ty: mặc định tính lúc tạo mới [Code]; tự điền lúc tạo mới; điền khi đổi Tuyến cung ứng, Công ty
- Phương thức cung ứng: mặc định Lấy từ tồn kho
- Thời gian hoàn thành: mặc định 0
- Huỷ dịch chuyển tiếp theo: mặc định False
- Thông báo của đơn vị vận chuyển: mặc định False
- Dịch chuyển tự động: mặc định Hoạt động thủ công

Khi chọn hoặc đổi trường trên form:
- Khi đổi Loại hoạt động: hệ thống điền Vị trí đích, Vị trí nguồn
- Khi đổi Tuyến cung ứng, Công ty: hệ thống điền Loại hoạt động

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Công ty | "Rule %s belongs to %s while the route belongs to %s." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Thông báo quy tắc | Khóa khi luôn khóa trên một số màn hình | Không thể chỉnh sửa |
| - | - | - |

Chi tiết điều kiện:
- Thông báo quy tắc: Không thể chỉnh sửa khi trạng thái bị khóa trên một số màn hình [Code].
- Xóa chứng từ: Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Hệ thống thực hiện tạo phiếu dịch chuyển kho khi thực hiện các thao tác liên quan đến quy tắc tồn kho.

Quy trình thực hiện:
1. Hệ thống tự động tạo phiếu dịch chuyển kho khi phát sinh từ quy tắc tồn kho.
2. Trạng thái và loại phiếu dịch chuyển kho chưa xác định [?].
3. Bút toán Nợ/Có của phiếu dịch chuyển kho chưa xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User | có | - | - | - |
| Administrator | có | có | có | có |
| user | có | - | - | - |
| Administrator | có | có | có | có |
| User: Own Documents Only | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn dựa trên quy tắc lọc theo trường công ty. Quy tắc lọc này áp dụng cho mọi người.

Quyền truy cập được gộp từ các nhóm người dùng. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có các chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền.

Nhóm Quản lý kho có quyền xem, tạo, sửa và xóa quy tắc kho. Nhóm Nhân viên bán hàng chỉ có quyền xem quy tắc kho. Nhóm Quản lý bán hàng có quyền xem, tạo, sửa và xóa quy tắc kho. [?]

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/kho_san_xuat/stock_rule.md](../../_tech/kho_san_xuat/stock_rule.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
