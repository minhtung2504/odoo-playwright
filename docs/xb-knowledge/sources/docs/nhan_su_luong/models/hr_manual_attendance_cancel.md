---
title: Hủy yêu cầu bổ sung chấm công
linh_vuc: Nhân sự & Lương
loai: wizard
model: hr.manual.attendance.cancel
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Hủy yêu cầu bổ sung chấm công

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hủy yêu cầu bổ sung chấm công
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chọn yêu cầu bổ sung chấm công cần xóa rồi nhấn nút Delete Attendance
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Delete Attendance thực hiện hành động hủy cho yêu cầu bổ sung chấm công
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Hủy yêu cầu bổ sung chấm công: Nút Delete Attendance làm gì:
Cách hỏi khác: Nút Delete Attendance có tác dụng gì
Nút này thực hiện hành động hủy cho yêu cầu bổ sung chấm công. Sau khi thực hiện, hệ thống hiển thị thông báo "Your manual attendance request has been canceled."
Xem mục Nút bấm và chức năng.

#### Hủy yêu cầu bổ sung chấm công:
Cách hỏi khác: Ai có quyền xóa yêu cầu bổ sung chấm công; Ai được phép thực hiện hủy yêu cầu
Nhóm người dùng cơ bản có quyền Đọc, Ghi, Tạo và Xóa đối với dữ liệu chấm công thủ công. Vai trò cụ thể của từng người dùng chưa xác định [?].
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mở chứng từ tại: không có.
Danh mục cần khai báo trước: Yêu cầu chấm công.
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Các bước chính của chức năng
1. Chọn yêu cầu bổ sung chấm công cần xóa.
2. Nhấn nút Delete Attendance.
3. Hệ thống thực hiện xóa yêu cầu bổ sung chấm công.

### Chuyển đổi trạng thái
| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
|---|---|---|---|---|
| - | - | - | - | - |

## Hướng dẫn thao tác

1. Chọn yêu cầu bổ sung chấm công cần hủy.
2. Nhấn nút Delete Attendance.
3. Hệ thống yêu cầu nhập Yêu cầu chấm công và Lý do.
4. Nhập thông tin vào các trường tương ứng và xác nhận thực hiện.
5. Hệ thống xóa yêu cầu bổ sung chấm công.

## Kịch bản minh họa

1. Chọn yêu cầu bổ sung chấm công cần xóa.
2. Nhấn nút Delete Attendance.
3. Hệ thống thực hiện hành động hủy cho yêu cầu bổ sung chấm công.
4. Hệ thống hiển thị thông báo "Your manual attendance request has been canceled."

Số liệu minh họa:
- Số lượng yêu cầu bổ sung chấm công: 1
- Trạng thái trước khi hủy: chưa xác định [?]
- Trạng thái sau khi hủy: chưa xác định [?]

Chứng từ được sinh:
- Không có chứng từ được sinh.

Bút toán:
- Không có bút toán phát sinh.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (2 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Yêu cầu chấm công | Attendance Request | Chọn yêu cầu chấm công cần bổ sung. | Tùy chỉnh Xboss |
| Lý do | Reason | Nhập lý do bổ sung chấm công. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Yêu cầu chấm công | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Lý do | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |



## Giá trị tự động điền

Không có giá trị tự động điền ngoài giá trị người dùng nhập. [Code+View]

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Delete Attendance | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Delete Attendance
- Kích hoạt: nút Delete Attendance trên Hủy yêu cầu bổ sung chấm công
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện hành động hủy cho yêu cầu bổ sung chấm công
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: hệ thống hiển thị thông báo "Your manual attendance request has been canceled."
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

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| - | - | - | - |

Hủy yêu cầu bổ sung chấm công

| Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- |
| - | - | - |

Chi tiết điều kiện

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
| user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ có quyền xem, tạo, sửa hoặc xóa khi thỏa mãn cả quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quy tắc lọc bản ghi áp dụng cho mọi người; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong số đó.

Hệ thống không có trường công ty trên mẫu dữ liệu và không có quy tắc lọc theo công ty [?]. Các trường, nút và menu không bị ẩn theo nhóm [?]. Các chức năng chạy quyền hệ thống không được xác định [?].

Nhóm người dùng cơ bản có quyền Đọc, Ghi, Tạo và Xóa đối với dữ liệu chấm công thủ công [Code]. Vai trò cụ thể của từng người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/nhan_su_luong/hr_manual_attendance_cancel.md](../../_tech/nhan_su_luong/hr_manual_attendance_cancel.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
