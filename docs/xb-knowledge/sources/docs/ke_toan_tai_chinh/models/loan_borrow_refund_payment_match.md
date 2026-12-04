---
title: Khớp khoản thanh toán hoàn gốc khoản vay
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: loan.borrow.refund.payment.match
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Khớp khoản thanh toán hoàn gốc khoản vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Khớp khoản thanh toán hoàn gốc khoản vay
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chọn khoản vay cần hoàn gốc và nhập số tiền hoàn gốc để xác nhận việc hoàn gốc khoản vay
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Khớp khoản thanh toán hoàn gốc khoản vay: Chứng từ này có trạng thái không?
Cách hỏi khác: Trạng thái của chứng từ hoàn gốc
Chứng từ này không có trường trạng thái. Xem mục Quy trình.

#### Khớp khoản thanh toán hoàn gốc khoản vay: Ai có quyền xóa bản ghi này?
Cách hỏi khác: Quyền xóa bản ghi hoàn gốc
Người dùng thuộc nhóm Quản lý khoản vay có quyền xóa bản ghi. Xem mục Phân quyền.

#### Khớp khoản thanh toán hoàn gốc khoản vay: Người dùng nhóm Kế toán có được xem bản ghi này không?
Cách hỏi khác: Quyền xem của kế toán
Người dùng thuộc nhóm Kế toán có quyền xem bản ghi này. Xem mục Phân quyền.

#### Khớp khoản thanh toán hoàn gốc khoản vay: Hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: Giá trị tự động điền
Hệ thống không có giá trị tự động điền ngoài giá trị người dùng nhập. Xem mục Giá trị tự động điền.

#### Khớp khoản thanh toán hoàn gốc khoản vay: Cần chuẩn bị những danh mục nào trước khi dùng?
Cách hỏi khác: Danh mục cần khai báo
Cần khai báo các danh mục: Hoàn Gốc, Giải ngân, Hợp đồng. Xem mục Cấu hình trước khi dùng.

#### Khớp khoản thanh toán hoàn gốc khoản vay: Các nhóm người dùng nào có quyền xem bản ghi này?
Cách hỏi khác: Nhóm Kế toán có được xem không?; quyền xem của nhóm Kế toán?
Người dùng thuộc nhóm Kế toán có quyền xem bản ghi này. Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.

Danh mục cần khai báo trước:
*   Hoàn Gốc
*   Giải ngân
*   Hợp đồng

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
1. Tạo và chọn khoản vay cần thực hiện hoàn gốc.
2. Nhập số tiền hoàn gốc và các thông tin liên quan.
3. Xác nhận và lưu chứng từ để ghi nhận việc hoàn gốc khoản vay.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Khớp khoản thanh toán hoàn gốc khoản vay không chứa thông tin về nút, số chứng từ, trường bắt buộc hoặc đường dẫn menu, các nội dung hướng dẫn thao tác chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản hoàn gốc khoản vay thông thường
Người dùng thực hiện các bước sau để ghi nhận việc hoàn gốc:
1. Chọn khoản vay cần thực hiện hoàn gốc.
2. Nhập số tiền hoàn gốc và các thông tin liên quan.
3. Xác nhận và lưu chứng từ.

Hệ thống tự điền các thông tin liên quan dựa trên khoản vay được chọn. Chứng từ được sinh ra sau khi lưu để ghi nhận việc hoàn gốc. Bút toán được ghi nhận với các tài khoản lấy từ trường cấu hình.

Số liệu minh họa:
- Số tiền hoàn gốc: 100.000.000 VNĐ.
- Bút toán:
  - Nợ: Tài khoản lấy từ trường cấu hình.
  - Có: Tài khoản lấy từ trường cấu hình.

Chưa xác định [?] các trạng thái của chứng từ vì chứng từ này không có trường trạng thái.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Hoàn Gốc | Refund | Chọn bản ghi hoàn gốc khoản vay. | Tùy chỉnh Xboss |
| Giải ngân | Disbursement Id | Chọn bản ghi giải ngân. | Tùy chỉnh Xboss |
| Hợp đồng | Order Id | Hợp đồng liên quan. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Hoàn Gốc | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Giải ngân | Tự lấy | lấy từ Hoàn Gốc | - | Luôn sửa được |
| Hợp đồng | Tự lấy | lấy từ Hoàn Gốc | - | Luôn sửa được |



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

Chi tiết điều kiện:
- Cho phép thêm: chưa xác định [?]
- Cho phép xóa: chưa xác định [?]
- Cho phép xóa chứng từ: chưa xác định [?]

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
| Show Full Accounting Features | có | - | - | - |
| User | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý khoản vay có quyền xem, tạo, chỉnh sửa và xóa bản ghi khớp toán thanh toán hoàn trả khoản vay. Người dùng thuộc nhóm Kế toán có quyền xem bản ghi này.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống không có quy tắc lọc theo công ty cho mẫu dữ liệu này. Các trường, nút và menu không bị ẩn theo nhóm. Các chức năng chạy quyền hệ thống chưa được xác định [?].

> **Lưu ý:** Quyền truy cập được gộp từ các nhóm kế thừa. Người dùng thuộc nhóm Quản lý khoản vay mặc định có quyền của nhóm Kế toán.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-154 | Trường Refund không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Refund. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_payment_match.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các logic xử lý ngầm. |
| HT-KT-155 | Trường Mã giải ngân không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_payment_match.md#trường) | Giữ nguyên. |
| HT-KT-156 | Trường Mã đơn hàng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được sử dụng trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_payment_match.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho các logic xử lý ngầm. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_borrow_refund_payment_match.md](../../_tech/ke_toan_tai_chinh/loan_borrow_refund_payment_match.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
