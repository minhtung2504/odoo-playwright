---
title: Gắn thẻ IPC
linh_vuc: Dự án & Thi công
loai: chung_tu
model: ipc.tag
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Gắn thẻ IPC

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Thẻ gắn IPC là danh mục dùng để gắn thẻ cho các chứng từ.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): không có
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Gắn thẻ IPC: Hệ thống có cho phép xóa thẻ gắn ở trạng thái nào không?
Cách hỏi khác: Khi nào có thể xóa thẻ gắn; Xóa thẻ gắn ở trạng thái nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Gắn thẻ IPC: Tại sao không thể xóa hoặc thêm chứng từ?
Cách hỏi khác: Tại sao không xóa được chứng từ; Tại sao không thêm được chứng từ?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Gắn thẻ IPC: Các nhóm người dùng nào có quyền chỉnh sửa dữ liệu?
Cách hỏi khác: Ai có quyền chỉnh sửa dữ liệu; Nhóm nào được quyền sửa dữ liệu?
Nhóm Quản lý kế toán và Quản lý dự án có quyền xem, tạo, chỉnh sửa và xóa dữ liệu. Xem mục Phân quyền.

#### Gắn thẻ IPC: Ai có quyền tạo và chỉnh sửa thẻ gắn IPC?
Cách hỏi khác: Ai được quyền quản lý thẻ gắn; Phân quyền cho thẻ gắn IPC
Nhóm Quản lý kế toán và Quản lý dự án có quyền xem, tạo, chỉnh sửa và xóa dữ liệu. Nhóm Nhân viên kế toán và Nhân viên dự án chỉ có quyền xem. Xem mục Phân quyền.

#### Gắn thẻ IPC: Trường Đang hoạt động có tự động điền không?
Cách hỏi khác: Trường Đang hoạt động lấy giá trị từ đâu; Giá trị mặc định của Đang hoạt động
Trường Đang hoạt động mặc định là True khi tạo mới. Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng
Truy cập đường dẫn: Project ‣ Configuration ‣ IPC ‣ IPC Tags.

Danh mục cần khai báo trước:
- Tên thẻ gắn (bắt buộc).

Tham số cần bật:
- Không có.

Cách cấp số chứng từ:
- Không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới thẻ gắn IPC
1. Truy cập menu IPC Tags.
2. Nhấn nút tạo mới.
3. Nhập thông tin vào trường Tên thẻ gắn.
4. Nhấn nút lưu.
Kết quả: Hệ thống tạo mới thẻ gắn với tên thẻ gắn đã nhập.

## Kịch bản minh họa

Do dữ kiện chưa xác định các bước thực hiện và trạng thái của chức năng Gắn thẻ IPC, kịch bản này chưa thể mô tả chi tiết các bước nghiệp vụ.

Trạng thái hiện tại:
- Chưa xác định [?].

Chứng từ và bút toán:
- Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Thứ tự | Sequence | Số thứ tự của thẻ gắn. | Tùy chỉnh Xboss |
| Tên thẻ gắn | Tag Name | Tên của thẻ gắn. | Tùy chỉnh Xboss |
| Màu sắc | Color | Màu sắc của thẻ gắn. | Tùy chỉnh Xboss |
| Đang hoạt động | Active | Trạng thái hoạt động của thẻ gắn. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Thứ tự | Người dùng nhập | - | - | Luôn sửa được |
| Tên thẻ gắn | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Màu sắc | Người dùng nhập | - | - | Luôn sửa được |
| Đang hoạt động | Người dùng nhập | mặc định True | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Đang hoạt động: mặc định True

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

Thêm và xóa chứng từ
Chưa xác định [?] khi nào có thể thêm hoặc xóa chứng từ.
Chưa xác định [?] chứng từ được xóa ở trạng thái nào.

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
| Billing | có | - | - | - |
| User | có | - | - | - |
| Billing Administrator | có | có | có | có |
| Administrator | có | có | có | có |

Mức tin cậy: [UI]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống có quy tắc lọc theo công ty mặc định. Quyền truy cập được gộp từ các nhóm người dùng; người dùng cần thỏa mãn đồng thời các quy tắc toàn cục nhưng chỉ cần một trong các quy tắc nhóm để có quyền truy cập.
Nhóm Quản lý kế toán và Quản lý dự án có quyền xem, tạo, chỉnh sửa và xóa dữ liệu. Nhóm Nhân viên kế toán và Nhân viên dự án chỉ có quyền xem. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng tương ứng. Hệ thống hỗ trợ chức năng vượt phân quyền cho các tác vụ quản trị.
Vai trò cụ thể của từng nhóm chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/ipc_tag.md](../../_tech/ke_toan_tai_chinh/ipc_tag.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
