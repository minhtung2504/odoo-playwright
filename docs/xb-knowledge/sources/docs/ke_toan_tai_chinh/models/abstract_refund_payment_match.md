---
title: abstract.refund.payment.match
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: abstract.refund.payment.match
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# abstract.refund.payment.match

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ hoàn tiền khớp thanh toán
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Thực hiện khớp lệnh thanh toán hoàn lại và xử lý khớp nối giữa khoản thanh toán hoàn lại và các chứng từ liên quan
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi lưu thay đổi Refund id và Matched amount nếu Matched Amount lớn hơn refund amount hoặc có sự lệch tiền tệ
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### abstract.refund.payment.match: Khớp lệnh thanh toán hoàn: Tôi có thể xóa chứng từ khi nào?
Cách hỏi khác: Làm sao để xóa chứng từ này?; Điều kiện xóa chứng từ là gì?
Người dùng có thể xóa chứng từ khi chứng từ đang ở trạng thái paid. Khi xóa, hệ thống thực hiện xác nhận lại các chứng từ hoàn tiền có trạng thái paid. Xem mục Sửa và xóa theo trạng thái.

#### abstract.refund.payment.match: Khớp lệnh thanh toán hoàn: Hệ thống có tự động điền thông tin nào cho chứng từ này không?
Cách hỏi khác: Có trường nào tự động điền không?; Chứng từ này có tự động điền dữ liệu không?
Hệ thống không có giá trị tự động điền nào ngoài các giá trị do người dùng nhập. Xem mục Giá trị tự động điền.

#### abstract.refund.payment.match: Khớp lệnh thanh toán hoàn: Làm thế nào để thực hiện khớp lệnh thanh toán hoàn lại?
Cách hỏi khác: Các bước khớp lệnh thanh toán hoàn lại; Quy trình khớp lệnh hoàn tiền?
Chưa xác định [?].
Xem mục Các trường.

#### abstract.refund.payment.match: Khớp lệnh thanh toán hoàn: Các trường thông tin nào có thể chỉnh sửa khi chứng từ ở trạng thái paid?
Cách hỏi khác: Chỉnh sửa được gì khi trạng thái paid?; Các trường nào cho phép sửa khi đã thanh toán?
Chưa xác định [?].
Xem mục Các trường.

#### abstract.refund.payment.match: Chứng từ hoàn tiền: Hệ thống báo lỗi gì khi lưu thay đổi Refund id?
Cách hỏi khác: Lỗi khi lưu Refund id; Thông báo lỗi Currency discrepancy
Hệ thống báo lỗi Currency discrepancy between Refund and Payment. Xem mục Quy tắc chặn.

#### abstract.refund.payment.match: Chứng từ hoàn tiền: Ai có quyền thực hiện các chức năng trên hệ thống?
Cách hỏi khác: Phân quyền hệ thống; Ai được làm
Chưa xác định [?]
Xem mục Các trường.

## Cấu hình trước khi dùng

Đường dẫn menu mở chứng từ: không có.
Danh mục cần khai báo trước:
* Thanh toán
* Tiền tệ
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Thực hiện khớp lệnh thanh toán hoàn lại.
- Hệ thống thực hiện xử lý khớp nối giữa khoản thanh toán hoàn lại và các chứng từ liên quan.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ **Hoàn tiền khớp thanh toán** không chứa thông tin về các nút, số chứng từ, trường bắt buộc hoặc đường dẫn menu, các nội dung hướng dẫn thao tác chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Khớp lệnh thanh toán hoàn lại
1. Thực hiện khớp lệnh thanh toán hoàn lại.
2. Hệ thống thực hiện xử lý khớp nối giữa khoản thanh toán hoàn lại và các chứng từ liên quan.

Kịch bản minh họa:
Người dùng thực hiện khớp nối giữa một khoản thanh toán hoàn lại và các chứng từ liên quan.
- Số liệu minh họa: Khoản thanh toán hoàn lại có giá trị 1.000.000 VNĐ.
- Trạng thái: Chứng từ không có trường trạng thái.
- Trường hệ thống tự điền: Chưa xác định [?].
- Chứng từ được sinh: Chưa xác định [?].
- Bút toán: Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Thanh toán | Payment | - | Tùy chỉnh Xboss |
| Tham chiếu | Name | - | Tùy chỉnh Xboss |
| Ngày thanh toán | Payment Date | - | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | The matching amount between loan payment and a loan refund | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Thanh toán | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Tham chiếu | Tự lấy | lấy từ Thanh toán | - | Luôn sửa được |
| Ngày thanh toán | Tự lấy | lấy từ Thanh toán | - | Luôn sửa được |
| Tiền tệ | Tự lấy | lấy từ Thanh toán | - | Luôn sửa được |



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

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Refund id, Matched amount | "Matched Amount must not be greater than the refund amount." | [?] |
| Lưu thay đổi Refund id | "Currency discrepancy between Refund and Payment." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Các trường thông tin | Chưa xác định [?] | Chưa xác định [?] |

Thêm và xóa chứng từ

*   Thêm: Chưa xác định [?].
*   Xóa: Hệ thống cho phép xóa chứng từ khi trạng thái là `paid`.

> **Lưu ý:** Khi xóa chứng từ, hệ thống thực hiện xác nhận lại các chứng từ hoàn tiền có trạng thái `paid`.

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong số đó. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị. Vai trò cụ thể thực hiện được các chức năng nào chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-108 | Trường Thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Thanh toán trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_refund_payment_match.md#trường) | Giữ nguyên vì trường này được sử dụng làm nguồn cho các trường liên quan và phục vụ chức năng kiểm tra dữ liệu. |
| HT-KT-109 | Trường Tên không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để phục vụ các ràng buộc kiểm tra dữ liệu. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_refund_payment_match.md#trường) | Giữ nguyên vì trường này được sử dụng trong các ràng buộc kiểm tra số tiền khớp lệnh và loại tiền tệ. |
| HT-KT-110 | Trường Ngày thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc nhập liệu trực tiếp trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_refund_payment_match.md#trường) | Giữ nguyên vì trường này được dùng để phục vụ các ràng buộc dữ liệu và kiểm tra logic nghiệp vụ. |
| HT-KT-111 | Trường Tiền tệ không hiển thị trên giao diện người dùng nhưng được sử dụng để kiểm tra tính hợp lệ của số tiền khớp và loại tiền của khoản hoàn trả. | Việc ẩn trường này không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để kiểm tra ràng buộc. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_refund_payment_match.md#trường) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/abstract_refund_payment_match.md](../../_tech/ke_toan_tai_chinh/abstract_refund_payment_match.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
