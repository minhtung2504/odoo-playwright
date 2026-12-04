---
title: Tóm tắt khoản thanh toán giải ngân
linh_vuc: Tài chính – Vay & cho vay
loai: chung_tu
model: abstract.disbursement.payment.match
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Tóm tắt khoản thanh toán giải ngân

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ Tóm tắt khoản thanh toán giải ngân
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Xem tóm tắt các khoản thanh toán giải ngân và xem các thông tin liên quan đến việc giải ngân
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Số tiền khớp không được lớn hơn số tiền giải ngân và loại tiền tệ của Thanh toán phải khớp với loại tiền tệ của Giải ngân
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Tóm tắt khoản thanh toán giải ngân: Làm thế nào để xóa chứng từ khi đang ở trạng thái Đang chuẩn bị?
Cách hỏi khác: Cách xóa chứng từ đang chuẩn bị; Xóa chứng từ trạng thái Đang chuẩn bị như thế nào?
Người dùng có thể xóa chứng từ khi trạng thái là Đang chuẩn bị.
Xem mục Sửa và xóa theo trạng thái.

#### Tóm tắt khoản thanh toán giải ngân: Hệ thống xử lý gì khi xóa chứng từ?
Cách hỏi khác: Xóa chứng từ thì hệ thống làm gì?; Sau khi xóa chứng từ hệ thống xử lý thế nào?
Hệ thống xác nhận lại khoản giải ngân liên quan, hủy các dòng hoàn tiền của khoản giải ngân liên quan và đưa các dòng hoàn tiền của khoản giải ngân liên quan về trạng thái Dự thảo.
Xem mục Sửa và xóa theo trạng thái.

#### Tóm tắt khoản thanh toán giải ngân: Tại sao hệ thống báo lỗi khi Số tiền khớp lớn hơn số tiền giải ngân?
Cách hỏi khác: Lỗi Số tiền khớp không được lớn hơn số tiền giải ngân là gì?; Tại sao không lưu được khi Số tiền khớp lớn hơn số tiền giải ngân?
Hệ thống chặn hành động lưu vì Số tiền khớp không được lớn hơn số tiền giải ngân. Người dùng cần kiểm tra lại Số tiền khớp để đảm bảo không vượt quá Số tiền giải ngân.
Xem mục Quy tắc chặn.

#### Tóm tắt khoản thanh toán giải ngân: Tại sao hệ thống báo lỗi về sự sai lệch tiền tệ?
Cách hỏi khác: Lỗi sự sai lệch tiền tệ giữa Giải ngân và Thanh toán là gì?; Tại sao không lưu được khi tiền tệ không khớp?
Hệ thống báo lỗi khi có sự sai lệch tiền tệ giữa Giải ngân và Thanh toán. Người dùng cần đảm bảo loại tiền tệ của Thanh toán khớp với loại tiền tệ của Giải ngân.
Xem mục Quy tắc chặn.

#### Tóm tắt khoản thanh toán giải ngân: Làm thế nào để xử lý khi hệ thống báo lỗi tiền tệ?
Cách hỏi khác: Cách xử lý lỗi tiền tệ giữa Giải ngân và Thanh toán; Xử lý lỗi Currency discrepancy giữa Giải ngân và Thanh toán?
Người dùng cần đảm bảo loại tiền tệ của Thanh toán khớp với loại tiền tệ của Giải ngân.
Xem mục Quy tắc chặn.

#### Tóm tắt khoản thanh toán giải ngân: Hệ thống kiểm tra gì khi xóa chứng từ?
Cách hỏi khác: Kiểm tra khi xóa chứng từ
Hệ thống kiểm tra số tiền khớp phải không lớn hơn số tiền giải ngân. Hệ thống kiểm tra sự đồng nhất về loại tiền tệ giữa khoản giải ngân và khoản thanh toán. Xem mục Sửa và xóa theo trạng thái.

#### Tóm tắt khoản thanh toán giải ngân: Tại sao hệ thống báo lỗi khi lưu thay đổi ID Giải ngân và Số tiền khớp?
Cách hỏi khác: Lỗi Số tiền khớp không được lớn hơn số tiền giải ngân
Hệ thống báo lỗi vì Số tiền khớp vượt quá Số tiền giải ngân. Người dùng cần kiểm tra lại Số tiền khớp để đảm bảo không vượt quá Số tiền giải ngân. Xem mục Quy tắc chặn.

#### Tóm tắt khoản thanh toán giải ngân: Tại sao hệ thống báo lỗi khi lưu thay đổi ID Giải ngân và Thanh toán?
Cách hỏi khác: Lỗi sai lệch tiền tệ giữa Giải ngân và Thanh toán
Hệ thống báo lỗi do có sự sai lệch tiền tệ giữa Giải ngân và Thanh toán. Người dùng cần đảm bảo loại tiền tệ của Thanh toán khớp với loại tiền tệ của Giải ngân. Xem mục Quy tắc chặn.

#### Tóm tắt khoản thanh toán giải ngân: Ai có quyền thực hiện các thao tác trên chứng từ này?
Cách hỏi khác: Phân quyền chứng từ
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

#### Tóm tắt khoản thanh toán giải ngân: Các trường thông tin có tự động điền không?
Cách hỏi khác: Trường tự điền
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Đường dẫn menu: không có.
Danh mục cần khai báo trước:
*   Thanh toán
*   Tiền tệ
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ không có trường trạng thái.

Các bước chính của chức năng:
- Xem tóm tắt các khoản thanh toán giải ngân.
- Xem các thông tin liên quan đến việc giải ngân.

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ Tóm tắt khoản thanh toán giải ngân không chứa thông tin về các nút, số chứng từ, trường bắt buộc hoặc đường dẫn menu, các nội dung hướng dẫn thao tác chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản xem tóm tắt các khoản thanh toán giải ngân

Người dùng xem tóm tắt các khoản thanh toán giải ngân để nắm bắt thông tin liên quan đến việc giải ngân.

1. Truy cập chức năng xem tóm tắt các khoản thanh toán giải ngân.
2. Hệ thống hiển thị các thông tin liên quan đến việc giải ngân.

Hệ thống tự điền các thông tin liên quan đến việc giải ngân.

Chứng từ không có trường trạng thái.

Bút toán Nợ/Có: Chưa xác định [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (4 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Thanh toán | Payment | Chọn thanh toán giải ngân cho giao dịch này. | Tùy chỉnh Xboss |
| Tham chiếu | Name | Nhập nội dung tham chiếu cho giao dịch. | Tùy chỉnh Xboss |
| Ngày thanh toán | Payment Date | Chọn ngày thực hiện thanh toán. | Tùy chỉnh Xboss |
| Tiền tệ | Currency Id | Chọn loại tiền tệ cho giao dịch. | Tùy chỉnh Xboss |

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
| Lưu thay đổi ID Giải ngân, Số tiền khớp | "Matched Amount must not be greater than the disbursement amount." (Số tiền khớp không được lớn hơn số tiền giải ngân.) | Kiểm tra lại Số tiền khớp để đảm bảo không vượt quá Số tiền giải ngân. |
| Lưu thay đổi ID Giải ngân, Thanh toán | "Currency discrepancy between Disbursement and Payment." (Có sự sai lệch tiền tệ giữa Giải ngân và Thanh toán.) | Đảm bảo loại tiền tệ của Thanh toán khớp với loại tiền tệ của Giải ngân. |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Cho phép sửa | Cho phép xóa |
| :--- | :--- | :--- | :--- |
| Các trường thông tin | Đã thanh toán | Không | Không |
| Các trường thông tin | Đang chuẩn bị | Có | Có |
| Các trường thông tin | Đã hủy | Không | Không |

Thêm và xóa chứng từ

Người dùng có thể thêm hoặc xóa chứng từ khi trạng thái là Đang chuẩn bị.

Xóa chứng từ

Hệ thống thực hiện các hành động sau khi xóa chứng từ:
- Xác nhận lại khoản giải ngân liên quan.
- Hủy các dòng hoàn tiền của khoản giải ngân liên quan.
- Đưa các dòng hoàn tiền của khoản giải ngân liên quan về trạng thái Dự thảo.

> **Lưu ý:** Hệ thống kiểm tra số tiền khớp phải không lớn hơn số tiền giải ngân.

> **Lưu ý:** Hệ thống kiểm tra sự đồng nhất về loại tiền tệ giữa khoản giải ngân và khoản thanh toán.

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

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì hệ thống không có trường công ty và không có quy tắc lọc theo công ty [?]. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần thỏa mãn một trong số đó. Các trường, nút và menu được ẩn hoặc hiển thị dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị. Vai trò cụ thể của người dùng chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-091 | Trường Thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc tương tác với trường Thanh toán trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_disbursement_payment_match.md#trường) | Giữ nguyên vì trường này được sử dụng để tính toán và ràng buộc dữ liệu. |
| HT-KT-092 | Trường Tên không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_disbursement_payment_match.md#trường) | Giữ nguyên. |
| HT-KT-093 | Trường Ngày thanh toán không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc thao tác với trường Ngày thanh toán trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_disbursement_payment_match.md#trường) | Giữ nguyên vì trường này được dùng để phục vụ các ràng buộc kiểm tra dữ liệu. |
| HT-KT-094 | Trường Tiền tệ không xuất hiện trên giao diện người dùng. | Người dùng không thể nhìn thấy hoặc thao tác trực tiếp trên trường này. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/abstract_disbursement_payment_match.md#trường) | cần hỏi khách |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/abstract_disbursement_payment_match.md](../../_tech/ke_toan_tai_chinh/abstract_disbursement_payment_match.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
