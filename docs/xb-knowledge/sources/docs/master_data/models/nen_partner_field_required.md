---
title: Trường đối tác bắt buộc
linh_vuc: -
loai: chung_tu
model: partner.field.required
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Trường đối tác bắt buộc

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ này dùng để quản lý thông tin đối tác.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng nhập thông tin vào trường Đối tác và lưu chứng từ.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Trường đối tác bắt buộc: Khi nào có thể sửa thông tin đối tác?
Cách hỏi khác: Sửa đối tác khi nào; Điều kiện sửa đối tác?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Trường đối tác bắt buộc: Hệ thống tự động điền những gì khi tạo mới?
Cách hỏi khác: Các trường tự động điền; Tạo mới tự động điền gì?
Hệ thống mặc định Trình tự là 10 và Hoạt động là True.
Xem mục Giá trị tự động điền.

#### Trường đối tác bắt buộc: Các trường nào tự động điền khi tạo mới?
Cách hỏi khác: Trường nào tự động điền; giá trị mặc định khi tạo mới
Trường Trình tự mặc định là 10 và trường Hoạt động mặc định là True. Xem mục Giá trị tự động điền.

#### Trường đối tác bắt buộc: Có thể xóa chứng từ khi nào?
Cách hỏi khác: Khi nào được xóa chứng từ; điều kiện xóa chứng từ
Cho phép xóa chứng từ khi trạng thái là chưa xác định [?]. Xem mục Sửa và xóa theo trạng thái.

#### Trường đối tác bắt buộc: Có công thức tính toán nào cho chứng từ này không?
Cách hỏi khác: Công thức tính toán; cách tính toán
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Trường đối tác bắt buộc: Chứng từ này có liên kết sang phân hệ nào không?
Cách hỏi khác: Có sang kế toán không; có sang kho không
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Trường đối tác bắt buộc: Số liệu trên báo cáo lấy từ đâu?
Cách hỏi khác: Nguồn dữ liệu báo cáo
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

không có

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Nhập thông tin vào trường Đối tác.
2. Lưu chứng từ.

## Hướng dẫn thao tác

1. Truy cập vào menu tương ứng.
2. Nhấn nút tạo mới.
3. Nhập thông tin vào trường Đối tác.
4. Nhấn nút lưu.
Kết quả: Hệ thống tạo mới chứng từ với thông tin đối tác bắt buộc.

## Kịch bản minh họa

Mức tin cậy: [UI]

### Kịch bản nhập thông tin Đối tác bắt buộc
Kịch bản này mô tả việc tạo mới một đối tác trong hệ thống.

1. Nhập thông tin vào trường Đối tác bắt buộc.
2. Hệ thống tự điền các thông tin liên quan dựa trên dữ liệu của đối tác đã chọn.
3. Lưu chứng từ để hoàn tất việc tạo mới.

Số liệu minh họa:
- Đối tác: Công ty A
- Số tiền: 1.000.000 VNĐ (số liệu minh họa)

Chứng từ được sinh:
- Hệ thống tạo chứng từ đối với đối tác.

Bút toán:
- Nợ: Tài khoản lấy từ trường cấu hình
- Có: Tài khoản lấy từ trường cấu hình

> **Lưu ý:** Các trường thông tin bổ sung cho đối tác chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên dùng để định danh bản ghi. | Tùy chỉnh Xboss |
| Mã | Code | Mã dùng để quản lý và tra cứu nhanh. | Tùy chỉnh Xboss |
| Trình tự | Sequence | Trình tự hiển thị trên danh sách. | Tùy chỉnh Xboss |
| Hoạt động | Active | Trạng thái hoạt động của bản ghi. | Tùy chỉnh Xboss |
| Loại | Type | Loại dùng để phân loại bản ghi. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mã | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Trình tự | Người dùng nhập | mặc định 10 | - | Luôn sửa được |
| Hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Loại | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Địa chỉ | Địa chỉ |
| Khác | Khác |

## Giá trị tự động điền

Lúc tạo mới:
- Trình tự: mặc định 10
- Hoạt động: mặc định True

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
| Đối tác | - | Chưa xác định [?] | Chưa xác định [?] |

Chi tiết điều kiện:
- Cho phép thêm/xóa khi trạng thái là chưa xác định [?].
- Cho phép xóa chứng từ khi trạng thái là chưa xác định [?].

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
| user | có | - | - | - |
| Settings | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng nội bộ có quyền xem mẫu dữ liệu Loại đối tác. Người dùng thuộc nhóm Quản trị viên có quyền xem, tạo, sửa và xóa mẫu dữ liệu Loại đối tác.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập mẫu dữ liệu dựa trên sự gộp nhóm: người dùng cần thuộc một trong các nhóm có quyền hoặc thỏa mãn các quy tắc toàn cục đồng thời. Vì mẫu dữ liệu không có trường Công ty và không có quy tắc lọc theo Công ty, dữ liệu không bị giới hạn theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Hệ thống không có chức năng chạy quyền hệ thống [?]. Vai trò của các nhóm chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-MD-005 | Trường Tên không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/partner_field_required.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong quy trình nghiệp vụ nội bộ hoặc các view khác chưa được quét. |
| HT-MD-006 | Trường Mã không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/partner_field_required.md#trường) | Giữ nguyên. |
| HT-MD-007 | Trường Sequence không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/partner_field_required.md#trường) | cần hỏi khách |
| HT-MD-008 | Trường Active không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Active trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/master_data/partner_field_required.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho trình xử lý logic nội bộ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/master_data/partner_field_required.md](../../_tech/master_data/partner_field_required.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
