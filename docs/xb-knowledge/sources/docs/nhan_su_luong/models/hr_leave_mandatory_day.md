---
title: Ngày bắt buộc
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: hr.leave.mandatory.day
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Ngày bắt buộc

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Mandatory Days dùng để quản lý ngày bắt buộc.
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Quản lý kỳ nghỉ.
- [Quy trình](#quy-trình): Người dùng chọn nút tạo mới và nhập các thông tin bắt buộc.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu nếu ngày bắt đầu lớn hơn ngày kết thúc.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Những thông tin nào là bắt buộc khi tạo mới ngày bắt buộc?
Cách hỏi khác: Cần nhập những gì khi tạo mới; Các trường bắt buộc là gì?
Người dùng cần nhập Tên, Công ty, Ngày bắt đầu và Ngày kết thúc.
Xem mục Cấu hình trước khi dùng.

#### Ngày bắt buộc: Hệ thống tự động điền thông tin nào khi tạo mới?
Cách hỏi khác: Trường nào tự động điền?
Hệ thống tự động điền Công ty và Màu sắc lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Làm thế nào để tạo mới một ngày bắt buộc?
Cách hỏi khác: Các bước tạo mới; Cách tạo mới ngày bắt buộc?
Người dùng truy cập menu Mandatory Days, chọn nút tạo mới, nhập các thông tin bắt buộc và nhấn nút lưu.
Xem mục Tạo mới.

#### Ai có quyền xem và chỉnh sửa dữ liệu ngày bắt buộc?
Cách hỏi khác: Ai được quyền quản lý ngày bắt buộc?
Người dùng thuộc nhóm Quản lý kỳ nghỉ có quyền xem, tạo, chỉnh sửa và xóa dữ liệu.
Xem mục Phân quyền.

#### Ngày bắt buộc: Hệ thống có cho phép xóa chứng từ trong trạng thái nào không?
Cách hỏi khác: Trạng thái nào được xóa?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Ngày bắt buộc: Công ty được tự động điền như thế nào?
Cách hỏi khác: Trường Công ty lấy từ đâu?; Công ty có tự động điền không?
Trường Công ty mặc định tính lúc tạo mới. Xem mục Giá trị tự động điền.

#### Ngày bắt buộc: Màu sắc được tự động điền như thế nào?
Cách hỏi khác: Trường Màu sắc lấy từ đâu?; Màu sắc có tự động điền không?
Trường Màu sắc mặc định tính lúc tạo mới. Xem mục Giá trị tự động điền.

#### Ngày bắt buộc: Ai có quyền quản lý dữ liệu này?
Cách hỏi khác: Ai được quyền xem và chỉnh sửa?; Ai có quyền truy cập?
Người dùng thuộc nhóm Quản lý kỳ nghỉ được quyền xem, tạo, chỉnh sửa và xóa dữ liệu. Các quyền truy cập được gộp từ nhóm người dùng và nhóm quản lý kỳ nghỉ. Xem mục Phân quyền.

#### Ngày bắt buộc: Hệ thống có cho phép xóa dữ liệu không?
Cách hỏi khác: Có thể xóa chứng từ không?; Trạng thái nào cho phép xóa?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Ngày bắt buộc: Hệ thống có báo lỗi gì khi lưu không?
Cách hỏi khác: Lưu bị lỗi gì?; Lỗi khi lưu là gì?
Hệ thống báo "The start date must be anterior than the end date." khi lưu do ràng buộc cơ sở dữ liệu. Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mở menu theo đường dẫn: Time Off ‣ Configuration ‣ Mandatory Days.

Cần khai báo danh mục cho trường Công ty.

Các trường bắt buộc khi tạo mới:
- Tên
- Công ty
- Ngày bắt đầu
- Ngày kết thúc

Không có tham số cần bật.
Không có cách cấp số chứng từ.

## Quy trình

Ngày bắt buộc là trường bắt buộc khi tạo chứng từ.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Mandatory Days.
2. Chọn nút tạo mới.
3. Nhập các thông tin bắt buộc:
   - Tên
   - Công ty
   - Ngày bắt đầu
   - Ngày kết thúc
4. Nhấn nút lưu để tạo mới chứng từ.
Kết quả: Hệ thống tạo mới chứng từ với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo chứng từ với Ngày bắt buộc

Người dùng tạo chứng từ và nhập thông tin vào trường Ngày bắt buộc. Hệ thống yêu cầu nhập giá trị cho trường này vì đây là trường bắt buộc khi tạo chứng từ.

Các bước thực hiện:
1. Người dùng chọn loại chứng từ và nhấn nút tạo mới.
2. Người dùng nhập dữ liệu vào các trường thông tin.
3. Người dùng nhập giá trị vào trường Ngày bắt buộc.
4. Hệ thống lưu chứng từ.

Trạng thái và dữ liệu:
- Trạng thái: Sau khi lưu, chứng từ chuyển sang trạng thái đã lưu.
- Trường hệ thống tự điền: Ngày tạo, Người tạo.
- Chứng từ được sinh: Hệ thống tạo chứng từ dựa trên dữ liệu nhập vào.
- Bút toán: Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình của loại chứng từ.

Số liệu minh họa:
- Ngày bắt buộc: 01/01/2024 (số liệu minh họa).
- Các trường khác: Nhập theo cấu hình của loại chứng từ.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (6 trường); 1 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Tên của bản ghi. | Chuẩn bị ghi đè |
| Công ty | Company Id | Công ty quản lý bản ghi. | Chuẩn Odoo |
| Ngày bắt đầu | Start Date | Ngày bắt đầu của bản ghi. | Chuẩn Odoo |
| Ngày kết thúc | End Date | Ngày kết thúc của bản ghi. | Chuẩn Odoo |
| Màu sắc | Color | - | Chuẩn Odoo |
| Phòng ban | Departments | Các phòng ban liên quan. | Chuẩn Odoo |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Luôn sửa được |
| Ngày bắt đầu | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Ngày kết thúc | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Màu sắc | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Phòng ban | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Công ty: mặc định tính lúc tạo mới [Code]
- Màu sắc: mặc định tính lúc tạo mới [Code]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu (ràng buộc cơ sở dữ liệu) | "The start date must be anterior than the end date." | [?] |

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
| user | có | - | - | - |
| Administrator | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý kỳ nghỉ được quyền xem, tạo, chỉnh sửa và xóa dữ liệu. Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn. Vì mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty, dữ liệu được bảo vệ theo phạm vi công ty. Các quyền truy cập được gộp từ nhóm người dùng và nhóm quản lý kỳ nghỉ. Người dùng thuộc nhóm Quản lý kỳ nghỉ có quyền truy cập thông qua việc kế thừa từ nhóm Người dùng kỳ nghỉ. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết. Vai trò của người dùng thuộc nhóm Người dùng kỳ nghỉ chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_leave_mandatory_day.md](../../_tech/nhan_su_luong/hr_leave_mandatory_day.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
