---
title: consumed.material
linh_vuc: Dự án & Thi công
loai: chung_tu
model: consumed.material
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# consumed.material

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): không có
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): chưa xác định
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### consumed.material: Vật tư tiêu thụ: trường Quantity có tự động điền không?
Cách hỏi khác: mặc định số lượng là bao nhiêu; giá trị mặc định của Quantity
Hệ thống mặc định giá trị là 1.0 khi tạo mới.
Xem mục Giá trị tự động điền.

#### consumed.material: Vật tư tiêu thụ: khi chọn sản phẩm hệ thống tự điền những thông tin nào?
Cách hỏi khác: đổi sản phẩm thì thông tin gì thay đổi; tự động điền khi chọn Product
Hệ thống tự điền Description và Unit of Measure khi người dùng chọn hoặc đổi trường Product.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Không có.

Danh mục cần khai báo trước:
- Sản phẩm
- Đơn vị tính
- Kế hoạch vật tư tiêu thụ
- Công ty

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ tiêu thụ vật tư không chứa thông tin về các nút, số chứng từ, trường bắt buộc, hay đường dẫn menu, các nội dung hướng dẫn thao tác chưa xác định [?].

## Kịch bản minh họa

Kịch bản này mô tả việc ghi nhận nguyên liệu tiêu thụ từ kho.

1. Người dùng tạo chứng từ tiêu thụ nguyên liệu.
2. Hệ thống tự điền các trường dựa trên cấu hình và dữ liệu tồn kho.
3. Người dùng xác nhận chứng từ.
4. Hệ thống tạo chứng từ liên quan.

Bút toán:
- Nợ: Tài khoản lấy từ trường cấu hình tương ứng.
- Có: Tài khoản lấy từ trường cấu hình tương ứng.

> **Lưu ý:** Các bước thực hiện cụ thể của chức năng chưa xác định [?].

## Các trường

Chưa tìm thấy bản dịch tiếng Việt của module; hai cột nhãn dùng chuỗi gốc trong mã nguồn.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (6 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Product | Product | Chọn sản phẩm. | Tùy chỉnh Xboss |
| Description | Description | Mô tả sản phẩm. | Tùy chỉnh Xboss |
| Quantity | Quantity | Số lượng sản phẩm. | Tùy chỉnh Xboss |
| Unit of Measure | Unit of Measure | Đơn vị tính sản phẩm. | Tùy chỉnh Xboss |
| Consumed Material Plan Task | Consumed Material Plan Task | Chọn công việc dự án. | Tùy chỉnh Xboss |
| Company Id | Company Id | Mã công ty. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Product | Người dùng nhập | - | - | Luôn sửa được |
| Description | Người dùng nhập | điền khi đổi Product | - | Luôn sửa được |
| Quantity | Người dùng nhập | mặc định 1.0 | - | Luôn sửa được |
| Unit of Measure | Người dùng nhập | điền khi đổi Product | - | Luôn sửa được |
| Consumed Material Plan Task | Người dùng nhập | - | - | Luôn sửa được |
| Company Id | Tự lấy | lấy từ Consumed Material Plan Task | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Quantity: mặc định 1.0

Khi chọn hoặc đổi trường trên form:
- Khi đổi Product: hệ thống điền Description, Unit of Measure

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

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

| Nhóm trường | Khả năng thêm/xóa |
| :--- | :--- |
| - | - |

| Nhóm trường | Khả năng xóa chứng từ |
| :--- | :--- |
| - | - |

Chưa xác định [?] các trường có thể sửa hoặc xóa tại các trạng thái khác nhau.
Chưa xác định [?] điều kiện thêm hoặc xóa dữ liệu.
Chưa xác định [?] trạng thái cho phép xóa chứng từ.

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
| User | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng dự án có quyền Đọc, Ghi, Tạo và Xóa đối với dữ liệu Vật tư tiêu thụ.

Quy tắc lọc bản ghi áp dụng cho mọi người đảm bảo người dùng chỉ thấy dữ liệu thuộc công ty đang chọn hoặc không thuộc công ty nào. Hệ thống hỗ trợ đa công ty vì mẫu dữ liệu có trường Công ty và có quy tắc lọc theo công ty. Các quyền truy cập được gộp từ nhóm người dùng và các nhóm kế thừa.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết. Vai trò cụ thể của người dùng trong các tác vụ khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-032 | Trường Sản phẩm không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/consumed_material.md#trường) | Giữ nguyên. |
| HT-DA-033 | Trường Mô tả không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị trường này không ảnh hưởng đến dữ liệu kế toán hoặc quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/consumed_material.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các chức năng mở rộng trong tương lai. |
| HT-DA-034 | Trường Số lượng không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu cho trường Số lượng trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/consumed_material.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các tính toán nội bộ hoặc chưa được gán vào giao diện. |
| HT-DA-035 | Trường Đơn vị tính sản phẩm không xuất hiện trên bất kỳ giao diện người dùng nào. | Việc thiếu hiển thị này không ảnh hưởng đến tính toán hoặc quy trình nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/consumed_material.md#trường) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/consumed_material.md](../../_tech/du_an_thi_cong/consumed_material.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
