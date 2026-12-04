---
title: Đồ thuật Tạo Hoá đơn Lãi Vay
linh_vuc: Tài chính – Vay & cho vay
loai: wizard
model: borrow.interest.invoicing.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Đồ thuật Tạo Hoá đơn Lãi Vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Đồ thuật Tạo Hoá đơn Lãi Vay không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chọn loại khoản vay và kỳ hạn để tạo hóa đơn lãi vay. Hệ thống tính toán số tiền lãi dựa trên cấu hình của loại khoản vay. Xác nhận thông tin và tạo hóa đơn.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Đồ thuật Tạo Hoá đơn Lãi Vay: Hệ thống tính toán lãi dựa trên yếu tố nào?
Cách hỏi khác: Căn cứ tính lãi là gì?
Hệ thống tính toán số tiền lãi dựa trên cấu hình của loại khoản vay.
Xem mục Quy trình.

#### Đồ thuật Tạo Hoá đơn Lãi Vay: Trường Lãi chờ Xuất hoá đơn to Invoice có tự động điền không?
Cách hỏi khác: Lãi chờ Xuất hoá đơn to Invoice có mặc định không?
Trường này mặc định tính lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Đồ thuật Tạo Hoá đơn Lãi Vay: Khi nào có thể xóa chứng từ?
Cách hỏi khác: Xóa chứng từ ở trạng thái nào?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Đồ thuật Tạo Hoá đơn Lãi Vay: Tại sao không thể thực hiện một số thao tác?
Cách hỏi khác: Có quy tắc chặn nào không?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy tắc chặn.

#### Đồ thuật Tạo Hoá đơn Lãi Vay: Ai có quyền xem và tạo bản ghi trên Wizard hóa đơn lãi vay?
Cách hỏi khác: Ai được phép sử dụng Wizard hóa đơn lãi vay?
Nhóm người dùng quản lý khoản vay có quyền xem và tạo bản ghi trên Wizard hóa đơn lãi vay.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

không có

## Quy trình

Đồ thuật Tạo Hoá đơn Lãi Vay không có trường trạng thái.

Các bước chính của chức năng:
1. Chọn loại khoản vay và kỳ hạn để tạo hóa đơn lãi vay.
2. Hệ thống tính toán số tiền lãi dựa trên cấu hình của loại khoản vay.
3. Xác nhận thông tin và tạo hóa đơn.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Đồ thuật Tạo Hoá đơn Lãi Vay không chứa thông tin về các nút, số chứng từ, trường bắt buộc hoặc đường dẫn menu, các nội dung hướng dẫn thao tác chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản tạo hóa đơn lãi vay đơn giản
Người dùng chọn Loại khoản vay và Kỳ hạn để tạo hóa đơn. Hệ thống tự động tính toán số tiền lãi dựa trên cấu hình của Loại khoản vay. Người dùng xác nhận thông tin và thực hiện tạo hóa đơn.

Các bước thực hiện:
1. Chọn Loại khoản vay và Kỳ hạn.
2. Hệ thống tính toán số tiền lãi.
3. Xác nhận thông tin và tạo hóa đơn.

Thông tin hệ thống:
- Số tiền lãi: Hệ thống tự điền dựa trên cấu hình của Loại khoản vay.
- Chứng từ được sinh: Hóa đơn lãi vay.
- Bút toán:
    - Nợ: Tài khoản lấy từ trường cấu hình của Loại khoản vay.
    - Có: Tài khoản lấy từ trường cấu hình của Loại khoản vay.

Số liệu minh họa:
- Loại khoản vay: Cho vay tiêu dùng.
- Kỳ hạn: 12 tháng.
- Số tiền lãi: [?] (chưa xác định).

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (1 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Lãi chờ Xuất hoá đơn to Invoice | Interests to Invoice | Lưu danh sách các dòng lãi chờ xuất hóa đơn. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Lãi chờ Xuất hoá đơn to Invoice | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Lãi chờ Xuất hoá đơn to Invoice: mặc định tính lúc tạo mới [Code]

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
| User | có | có | có | - |

Hệ thống phân quyền dựa trên nhóm người dùng và quy tắc lọc bản ghi. Quyền truy cập được gộp từ quyền của nhóm và các nhóm kế thừa. Quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Đối với dữ liệu đa công ty, hệ thống không có trường công ty trên model và không có quy tắc lọc theo công ty [?]. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống hỗ trợ chức năng chạy quyền hệ thống để vượt phân quyền khi cần thiết.

Nhóm người dùng quản lý khoản vay có quyền xem và tạo bản ghi trên Wizard hóa đơn lãi vay. Các quyền khác của vai trò này chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/borrow_interest_invoicing_wizard.md](../../_tech/ke_toan_tai_chinh/borrow_interest_invoicing_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
