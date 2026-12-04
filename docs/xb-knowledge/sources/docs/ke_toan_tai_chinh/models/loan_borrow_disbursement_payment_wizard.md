---
title: Wizard thanh toán giải ngân vay
linh_vuc: Tài chính – Vay & cho vay
loai: wizard
model: loan.borrow.disbursement.payment.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Wizard thanh toán giải ngân vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Wizard thanh toán giải ngân vay không có trường trạng thái.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng mở Wizard thanh toán giải ngân vay và thực hiện các thao tác thanh toán giải ngân theo quy trình nghiệp vụ.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Wizard thanh toán giải ngân vay: Khi nào có thể thêm hoặc xóa chứng từ?
Cách hỏi khác: Cho phép thêm xóa khi nào?; Quy định xóa chứng từ?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Sửa và xóa theo trạng thái.

#### Wizard thanh toán giải ngân vay: Hệ thống tự động điền thông tin gì khi tạo mới?
Cách hỏi khác: Trường nào tự động điền?; Tạo mới tự điền gì?
Hệ thống mặc định tính Khoản Giải ngân lúc tạo mới.
Xem mục Giá trị tự động điền.

#### Wizard thanh toán giải ngân vay: Trường Khoản Giải ngân được lấy dữ liệu từ đâu?
Cách hỏi khác: Khoản Giải ngân tự động điền từ đâu?; dữ liệu Khoản Giải ngân lấy từ đâu?
Trường Khoản Giải ngân mặc định tính lúc tạo mới. Xem mục Giá trị tự động điền.

#### Wizard thanh toán giải ngân vay: Có thể xóa chứng từ này khi nào?
Cách hỏi khác: Xóa chứng từ ở trạng thái nào?; khi nào được xóa?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Wizard thanh toán giải ngân vay: Có liên kết sang phân hệ kế toán hay kho không?
Cách hỏi khác: Có ghi sổ sang kế toán không?; có liên kết phân hệ khác không?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Wizard thanh toán giải ngân vay: Báo cáo liên quan đến chứng từ này lấy từ đâu?
Cách hỏi khác: Xem báo cáo nào?; số liệu báo cáo lấy từ đâu?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [?]

không có

## Quy trình

Wizard thanh toán giải ngân vay không có trường trạng thái.

Các bước chính của chức năng:
1. Người dùng mở Wizard thanh toán giải ngân vay.
2. Hệ thống hiển thị các thông tin liên quan đến việc thanh toán giải ngân.
3. Người dùng thực hiện các thao tác thanh toán giải ngân theo quy trình nghiệp vụ.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Thanh toán giải ngân vay
Chưa xác định [?] các bước thực hiện và các trường bắt buộc vì dữ kiện không cung cấp thông tin về nút, số chứng từ, trường bắt buộc và menu.

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản thanh toán giải ngân vay đơn giản

Người dùng mở Wizard thanh toán giải ngân vay để thực hiện giải ngân cho một khoản vay.

1. Người dùng nhập các thông tin cần thiết vào Wizard.
2. Hệ thống hiển thị các thông tin liên quan đến việc thanh toán giải ngân.
3. Người dùng thực hiện các thao tác thanh toán giải ngân theo quy trình nghiệp vụ.

Trạng thái và dữ liệu:
- Wizard thanh toán giải ngân vay không có trường trạng thái.
- Các trường hệ thống tự điền chưa xác định [?].
- Chứng từ được sinh chưa xác định [?].
- Bút toán Nợ/Có chưa xác định [?].

Số liệu minh họa:
- Số liệu minh họa chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (1 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Khoản Giải ngân | Disbursements | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Khoản Giải ngân | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Khoản Giải ngân: mặc định tính lúc tạo mới [Code]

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý khoản vay được cấp quyền xem, tạo và chỉnh sửa các bản ghi liên quan đến thanh toán giải ngân.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống kiểm tra quyền truy cập dựa trên nhóm người dùng và các quyền kế thừa từ nhóm kế toán. Đối với dữ liệu đa công ty, hệ thống chưa có quy tắc lọc theo công ty và không có trường công ty trên mẫu dữ liệu này [?].

Các nút chức năng và menu được hiển thị dựa trên quyền của nhóm. Hệ thống hỗ trợ thực thi các tác vụ vượt phân quyền khi cần thiết. Vai trò cụ thể của từng nhóm người dùng chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_borrow_disbursement_payment_wizard.md](../../_tech/ke_toan_tai_chinh/loan_borrow_disbursement_payment_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
