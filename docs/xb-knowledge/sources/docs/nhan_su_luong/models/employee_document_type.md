---
title: Kiểu tài liệu NV
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: employee.document.type
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Kiểu tài liệu NV

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Cấu hình loại tài liệu nhân viên
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Lưu thay đổi Được giữ bởi hoặc Trả lại sau khi chấm dứt khi hệ thống báo lỗi cấu hình
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Kiểu tài liệu NV: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: Các giá trị mặc định khi tạo mới; Tạo mới tự điền gì?
Hệ thống tự động điền Kiểu là CMND/CCCD, Số ngày báo trước là 7 và Được giữ bởi là Nhân viên. Xem mục Giá trị tự động điền.

#### Kiểu tài liệu NV: Khi thay đổi trường Được giữ bởi thì hệ thống làm gì?
Cách hỏi khác: Đổi Được giữ bởi thì sao; Thay đổi Được giữ bởi tự điền gì?
Hệ thống tự động điền Trả lại sau khi chấm dứt khi người dùng đổi trường Được giữ bởi. Xem mục Giá trị tự động điền.

#### Kiểu tài liệu NV: Những trường nào là bắt buộc phải nhập khi tạo mới?
Cách hỏi khác: Cần nhập những gì khi tạo mới; Các trường bắt buộc là gì?
Người dùng phải nhập các trường Tên, Kiểu, Số ngày báo trước và Được giữ bởi. Xem mục Tạo mới.

#### Kiểu tài liệu NV: Ai có quyền Xóa loại tài liệu?
Cách hỏi khác: Ai được xóa loại tài liệu; Quyền xóa thuộc về ai?
Người dùng thuộc nhóm Quản lý nhân sự có quyền Xem, Tạo, Chỉnh sửa, Xóa. Xem mục Phân quyền.

#### Kiểu tài liệu NV: Nhân viên nhân sự có quyền gì đối với Loại tài liệu?
Cách hỏi khác: Quyền của nhân viên nhân sự; Nhân viên nhân sự được làm gì?
Nhân viên nhân sự có quyền Xem, Tạo, Chỉnh sửa. Xem mục Phân quyền.

#### Kiểu tài liệu NV: Khi tạo mới hệ thống tự điền những gì?
Cách hỏi khác: Các trường mặc định khi tạo mới là gì?; Hệ thống tự điền gì khi tạo mới?
Khi tạo mới, hệ thống mặc định Kiểu là CMND/CCCD, Số ngày báo trước là 7 và Được giữ bởi là Nhân viên.
Xem mục Giá trị tự động điền.

#### Kiểu tài liệu NV: Khi đổi trường Được giữ bởi hệ thống sẽ tự điền gì?
Cách hỏi khác: Đổi Được giữ bởi thì hiện tại là gì?; Thay đổi Được giữ bởi thì hệ thống điền gì?
Khi đổi trường Được giữ bởi, hệ thống tự điền Trả lại sau khi chấm dứt.
Xem mục Giá trị tự động điền.

#### Kiểu tài liệu NV: Ai có quyền Xóa loại tài liệu?
Cách hỏi khác: Ai được quyền xóa?; Ai có quyền xóa loại tài liệu nhân viên?
Người dùng thuộc nhóm Quản lý nhân sự có quyền Xem, Tạo, Chỉnh sửa và Xóa.
Xem mục Phân quyền.

#### Kiểu tài liệu NV: Nhân viên nhân sự có quyền gì đối với loại tài liệu?
Cách hỏi khác: Nhân viên nhân sự được làm gì?; Quyền của nhân viên nhân sự là gì?
Nhân viên nhân sự có quyền Xem, Tạo và Chỉnh sửa.
Xem mục Phân quyền.

#### Kiểu tài liệu NV: Hệ thống báo lỗi gì khi lưu thay đổi Được giữ bởi?
Cách hỏi khác: Lỗi gì khi lưu Được giữ bởi?; Thông báo lỗi khi lưu thay đổi là gì?
Hệ thống báo lỗi "Invalid configuration! This type of document cannot be set returned to the owner while it is already being kept by the owner."
Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Employees ‣ Configuration ‣ Document Type để thiết lập các thông tin cần thiết.

Hệ thống yêu cầu khai báo các trường bắt buộc sau:
* Tên
* Kiểu
* Số ngày báo trước
* Được giữ bởi

Không có danh mục cần chọn trước.
Không có quy định về cách cấp số chứng từ.

## Quy trình

Kiểu tài liệu NV không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập menu Document Type.
2. Chọn tạo mới loại tài liệu.
3. Nhập các thông tin bắt buộc:
   - Tên
   - Kiểu
   - Số ngày báo trước
   - Được giữ bởi
4. Nhấn nút lưu để hoàn tất.

Kết quả: Hệ thống tạo mới bản ghi với các thông tin đã nhập.

Lưu ý: Các trường Tên, Kiểu, Số ngày báo trước và Được giữ bởi là bắt buộc phải nhập.

## Kịch bản minh họa

1. Người dùng tạo mới Kiểu tài liệu NV.
2. Hệ thống ghi nhận các thông tin cơ bản của Kiểu tài liệu NV.
3. Hệ thống lưu trữ dữ liệu và hiển thị trên danh sách.

Số liệu minh họa:
- Tên: Kiểu tài liệu mẫu 1
- Mô tả: Mô tả cho kiểu tài liệu mẫu 1
- Các trường khác: [?] chưa xác định.

Trạng thái:
- Kiểu tài liệu NV không có trường trạng thái.

Chứng từ được sinh:
- Không có chứng từ nào được sinh trong bước này.

Bút toán:
- Không có bút toán nào được sinh trong bước này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (6 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Tên | Name | Nhập tên của loại tài liệu. | Tùy chỉnh Xboss |
| Kiểu | Type | Chọn loại tài liệu. | Tùy chỉnh Xboss |
| Mô tả | Description | Nhập mô tả chi tiết về loại tài liệu. | Tùy chỉnh Xboss |
| Số ngày báo trước | Days to Notify | Số ngày hệ thống tự động gửi thông báo trước khi tài liệu hết hạn. | Tùy chỉnh Xboss |
| Được giữ bởi | Being kept by | Chọn người chịu trách nhiệm giữ tài liệu. | Tùy chỉnh Xboss |
| Trả lại sau khi chấm dứt | Return Upon Termination | The default value for the documents of this type to indicate if the origin of the document should be returned to its owner upon termination | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Tên | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Kiểu | Người dùng nhập | mặc định CMND/CCCD | Luôn bắt buộc | Luôn sửa được |
| Mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Số ngày báo trước | Người dùng nhập | mặc định 7 | Luôn bắt buộc | Luôn sửa được |
| Được giữ bởi | Người dùng nhập | mặc định Nhân viên | Luôn bắt buộc | Luôn sửa được |
| Trả lại sau khi chấm dứt | Người dùng nhập | điền khi đổi Được giữ bởi | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Kiểu:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| CMND/CCCD | Chứng minh nhân dân hoặc Căn cước công dân |
| Hộ chiếu | - |
| Hợp đồng Lao động | Hợp đồng lao động |
| Tài liệu xã hội | Tần tài liệu xã trị |
| Khác | Các loại tài liệu khác |

Giá trị của Được giữ bởi:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nhân viên | - |
| Công ty | - |

## Giá trị tự động điền

Lúc tạo mới:
- Kiểu: mặc định CMND/CCCD
- Số ngày báo trước: mặc định 7
- Được giữ bởi: mặc định Nhân viên

Khi chọn hoặc đổi trường trên form:
- Khi đổi Được giữ bởi: hệ thống điền Trả lại sau khi chấm dứt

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
| Lưu thay đổi Được giữ bởi, Trả lại sau khi chấm dứt | "Invalid configuration! This type of document cannot be set returned to the owner while it is already being kept by the owner." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

Người dùng có thể thực hiện các thao tác chỉnh sửa hoặc xóa chứng từ tùy thuộc vào trạng thái hiện tại của chứng từ.

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| - | - | - |

| Hành động | Điều kiện |
| :--- | :--- |
| Thêm | Chưa xác định [?] |
| Xóa | Chưa xác định [?] |
| Xóa chứng từ | Chưa xác định [?] |

> **Lưu ý:** Hệ thống hiển thị thông báo "Invalid configuration! This type of document cannot be set returned to the owner while it is already being kept by the owner." khi thực hiện các thao tác liên quan đến quyền sở hữu của chứng từ.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mục Tự động chạy và thông báo không có.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | - | - | - |
| Officer: Manage all employees | có | có | có | - |
| Administrator | có | có | có | có |

Mức tin cậy: [Code]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty. Quyền truy cập được gộp từ các nhóm người dùng: người dùng cần thỏa mãn tất cả quy tắc toàn cục nhưng chỉ cần một trong các quy tắc nhóm.

Nhóm người dùng có quyền hạn khác nhau đối với Loại tài liệu nhân viên:
- Người dùng cơ bản: Chỉ có quyền Xem.
- Nhân viên nhân sự: Có quyền Xem, Tạo, Chỉnh sửa.
- Quản lý nhân sự: Có quyền Xem, Tạo, Chỉnh sửa, Xóa.

Các trường, nút và menu sẽ bị ẩn dựa trên nhóm người dùng được gán. Hệ thống có chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền. Vai trò cụ thể của từng người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/employee_document_type.md](../../_tech/nhan_su_luong/employee_document_type.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
