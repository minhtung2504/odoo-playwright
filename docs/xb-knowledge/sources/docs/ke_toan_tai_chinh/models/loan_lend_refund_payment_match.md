---
title: Khớp khoản thanh toán hoàn gốc cho vay
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: loan.lend.refund.payment.match
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# Khớp khoản thanh toán hoàn gốc cho vay

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Khớp khoản thanh toán hoàn gốc cho vay
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo mới và nhập thông tin khống khoản thanh toán hoàn gốc cho vay rồi xác nhận và thực hiện các bước nghiệp vụ liên quan
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Khớp khoản thanh toán hoàn gốc cho vay: Người dùng nhóm Kế toán có thể sửa chứng từ không?
Cách hỏi khác: Kế toán có quyền sửa không?
Người dùng nhóm Kế toán chỉ có quyền xem.
Xem mục Phân quyền.

#### Khớp khoản thanh toán hoàn gốc cho vay: Làm thế nào để xóa chứng từ?
Cách hỏi khác: Cách xóa chứng từ, xóa chứng từ hoàn gốc
Cho phép xóa chứng từ khi trạng thái là chưa xác định [?].
Xem mục Sửa và xóa theo trạng thái.

#### Khớp khoản thanh toán hoàn gốc cho vay: Hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: Có tự động điền không?
Không có giá trị tự động điền ngoài giá trị người dùng nhập.
Xem mục Giá trị tự động điền.

#### Khớp khoản thanh toán hoàn gốc cho vay: Hệ thống có tự động điền thông tin nào không?
Cách hỏi khác: Trường nào tự động lấy dữ liệu; có giá trị mặc định nào không
Chưa đủ dữ liệu trong tài liệu.
Xem mục Giá trị tự động điền.

#### Khớp khoản thanh toán hoàn gốc cho vay: Có thể xóa chứng từ khi nào?
Cách hỏi khác: Điều kiện xóa chứng từ; khi nào được xóa
Cho phép xóa chứng từ khi trạng thái là chưa xác định [?].
Xem mục Sửa và xóa theo trạng thái.

#### Khớp khoản thanh toán hoàn gốc cho vay: Có thể sửa chứng từ khi nào?
Cách hỏi khác: Điều kiện chỉnh sửa; khi nào được sửa
Cho phép thêm hoặc xóa khi trạng trị là chưa xác định [?].
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Không có.

## Quy trình

Chứng từ không có trường trạng thái. Các bước chính của chức năng bao gồm:
1. Tạo mới và nhập thông tin khống khoản thanh toán hoàn gốc cho vay.
2. Xác nhận và thực hiện các bước nghiệp vụ liên quan đến việc hoàn gốc cho vay.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Khớp khoản thanh toán hoàn gốc cho vay không chứa thông tin về nút, số chứng từ, trường bắt buộc hoặc menu, nên các bước thao tác chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản hoàn gốc cho vay
1. Tạo mới và nhập thông tin khống khoản thanh toán hoàn gốc cho vay.
2. Xác nhận và thực hiện các bước nghiệp vụ liên quan đến việc hoàn gốc cho vay.

Hệ thống tự điền: chưa xác định [?].
Chứng từ được sinh: chưa xác định [?].
Bút toán Nợ/Có: chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (3 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Hoàn Gốc | Refund | - | Tùy chỉnh Xboss |
| Giải ngân | Disbursement Id | - | Tùy chỉnh Xboss |
| Hợp đồng | Order Id | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Hoàn Gốc | Người dùng nhập | - | - | Luôn sửa được |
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
| Show Full Accounting Features | có | - | - | - |
| User | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý khoản vay có quyền xem, tạo, sửa và xóa bản ghi khớp thanh toán hoàn tiền. Người dùng thuộc nhóm Kế toán chỉ có quyền xem.

Quy tắc lọc bản ghi chưa được thiết lập [?]. Hệ thống kiểm tra quyền truy cập dựa trên nhóm người dùng và các quyền kế thừa giữa các nhóm. Đối với dữ liệu đa công ty, mẫu dữ liệu này không có trường công ty và không có quy tắc lọc theo công ty [?].

Các trường, nút và menu không bị ẩn theo nhóm [?]. Hệ thống có chức năng chạy quyền hệ thống để vượt phân quyền [?]. Vai trò cụ thể của từng người dùng chưa được xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-165 | Trường Refund không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_refund_payment_match.md#trường) | Giữ nguyên. |
| HT-KT-166 | Trường Mã giải ngân không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_refund_payment_match.md#trường) | Giữ nguyên. |
| HT-KT-167 | Trường Mã đơn hàng không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_lend_refund_payment_match.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_lend_refund_payment_match.md](../../_tech/ke_toan_tai_chinh/loan_lend_refund_payment_match.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
