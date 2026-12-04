---
title: action.approval.request
linh_vuc: -
loai: chung_tu
model: action.approval.request
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# action.approval.request

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Yêu cầu phê duyệt
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh



## Cấu hình trước khi dùng

Mở chứng từ tại: không có.
Danh mục cần khai báo trước:
- Linked Activity
- Approval Rule
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Yêu cầu phê duyệt không chứa thông tin về các nút, số chứng từ, trường bắt buộc, menu hoặc các bước thao tác cụ thể, các nội dung dưới đây chưa xác định [?].

### Tạo mới
1. Truy cập vào menu chưa xác định [?].
2. Nhấn nút chưa xác định [?].
3. Nhập các thông tin vào các trường chưa xác định [?].
4. Nhấn nút chưa xác định [?].
Kết quả: Hệ thống tạo mới chứng từ với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản phê duyệt yêu cầu
Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Linked Activity | Linked Activity | Liên kết với hoạt động liên quan. | Tùy chỉnh Xboss |
| Approval Rule | Approval Rule | Quy tắc phê duyệt. | Tùy chỉnh Xboss |
| ID tập dữ liệu | Record ID | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Linked Activity | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Approval Rule | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| ID tập dữ liệu | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |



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

Chi tiết điều kiện chỉnh sửa và xóa

*   Thêm mới: Chưa xác định [?].
*   Xóa chứng từ: Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động cho nghiệp vụ này.

Hệ thống không có hành động tự động, không gửi email và không có việc cần làm cho nghiệp vụ này.

Hệ thống không có ghi theo dõi thay đổi trên chứng từ.

Hệ thống không có tác động phụ.

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Settings | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản trị hệ thống có quyền Đọc, Ghi, Tạo và Xóa đối với các yêu cầu phê duyệt.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Đối với hệ thống đa công ty, mẫu dữ liệu này không có trường Công ty và chưa có quy tắc lọc theo công ty [?]. Các trường, nút và menu không bị ẩn theo nhóm [?].

Hệ thống không hỗ trợ các chức năng chạy vượt phân quyền [?]. Các vai trò cụ thể và quyền hạn chi tiết của từng vai trò chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-HC-034 | Trường Hoạt động liên kết không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_request.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho logic xử lý ngầm. |
| HT-HC-035 | Trường Quy tắc phê duyệt hiện diện trong hệ thống nhưng không hiển thị trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_request.md#trường) | Giữ nguyên vì trường này không có trên view nào đã quét. |
| HT-HC-036 | Trường Mã bản ghi không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/hanh_chinh/action_approval_request.md#trường) | Giữ nguyên vì trường này chỉ dùng cho mục đích nội bộ hoặc xử lý logic hệ thống. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/action_approval_request.md](../../_tech/hanh_chinh/action_approval_request.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
