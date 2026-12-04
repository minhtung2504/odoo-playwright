---
title: Nhóm dòng hóa đơn cho IPC
linh_vuc: Dự án & Thi công
loai: wizard
model: ipc.invoice.line.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Nhóm dòng hóa đơn cho IPC

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Nhóm dòng hóa đơn cho IPC
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới nhóm dòng hóa đơn cho IPC và nhập thông tin cần thiết
- [Trường và công thức chính](#công-thức-tính): Thành tiền (trước thuế) bằng tổng các dòng IPC cần nhóm
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Nhóm dòng hóa đơn cho IPC: Hệ thống tự động điền trường nào khi lưu?
Cách hỏi khác: Trường nào tự động cập nhật khi lưu?
Hệ thống tự động điền trường Thành tiền (trước thuế) khi lưu.
Xem mục Giá trị tự động điền.

#### Nhóm dòng hóa đơn cho IPC: Trường Thành tiền (trước thuế) tự động điền từ đâu?
Cách hỏi khác: Thành tiền (trước thuế) lấy từ đâu; Giá trị tự động của Thành tiền (trước thuế)
Thành tiền (trước thuế) được hệ thống tự động tính toán và lưu khi lưu chứng từ.
Xem mục Giá trị tự động điền.

#### Nhóm dòng hóa đơn cho IPC: Ai có quyền thao tác với hóa đơn IPC?
Cách hỏi khác: Phân quyền hóa đơn IPC; Ai được quyền sửa hóa đơn IPC
Người dùng thuộc nhóm Quản lý dự án có quyền Đọc, Ghi, Tạo và Xóa đối với các bản ghi liên quan đến hóa đơn IPC. Vai trò Quản lý dự án có quyền thực hiện các thao tác trên hóa đơn IPC [?].
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.
Danh mục cần khai báo trước: Trình trợ giúp / Trình tạo.
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Nhóm dòng hóa đơn cho IPC không có trường trạng thái.

### Các bước chính của chức năng
1. Tạo mới nhóm dòng hóa đơn cho IPC.
2. Nhập các thông tin cần thiết vào hệ thống.
3. Lưu thông tin để sử dụng cho các bước tiếp theo.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho mục "Nhóm dòng hóa đơn cho IPC" không chứa thông tin về các nút, số chứng từ, trường bắt buộc hoặc đường dẫn menu, nội dung này chưa xác định [?].

## Kịch bản minh họa

Kịch bản này mô tả việc nhóm 2 dòng IPC có Thành tiền (trước thuế) là 100.000 và 200.000 (số liệu minh họa).

1. Tạo mới nhóm dòng hóa đơn cho IPC.
2. Nhập các dòng IPC cần nhóm vào hệ thống.
3. Hệ thống tự động tính toán Thành tiền (trước thuế) bằng cách cộng tổng các dòng IPC cần nhóm.
4. Lưu thông tin để sử dụng cho các bước tiếp theo.

Kết quả:
- Thành tiền (trước thuế) hiển thị là 300.000.
- Hệ thống sinh ra nhóm dòng hóa đơn cho IPC.
- Bút toán được ghi nhận với các tài khoản lấy từ cấu hình của hệ thống.

### Nhóm dòng hóa đơn cho IPC với 1 dòng sản phẩm
Kịch bản này mô tả việc nhóm 1 dòng IPC có Thành tiền (trước thuế) là 500.000 (số liệu minh họa).

1. Tạo mới nhóm dòng hóa đơn cho IPC.
2. Nhập dòng IPC cần nhóm vào hệ thống.
3. Hệ thống tự động tính toán Thành tiền (trước thuế) bằng cách cộng tổng các dòng IPC cần nhóm.
4. Lưu thông tin để sử dụng cho các bước tiếp theo.

Kết quả:
- Thành tiền (trước thuế) hiển thị là 500.000.
- Hệ thống sinh ra nhóm dòng hóa đơn cho IPC.
- Bút toán được ghi nhận với các tài khoản lấy từ cấu hình của hệ thống.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Trình trợ giúp / Trình tạo | Wizard Id | Chọn trình trợ giúp tạo hóa đơn cho CĐTV. | Tùy chỉnh Xboss |
| Các dòng IPC cần nhóm | IPC Lines to Group | Chọn các dòng IPC cần nhóm. | Tùy chỉnh Xboss |
| Thay đổi mô tả | Custom Description | Thay đổi mô tả. | Tùy chỉnh Xboss |
| Thành tiền (trước thuế) | Subtotal | Tính thành tiền trước thuế. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Trình trợ giúp / Trình tạo | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Các dòng IPC cần nhóm | Người dùng nhập | - | - | Luôn sửa được |
| Thay đổi mô tả | Người dùng nhập | - | - | Luôn sửa được |
| Thành tiền (trước thuế) | Tự tính | tự tính từ Các dòng IPC cần nhóm (có lưu) | - | Luôn sửa được |



## Giá trị tự động điền


Khi lưu (trường tính có lưu và giá trị gán thêm):
- Thành tiền (trước thuế)

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|



## Công thức tính

Mức tin cậy: [Code]

### Công thức tính

Thành tiền (trước thuế)
Công thức: Tổng các dòng IPC cần nhóm.
Ký hiệu: Thành tiền (trước thuế) = Tổng (Các dòng IPC cần nhóm).
Làm tròn: Không có.
Ngày: Không có.
Tỷ giá: Không có.
Trường hợp biên: Không có.

Ví dụ minh họa:
Giả sử có 2 dòng IPC cần nhóm với Thành tiền (trước thuế) lần lượt là 100.000 và 200.000.
Thành tiền (trước thuế) = 100.000 + 200.000 = 300.000.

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

| Nhóm trường | Khả năng thêm/xóa |
| :--- | :--- |
| - | - |

| Nhóm trường | Khả năng xóa chứng từ |
| :--- | :--- |
| - | - |

Chưa xác định [?] các trường có thể sửa hoặc xóa tại trạng thái nào.
Chưa xác định [?] các trường có thể thêm hoặc xóa tại trạng thái nào.
Chưa xác định [?] trạng thái cho phép xóa chứng từ.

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý dự án có quyền Đọc, Ghi, Tạo và Xóa đối với các bản ghi liên quan đến hóa đơn IPC.

Quy tắc lọc bản ghi áp dụng cho mọi người trong hệ thống. Các quy tắc toàn cục yêu cầu thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Hệ thống không có trường công ty trên mẫu dữ liệu này và không có quy tắc lọc theo công ty.

Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Các chức năng chạy quyền hệ thống cho phép thực hiện hành động vượt phân quyền.

Vai trò Quản lý dự án có quyền thực hiện các thao tác trên hóa đơn IPC [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-DA-068 | Trường Wizard ID không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/ipc_invoice_line_wizard.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong logic xử lý ngầm. |
| HT-DA-069 | Trường IPC Lines to Group không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường này trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/ipc_invoice_line_wizard.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho nội bộ hoặc xử lý logic ngầm. |
| HT-DA-070 | Trường Mô tả tùy chỉnh không xuất hiện trên giao diện người dùng. | - | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/ipc_invoice_line_wizard.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các mục đích nội bộ hoặc ẩn trên giao diện. |
| HT-DA-071 | Trường Tổng tiền chưa được hiển thị trên giao diện người dùng. | Người dùng không thấy được giá trị tổng tiền trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/du_an_thi_cong/ipc_invoice_line_wizard.md#trường) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/du_an_thi_cong/ipc_invoice_line_wizard.md](../../_tech/du_an_thi_cong/ipc_invoice_line_wizard.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
