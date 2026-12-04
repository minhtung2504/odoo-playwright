---
title: Đồ thuật Xuất hoá đơn Lãi Cho vay
linh_vuc: Tài chính – Vay & cho vay
loai: wizard
model: lend.interest.invoicing.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Đồ thuật Xuất hoá đơn Lãi Cho vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Đồ thuật Xuất hoá đơn Lãi Cho vay
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới Đồ thuật Xuất hoá đơn Lãi Cho vay và nhập thông tin cần thiết
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Đồ thuật Xuất hoá đơn Lãi Cho vay: Làm thế nào để hủy chứng từ?
Cách hỏi khác: Cách hủy chứng từ; Hủy chứng từ như thế nào
Chọn chứng từ cần hủy và nhấn nút hủy. Xem mục Hủy.

#### Đồ thuật Xuất hoá đơn Lãi Cho vay: Nút đảo hoặc điều chỉnh có tác dụng gì?
Cách hỏi khác: Nút đảo hoặc điều chỉnh làm gì; Chức năng nút đảo hoặc điều chỉnh
Hệ thống thực hiện đảo hoặc điều chỉnh cho chứng từ khi nhấn nút này. Xem mục Đảo hoặc điều chỉnh.

#### Đồ thuật Xuất hoá đơn Lãi Cho vay: Hệ thống tự động điền thông tin gì khi tạo mới?
Cách hỏi khác: Trường nào tự động điền; Lãi chờ Xuất hoá đơn to Invoice mặc định thế nào
Trường Lãi chờ Xuất hoá đơn to Invoice mặc định tính lúc tạo mới. Xem mục Giá trị tự động điền.

#### Đồ thuật Xuất hoá đơn Lãi Cho vay: Tại sao không thể xóa hoặc sửa chứng từ?
Cách hỏi khác: Điều kiện xóa chứng từ; Khi nào được sửa chứng từ
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Đồ thuật Xuất hoá đơn Lãi Cho vay: Ai có quyền xem và tạo chứng từ này?
Cách hỏi khác: Ai được quyền quản lý hóa đơn lãi vay; Quyền của nhóm Quản lý khoản vay
Người dùng thuộc nhóm Quản lý khoản vay được cấp quyền Xem, Tạo và Cập nhật đối với các bản ghi liên quan đến hóa đơn lãi vay. Xem mục Phân quyền.

#### Đồ thuật Xuất hoá đơn Lãi Cho vay: Ai có quyền Xem, Tạo và Cập nhật chứng từ này?
Cách hỏi khác: Ai được phép thao tác với hóa đơn lãi vay; quyền hạn của nhóm Quản lý khoản vay
Người dùng thuộc nhóm Quản lý khoản vay được cấp quyền Xem, Tạo và Cập nhật đối với các bản ghi liên quan đến hóa đơn lãi vay.
Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

### Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo mới Đồ thuật Xuất hoá đơn Lãi Cho vay.
2. Nhập các thông tin cần thiết vào hệ thống.
3. Thực hiện các bước nghiệp vụ liên quan đến việc xuất hóa đơn lãi cho vay.

## Hướng dẫn thao tác

1. Truy cập menu và chọn tạo mới chứng từ.
2. Nhập các thông tin bắt buộc vào các trường tương ứng.
3. Nhấn nút để lưu và tạo mới chứng từ.
Kết quả: Hệ thống tạo mới chứng từ với các thông tin đã nhập.

### Xác nhận
1. Chọn chứng từ cần xác nhận.
2. Nhấn nút xác nhận.
Kết quả: Chứng từ chuyển sang trạng thái đã xác nhận.

### Hủy
1. Chọn chứng từ cần hủy.
2. Nhấn nút hủy.
Kết quả: Chứng từ chuyển sang trạng thái đã hủy.

### Đảo hoặc điều chỉnh
1. Chọn chứng từ cần đảo hoặc điều chỉnh.
2. Nhấn nút đảo hoặc điều chỉnh.
Kết quả: Hệ thống thực hiện đảo hoặc điều chỉnh cho chứng từ.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản xuất hóa đơn lãi cho vay đơn giản
1. Tạo mới Đồ thuật Xuất hoá đơn Lãi Cho vay.
2. Nhập các thông tin cần thiết vào hệ thống.
3. Thực hiện các bước nghiệp vụ liên quan đến việc xuất hóa đơn lãi cho vay.
4. Hệ thống tự điền các trường chưa xác định [?].
5. Chứng từ được sinh chưa xác định [?].
6. Bút toán Nợ/Có chưa xác định [?].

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

Chưa xác định [?] khi nào có thể thêm hoặc xóa thông tin trên Đồ thuật Xuất hoá đơn Lãi Cho vay.
Chưa xác định [?] trạng thái nào cho phép xóa chứng từ.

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý khoản vay được cấp quyền Xem, Tạo và Cập nhật đối với các bản ghi liên quan đến hóa đơn lãi vay.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống áp dụng cơ chế gộp quyền của Odoo 17: quyền truy cập mẫu dữ liệu được cộng gộp qua các nhóm, trong đó các quy tắc toàn cục phải thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Đối với dữ liệu đa công ty, hệ thống chưa có quy tắc lọc theo công ty [?]. Các trường, nút và menu không được ẩn theo nhóm [?]. Các chức năng chạy quyền hệ thống để vượt phân quyền chưa được xác định [?].

Vai trò Quản lý khoản vay có quyền Xem, Tạo và Cập nhật [Code]. Các quyền khác chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/lend_interest_invoicing_wizard.md](../../_tech/ke_toan_tai_chinh/lend_interest_invoicing_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
