---
title: account.reconcile.wizard
linh_vuc: Kế toán – Mở rộng
loai: wizard
model: account.reconcile.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# account.reconcile.wizard

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ này không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): chưa xác định
- [Trường và công thức chính](#công-thức-tính): không có công thức tính riêng
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### account.reconcile.wizard: Đối chiếu: Bấm nút này thì hệ thống làm gì?
Cách hỏi khác: Nút này có tác dụng gì?; Chức năng của nút?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### account.reconcile.wizard: Đối chiếu: Làm thế nào nếu nhập sai dữ liệu?
Cách hỏi khác: Sửa lỗi thế nào?; Nhập sai thì xử lý ra sao?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
- [?] chưa xác định.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới
1. Truy cập vào menu chưa xác định [?].
2. Nhấn nút chưa xác định [?].
3. Nhập các thông tin vào các trường chưa xác định [?].
4. Nhấn nút chưa xác định [?].
Kết quả: Hệ thống tạo mới chứng từ với các thông tin đã nhập.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản đối soát thủ công
Chứng từ này không có trường trạng thái. Các bước thực hiện của chức năng chưa xác định [?]. Hệ thống chưa cung cấp dữ kiện về các trường tự động điền, chứng từ được sinh hoặc các bút toán Nợ/Có phát sinh trong quy trình này.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (0 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|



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

Chưa xác định [?] khi nào có thể thêm hoặc xóa dữ liệu.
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
| (không có dòng quyền riêng cho model này) | - | - | - | - |

Mức tin cậy: [?]

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn nếu hệ thống có quy tắc lọc theo công ty và trường công ty trên mẫu dữ liệu. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Các quyền truy cập mẫu dữ liệu được gộp qua các nhóm người dùng. Các trường, nút và menu sẽ bị ẩn hoặc hiển thị dựa trên nhóm người dùng được gán. Một số chức năng được thực thi với quyền hệ thống để vượt phân quyền.

Hiện tại, các quy tắc lọc bản ghi, quyền truy cập mẫu dữ liệu, nút giới hạn nhóm và chức năng chạy quyền hệ thống chưa được xác định [?]. Vai trò cụ thể của từng người dùng chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_reconcile_wizard.md](../../_tech/ke_toan_tai_chinh/account_reconcile_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
