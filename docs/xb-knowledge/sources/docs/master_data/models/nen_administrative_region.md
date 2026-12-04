---
title: Vùng hành chính
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: administrative.region
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Vùng hành chính

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ hành chính khu vực
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Vùng hành chính: Tại sao không thể xóa hoặc sửa chứng từ?
Cách hỏi khác: Điều kiện xóa chứng từ; Cho phép sửa khi nào?
Chưa xác định [?].
Xem mục Các trường.

#### Vùng hành chính: Trường Lương tối thiểu có tự động điền không?
Cách hỏi khác: Lương tối thiểu mặc định là bao nhiêu?; Trường Lương tối thiểu lấy giá trị từ đâu?
Hệ thống mặc định giá trị 0.0 khi tạo mới.
Ví dụ số liệu minh họa: Khi tạo mới chứng từ, trường Lương tối thiểu sẽ hiển thị 0.0.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mở chứng từ tại Kế toán ‣ Cấu hình ‣ Thiết lập.

Các danh mục cần khai báo trước:
- Quốc gia
- Tiền tệ

Các tham số cần bật:
- không có

Cách cấp số chứng từ:
- không có

## Quy trình

Vùng hành chính không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

1. Chọn mục tương ứng trong menu.
2. Nhấn nút tạo mới.
3. Nhập thông tin vào các trường:
- Tên
- Quốc gia
4. Nhấn nút lưu.
Kết quả: Hệ thống tạo mới chứng từ với các thông tin đã nhập.

## Kịch bản minh họa

Vùng hành chính không có trường trạng thái.

Các bước thực hiện:
1. Người dùng tạo mới bản ghi Vùng hành chính.
2. Hệ thống tự điền các trường chưa xác định [?].
3. Hệ thống sinh chứng từ chưa xác định [?].

Bút toán:
Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên | Tùy chỉnh Xboss |
| Quốc gia | Country | Quốc gia | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Tiền tệ | Tùy chỉnh Xboss |
| Lương tối thiểu | Minimum Wage | Lương tối thiểu do nhà nước hoặc chính phủ quy định. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Quốc gia | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Quốc gia | - | Luôn sửa được |
| Lương tối thiểu | Người dùng nhập | mặc định 0.0 | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Lương tối thiểu: mặc định 0.0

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

Chi tiết điều kiện chỉnh sửa và xóa

- Thêm mới: Chưa xác định [?].
- Xóa chứng từ: Chưa xác định [?].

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
| - | có | - | - | - |
| Contact Creation | có | có | có | có |
| Administrative Region Creation | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền.

Người dùng thuộc nhóm Quản lý đối tác có quyền xem, tạo, sửa và xóa bản ghi hành chính khu vực. Người dùng thuộc nhóm Quản lý hành chính khu vực có quyền xem, tạo, sửa và xóa bản ghi hành chính khu vực. Người dùng không thuộc các nhóm trên chỉ có quyền xem bản ghi hành chính khu vực [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/master_data/administrative_region.md](../../_tech/master_data/administrative_region.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
