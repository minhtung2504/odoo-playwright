---
title: sale.order.advance.line
linh_vuc: Dự án & Thi công
loai: chung_tu
model: sale.order.advance.line
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# sale.order.advance.line

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ này dùng để tạo mới dòng đơn hàng đặt trước.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### sale.order.advance.line: Dòng thanh toán trước: Người dùng nội bộ có quyền gì?
**Cách hỏi khác:** Quyền của người dùng nội bộ là gì?
Người dùng thuộc nhóm **Người dùng nội bộ** có quyền **Đọc**, **Ghi**, **Tạo** và **Xóa** đối với các dòng thanh toán trước của đơn hàng.
Xem mục Phân quyền.

#### sale.order.advance.line: Dòng thanh toán trước: Hệ thống có tự động điền thông tin nào không?
**Cách hỏi khác:** Có trường nào tự động điền không?
Hệ thống không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

#### sale.order.advance.line: Dòng thanh toán trước: Làm thế nào để tạo mới?
**Cách hỏi khác:** Cách tạo dòng thanh toán trước?
Chưa xác định [?].
Xem mục Tạo mới.

#### sale.order.advance.line: Dòng thanh toán trước: Làm thế nào để sửa hoặc xóa?
**Cách hỏi khác:** Cách xóa dòng thanh toán trước?
Chưa xác định [?].
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mở chứng từ tại: không có.
Danh mục cần khai báo trước:
* Đơn hàng
* Tiền tệ
* Công ty
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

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

### Kịch bản đặt hàng trả trước
Chứng từ này không có trường trạng thái.
Các bước chính của chức năng:
- [?] chưa xác định.

Hệ thống tự điền các trường sau:
- [?] chưa xác định.

Chứng từ được sinh:
- [?] chưa xác định.

Bút toán Nợ/Có:
- [?] chưa xác định.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Sale Order | Sale Order | Chọn đơn bán hàng. | Tùy chỉnh Xboss |
| Currency | Currency | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Company | Company | Nhập công ty quản lý. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Sale Order | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Currency | Tự lấy | lấy từ Sale Order | - | Luôn sửa được |
| Company | Tự lấy | lấy từ Sale Order | - | Luôn sửa được |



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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng nội bộ có quyền Đọc, Ghi, Tạo và Xóa đối với các dòng thanh toán trước của đơn hàng.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên các nhóm người dùng được gán cho tài khoản. Đối với dữ liệu đa công ty, hệ thống có trường Công ty và áp dụng quy tắc lọc theo công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng được gán. Hệ thống hỗ trợ các chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền khi cần thiết. Vai trò cụ thể của từng nhóm người dùng chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-051 | Trường Đơn hàng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để liên kết dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/sale_order_advance_line.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |
| HT-DA-052 | Trường Tiền tệ không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc thao tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/sale_order_advance_line.md#trường) | Giữ nguyên vì trường này không có trên giao diện nhưng vẫn cần thiết cho logic xử lý nội bộ. |
| HT-DA-053 | Trường Công ty không xuất hiện trên bất kỳ giao diện nào. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/sale_order_advance_line.md#trường) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/sale_order_advance_line.md](../../_tech/du_an_thi_cong/sale_order_advance_line.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
