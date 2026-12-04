---
title: Wizard thanh toán hoàn gốc khoản vay
linh_vuc: Tài chính – Vay & cho vay
loai: wizard
model: loan.borrow.refund.payment.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Wizard thanh toán hoàn gốc khoản vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Wizard thanh toán hoàn gốc khoản vay không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng mở Wizard thanh toán hoàn gốc khoản vay và thực hiện các thao tác cần thiết trên Wizard.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Wizard thanh toán hoàn gốc khoản vay: Tại sao không thể xóa chứng từ này?
Cách hỏi khác: Điều kiện xóa chứng từ là gì?
Chưa xác định [?].
Xem mục Các trường.

#### Wizard thanh toán hoàn gốc khoản vay: Làm thế nào để sửa thông tin trên Wizard?
Cách hỏi khác: Cho phép sửa khi nào?
Chưa xác định [?].
Xem mục Các trường.

#### Wizard thanh toán hoàn gốc khoản vay: Làm thế nào để thực hiện thanh toán hoàn gốc?
Cách hỏi khác: Các bước thực hiện thanh toán hoàn gốc?
Chưa xác định [?].
Xem mục Các trường.

#### Wizard thanh toán hoàn gốc khoản vay: trường Hoàn gốc được tự động điền như thế nào?
Cách hỏi khác: giá trị mặc định của trường Hoàn gốc; trường Hoàn gốc tự lấy từ đâu
Trường Hoàn gốc mặc định tính lúc tạo mới.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

không có

## Quy trình

Wizard thanh toán hoàn gốc khoản vay không có trường trạng thái.

Các bước chính của chức năng:
1. Người dùng mở Wizard thanh toán hoàn gốc khoản vay.
2. Hệ thống hiển thị các thông tin liên quan đến việc thanh toán hoàn gốc.
3. Người dùng thực hiện các thao tác cần thiết trên Wizard để xử lý thanh toán hoàn gốc.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Thanh toán hoàn gốc khoản vay
Chưa xác định [?] các bước thực hiện và các trường bắt buộc vì dữ kiện không cung cấp thông tin về nút, số chứng từ, trường bắt buộc và menu.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản thanh toán hoàn gốc khoản vay
Người dùng mở Wizard thanh toán hoàn gốc khoản vay để thực hiện thanh toán. Hệ thống hiển thị các thông tin liên quan đến việc thanh toán hoàn gốc. Người dùng thực hiện các thao tác cần thiết trên Wizard để xử lý thanh toán hoàn gốc.

Số liệu minh họa:
- Số tiền thanh toán hoàn gốc: 100.000.000 VNĐ.

Các bước thực hiện:
1. Người dùng mở Wizard thanh toán hoàn gốc khoản vay.
2. Hệ thống hiển thị các thông tin liên quan đến việc thanh toán hoàn gốc.
3. Người dùng thực hiện các thao tác cần thiết trên Wizard để xử lý thanh toán hoàn gốc.

Trạng thái và chứng từ:
- Hệ thống không có trường trạng thái trên Wizard.
- Chưa xác định chứng từ được sinh [?].
- Chưa xác định bút toán Nợ/Có [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (1 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Hoàn gốc | Refunds | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Hoàn gốc | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Hoàn gốc: mặc định tính lúc tạo mới [Code]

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý khoản vay được cấp quyền xem, tạo và chỉnh sửa đối với các bản ghi liên quan đến thanh toán hoàn trả khoản vay.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống áp dụng cơ chế gộp quyền của Odoo 17: quyền truy cập mẫu dữ liệu được cộng gộp qua các nhóm, trong khi các quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Đối với dữ liệu đa công ty, hệ thống chưa xác định có trường công ty hoặc quy tắc lọc theo công ty hay không [?]. Các trường, nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống để vượt phân quyền chưa được xác định [?].

Vai trò Quản lý khoản vay có quyền thực hiện các tác vụ liên quan đến thanh toán hoàn trả khoản vay [Code].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_borrow_refund_payment_wizard.md](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_payment_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
