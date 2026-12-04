---
title: Đồ thuật Thanh toán Hoàn gốc cho vay
linh_vuc: Tài chính – Vay & cho vay
loai: wizard
model: loan.lend.refund.payment.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Đồ thuật Thanh toán Hoàn gốc cho vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Đồ thuật Thanh toán Hoàn gốc cho vay
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo và lưu thông tin Đồ thuật Thanh toán Hoàn gốc cho vay, xác nhận thông tin liên quan, thực hiện các bước nghiệp vụ để hoàn tất quy trình thanh toán.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Đồ thuật Thanh toán Hoàn gốc cho vay: Quyền của người dùng đối với chứng từ này?
Cách hỏi khác: Quyền của người dùng; quyền quản lý khoản vay
Người dùng thuộc nhóm Quản lý khoản vay được cấp quyền xem, tạo và chỉnh sửa đối với các bản ghi liên quan đến hoàn trả khoản vay.
Xem mục Phân quyền.

#### Đồ thuật Thanh toán Hoàn gốc cho vay: Trường Hoàn gốc được tự động điền như thế nào?
Cách hỏi khác: Giá trị Hoàn gốc lấy từ đâu?; trường Hoàn gốc tự động điền không?
Trường Hoàn gốc mặc định tính lúc tạo mới.
Xem mục Giá trị tự động điền.

## Cấu hình trước khi dùng

Mở chứng từ tại menu Kế toán ‣ Cấu hình ‣ Thiết lập.

Không có danh mục cần khai báo trước.

Không có tham số cần bật.

Không có cách cấp số chứng từ.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:
- Tạo và lưu thông tin Đồ thuật Thanh toán Hoàn gốc cho vay.
- Xác nhận các thông tin liên quan đến việc hoàn gốc khoản vay.
- Thực hiện các bước nghiệp vụ để hoàn tất quy trình thanh toán.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Đồ thuật Thanh toán Hoàn gốc cho vay không chứa thông tin về các nút, số chứng từ, trường bắt buộc hoặc đường dẫn menu, các nội dung hướng dẫn thao tác chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản hoàn gốc khoản vay đơn giản
Người dùng tạo và lưu thông tin Đồ thuật Thanh toán Hoàn gốc cho vay để bắt đầu quy trình. Hệ thống lưu trữ các thông tin cơ bản của nghiệp vụ.

Người dùng xác nhận các thông tin liên quan đến việc hoàn gốc khoản vay.

Người dùng thực hiện các bước nghiệp vụ để hoàn tất quy trình thanh toán.

Các trường hệ thống tự điền chưa xác định [?].
Chứng từ được sinh chưa xác định [?].
Bút toán Nợ/Có chưa xác định [?].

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

Chi tiết điều kiện chỉnh sửa và xóa

- Cho phép thêm hoặc xóa khi trạng thái là chưa xác định [?].
- Cho phép xóa chứng từ khi trạng thái là chưa xác định [?].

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý khoản vay được cấp quyền xem, tạo và chỉnh sửa đối với các bản ghi liên quan đến hoàn trả khoản vay.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Hệ thống áp dụng cơ chế gộp quyền của Odoo 17: quyền truy cập mẫu dữ liệu được cộng gộp qua các nhóm, trong khi các quy tắc lọc toàn cục yêu cầu thỏa mãn đồng thời, còn quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Đối với dữ liệu đa công ty, hệ thống chưa xác định có trường công ty hoặc quy tắc lọc theo công ty hay không [?]. Các trường, nút và menu không được ẩn theo nhóm. Hệ thống không hỗ trợ chức năng vượt phân quyền [?].

Vai trò Quản lý khoản vay có quyền xem, tạo và chỉnh sửa [Code]. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_lend_refund_payment_wizard.md](../../_tech/ke_toan_tai_chinh/loan_lend_refund_payment_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
