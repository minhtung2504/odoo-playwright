---
title: Điều chỉnh nghỉ
linh_vuc: Nhân sự & Lương
loai: wizard
model: adjustment.leave
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Điều chỉnh nghỉ

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chức năng điều chỉnh nghỉ giúp hệ thống ghi nhận thông tin điều chỉnh nghỉ.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo bản ghi Điều chỉnh nghỉ và nhấn nút Confirm để xác nhận thông tin.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Confirm lấy ngày bắt bày và ngày kết thúc từ loại nghỉ phép liên quan để thực hiện điều chỉnh ngày.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Điều chỉnh nghỉ: hệ thống có trạng thái nào không?
Cách hỏi khác: Chứng từ này có trạng thái không?; Có các trạng thái nào cho điều chỉnh nghỉ?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Điều chỉnh nghỉ: khi nào có thể xóa chứng từ?
Cách hỏi khác: Trạng thái nào cho phép xóa?; Làm sao để xóa bản ghi này?
Chưa xác định [?] trạng thái nào cho phép xóa chứng từ. Xem mục Sửa và xóa theo trạng thái.

#### Điều chỉnh nghỉ: Hệ thống thực hiện điều chỉnh ngày dựa trên điều kiện gì?
Cách hỏi khác: Điều chỉnh ngày dựa trên cái gì?; Cơ chế điều chỉnh ngày là gì?
Hệ thống thực hiện điều chỉnh ngày dựa trên thời gian của ngày bắt đầu và ngày kết thúc. Xem mục Confirm.

#### Điều chỉnh nghỉ: Ai có quyền thực hiện các thao tác trên dữ liệu nghỉ phép?
Cách hỏi khác: Ai được quyền quản lý nghỉ phép?; Phân quyền cho nhóm quản lý nghỉ phép như thế nào?
Nhóm Quản lý nghỉ phép có quyền Đọc, Ghi, Tạo và Xóa đối với dữ liệu nghỉ phép. Nhóm này kế thừa quyền từ nhóm Người dùng nghỉ phép. Xem mục Phân quyền.

#### Điều chỉnh nghỉ: Các trường dữ liệu nào được tự động điền?
Cách hỏi khác: Có trường nào tự động điền không?; Giá trị tự động điền là gì?
Không có giá trị tự động điền ngoài giá trị người dùng nhập. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.
Danh mục cần khai báo trước: Nghỉ.
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Điều chỉnh nghỉ không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo bản ghi Điều chỉnh nghỉ.
2. Nhấn nút Confirm để xác nhận thông tin.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Điều chỉnh nghỉ

1. Chọn loại nghỉ và nhập Ngày bắt đầu, Ngày kết thúc.
2. Nhấn nút Confirm.

Kết quả: Hệ thống ghi nhận thông tin điều chỉnh nghỉ.

## Kịch bản minh họa

Kịch bản 1: Điều chỉnh ngày bắt đầu và ngày kết thúc của loại nghỉ phép

1. Người dùng tạo bản ghi Điều chỉnh nghỉ.
2. Người dùng nhấn nút Xác nhận.
3. Hệ thống lấy ngày bắt đầu và ngày kết thúc từ loại nghỉ phép liên quan.
4. Hệ thống thực hiện điều chỉnh ngày dựa trên thời gian của ngày bắt đầu và ngày kết thúc.
5. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Ngày bắt đầu: 01/01/2024
- Ngày kết thúc: 05/01/2024
- Ngày điều chỉnh: [?]

Trạng thái và chứng từ:
- Bản ghi Điều chỉnh nghỉ không có trường trạng thái.
- Chứng từ được sinh: chưa xác định [?].
- Bút toán: Nợ/Có theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Nghỉ | Time Off | Chọn loại nghỉ phép. | Tùy chỉnh Xboss |
| Ngày bắt đầu | Date From | Chọn ngày bắt đầu. | Tùy chỉnh Xboss |
| Ngày kết thúc | Date To | Ngày kết thúc. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Nghỉ | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Ngày bắt đầu | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Ngày kết thúc | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Confirm | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Confirm
- Kích hoạt: nút Confirm trên Điều chỉnh nghỉ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy ngày bắt đầu và ngày kết thúc từ loại nghỉ phép liên quan.
  2. Hệ thống thực hiện điều chỉnh ngày dựa trên thời gian của ngày bắt đầu và ngày kết thúc.
- Dữ liệu tự lấy: ngày bắt đầu và ngày kết thúc lấy từ loại nghỉ phép liên quan
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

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

| Nhóm trường | Khả năng thêm | Khả năng xóa |
| :--- | :--- | :--- |
| - | - | - |

| Nhóm trường | Trạng thái cho phép xóa |
| :--- | :--- |
| - | - |

Chưa xác định [?] khi nào có thể thêm hoặc xóa dữ liệu.
Chưa xác định [?] trạng thái nào cho phép xóa chứng từ.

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
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Nhóm Quản lý nghỉ phép có quyền Đọc, Ghi, Tạo và Xóa đối với dữ liệu nghỉ phép. Nhóm này kế thừa quyền từ nhóm Người dùng nghỉ phép. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền.

Vai trò của người dùng thuộc nhóm Quản lý nghỉ phép là [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/adjustment_leave.md](../../_tech/nhan_su_luong/adjustment_leave.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
