---
title: Bảng thông tin chấm công không thành công
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: attendance.device.qrcode.issue.log
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Bảng thông tin chấm công không thành công

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý các bản ghi lỗi mã QR của máy chấm công
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng xem danh sách và chi tiết các bản ghi không thành công
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Bảng thông tin chấm công không thành công: Hệ thống có quy định xóa bản ghi ở trạng thái nào không?
Cách hỏi khác: -
Trạng thái xóa bản ghi;Điều kiện xóa
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Bảng thông tin chấm công không thành công: Tại sao không thể tìm thấy quy tắc lọc theo công ty cho bản ghi này?
Cách hỏi khác: -
Lý do không lọc theo công ty;Điều kiện lọc
Mẫu dữ liệu này không có trường công công ty và chưa có quy tắc lọc theo công ty [?].
Xem mục Phân quyền.

#### Bảng thông tin chấm công không thành công: Hệ thống có tự động điền thông tin nào cho bản ghi không?
Cách hỏi khác: -
Các trường tự động điền;Điều kiện điền
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

#### Bảng thông tin chấm công không thành công: Hệ thống tự động xóa bản ghi lỗi mã QR khi nào?
Cách hỏi khác: Bản ghi lỗi được xóa sau bao lâu?; Điều kiện xóa bản ghi lỗi là gì?
Hệ thống tự động xóa các bản ghi có ngày tạo trước thời điểm hiện tại quá 60 ngày. Quá trình này được thực hiện bởi tác vụ chạy định kỳ 3 ngày một lần.
Xem mục Tự động chạy và thông báo.

#### Bảng thông tin chấm công không thành công: Ai có quyền xem bản ghi nhật ký lỗi mã QR?
Cách hỏi khác: Ai được xem dữ liệu này?; Phân quyền cho nhóm nào?
Nhóm Quản trị thiết bị chấm công được cấp quyền Xem bản ghi nhật ký lỗi mã QR. Các trường, nút và menu không được cấu hình ẩn theo nhóm.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Truy cập vào menu Attendances ‣ Attendance Machines ‣ Attendance Device Qrcode Issue Logs để quản lý các bản ghi lỗi mã QR của máy chấm công.

Trước khi sử dụng, cần khai báo các danh mục sau:
- Máy chấm công
- Nhân viên

Không có tham số cần bật.
Không có cách cấp số chứng từ.

## Quy trình

Bảng thông tin chấm công không thành công không có trường trạng thái.

Các bước chính của chức năng:
1. Hệ thống ghi nhận các bản ghi chấm công không thành công.
2. Người dùng xem danh sách và chi tiết các bản ghi không thành công.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Attendance Device Qrcode Issue Logs.
2. Thực hiện tạo mới bảng thông tin chấm công không thành công.
3. Hệ thống chưa xác định các trường bắt buộc và nút bấm để hoàn tất việc tạo mới [?].
4. Hệ thống chưa xác định các bước và kết quả sau khi tạo mới [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản xem danh sách bản ghi không thành công
Người dùng xem danh sách các bản ghi chấm công không thành công tại danh sách Bảng thông tin chấm công không thành công. Hệ thống hiển thị danh sách các bản ghi đã được ghi nhận. Người dùng chọn một bản ghi để xem chi tiết các thông tin liên quan.

### Kịch bản xem chi tiết bản ghi không thành công
Người dùng xem chi tiết một bản ghi cụ thể trong danh sách Bảng thông tin chấm công không thành công. Hệ thống hiển thị các thông tin của bản ghi không thành công. Chưa xác định [?] các trường thông tin cụ thể hiển thị trong chi tiết bản ghi. Hệ thống không sinh chứng từ và không phát sinh bút toán cho loại bản ghi này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Loại lỗi | Error Type | Chọn loại lỗi xảy ra. | Tùy chỉnh Xboss |
| Máy chấm công | Machine | Chọn máy chấm công. | Tùy chỉnh Xboss |
| Nhân viên | Employee | Chọn nhân viên. | Tùy chỉnh Xboss |
| Data | Data | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Loại lỗi | Người dùng nhập | - | - | Luôn sửa được |
| Máy chấm công | Người dùng nhập | - | - | Luôn sửa được |
| Nhân viên | Người dùng nhập | - | - | Luôn sửa được |
| Data | Người dùng nhập | - | - | Luôn sửa được |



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

Chi tiết điều kiện:
- Chưa xác định [?] khi nào có thể thêm hoặc xóa.
- Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

QrCode Issue Log Cleaner chạy định kỳ với tần suất 3 ngày một lần. Việc kích hoạt và số lần gọi được thiết lập theo cấu hình khi cài [?].

Hệ thống tự động tìm kiếm các bản ghi có ngày tạo trước thời điểm hiện tại quá 60 ngày và thực hiện xóa các bản ghi này.

Điều kiện kích hoạt
- Bản ghi có ngày tạo trước thời điểm hiện tại quá 60 ngày.

Bản ghi bị tác động
- Bản ghi lỗi của thiết bị chấm công mã QR.

Người nhận
- Không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Attendance Machine Manager | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty. Hiện tại, mẫu dữ liệu này không có trường công ty và chưa có quy tắc lọc theo công ty [?].

Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Nhóm Quản trị thiết bị chấm công được cấp quyền Xem bản ghi nhật ký lỗi mã QR. Các trường, nút và menu không được cấu hình ẩn theo nhóm [?]. Hệ thống hỗ trợ thực thi các chức năng vượt phân quyền khi cần thiết. Vai trò cụ thể của từng người dùng chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/attendance_device_qrcode_issue_log.md](../../_tech/nhan_su_luong/attendance_device_qrcode_issue_log.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
