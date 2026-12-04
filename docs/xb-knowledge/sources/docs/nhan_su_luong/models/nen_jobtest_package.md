---
title: Gói Jobtest
linh_vuc: -
loai: chung_tu
model: jobtest.package
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Gói Jobtest

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): -
- [Ai thao tác](#phân-quyền): -
- [Quy trình](#quy-trình): -
- [Trường và công thức chính](#công-thức-tính): -
- [Nút chính](#nút-bấm-và-chức-năng): -
- [Chặn chính](#quy-tắc-chặn): -
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): -

## Hỏi đáp nhanh

#### Gói Jobtest: Làm thế nào để tạo mới gói kiểm tra?
Cách hỏi khác: Cách tạo gói kiểm tra; Các bước tạo mới
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy trình.

#### Gói Jobtest: Hệ thống có tự động điền thông tin nào cho gói kiểm tra không?
Cách hỏi khác: Có trường nào tự động lấy dữ liệu không?; Các trường tự động điền là gì?
Chưa đủ dữ liệu trong tài liệu. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

### Cấu hình trước khi dùng

Không có danh mục cần khai báo trước.
Không có tham số cần bật.
Không có cách cấp số chứng từ.

## Quy trình

Gói Jobtest không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Gói Jobtest không chứa thông tin về nút, số chứng từ, trường bắt buộc, và menu, các nội dung hướng dẫn thao tác chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản Gói Jobtest
Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên gói | Name | Tên gói dùng để định danh gói hàng. | Tùy chỉnh Xboss |
| Mã gói | Package ID | Mã gói dùng để quản lý và phân loại gói hàng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên gói | Người dùng nhập | - | - | Luôn sửa được |
| Mã gói | Người dùng nhập | - | - | Luôn sửa được |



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

Chi tiết điều kiện thay đổi

*   Thêm: Chưa xác định [?].
*   Xóa: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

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
| Settings | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị hệ thống có quyền Đọc, Ghi, Tạo và Xóa đối với dữ liệu gói kiểm tra.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống áp dụng cơ chế gộp quyền: quyền truy cập mẫu dữ liệu được cộng gộp qua các nhóm, trong đó các quy tắc toàn cục phải thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Vì mẫu dữ liệu không có trường Công ty và không có quy tắc lọc theo Công ty, dữ liệu không bị giới hạn theo đơn vị kinh doanh. Các nút và menu không bị ẩn theo nhóm. Một số chức năng chạy với quyền hệ thống để vượt phân quyền bao gồm: lấy tiêu đề gói kiểm tra, lấy địa chỉ URL API, lấy địa chỉ URL cơ sở và lấy địa chỉ URL báo cáo.

Vai trò cụ thể của từng nhóm người dùng chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-047 | Hệ thống sử dụng quyền hệ thống để truy cập thông tin cấu hình của gói JobTest. | Việc sử dụng quyền hệ thống là cần thiết để đọc các tham số cấu hình hệ thống chung. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/jobtest_package.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-NS-048 | Hệ thống sử dụng quyền hệ thống để truy cập thông tin cấu hình công ty. | Việc sử dụng quyền hệ thống ở đây là cần thiết để lấy thông tin cấu hình chung của hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/jobtest_package.md#chuỗi-hàm-và-ghi-đè) | cần hỏi khách |
| HT-NS-049 | Hệ thống sử dụng quyền hệ thống để lấy cấu hình URL cơ sở của gói Jobtest. | Việc sử dụng quyền hệ thống là cần thiết để truy cập dữ liệu cấu hình hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/jobtest_package.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |
| HT-NS-050 | Hệ thống sử dụng quyền hệ thống để truy cập cấu hình báo cáo của gói kiểm tra. | Việc sử dụng quyền hệ thống là cần thiết để đọc cấu hình chung của hệ thống. | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/jobtest_package.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/jobtest_package.md](../../_tech/nhan_su_luong/jobtest_package.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
