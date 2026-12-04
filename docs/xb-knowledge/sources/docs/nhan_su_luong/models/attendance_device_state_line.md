---
title: Trạng thái vào/ra ở máy chấm công
linh_vuc: Nhân sự & Lương
loai: chung_tu
model: attendance.device.state.line
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Trạng thái vào/ra ở máy chấm công

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Máy chấm công không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nhập dữ liệu vào máy chấm công và xuất dữ liệu từ máy chấm công.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo The Code must be unique per Machine khi lưu.
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Trạng thái vào/ra ở máy chấm công: Làm thế nào để sửa mã số của máy chấm công?
Cách hỏi khác: -
Không thể sửa trực tiếp mã số. Hệ thống tự tính hoặc tự lấy mã số này.
Xem mục Sửa và xóa theo trạng thái.

#### Trạng thái vào/ra ở máy chấm công: Người dùng thông thường có thể xóa bản ghi trạng thái thiết bị không?
Cách hỏi khác: -
Không thể xóa. Người dùng thông thường chỉ có quyền xem bản ghi trạng trình trạng thiết bị.
Xem mục Phân quyền.

#### Trạng thái vào/ra ở máy chấm công: Làm thế nào để xem và sửa bản ghi trạng thái thiết bị?
Cách hỏi khác: -
Người dùng thuộc nhóm Quản trị thiết bị điểm danh có quyền xem, tạo, sửa và xóa bản ghi trạng thái thiết bị.
Xem mục Phân quyền.

#### Trạng thái vào/ra ở máy chấm công: Khi nào có thể xóa chứng từ máy chấm công?
Cách hỏi khác: -
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Trạng thái vào/ra ở máy chấm công: Làm thế nào để thêm hoặc xóa dữ liệu máy chấm công?
Cách hỏi khác: -
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Trạng thái vào/ra ở máy chấm công: Hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: -
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

#### Trạng thái vào/ra ở máy chấm công: Mã số của bản ghi có cho phép chỉnh sửa thủ công không?
Cách hỏi khác: -
Không cho phép sửa tay vì mã số được tự tính hoặc tự lấy.
Xem mục Sửa và xóa theo trạng thái.

#### Trạng thái vào/ra ở máy chấm công: Hệ thống có báo lỗi gì khi lưu bản ghi không?
Cách hỏi khác: -
Hệ thống báo lỗi "The Code must be unique per Machine" khi lưu nếu vi phạm ràng buộc cơ sở dữ liệu. Cách xử lý chưa xác định [?].
Xem mục Quy tắc chặn.

## Cấu hình trước khi dùng

Đường dẫn menu: không có
Danh mục cần khai báo trước:
- Mã trạng thái
- Máy chấm công
Tham số cần bật: không có
Cách cấp số chứng từ: không có

## Quy trình

Máy chấm công không có trường trạng thái.

Các bước chính của chức năng:
1. Nhập dữ liệu vào máy chấm công.
2. Xuất dữ liệu từ máy chấm công.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp không chứa thông tin về các nút, số chứng từ, trường bắt buộc, menu hoặc các bước thao tác cụ thể cho chứng từ Trạng thái vào/ra ở máy chấm công, các nội dung hướng dẫn thao tác hiện chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản nhập dữ liệu máy chấm công
Người dùng thực hiện nhập dữ liệu vào máy chấm công. Hệ thống ghi nhận dữ liệu từ máy chấm công.

Các bước thực hiện:
1. Nhập dữ liệu vào máy chấm công.
2. Xuất dữ liệu từ máy chấm công.

Trạng thái và dữ liệu:
- Máy chấm công không có trường trạng thái.
- Hệ thống tự điền các trường sau khi xuất dữ liệu từ máy chấm công [?].
- Chứng từ được sinh sau khi xuất dữ liệu từ máy chấm công [?].
- Bút toán Nợ/Có phát sinh sau khi xuất dữ liệu từ máy chấm công [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mã trạng thái | State Code | Chọn trạng thái vào hoặc ra của nhân viên. | Tùy chỉnh Xboss |
| Máy chấm công | Machine | Chọn máy chấm công được sử dụng. | Tùy chỉnh Xboss |
| Mã số | Code Number | - | Tùy chỉnh Xboss |
| Kiểu hoạt động | Type | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mã trạng thái | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Máy chấm công | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Mã số | Tự lấy | lấy từ Mã trạng thái | - | Không sửa tay (tự tính hoặc tự lấy) |
| Kiểu hoạt động | Tự lấy | lấy từ Mã trạng thái | - | Luôn sửa được |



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

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu (ràng buộc cơ sở dữ liệu) | "The Code must be unique per Machine" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mã số | - | Không sửa tay (tự tính hoặc tự lấy) |

Chi tiết thay đổi:
- Không có dữ kiện về việc thêm hoặc xóa khi nào [?].
- Không có dữ kiện về việc xóa chứng từ ở trạng thái nào [?].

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị thiết bị điểm danh có quyền xem, tạo, sửa và xóa bản ghi trạng thái thiết bị. Người dùng thông thường chỉ có quyền xem bản ghi trạng thái thiết bị.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống không có trường công ty trên mẫu dữ liệu này và không có quy tắc lọc theo công ty. Các trường, nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống chưa được xác định [?].

> **Lưu ý:** Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-086 | Trường Mã số không xuất hiện trên bất kỳ giao diện nào trong phạm vi quét. | Việc tồn tại trường dữ liệu không hiển thị trên giao diện có thể gây khó khăn cho việc quản lý dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/attendance_device_state_line.md#trường) | Giữ nguyên vì trường này được thiết lập để lưu trữ và liên kết với trạng thái điểm danh, phục vụ cho việc tính toán và ràng buộc dữ liệu. |
| HT-NS-087 | Trường Loại không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/attendance_device_state_line.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/attendance_device_state_line.md](../../_tech/nhan_su_luong/attendance_device_state_line.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
