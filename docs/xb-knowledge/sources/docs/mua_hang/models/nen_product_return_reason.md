---
title: Lý do trả hàng
linh_vuc: Tồn kho & Sản xuất
loai: chung_tu
model: product.return.reason
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Lý do trả hàng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ này dùng để quản lý các lý do trả hàng.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo mới, cập nhật thông tin chi tiết và xóa lý do trả hàng.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Tiêu đề lý do trả hàng phải là duy nhất và không được trùng với mô tả.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Làm thế nào để tạo mới lý do trả hàng?
Cách hỏi khác: Cách tạo lý do trả hàng; Các bước tạo mới lý do trả hàng
Nhấn nút tạo mới tại menu Products Return Reasons và nhập thông tin vào trường Tiêu đề. Nhấn nút lưu để hệ thống tạo bản ghi mới.
Xem mục Tạo mới.

#### Hệ thống có cho phép xóa lý do trả hàng không?
Cách hỏi khác: Có xóa được lý do trả hàng không?; Xóa lý do trả hàng như thế nào?
Chưa xác định [?].
Xem mục Sửa và xóa theo trạng thái.

#### Làm thế nào để cập nhật thông tin cho lý do trả hàng?
Cách hỏi khác: Cách sửa lý do trả hàng; Cập nhật thông tin lý do trả hàng
Nhấn nút tạo mới hoặc chọn bản ghi hiện có để cập nhật thông tin chi tiết.
Xem mục Quy trình xử lý lý do trả hàng.

#### Lý do trả hàng: Các trường nào tự động điền khi tạo mới?
Cách hỏi khác: Trường nào tự động điền?
Trường Có hiệu lực mặc định là True.
Xem mục Giá trị tự động điền.

#### Làm thế nào để xem danh sách lý do trả hàng?
Cách hỏi khác: Xem lý do trả hàng ở đâu?
Truy cập menu Products Return Reasons để xem danh sách.
Xem mục Tạo mới.

#### Tại sao người dùng cơ bản không thể sửa lý do trả hàng?
Cách hỏi khác: Tại sao không sửa được?
Người dùng thuộc nhóm Người dùng cơ bản chỉ có quyền xem dữ liệu [?].
Xem mục Phân quyền.

#### Ai có quyền xóa lý do trả hàng?
Cách hỏi khác: Quyền xóa lý do trả hàng; Ai được xóa?
Người dùng thuộc nhóm Quản lý lý do trả hàng có quyền xem, tạo, sửa và xóa bản ghi. Người dùng thuộc nhóm Người dùng cơ bản chỉ có quyền xem. Xem mục Phân quyền.

#### Lý do trả hàng: Trường Có hiệu lực mặc định là gì khi tạo mới?
Cách hỏi khác: Giá trị mặc định của Có hiệu lực; Có hiệu lực mặc định là gì?
Trường Có hiệu lực mặc định là True khi tạo mới. Xem mục Giá trị tự động điền.

#### Lý do trả hàng: Các sản phẩm đã trả lại được lấy từ đâu?
Cách hỏi khác: Sản phẩm đã trả lại lấy từ đâu; Nguồn của sản phẩm đã trả lại?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Inventory ‣ Products ‣ Products Return Reasons.

Hệ thống yêu cầu khai báo các danh mục sau trước khi sử dụng:
- Tiêu đề

Không có tham số cần bật.

Không có quy định về cách cấp số chứng từ.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình xử lý lý do trả hàng

Các bước chính của chức năng:
1. Tạo mới lý do trả hàng.
2. Cập nhật thông tin chi tiết cho lý do trả hàng.
3. Xóa lý do trả hàng.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Products Return Reasons.
2. Nhấn nút tạo mới.
3. Nhập thông tin vào trường Tiêu đề.
4. Nhấn nút lưu.

Kết quả: Hệ thống tạo mới bản ghi Lý do trả hàng.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo mới lý do trả hàng
1. Người dùng tạo mới lý do trả hàng.
2. Hệ thống tự điền các trường chưa xác định [?].
3. Người dùng cập nhật thông tin chi tiết cho lý do trả hàng.
4. Hệ thống lưu trữ thông tin.

Chứng từ được sinh: Lý do trả hàng.
Bút toán: Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (6 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tiêu đề | Title | Nhập tiêu đề cho lý do trả hàng. | Tùy chỉnh Xboss |
| Có hiệu lực | Active | Ẩn hoặc hiện lý do trả hàng. | Tùy chỉnh Xboss |
| Các sản phẩm đã trả lại | Returned Products | Chọn các sản phẩm được trả lại. | Tùy chỉnh Xboss |
| Số lượng sản phẩm | Products Count | - | Tùy chỉnh Xboss |
| Mô tả | Description | Nhập mô tả chi tiết. | Tùy chỉnh Xboss |
| Dịch chuyển kho | Stock Moves | Stock Moves that concern this return reason | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tiêu đề | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Có hiệu lực | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Các sản phẩm đã trả lại | Tự tính | tự tính từ Dịch chuyển kho (có lưu) | - | Luôn sửa được |
| Số lượng sản phẩm | Tự tính | tự tính từ Các sản phẩm đã trả lại | - | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Dịch chuyển kho | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Có hiệu lực: mặc định True

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Các sản phẩm đã trả lại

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
| Lưu (ràng buộc cơ sở dữ liệu) | "The Title of the reason must be unique" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The title of the reason should not be the description" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Chi tiết thay đổi

*   Thêm/Xóa: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| return reason manager | có | có | có | có |

Hệ thống phân quyền dựa trên nhóm người dùng và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý lý do trả hàng có quyền xem, tạo, sửa và xóa bản ghi. Người dùng thuộc nhóm Người dùng cơ bản chỉ có quyền xem.

Quy tắc lọc bản ghi áp dụng cho mọi người [?]. Hệ thống kiểm tra quyền truy cập dựa trên sự kết hợp giữa quyền truy cập mẫu và quy tắc lọc. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các quy tắc.

Mẫu dữ liệu không có trường Công ty và không có quy tắc lọc theo Công ty. Các trường, nút và menu không bị ẩn theo nhóm [?]. Hệ thống có chức năng chạy quyền hệ thống để vượt phân quyền [?].

Vai trò Quản lý lý do trả hàng có quyền thực hiện các thao tác quản trị trên lý do trả hàng. Vai trò Người dùng cơ bản chỉ có quyền xem dữ liệu [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Dịch chuyển kho | Danh sách dòng con của chứng từ | Dịch chuyển kho |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MH-002 | Trường Số lượng sản phẩm không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/product_return_reason.md#trường) | Giữ nguyên. |
| HT-MH-003 | Trường Stock Moves không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến chức năng nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/mua_hang/product_return_reason.md#trường) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/mua_hang/product_return_reason.md](../../_tech/mua_hang/product_return_reason.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
