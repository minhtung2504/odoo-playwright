---
title: Mẫu vân tay
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: finger.template
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Mẫu vân tay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Mẫu vân tay dùng để quản lý thông tin thiết bị và nhân viên.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Hệ thống tự động điền những thông tin nào khi tạo mới mẫu vân tay?
Cách hỏi khác: Thông tin nào tự động điền?; Tạo mới tự điền gì?
Hệ thống mặc định trường Có hiệu lực là True. Giá trị này được tự tính từ Máy chấm công và Nhân viên khi lưu. Xem mục Giá trị tự động điền.

#### Nút lưu mẫu vân tay có tác dụng gì?
Cách hỏi khác: Nhấn lưu thì sao?; Lưu mẫu vân tay làm gì?
Hệ thống tạo mới mẫu vân tay sau khi người dùng nhấn nút lưu. Xem mục Tạo mới.

#### Làm thế nào để tạo mới mẫu vân tay?
Cách hỏi khác: Cách tạo mẫu vân tay?; Các bước tạo mới?
Người dùng truy cập menu Finger Template, nhấn nút tạo mới, nhập thông tin vào các trường bắt buộc và nhấn nút lưu. Xem mục Tạo mới.

#### Mẫu vân tay: Trường Có hiệu lực được tự động điền như thế nào?
Cách hỏi khác: -
Trường **Có hiệu lực** mặc định là **True** khi tạo mới. Giá trị này được tự tính từ **Máy chấm công** và **Nhân viên**.
Ví dụ số liệu minh họa: Khi tạo mới mẫu vân tay, hệ thống tự động gán giá trị Có hiệu lực là True.
Xem mục Giá trị tự động điền.

#### Mẫu vân tay: Trường Giao thức có cho phép chỉnh sửa thủ công không?
Cách hỏi khác: -
Trường **Giao thức** không cho sửa tay vì hệ thống tự tính hoặc tự lấy giá trị.
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Attendances ‣ Attendance Machines ‣ Finger Template.

Các danh mục cần khai báo trước:
*   Người dùng thiết bị
*   Nhân viên
*   Máy chấm công

Cách cấp số chứng từ: không có.

## Quy trình

Mẫu vân tay không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Finger Template.
2. Nhấn nút tạo mới.
3. Nhập thông tin vào các trường bắt buộc.
4. Nhấn nút lưu.

Kết quả: Hệ thống tạo mới mẫu vân tay.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản mẫu vân tay
Do dữ kiện chưa xác định [?], chưa có kịch bản mẫu vân tay cụ thể.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (11 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Người dùng thiết bị | Machine User | Người dùng thiết bị xác định chủ sở hữu mẫu vân tay. | Tùy chỉnh Xboss |
| Nhân viên | Employee | Nhân viên sở hữu mẫu vân tay này. | Tùy chỉnh Xboss |
| UId | UId | - | Tùy chỉnh Xboss |
| Số ID | ID Number | Số định danh của người dùng trên máy chấm công. | Tùy chỉnh Xboss |
| Máy chấm công | Attendance Machine | Máy chấm công chứa mẫu vân tay này. | Tùy chỉnh Xboss |
| ID mẫu vân tay | Finger Id | Số định danh mẫu vân tay trên máy chấm công. | Tùy chỉnh Xboss |
| Hợp lệ | Valid | - | Tùy chỉnh Xboss |
| Mẫu | Template | Dữ liệu mẫu vân tay. | Tùy chỉnh Xboss |
| Có hiệu lực | Active | Trạng thái hoạt động của mẫu vân tay. | Tùy chỉnh Xboss |
| Giao thức | Protocol | Phương thức kết nối với máy chấm công. | Tùy chỉnh Xboss |
| Kích thước của vân tay | Size Of Finger Template | Kích thước của mẫu vân tay. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Người dùng thiết bị | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Nhân viên | Tự tính | tự tính từ Người dùng thiết bị (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| UId | Tự lấy | lấy từ Người dùng thiết bị | - | Khóa khi luôn khóa trên một số màn hình |
| Số ID | Tự lấy | lấy từ Người dùng thiết bị | - | Khóa khi luôn khóa trên một số màn hình |
| Máy chấm công | Tự lấy | lấy từ Người dùng thiết bị | - | Khóa khi luôn khóa trên một số màn hình |
| ID mẫu vân tay | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Hợp lệ | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Mẫu | Người dùng nhập | - | - | Luôn sửa được |
| Có hiệu lực | Tự tính | mặc định True; tự tính từ Máy chấm công, Nhân viên (có lưu) | - | Luôn sửa được |
| Giao thức | Tự lấy | lấy từ Máy chấm công | - | Không sửa tay (tự tính hoặc tự lấy) |
| Kích thước của vân tay | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Có hiệu lực: mặc định True; tự tính từ Máy chấm công, Nhân viên (có lưu)

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Có hiệu lực, Nhân viên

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
| Người dùng thiết bị | Khóa khi luôn khóa trên một số màn hình | - |
| Nhân viên | Khóa khi luôn khóa trên một số màn hình | - |
| UId | Khóa khi luôn khóa trên một số màn hình | - |
| Số ID | Khóa khi luôn khóa trên một số màn hình | - |
| Máy chấm công | Khóa khi luôn khóa trên một số màn hình | - |
| ID mẫu vân tay | Khóa khi luôn khóa trên một số màn hình | - |
| Hợp lệ | Khóa khi luôn khóa trên một số màn hình | - |
| Giao thức | Không sửa tay (tự tính hoặc tự lấy) | - |

Chi tiết chỉnh sửa và xóa:

*   Thêm mới: Chưa xác định [?].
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
| user | có | - | - | - |
| attendance devices manager | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty và trường công ty trên mẫu dữ liệu. Hiện tại, mẫu dữ liệu không có trường công ty và chưa có quy tắc lọc theo công ty [?].

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các quy tắc. Nhóm quản trị thiết bị điểm danh có quyền xem, tạo, chỉnh sửa và xóa mẫu dữ liệu. Các nhóm khác chỉ có quyền xem.

Hệ thống ẩn các trường, nút và menu dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền. Vai trò của người dùng được xác định dựa trên các nhóm quyền được gán cho họ.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-120 | Trường Template hiện không có trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/finger_template.md#trường) | Giữ nguyên vì trường này được sử dụng trong hàm Tải lên thiết bị để gửi dữ liệu lên thiết bị. |
| HT-NS-121 | Trường Hoạt động không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để kiểm tra trạng thái hoạt động của mẫu vân tay. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/finger_template.md#trường) | Giữ nguyên vì trường này được tính toán tự động dựa trên trạng thái của thiết bị và nhân viên. |
| HT-NS-122 | Trường Size Of Finger Template hiện diện trong mã nguồn nhưng không xuất hiện trên bất kỳ giao diện người dùng nào. | Việc thiếu hiển thị này không ảnh hưởng đến tính năng và dữ liệu kế toán. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/finger_template.md#trường) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/finger_template.md](../../_tech/nhan_su_luong/finger_template.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
