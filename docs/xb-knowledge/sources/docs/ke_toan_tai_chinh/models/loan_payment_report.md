---
title: loan.payment.report
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: loan.payment.report
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# loan.payment.report

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Báo cáo thanh toán khoản vay
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Xem báo cáo thanh toán khoản vay và xem chi tiết các khoản thanh toán
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### loan.payment.report: Báo cáo thanh toán khoản vay: Ai có quyền xem báo cáo?
Cách hỏi khác: Ai được phép xem báo cáo này?; phân quyền xem báo cáo.
Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống có trường Công ty và quy tắc lọc theo công ty. Xem mục Phân quyền.

## Cấu hình trước khi dùng

Mở chứng từ tại: không có.
Danh mục cần khai báo trước:
- Người dùng
- Đối tác
- Công ty
- Đơn vị tiền tệ
- Tài khoản
- Tài khoản tổng hợp
- Chứng từ kế toán
- Sản phẩm
- Đơn vị tính sản phẩm
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

Các bước chính của chức năng:
1. Xem báo cáo thanh toán khoản vay.
2. Xem chi tiết các khoản thanh toán.

## Hướng dẫn thao tác

Chưa có dữ kiện về các nút, số chứng từ, trường bắt buộc hoặc đường dẫn menu cho loại chứng từ Báo cáo thanh toán khoản vay. [?]

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản xem báo cáo thanh toán khoản vay
Người dùng xem báo cáo thanh toán khoản vay để kiểm tra danh sách các khoản thanh toán.
1. Truy cập báo cáo thanh toán khoản vay.
2. Hệ thống hiển thị danh sách các khoản thanh toán.
3. Người dùng xem chi tiết các khoản thanh toán.

Lưu ý: Chứng từ này không có trường trạng thái.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (14 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Date | Date | - | Tùy chỉnh Xboss |
| User | User | - | Tùy chỉnh Xboss |
| Description | Description | - | Tùy chỉnh Xboss |
| Partner | Partner | - | Tùy chỉnh Xboss |
| Company | Company | - | Tùy chỉnh Xboss |
| Currency | Currency | - | Tùy chỉnh Xboss |
| Account | Account | - | Tùy chỉnh Xboss |
| General Account | General Account | - | Tùy chỉnh Xboss |
| Move | Move | - | Tùy chỉnh Xboss |
| Product | Product | - | Tùy chỉnh Xboss |
| Product Unit of Measure | Product Unit of Measure | - | Tùy chỉnh Xboss |
| Amount | Amount | - | Tùy chỉnh Xboss |
| Unit Amount | Unit Amount | - | Tùy chỉnh Xboss |
| # Entries | # Entries | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Date | Hệ thống điền | - | - | Không sửa tay |
| User | Hệ thống điền | - | - | Không sửa tay |
| Description | Hệ thống điền | - | - | Không sửa tay |
| Partner | Hệ thống điền | - | - | Không sửa tay |
| Company | Hệ thống điền | - | - | Không sửa tay |
| Currency | Hệ thống điền | - | - | Không sửa tay |
| Account | Hệ thống điền | - | - | Không sửa tay |
| General Account | Hệ thống điền | - | - | Không sửa tay |
| Move | Hệ thống điền | - | - | Không sửa tay |
| Product | Hệ thống điền | - | - | Không sửa tay |
| Product Unit of Measure | Hệ thống điền | - | - | Không sửa tay |
| Amount | Hệ thống điền | - | - | Không sửa tay |
| Unit Amount | Hệ thống điền | - | - | Không sửa tay |
| # Entries | Hệ thống điền | - | - | Không sửa tay |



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

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Date | Tất cả trạng thái | Không sửa tay |
| User | Tất cả trạng thái | Không sửa tay |
| Description | Tất cả trạng thái | Không sửa tay |
| Partner | Tất cả trạng thái | Không sửa tay |
| Company | Tất cả trạng thái | Không sửa tay |
| Currency | Tất cả trạng thái | Không sửa tay |
| Account | Tất cả trạng thái | Không sửa tay |
| General Account | Tất cả trạng thái | Không sửa tay |
| Move | Tất cả trạng thái | Không sửa tay |
| Product | Tất cả trạng thái | Không sửa tay |
| Product Unit of Measure | Tất cả trạng thái | Không sửa tay |
| Amount | Tất cả trạng thái | Không sửa tay |
| Unit Amount | Tất cả trạng thái | Không sửa tay |
| # Entries | Tất cả trạng thái | Không sửa tay |

Chứng từ không thể thêm mới khi ở trạng thái đã xác định [?].
Chứng từ không thể xóa khi ở trạng thái đã xác định [?].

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống có trường Công ty và quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền của nhóm. Quy tắc toàn cục yêu cầu thỏa mãn đồng thời tất cả điều kiện, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị. [?]

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-171 | Trường Ngày không xuất hiện trên bất kỳ giao diện nào đã quét. | Việc thiếu hiển thị trường này không ảnh hưởng đến tính toán hoặc dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_payment_report.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các báo cáo hoặc giao diện chưa được quét. |
| HT-KT-172 | Trường Người dùng không xuất hiện trên bất kỳ giao diện nào trong báo cáo thanh toán khoản vay. | Việc thiếu hiển thị không ảnh hưởng đến tính toán và dữ liệu của báo cáo. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_payment_report.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc báo cáo chi tiết chưa được kích hoạt. |
| HT-KT-173 | Trường Mô tả không xuất hiện trên bất kỳ giao diện nào. | Việc thiếu hiển thị không ảnh hưởng đến tính toán hoặc dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_payment_report.md#trường) | Giữ nguyên vì trường này có thể được sử dụng cho mục đích nội bộ hoặc báo cáo. |
| HT-KT-174 | Trường Đối tác không xuất hiện trên bất kỳ giao diện nào. | Ảnh hưởng thấp vì đây là trường dữ liệu bổ sung cho báo cáo. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/loan_payment_report.md#trường) | Giữ nguyên vì trường này phục vụ cho việc truy vấn dữ liệu báo cáo. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/loan_payment_report.md](../../_tech/ke_toan_tai_chinh/loan_payment_report.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
