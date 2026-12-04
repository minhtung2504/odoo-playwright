---
title: approval.support.mapping.payment.wizard
linh_vuc: Kế toán & Tài chính
loai: wizard
model: approval.support.mapping.payment.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-28
---
# approval.support.mapping.payment.wizard

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-28 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ hỗ trợ ánh xạ thanh toán
- [Ai thao tác](#phân-quyền): Nhóm quyền hỗ trợ ánh xạ thanh toán
- [Quy trình](#quy-trình): Người dùng mở cửa sổ hỗ trợ ánh xạ thanh toán và nhấn nút Apply để xử lý
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Apply cập nhật số tiền và liên kết chứng từ thanh toán vào dòng phân bổ
- [Chặn chính](#quy-tắc-chặn): Hệ thống báo lỗi khi người dùng không thuộc nhóm quyền hỗ trợ ánh xạ thanh toán
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### approval.support.mapping.payment.wizard: hỗ trợ.ánh.sát.thanh.toán.quyền.truy.cập: Tại sao không bấm được nút Apply?
Cách hỏi khác: Lỗi không được phép ánh xạ thanh toán; Tại sao hệ thống báo không có quyền?
Hệ thống báo lỗi "You are not allowed to map allocation payments." nếu người dùng không thuộc nhóm quyền hỗ trợ ánh xạ thanh toán. Xem mục Nút bấm và chức năng.

#### approval.support.mapping.payment.wizard: hỗ trợ.ánh.sát.thanh.toán.trường.không.cho.sửa: Tại sao không cho sửa các trường như Allocation Line hay Journal Id?
Cách hỏi khác: Tại sao không chỉnh sửa được các trường này?; Hệ thống khóa các trường nào?
Hệ thống không cho phép chỉnh sửa thủ công các trường Allocation Line, Currency Id, Company Id, Journal Id, Communication, và Residual Amount. Xem mục Sửa và xóa theo trạng thái.

#### approval.support.mapping.payment.wizard: hỗ trợ.ánh.sát.thanh.toán.dữ.liệu.tự.điền: Khi chọn trường Payments hệ thống điền gì?
Cách hỏi khác: Trường Payments tự động điền gì?; Khi đổi Payments thì sao?
Hệ thống tự điền Thanh toán. Xem mục Giá trị tự động điền.

#### approval.support.mapping.payment.wizard: hỗ trợ.ánh.sát.thanh.toán.dữ.liệu.tự.điền: Khi chọn trường Thanh toán hệ thống điền gì?
Cách hỏi khác: Trường Thanh toán tự động điền gì?; Khi đổi Thanh toán thì sao?
Hệ thống tự điền Payments. Xem mục Giá trị tự động điền.

#### approval.support.mapping.payment.wizard: hỗ trợ.ánh.sát.thanh.toán.dữ.liệu.cần.thiết: Cần nhập gì trước khi nhấn Apply?
Cách hỏi khác: Cần điền thông tin gì?; Trước khi bấm Apply cần chuẩn bị gì?
Người dùng cần nhập đầy đủ thông tin tại trường Allocation Line và Payment Amount. Hệ thống yêu cầu nhập đầy đủ thông tin tại hai trường này trước khi xử lý. Xem mục Tạo mới và áp dụng bản đồ thanh toán.

#### approval.support.mapping.payment.wizard: hỗ trợ.ánh.sát.thanh.toán.trạng.thái: Chứng từ này có trạng thái không?
Cách hỏi khác: Chứng từ này có trạng thái nào không?; Xem trạng thái của chứng từ.
Chứng từ này không có trường trạng thái. Xem mục Quy trình.

#### approval.support.mapping.payment.wizard: hỗ trợ ánh xạ thanh toán:
Cách hỏi khác: ai có quyền bấm nút Apply; quyền hạn sử dụng nút Apply
Nhóm quyền hỗ trợ ánh xạ thanh toán được quyền chạy nút Apply. Hệ thống sẽ báo lỗi "You are not allowed to map allocation payments." nếu người dùng không thuộc nhóm này. Xem mục Nút bấm và chức năng.

#### approval.support.mapping.payment.wizard: hỗ trợ ánh xạ thanh toán:
Cách hỏi khác: các trường nào không cho sửa; trường nào tự động điền
Các trường Allocation Line, Currency Id, Company Id, Journal Id, Communication và Residual Amount không cho chỉnh sửa thủ công. Các trường này được hệ thống tự tính hoặc tự lấy. Xem mục Sửa và xóa theo trạng thái.

#### approval.support.mapping.payment.wizard: hỗ trợ ánh xạ thanh toán:
Cách hỏi khác: dữ liệu nào tự động điền; trường nào tự cập nhật
Khi đổi trường Payments, hệ thống điền Thanh toán và ngược lại. Số tiền được lấy từ trường Số tiền trên cửa sổ hỗ trợ ánh xạ thanh toán. Xem mục Giá trị tự động điền.

#### approval.support.mapping.payment.wizard: hỗ trợ ánh xạ thanh toán:
Cách hỏi khác: kết quả sau khi bấm Apply; hệ thống xử lý gì sau khi Apply
Chưa đủ dữ liệu trong tài liệu.
Xem mục Các trường.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Đường dẫn menu: không có.

Danh mục cần khai báo trước:
- Dòng phân bổ
- Đơn vị tiền tệ
- Công ty
- Nhật ký
- Thanh toán

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình thực hiện
1. Người dùng mở cửa sổ hỗ trợ ánh xạ thanh toán.
2. Người dùng nhấn nút Apply để thực hiện xử lý.
3. Hệ thống thực hiện xử lý sau khi nhấn nút Apply.
4. Kết quả xử lý sau khi nhấn nút Apply chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới và áp dụng bản đồ thanh toán
1. Chọn nút Apply.
2. Nhập thông tin vào trường Allocation Line.
3. Nhập thông tin vào trường Payment Amount.
4. Hệ thống yêu cầu nhập đầy đủ thông tin tại trường Allocation Line và Payment Amount.
5. Sau khi nhấn nút Apply, hệ thống thực hiện xử lý dựa trên dữ liệu đã nhập.

> **Lưu ý:** Hiện tại chưa xác định [?] kết quả sau khi nhấn nút **Apply** và các bước xử lý tiếp theo của hệ thống.

## Kịch bản minh họa

Người dùng thực hiện ánh xạ thanh toán cho một chứng từ thanh toán cụ thể.

1. Người dùng mở cửa sổ hỗ trợ ánh xạ thanh toán.
2. Người dùng nhập các thông tin cần thiết vào cửa sổ.
3. Người dùng nhấn nút Apply.
4. Hệ thống xác định danh sách các chứng từ thanh toán liên quan và xác định chứng từ thanh toán chính từ danh sách này.
5. Hệ thống cập nhật trường Số tiền và trường Chứng từ thanh toán vào dòng phân bổ.
6. Hệ thống cập nhật trường Các chứng từ thanh toán.
7. Hệ thống tạo bút toán Nợ/Có dựa trên các trường cấu hình.

Số liệu minh họa:
- Số tiền: 1.000.000 VNĐ (số liệu minh họa).
- Chứng từ thanh toán: [Tên chứng từ thanh toán].

Kết quả:
- Chứng từ được sinh ra là các bút toán Nợ/Có với tài khoản lấy từ trường cấu hình.
- Trường Số tiền và Chứng từ thanh toán được cập nhật giá trị mới.
- Trường Các chứng từ thanh toán được cập nhật danh sách liên quan.

Kết quả xử lý sau khi nhấn nút Apply chưa xác định [?].

## Các trường

Chưa tìm thấy bản dịch tiếng Việt của module; hai cột nhãn dùng chuỗi gốc trong mã nguồn.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (9 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Allocation Line | Allocation Line | Chọn dòng phân bổ cho giao dịch này. | Tùy chỉnh Xboss |
| Currency Id | Currency Id | Chọn đơn vị tiền tệ cho giao dịch. | Tùy chỉnh Xboss |
| Company Id | Company Id | - | Tùy chỉnh Xboss |
| Journal Id | Journal Id | Chọn sổ nhật ký cho giao dịch. | Tùy chỉnh Xboss |
| Communication | Communication | Nhập nội dung trao đổi hoặc ghi chú. | Tùy chỉnh Xboss |
| Residual Amount | Residual Amount | Số tiền còn lại chưa thanh toán. | Tùy chỉnh Xboss |
| Payment Amount | Payment Amount | Số tiền thanh toán. | Tùy chỉnh Xboss |
| Thanh toán | Payment | Chọn thanh toán liên quan. | Tùy chỉnh Xboss |
| Payments | Payments | Chọn danh sách các thanh toán liên quan. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Allocation Line | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Currency Id | Tự lấy | lấy từ Allocation Line | - | Không sửa tay (tự tính hoặc tự lấy) |
| Company Id | Tự lấy | lấy từ Allocation Line | - | Không sửa tay (tự tính hoặc tự lấy) |
| Journal Id | Tự lấy | lấy từ Allocation Line | - | Không sửa tay (tự tính hoặc tự lấy) |
| Communication | Tự lấy | lấy từ Allocation Line | - | Không sửa tay (tự tính hoặc tự lấy) |
| Residual Amount | Tự lấy | lấy từ Allocation Line | - | Không sửa tay (tự tính hoặc tự lấy) |
| Payment Amount | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Thanh toán | Người dùng nhập | điền khi đổi Payments | - | Luôn sửa được |
| Payments | Người dùng nhập | điền khi đổi Thanh toán | - | Luôn sửa được |



## Giá trị tự động điền


Khi chọn hoặc đổi trường trên form:
- Khi đổi Payments: hệ thống điền Thanh toán
- Khi đổi Thanh toán: hệ thống điền Payments

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Apply | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Apply
- Kích hoạt: nút Apply trên cửa sổ hỗ trợ ánh xạ thanh toán
- Ai được chạy: nhóm quyền hỗ trợ ánh xạ thanh toán. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: người dùng phải thuộc nhóm quyền hỗ trợ ánh xạ thanh toán. Thiếu thì hệ thống báo "You are not allowed to map allocation payments."
- Các bước xử lý:
  1. Hệ thống xác định danh sách các chứng từ thanh toán liên quan.
  2. Hệ thống xác định chứng từ thanh toán chính từ danh sách trên.
  3. Hệ thống cập nhật số tiền và liên kết chứng từ thanh toán vào dòng phân bổ.
- Dữ liệu tự lấy: Số tiền lấy từ trường Số tiền trên cửa sổ hỗ trợ ánh xạ thanh toán
- Kết quả: trường Số tiền và trường Chứng từ thanh toán được cập nhật; trường Các chứng từ thanh toán được cập nhật; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Không có công thức tính riêng.

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Bấm nút Apply | "You are not allowed to map allocation payments." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Allocation Line | Mọi trạng thái | Không sửa tay |
| Currency Id | Mọi trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Company Id | Mọi trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Journal Id | Mọi trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Communication | Mọi trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Residual Amount | Mọi trạng thái | Không sửa tay (tự tính hoặc tự lấy) |

Chi tiết điều kiện:
- Hệ thống không cho phép chỉnh sửa thủ công các trường Allocation Line, Currency Id, Company Id, Journal Id, Communication, và Residual Amount.
- Chưa xác định [?] điều kiện thêm hoặc xóa chứng từ tại các trạng thái cụ thể.
- Chưa xác định [?] trạng thái cho phép xóa chứng từ.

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
| approval support mapping payment | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn vì mẫu dữ liệu có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty. Quyền truy cập được gộp từ quyền mẫu dữ liệu và quyền qua nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi quy tắc nhóm chỉ cần một quy tắc thỏa mãn. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống có chức năng chạy vượt phân quyền cho các tác vụ quản trị. Vai trò thuộc nhóm phê duyệt thanh toán được quyền đọc, viết, tạo và xóa bản ghi trên mẫu thanh toán hỗ trợ phê duyệt [Code]. Các quyền khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/approval_support_mapping_payment_wizard.md](../../_tech/ke_toan_tai_chinh/approval_support_mapping_payment_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
