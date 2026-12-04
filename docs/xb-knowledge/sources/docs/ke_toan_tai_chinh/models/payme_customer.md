---
title: payme.customer
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: payme.customer
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# payme.customer

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ khách hàng Payme
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chưa tạo VA sang Đã liên kết VA hoặc Đã hủy VA
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): không có
- [Chặn chính](#quy-tắc-chặn): Mỗi partner chỉ có 1 PayME customer trên 1 connector
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### payme.customer: Khách hàng Payme: Có thể chỉnh sửa chứng từ khi ở trạng thái Đã liên kết VA không?
Cách hỏi khác: Trạng thái Đã liên kết VA có cho sửa không
Có thể sửa được. Hệ thống cho phép sửa cả trường thông tin và trạng thái khi chứng từ ở trạng thái Đã liên kết VA. Xem mục Sửa và xóa theo trạng thái.

#### payme.customer: Khách hàng Payme: Khi tạo mới chứng từ, trạng thái mặc định là gì?
Cách hỏi khác: Trạng thái mặc định khi tạo mới
Trạng thái mặc định là Chưa tạo VA. Trường Active mặc định là True. Xem mục Giá trị tự động điền.

#### payme.customer: Khách hàng Payme: Người dùng thuộc nhóm Quản lý tài khoản có quyền gì?
Cách hỏi khác: Quyền của nhóm Quản lý tài khoản
Người dùng thuộc nhóm Quản lý tài khoản có quyền đọc, ghi, tạo và xóa bản ghi khách hàng. Xem mục Phân quyền.

#### payme.customer: Khách hàng Payme: Có thể sửa chứng từ khi ở trạng thái Đã hủy VA không?
Cách hỏi khác: Trạng thái Đã hủy VA có cho sửa không
Có thể sửa được. Hệ thống cho phép sửa cả trường thông tin và trạng thái khi chứng từ ở trạng thái Đã hủy VA. Xem mục Sửa và xóa theo trạng thái.

#### payme.customer: Khách hàng Payme: Làm thế nào để xem bản ghi khách hàng nếu thuộc nhóm Quản lý hóa đơn?
Cách hỏi khác: Nhóm Quản lý hóa đơn có xem được không
Người dùng thuộc nhóm Quản lý hóa đơn có quyền xem bản ghi khách hàng. Xem mục Phân quyền.

#### payme.customer: Khách hàng: hệ thống có hỗ trợ đa công ty không?
Cách hỏi khác: có hỗ trợ nhiều công ty không?
Hệ thống hỗ trợ đa công ty vì mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty.
Xem mục Phân quyền.

#### payme.customer: Khách hàng: trạng thái mặc định khi tạo mới là gì?
Cách hỏi khác: khi tạo mới trạng thái là gì?
Trạng thái mặc định là Chưa tạo VA.
Xem mục Giá trị tự động điền.

#### payme.customer: Khách hàng: trường Active mặc định là gì?
Cách hỏi khác: mặc định trường Active là gì?
Trường Active mặc định là True.
Xem mục Giá trị tự động điền.

#### payme.customer: Khách hàng: hệ thống có cho phép sửa bản ghi ở trạng thái Đã liên kết VA không?
Cách hỏi khác: trạng thái Đã liên kết VA có sửa được không?
Người dùng có thể sửa được bản ghi ở trạng thái Đã liên kết VA.
Xem mục Sửa và xóa theo trạng thái.

#### payme.customer: Khách hàng: hệ thống có cho phép xóa bản ghi ở trạng thái Đã hủy VA không?
Cách hỏi khác: xóa bản ghi Đã hủy VA được không?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mở chứng từ tại menu: không có.
Danh mục cần khai báo trước:
- Đối tác (Odoo)
- PayME Connector
- Công ty
Tham số cần bật: không có.
Cách cấp số chứng từ: không có.

## Quy trình

Chưa tạo VA -> Đã liên kết VA / Đã hủy VA

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Chưa tạo VA | Đã liên kết VA | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |
| Chưa tạo VA | Đã hủy VA | Chưa xác định [?] | Chưa xác định [?] | Chưa xác định [?] |

## Hướng dẫn thao tác

Vì dữ kiện cung cấp cho chứng từ khách hàng Payme không chứa thông tin về nút, số chứng từ, trường bắt buộc, menu và các bước thao tác cụ thể, các nội dung hướng dẫn thao tác hiện chưa xác định [?].

## Kịch bản minh họa

Mức tin cậy: [?]

### Kịch bản liên kết hoặc hủy VA

Hiện tại, hệ thống chưa có dữ kiện về các bước thực hiện, điều kiện chuyển đổi trạng thái hoặc các trường tự động điền khi chuyển từ trạng thái Chưa tạo VA sang Đã liên kết VA hoặc Đã hủy VA.

Trạng thái hiện tại:
- Chưa tạo VA: Chưa xác định [?]
- Đã liên kết VA: Chưa xác định [?]
- Đã hủy VA: Chưa xác định [?]

Chứng từ và bút toán:
- Chứng từ được sinh: Chưa xác định [?]
- Bút toán Nợ/Có: Chưa xác định [?]

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (13 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Partner (Odoo) | Partner (Odoo) | Chọn đối tác liên quan. | Tùy chỉnh Xboss |
| PayME Connector | PayME Connector | Chọn cổng kết nối PayME. | Tùy chỉnh Xboss |
| PayME Customer ID | PayME Customer ID | Mã định danh khách hàng trên hệ thống PayME. | Tùy chỉnh Xboss |
| Họ tên trên PayME | Họ tên trên PayME | Họ tên hiển thị trên PayME. | Tùy chỉnh Xboss |
| Số điện thoại | Số điện thoại | Số điện thoại liên hệ. | Tùy chỉnh Xboss |
| Email | Email | email liên hệ. | Tùy chỉnh Xboss |
| Số tài khoản ảo (VA) | Số tài khoản ảo (VA) | Số tài khoản ảo (VA) của khách hàng. | Tùy chỉnh Xboss |
| Ngân hàng VA | Ngân hàng VA | Tên ngân hàng phát hành tài khoản ảo. | Tùy chỉnh Xboss |
| Swift code VA | Swift code VA | Swift code của tài khoản ảo. | Tùy chỉnh Xboss |
| QR Code content | QR Code content | Nội dung mã QR thanh toán. | Tùy chỉnh Xboss |
| State | State | Trạng thái của bản ghi. | Tùy chỉnh Xboss |
| Active | Active | - | Tùy chỉnh Xboss |
| Company Id | Company Id | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Partner (Odoo) | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| PayME Connector | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| PayME Customer ID | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Họ tên trên PayME | Người dùng nhập | - | - | Luôn sửa được |
| Số điện thoại | Người dùng nhập | - | - | Luôn sửa được |
| Email | Người dùng nhập | - | - | Luôn sửa được |
| Số tài khoản ảo (VA) | Người dùng nhập | - | - | Luôn sửa được |
| Ngân hàng VA | Người dùng nhập | - | - | Luôn sửa được |
| Swift code VA | Người dùng nhập | - | - | Luôn sửa được |
| QR Code content | Người dùng nhập | - | - | Luôn sửa được |
| State | Người dùng nhập | mặc định Chưa tạo VA | Luôn bắt buộc | Luôn sửa được |
| Active | Người dùng nhập | mặc định True | - | Luôn sửa được |
| Company Id | Tự lấy | lấy từ PayME Connector | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của State:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chưa tạo VA | Chưa tạo VA |
| Đã liên kết VA | Đã liên kết VA |
| Đã hủy VA | Đã hủy VA |

## Giá trị tự động điền

Lúc tạo mới:
- State: mặc định Chưa tạo VA
- Active: mặc định True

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
| Lưu (ràng buộc cơ sở dữ liệu) | "Mỗi partner chỉ có 1 PayME customer trên 1 connector." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [?]

### Sửa và xóa theo trạng thái

| Nhóm trường | Chưa tạo VA | Đã liên kết VA | Đã hủy VA |
| - | Sửa được | Sửa được | Sửa được |
| **Trạng thái** | Sửa được | Sửa được | Sửa được |

Thêm và xóa
*   Thêm: Chưa xác định [?].
*   Xóa: Chưa xác định [?].

Xóa chứng từ
*   Chưa tạo VA: Chưa xác định [?].
*   Đã liên kết VA: Chưa xác định [?].
*   Đã hủy VA: Chưa xác định [?].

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
| Billing Administrator | có | có | có | có |
| Billing | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý hóa đơn có quyền xem bản ghi khách hàng. Người dùng thuộc nhóm Quản lý tài khoản có quyền đọc, ghi, tạo và xóa bản ghi khách hàng.

Quy tắc lọc bản ghi áp dụng cho mọi người nhưng chưa xác định [?] vì không có quy tắc lọc nào được thiết lập. Hệ thống hỗ trợ đa công ty vì mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ chức năng vượt phân quyền cho các tác vụ hệ thống.

Vai trò của người dùng được xác định dựa trên các nhóm kế thừa:
- Nhóm Quản lý hóa đơn kế thừa từ nhóm Người dùng.
- Nhóm Quản lý tài khoản kế thừa từ nhóm Quản lý hóa đơn.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-177 | Trường Đối tác (Odoo) hiện không hiển thị trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này được sử dụng để ràng buộc dữ liệu duy nhất. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/payme_customer.md#trường) | cần hỏi khách |
| HT-KT-178 | Trường PayME Connector hiện không có trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này chỉ dùng để lưu trữ thông tin liên kết với cổng thanh toán. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/payme_customer.md#trường) | Giữ nguyên vì trường này cần thiết cho logic xử lý dữ liệu phía sau. |
| HT-KT-179 | Trường Mã khách hàng PayME không xuất hiện trên giao diện người dùng. | Người dùng không thể nhập liệu hoặc xem thông tin Mã khách hàng PayME trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/payme_customer.md#trường) | Giữ nguyên vì trường này có thể được sử dụng trong các quy trình xử lý ngầm hoặc tích hợp hệ thống. |
| HT-KT-180 | Trường Họ tên trên PayME không xuất hiện trên giao diện người dùng. | Người dùng không thể xem hoặc nhập liệu trực tiếp trên giao diện. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/payme_customer.md#trường) | Giữ nguyên vì trường này chỉ dùng để lưu trữ thông tin từ kết nối PayME. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/payme_customer.md](../../_tech/ke_toan_tai_chinh/payme_customer.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
