---
title: Dòng yêu cầu mua hàng
linh_vuc: Mua hàng
loai: chung_tu
model: purchase.requisition.line
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Dòng yêu cầu mua hàng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Dòng yêu cầu mua hàng không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới dòng yêu cầu mua hàng, cập nhật thông tin chi tiết, lưu và xác nhận thông tin.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### Dòng yêu cầu mua hàng: Tôi có thể chỉnh sửa đơn giá khi nào?
Cách hỏi khác: Khi nào được sửa đơn giá?; Đơn giá bị khóa khi nào?
Người dùng có thể chỉnh sửa đơn giá khi trạng thái là Draft, Cancel hoặc Done. Các trạng thái khác bị khóa [?]. Xem mục Sửa và xóa theo trạng thái.

#### Dòng yêu cầu mua hàng: Tại sao hệ thống không cho xác nhận đơn hàng?
Cách hỏi khác: Lỗi xác nhận đơn hàng; Tại sao không xác nhận được?
Hệ thống không cho phép xác nhận đơn hàng nếu đơn giá bằng hoặc nhỏ hơn 0.0 khi trạng thái không thuộc Draft, Cancel, Done và thuộc loại sao chép số lượng. Xem mục Sửa và xóa theo trạng thái.

#### Dòng yêu cầu mua hàng: Khi đổi sản phẩm thì hệ thống tự động cập nhật những gì?
Cách hỏi khác: Đổi sản phẩm thì hiện gì?; Sản phẩm thay đổi thì gì tự nhảy?
Hệ thống tự động điền Số lượng, Đơn vị tính sản phẩm và Ngày đã lên lịch. Xem mục Giá trị tự động điền.

#### Dòng yêu cầu mua hàng: Khi lưu chứng từ, những trường nào sẽ được hệ thống tự động tính toán?
Cách hỏi khác: Lưu xong thì cái gì tự nhảy?; Các trường tự động điền khi lưu?
Hệ thống tự động điền Đơn vị tính sản phẩm, Subtotal và Total. Xem mục Giá trị tự động điền.

#### Dòng yêu cầu mua hàng: Khi tạo mới dòng yêu cầu mua hàng, hệ thống có liên kết với thông tin nào khác không?
Cách hỏi khác: Tạo yêu cầu mua hàng có tạo gì khác không?; Liên kết với bảng giá không?
Hệ thống tự động tạo thông tin trên Bảng giá nhà cung cấp khi tạo Dòng yêu cầu mua hàng. Xem mục Liên kết phân hệ khác.

#### Dòng yêu cầu mua hàng: Những trường nào tự động điền khi chọn sản phẩm?
Cách hỏi khác: Chọn sản phẩm thì hệ thống điền gì?; Sản phẩm tự điền trường nào
Khi đổi Sản phẩm, hệ thống tự động điền Số lượng, Đơn vị tính sản phẩm và Ngày đã lên lịch.
Xem mục Giá trị tự động điền.

#### Dòng yêu cầu mua hàng: Ai có quyền xóa dòng yêu cầu mua hàng?
Cách hỏi khác: Ai được xóa dòng yêu cầu mua hàng?; Quyền xóa dòng yêu cầu mua hàng
Người dùng thuộc nhóm Người mua hàng có quyền Xóa đối với Dòng yêu cầu mua hàng.
Xem mục Phân quyền.

#### Dòng yêu cầu mua hàng: Hệ thống tự động tạo thông tin gì khi tạo mới?
Cách hỏi khác: Tạo mới dòng yêu cầu mua hàng có tự tạo gì không?; Liên kết với bảng giá khi tạo mới
Khi tạo Dòng yêu cầu mua hàng, hệ thống tự động tạo thông tin trên Bảng giá nhà cung cấp.
Xem mục Liên kết phân hệ khác.

#### Dòng yêu cầu mua hàng: Tại sao hệ thống không cho xác nhận đơn hàng?
Cách hỏi khác: Lỗi không xác nhận đơn hàng; Tại sao không xác nhận được đơn hàng
Hệ thống không cho xác nhận đơn hàng nếu đơn giá bằng hoặc nhỏ hơn 0.0 khi trạng thái không thuộc Draft, Cancel, Done và thuộc loại sao chép số lượng.
Xem mục Sửa và xóa theo trạng thái.

#### Dòng yêu cầu mua hàng: Những trường nào được cập nhật khi nhấn lưu?
Cách hỏi khác: Lưu dòng yêu cầu mua hàng thì trường nào thay đổi?; Cập nhật khi lưu
Khi lưu, hệ thống cập nhật Đơn vị tính sản phẩm, Subtotal và Total.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Đường dẫn menu: không có
Danh mục cần khai báo trước:
* Tiền tệ
* Kế hoạch vật tư
Cách cấp số chứng từ: không có

## Quy trình

Dòng yêu cầu mua hàng không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới dòng yêu cầu mua hàng.
2. Cập nhật thông tin chi tiết cho dòng yêu cầu mua hàng.
3. Lưu và xác nhận thông tin dòng yêu cầu mua hàng.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập vào menu chưa xác định [?].
2. Nhấn nút chưa xác định [?].
3. Nhập các thông tin vào các trường bắt buộc chưa xác định [?].
4. Nhấn nút chưa xác định [?].
Kết quả: Hệ thống tạo mới dòng yêu cầu mua hàng.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới Dòng yêu cầu mua hàng

1. Tạo mới Dòng yêu cầu mua hàng.
2. Cập nhật thông tin chi tiết cho Dòng yêu cầu mua hàng.
3. Lưu và xác nhận thông tin Dòng yêu cầu mua hàng.

Khi tạo Dòng yêu cầu mua hàng, hệ thống tự động tạo thông tin trên Bảng giá nhà cung cấp.

Số liệu minh họa:
- Số lượng: 10
- Đơn giá: 100.000
- Tổng cộng: 1.000.000

Chưa xác định [?] các bút toán hoặc phiếu kho phát sinh sang kế toán, kho, dự án, lương từ hành động này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (6 trường); 10 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Số lượng đã đặt | Ordered Quantities | Lưu số lượng hàng hóa đã đặt mua. | Chuẩn bị ghi đè |
| Dòng bút toán | Journal Items | Hiển thị danh sách các dòng bút toán. | Tùy chỉnh Xboss |
| Subtotal | Subtotal | Tính tổng tiền cho từng mặt hàng. | Tùy chỉnh Xboss |
| Total | Total | Tính tổng giá trị đơn hàng. | Tùy chỉnh Xboss |
| Currency | Currency | Chọn loại tiền tệ cho giao dịch. | Tùy chỉnh Xboss |
| Material Plan | Material Plan | Liên kết với kế hoạch vật tư tương ứng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Số lượng đã đặt | Tự tính | tự tính | - | Luôn sửa được |
| Dòng bút toán | Người dùng nhập | - | - | Luôn sửa được |
| Subtotal | Tự tính | tự tính từ Số lượng, Đơn giá (có lưu) | - | Luôn sửa được |
| Total | Tự tính | tự tính từ Số lượng, Đơn giá (có lưu) | - | Luôn sửa được |
| Currency | Tự lấy | lấy từ Hợp đồng mua hàng | - | Luôn sửa được |
| Material Plan | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền


Khi chọn hoặc đổi trường trên form:
- Khi đổi Sản phẩm: hệ thống điền Số lượng, Đơn vị tính sản phẩm, Ngày đã lên lịch

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Đơn vị tính sản phẩm, Subtotal, Total

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Đơn giá | Draft, Cancel, Done | Cho phép chỉnh sửa |
| Đơn giá | Khác | Bị khóa [?] |

| Hành động | Điều kiện |
| :--- | :--- |
| Thêm dòng | Cho phép khi trạng thái không thuộc Draft, Cancel, Done [Code] |
| Xóa dòng | Cho phép khi trạng thái không thuộc Draft, Cancel, Done [Code] |
| Xóa chứng từ | Cho phép khi trạng thái không thuộc Draft, Cancel, Done [Code] |

> **Lưu ý:** Hệ thống không cho phép xác nhận đơn hàng nếu đơn giá bằng hoặc nhỏ hơn 0.0 khi trạng thái không thuộc Draft, Cancel, Done và thuộc loại sao chép số lượng.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [?]

### Liên kết phân hệ khác

Khi tạo Dòng yêu cầu mua hàng, hệ thống tự động tạo thông tin trên Bảng giá nhà cung cấp.

Chưa xác định [?] các bút toán hoặc phiếu kho phát sinh sang kế toán, kho, dự án, lương từ hành động này.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User | có | có | có | có |
| Administrator | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người mua hàng có quyền Đọc, Ghi, Tạo và Xóa đối với Dòng yêu cầu mua hàng. Nhóm Quản lý mua hàng kế thừa quyền từ nhóm Người mua hàng nhưng chỉ có quyền Đọc.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép thấy dữ liệu thuộc công ty đang chọn. Vì mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty, hệ thống đảm bảo tính riêng tư giữa các đơn vị. Các trường, nút và menu sẽ được ẩn hoặc hiện dựa trên nhóm người dùng.

Hệ thống hỗ trợ các chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết, ví dụ như chức năng Tạo thông tin nhà cung cấp.

> **Lưu ý:** Các quyền cụ thể cho từng vai trò khác ngoài các nhóm trên chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Thông tin nhà cung cấp | Danh sách dòng con của chứng từ | Bảng giá nhà cung cấp |
| Dòng bút toán | Danh sách dòng con của chứng từ | Hạng mục bút toán |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MH-001 | Trường Tiền tệ không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để phục vụ tính toán và lưu trữ dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/purchase_requisition_line.md#trường) | Giữ nguyên vì trường này được thiết lập để tự động cập nhật từ yêu cầu mua hàng. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/mua_hang/purchase_requisition_line.md](../../_tech/mua_hang/purchase_requisition_line.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
