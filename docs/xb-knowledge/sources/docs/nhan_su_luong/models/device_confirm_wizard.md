---
title: Đồ thuật xác nhận thao tác với máy chấm công
linh_vuc: Nhân sự & Lương
loai: wizard
model: device.confirm.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Đồ thuật xác nhận thao tác với máy chấm công

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Đồ thuật xác nhận thao tác với máy chấm công
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng thực hiện thao tác trên giao diện và nhấn nút OK để hoàn tất
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút OK kiểm tra ô cam kết trước khi thực hiện hành động xóa điểm danh
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi nếu người dùng chưa tích chọn vào ô cam kết
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Nút OK trên Đồ thuật xác nhận thao tác với máy chấm công có tác dụng gì?
Cách hỏi khác: Nút OK làm gì?; Chức năng của nút OK
Hệ thống thực hiện xác nhận thao tác với máy chấm công sau khi kiểm tra điều kiện cam kết. Nếu điều kiện thỏa mãn, hệ thống thực thi hành động tương ứng trên thiết bị.
Xem mục Nút bấm và chức năng.

#### Đồ thuật xác nhận thao tác với máy chấm công: Hệ thống tự động điền những thông tin nào khi tạo mới?
Cách hỏi khác: Các trường tự động điền là gì?
Hệ thống tự động điền các trường Máy chấm công, Tiêu đề xác nhận, Xác nhận và Trạng thái an toàn đã được xác nhận lúc tạo mới. Trường Trạng thái an toàn đã được kiểm tra mặc định là False.
Xem mục Giá trị tự động điền.

#### Đồ thuật xác nhận thao tác với máy chấm công: Làm thế nào để hệ thống tự động điền tiêu đề xác nhận khi tạo mới?
Cách hỏi khác: Tiêu đề xác nhận tự điền từ đâu?; Khi tạo mới tiêu đề xác nhận lấy từ đâu?
Hệ thống tự động tính toán tiêu đề xác nhận khi tạo mới.
Xem mục Giá trị tự động điền.

#### Đồ thuật xác nhận thao tác với máy chấm công: Làm thế nào để hệ thống tự động điền xác nhận khi tạo mới?
Cách hỏi khác: Xác nhận tự điền từ đâu?; Khi tạo mới xác nhận lấy từ đâu?
Hệ thống tự động tính toán xác nhận khi tạo mới.
Xem mục Giá trị tự động điền.

#### Đồ thuật xác nhận thao tác với máy chấm công: Làm thế nào để hệ thống tự động điền trạng thái an toàn đã được xác nhận khi tạo mới?
Cách hỏi khác: Trạng thái an toàn đã được xác nhận tự điền từ đâu?; Khi tạo mới trạng thái an toàn đã được xác nhận lấy từ đâu?
Hệ thống tự động tính toán trạng thái an toàn đã được xác nhận khi tạo mới.
Xem mục Giá trị tự động điền.

#### Đồ thuật xác nhận thao tác với máy chấm công: Ai có quyền thực hiện thao tác xác nhận với máy chấm công?
Cách hỏi khác: Ai được phép xác nhận máy chấm công?; Ai có quyền thực hiện?
Vai trò quản lý thiết bị điểm danh có quyền xem và tạo bản ghi cho mẫu xác nhận thiết bị.
Xem mục Phân quyền.

#### Đồ thuật xác nhận thao tác với máy chấm công: Làm thế nào để thực hiện hành động xóa điểm danh?
Cách hỏi khác: Cách xóa điểm danh?; Làm sao để xóa điểm danh?
Người dùng nhấn nút OK trên giao diện Đồ thuật xác nhận thao tác với máy chấm công. Hệ thống yêu cầu người dùng phải tích chọn vào ô cam kết "I am sure about this." trước khi thực hiện.
Xem mục Nút bấm và chức năng.

## Cấu hình trước khi dùng

Mở chứng từ tại: không có.
Danh mục cần khai báo trước: Máy chấm công.
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Đồ thuật xác nhận thao tác với máy chấm công không có trường trạng thái.

### Các bước thực hiện
1. Người dùng thực hiện các thao tác trên giao diện Đồ thuật xác nhận thao tác với máy chấm công.
2. Nhấn nút OK để hoàn tất thao tác.

> **Lưu ý:** Hệ thống chưa xác định hành vi của nút **OK** [?].

## Hướng dẫn thao tác

1. Nhấn nút OK.
2. Hệ thống thực hiện xác nhận thao tác với máy chấm công.

## Kịch bản minh họa

Người dùng thực hiện thao tác xóa điểm danh trên giao diện Đồ thuật xác nhận thao tác với máy chấm công.

1. Người dùng tích chọn vào ô cam kết "I am sure about this."
2. Người dùng nhấn nút OK.
3. Hệ thống kiểm tra phương thức thực thi từ ngữ cảnh và xác nhận ô cam kết đã được tích chọn.
4. Hệ thống thực thi hành động xóa điểm danh trên thiết bị.

> **Lưu ý:** Hệ thống chưa xác định hành vi của nút **OK** [?].
> **Lưu ý:** Hệ thống chưa xác định dữ liệu tự lấy và kết quả sau khi thực thi [?].

Số liệu minh họa:
- Người dùng thực hiện xóa điểm danh cho một nhân viên tại một thời điểm cụ thể.
- Hệ thống thực thi hành động xóa trên thiết bị.

Trạng thái:
- Đồ thuật xác nhận thao tác với máy chấm công không có trường trạng thái.

Chứng từ được sinh:
- Chưa xác định [?].

Bút toán:
- Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (5 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Máy chấm công | Device Id | Chọn máy chấm công. | Tùy chỉnh Xboss |
| Tiêu đề xác nhận | Title of confirmation | Nhập tiêu đề xác nhận. | Tùy chỉnh Xboss |
| Xác nhận | Confirmation content | Nhập nội dung xác nhận. | Tùy chỉnh Xboss |
| Trạng thái an toàn đã được xác nhận | Safety To Confirm | Đánh dấu trạng thái an toàn đã được xác nhận. | Tùy chỉnh Xboss |
| Trạng thái an toàn đã được kiểm tra | Safe Checked | Đánh dấu trạng thái an toàn đã được kiểm tra. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Máy chấm công | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Tiêu đề xác nhận | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi luôn khóa trên một số màn hình |
| Xác nhận | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi luôn khóa trên một số màn hình |
| Trạng thái an toàn đã được xác nhận | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Trạng thái an toàn đã được kiểm tra | Người dùng nhập | mặc định False | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Máy chấm công: mặc định tính lúc tạo mới [Code]
- Tiêu đề xác nhận: mặc định tính lúc tạo mới [Code]
- Xác nhận: mặc định tính lúc tạo mới [Code]
- Trạng thái an toàn đã được xác nhận: mặc định tính lúc tạo mới [Code]
- Trạng thái an toàn đã được kiểm tra: mặc định False

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| OK | luôn hiện | - | Tùy chỉnh Xboss | có |

#### OK
- Kích hoạt: nút OK trên Đồ thuật xác nhận thao tác với máy chấm công
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: khi thực hiện hành động xóa điểm danh (attendance_clear), người dùng phải tích chọn vào ô cam kết "I am sure about this." Nếu chưa tích, hệ thống báo "You must check the commitment \"I am sure about this.\" first!"
- Các bước xử lý:
  1. Hệ thống kiểm tra phương thức thực thi từ ngữ cảnh (context).
  2. Nếu phương thức là xóa điểm danh và ô cam kết chưa được tích, hệ thống dừng xử lý và hiển thị thông báo lỗi.
  3. Nếu điều kiện thỏa mãn, hệ thống thực thi hành động tương ứng trên thiết bị.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút OK | "You must check the commitment "I am sure about this." first!" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Tiêu đề xác nhận | Khóa khi luôn khóa trên một số màn hình | Không thể sửa |
| Xác nhận | Khóa khi luôn khóa trên một số màn hình | Không thể sửa |

Chi tiết điều kiện:
- Thêm mới: Chưa xác định [?]
- Xóa: Chưa xác định [?]
- Xóa chứng từ: Chưa xác định [?]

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
| attendance devices manager | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu mẫu dữ liệu có trường công ty và có quy tắc lọc công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Nhóm quản lý thiết bị điểm danh có quyền xem và tạo bản ghi cho mẫu xác nhận thiết bị. Các trường, nút và menu liên quan đến chức năng này được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống không có quy tắc lọc bản ghi cụ thể nào cho các mẫu dữ liệu hiện tại. Các chức năng chạy quyền hệ thống chưa được xác định [?]. Vai trò quản lý thiết bị điểm danh có quyền xem và tạo bản ghi cho mẫu xác nhận thiết bị [Code].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-NS-090 | Trường Thiết bị không xuất hiện trên giao diện nhưng vẫn được định nghĩa trong cửa sổ xác nhận thiết bị. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để xác định thiết bị cần thực hiện hành động. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/nhan_su_luong/device_confirm_wizard.md#trường) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/device_confirm_wizard.md](../../_tech/nhan_su_luong/device_confirm_wizard.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
