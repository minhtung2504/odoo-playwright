---
title: purchase.order.advance.line
linh_vuc: Dự án & Thi công
loai: chung_tu
model: purchase.order.advance.line
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# purchase.order.advance.line

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chức năng quản lý các dòng đơn hàng đặt trước của đơn mua hàng.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo và quản lý các dòng đơn hàng đặt trước.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### purchase.order.advance.line: Dòng đơn hàng đặt trước: Hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: Có trường nào tự động điền không?; Dữ liệu tự động điền?
Hệ thống không có giá trị tự động điền ngoài giá trị người dùng nhập. Xem mục Giá trị tự động điền.

#### purchase.order.advance.line: Dòng đơn hàng đặt trước: Tôi có quyền gì đối với dòng thanh toán trước của đơn mua hàng?
Cách hỏi khác: Quyền hạn của tôi là gì?; Tôi có quyền gì?
Vai trò Người dùng có quyền Đọc, Ghi, Tạo và Xóa đối với dòng thanh toán trước của đơn mua hàng. Xem mục Phân quyền.

#### purchase.order.advance.line: Dòng đơn hàng đặt trước: Làm thế nào để sửa hoặc xóa dòng đơn hàng đặt trước?
Cách hỏi khác: Cách chỉnh sửa dòng đơn hàng?; Cách xóa dòng đơn hàng?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### purchase.order.advance.line: Dòng đơn hàng đặt trước: Hệ thống có quy tắc chặn nào khi tạo dòng đơn hàng không?
Cách hỏi khác: Có lỗi gì khi tạo đơn hàng không?; Quy tắc chặn?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### purchase.order.advance.line: dòng đơn hàng đặt trước của đơn mua hàng: hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: các trường tự động điền; dữ liệu tự động điền
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Đường dẫn menu: không có.
Danh mục cần khai báo trước:
- Đơn mua hàng (viết tắt: đơn mua)
- Currency
- Company
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:
- Tạo và quản lý các dòng đơn hàng mua trước.
- Cập nhật thông tin chi tiết cho từng dòng đơn hàng.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập vào menu chưa xác định [?].
2. Nhấn nút chưa xác định [?].
3. Nhập các thông tin vào các trường chưa xác định [?].
4. Nhấn nút chưa xác định [?].
Kết quả: Hệ thống tạo mới dòng đơn hàng đặt trước.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản mua trước đơn hàng
1. Tạo mới đơn hàng mua trước với các thông tin cơ bản.
2. Cập nhật thông tin chi tiết cho từng dòng đơn hàng.
3. Hệ thống tự điền các trường thông tin dựa trên dữ kiện đơn hàng.
4. Chứng từ được lưu lại trong hệ thống.
5. Bút toán Nợ/Có: Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Đơn mua hàng (viết tắt: đơn mua) | Purchase Order | Chọn đơn mua hàng. | Tùy chỉnh Xboss |
| Currency | Currency | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Company | Company | Chọn công ty. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Đơn mua hàng (viết tắt: đơn mua) | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Currency | Tự lấy | lấy từ Đơn mua hàng (viết tắt: đơn mua) | - | Luôn sửa được |
| Company | Tự lấy | lấy từ Đơn mua hàng (viết tắt: đơn mua) | - | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Thêm và xóa
Chưa xác định [?].

Xóa chứng từ
Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì mẫu dữ liệu có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết. Vai trò Người dùng có quyền Đọc, Ghi, Tạo và Xóa đối với dòng thanh toán trước của đơn mua hàng. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-043 | Trường đơn hàng không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/purchase_order_advance_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm hoặc các view cấu hình chưa được quét. |
| HT-DA-044 | Trường Tiền tệ không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/purchase_order_advance_line.md#trường) | Giữ nguyên. |
| HT-DA-045 | Trường Công ty không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/purchase_order_advance_line.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/purchase_order_advance_line.md](../../_tech/du_an_thi_cong/purchase_order_advance_line.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
