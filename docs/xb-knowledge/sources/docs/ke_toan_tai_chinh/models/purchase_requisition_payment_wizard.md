---
title: purchase.requisition.payment.wizard
linh_vuc: Mua hàng
loai: wizard
model: purchase.requisition.payment.wizard
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# purchase.requisition.payment.wizard

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Chứng từ thanh toán yêu cầu mua hàng
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Nhấn nút Create để khởi tạo chứng từ
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Create trên phiếu yêu cầu thanh toán tự động sinh chứng từ thanh toán với các thông tin từ đơn hàng
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Hệ thống tạo chứng từ Thanh toán từ yêu cầu mua hàng

## Hỏi đáp nhanh

#### purchase.requisition.payment.wizard: Chứng từ thanh toán yêu cầu mua hàng: Tại sao không lưu được khi thay đổi Số tiền tạm ứng hoặc Payment Currency?
Cách hỏi khác: Lỗi Amount of advance must be positive là gì?; Tại sao báo lỗi khi lưu Số tiền tạm ứng?
<đáp: Hệ thống báo lỗi "Amount of advance must be positive." hoặc "Amount of advance is greater than residual amount on %s". Cách xử lý chưa xác định [?]. Xem mục Quy tắc chặn.>

#### purchase.requisition.payment.wizard: Chứng từ thanh toán yêu cầu mua hàng: Hệ thống tự động lấy thông tin nào khi tạo chứng từ thanh toán?
Cách hỏi khác: Các trường nào được tự động điền?; Thông tin nào được lấy từ đơn hàng?
<đáp: Hệ thống tự lấy Đối tác từ Nhà cung cấp của đơn hàng, Công ty từ Công ty của đơn hàng, Loại tiền tệ từ Loại tiền tệ của phiếu yêu cầu thanh toán, Ngày từ Ngày trên phiếu yêu cầu thanh toán, Số tiền từ Số tiền thanh toán trên phiếu yêu cầu thanh toán, Tham chiếu từ Mã gốc hoặc Tên đơn hàng và Phương thức thanh toán từ Phương thức thanh toán trên phiếu yêu cầu thanh toán. Xem mục Nút bấm và chức năng.>

#### purchase.requisition.payment.wizard: Chứng từ thanh toán yêu cầu mua hàng: Khi tạo mới chứng từ thanh toán yêu cầu mua hàng, các trường nào được mặc định?
Cách hỏi khác: Trường nào tự động điền khi tạo mới?; Payment Date và Journal mặc định là gì?
<đáp: Payment Date mặc định là ngày hiện tại (fields.Date.context_today). Payment (Journal) mặc định là nhật ký mặc định. Xem mục Giá trị tự động điền.>

#### purchase.requisition.payment.wizard: Chứng từ thanh toán yêu cầu mua hàng: Chứng từ Thanh toán được tạo ra từ yêu cầu mua hàng có liên kết gì?
Cách hỏi khác: Liên kết giữa thanh toán và yêu cầu mua hàng như thế nào?
<đáp: Hệ thống tạo chứng từ Thanh toán từ yêu cầu mua hàng với các giá trị chuẩn bị từ yêu cầu mua hàng. Chứng từ Thanh toán được liên kết với đơn hàng. Xem mục Liên kết phân hệ khác.>

#### purchase.requisition.payment.wizard: Chứng từ thanh toán yêu cầu mua hàng: Có thể sửa hoặc xóa các trường Origin và Payment Currency không?
Cách hỏi khác: Trường Origin có cho sửa không?; Xóa chứng từ thanh toán như thế nào?
<đáp: Không thể sửa trường Origin và Payment Currency vì chúng bị khóa trên một số màn hình. Việc xóa chứng từ hiện chưa xác định [?]. Xem mục Sửa và xóa theo trạng thái.>

#### purchase.requisition.payment.wizard: Phiếu yêu cầu thanh toán: Khi nhấn nút Create, hệ thống tạo ra chứng từ gì?
Cách hỏi khác: Nút Create tạo ra cái gì?; Nhấn Create thì ra chứng từ nào?
Hệ thống sinh ra chứng từ Thanh toán với loại thanh toán là Outbound. Đối tác là Nhà cung cấp của đơn hàng, Loại đối tác là Supplier. Ngày thanh toán, Số tiền, Chứng từ gốc, Phương thức thanh toán và Tham chiếu được lấy từ phiếu yêu cầu thanh toán. Xem mục Nút bấm và chức năng.

#### purchase.requisition.payment.wizard: Phiếu yêu cầu thanh toán: Chứng từ Thanh toán được tạo ra có liên kết với phân hệ nào?
Cách hỏi khác: Thanh toán này có liên kết với phân hệ nào?; Ghi sổ gì sang kế toán?
Khi thực hiện thanh toán từ yêu cầu mua hàng, hệ thống tạo chứng từ Thanh toán. Chứng từ Thanh toán được tạo với các giá trị chuẩn bị từ yêu cầu mua hàng. Xem mục Liên kết phân hệ khác.

#### purchase.requisition.payment.wizard: Phiếu yêu cầu thanh toán: Ai có quyền thực hiện các thao tác trên mẫu dữ liệu này?
Cách hỏi khác: Ai được làm?; Phân quyền như thế nào?
Vai trò Người dùng có quyền Đọc, Ghi, Tạo và Xóa đối với mẫu dữ liệu thanh toán yêu cầu mua hàng. Vai trò Quản trị viên hệ thống có quyền tối đa trên mọi dữ liệu. Xem mục Phân quyền.

#### purchase.requisition.payment.wizard: Phiếu yêu cầu thanh toán: Các trường nào tự động điền giá trị mặc định khi tạo mới?
Cách hỏi khác: Trường nào tự điền?; Giá trị mặc định là gì?
Trường Payment Date mặc định lấy giá trị từ fields.Date.context_today. Trường Payment (Journal) mặc định lấy giá trị từ tài khoản mặc định. Xem mục Giá trị tự động điền.

#### purchase.requisition.payment.wizard: Phiếu yêu cầu thanh toán: Hệ thống có cho phép sửa đổi các trường Origin và Payment Currency không?
Cách hỏi khác: Có sửa được Origin không?; Payment Currency có sửa được không?
Không thể sửa các trường Origin và Payment Currency vì chúng bị khóa khi luôn khóa trên một số màn hình. Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Đường dẫn menu: không có.

Danh mục cần khai báo trước:
- Đơn vị tiền tệ thanh toán
- Nhật ký thanh toán
- Phương thức thanh toán
- Yêu cầu mua hàng

Tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái.

### Quy trình thực hiện
Nhấn nút Create để khởi tạo chứng từ.

## Hướng dẫn thao tác

Mức tin cậy: [?]

### Tạo mới thanh toán yêu cầu mua hàng

1. Nhấn nút Create.
2. Nhập thông tin vào các trường bắt buộc:
   - Payment Date
   - Payment (Journal)
3. Xác nhận lưu thông tin.

Kết quả: Hệ thống tạo mới bản ghi thanh toán yêu cầu mua hàng.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Kịch bản thanh toán từ yêu cầu mua hàng

Người dùng thực hiện thanh toán cho một đơn hàng đang hoạt động từ phiếu yêu cầu thanh toán.

Các bước thực hiện:
1. Người dùng nhấn nút Create trên phiếu yêu cầu thanh toán.
2. Hệ thống xác định đơn hàng đang hoạt động từ phiếu yêu cầu thanh toán.
3. Hệ thống tạo chứng từ Thanh toán với các thông tin sau:
   - Loại thanh toán: Outbound
   - Đối tác: Nhà cung cấp của đơn hàng
   - Loại đối tác: Supplier
   - Ngày thanh toán: Ngày trên phiếu yêu cầu thanh toán
   - Số tiền: Số tiền thanh toán trên phiếu yêu cầu thanh toán
   - Chứng từ gốc: Liên kết với đơn hàng
   - Phương thức thanh toán: Lấy từ phương thức thanh toán trên phiếu yêu cầu thanh toán
   - Tham chiếu: Lấy từ Mã gốc hoặc Tên đơn hàng
4. Hệ thống lưu và trả về chứng từ thanh toán mới.

Số liệu minh họa:
- Ngày trên phiếu yêu cầu thanh toán: 01/01/2024
- Số tiền thanh toán trên phiếu yêu cầu thanh toán: 1.000.000
- Phương thức thanh toán trên phiếu yêu cầu thanh toán: Chuyển khoản
- Mã gốc của đơn hàng: DH001

Kết quả:
- Hệ thống sinh chứng từ Thanh toán.
- Các trường tự động lấy dữ liệu:
  - Đối tác lấy từ Nhà cung cấp của đơn hàng
  - Công ty lấy từ Công ty của đơn hàng
  - Loại tiền tệ lấy từ Loại tiền tệ của phiếu yêu cầu thanh toán
  - Ngày lấy từ Ngày trên phiếu yêu cầu thanh toán
  - Số tiền lấy từ Số tiền thanh toán trên phiếu yêu cầu thanh toán
  - Tham chiếu lấy từ Mã gốc hoặc Tên đơn hàng
- Bút toán Nợ/Có được ghi nhận theo trường cấu hình [?].

> **Lưu ý:** Các bút toán Nợ/Có của chứng từ Thanh toán được xác định dựa trên cấu hình của hệ thống [?].

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (8 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Origin | Origin | Nguồn gốc của khoản thanh toán. | Tùy chỉnh Xboss |
| Payment Currency | Payment Currency | Đơn vị tiền tệ của khoản thanh toán. | Tùy chỉnh Xboss |
| Số tiền tạm ứng | Advance Pay Amount | Số tiền tạm ứng. | Tùy chỉnh Xboss |
| Payment Date | Payment Date | Ngày thực hiện thanh toán. | Tùy chỉnh Xboss |
| Payment (Journal) | Payment (Journal) | Chọn sổ nhật ký thanh toán. | Tùy chỉnh Xboss |
| Payment Method | Payment Method | Phương thức thanh toán. | Tùy chỉnh Xboss |
| Phương thức thanh toán khả dụng | Available Payment Method Line Ids | Các phương thức thanh toán khả dụng. | Tùy chỉnh Xboss |
| Yêu cầu mua hàng | Purchase Requisition | Liên kết với yêu cầu mua hàng. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Origin | Tự tính | tự tính từ Payment (Journal) | - | Khóa khi luôn khóa trên một số màn hình |
| Payment Currency | Tự tính | tự tính từ Payment (Journal) | - | Khóa khi luôn khóa trên một số màn hình |
| Số tiền tạm ứng | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Payment Date | Người dùng nhập | mặc định fields.Date.context_today | Luôn bắt buộc | Luôn sửa được |
| Payment (Journal) | Người dùng nhập | mặc định _default_journal_id | Luôn bắt buộc | Luôn sửa được |
| Payment Method | Người dùng nhập | - | - | Luôn sửa được |
| Phương thức thanh toán khả dụng | Tự tính | tự tính từ Payment (Journal) | - | Luôn sửa được |
| Yêu cầu mua hàng | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Payment Date: mặc định fields.Date.context_today
- Payment (Journal): mặc định _default_journal_id

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Create | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Create
- Kích hoạt: nút Create trên phiếu yêu cầu thanh toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định đơn hàng đang hoạt động từ phiếu yêu cầu thanh toán
  2. Hệ thống tạo chứng từ thanh toán với các thông tin sau:
     - Loại thanh toán: Outbound
     - Đối tác: Nhà cung cấp của đơn hàng
     - Loại đối tác: Supplier
     - Ngày thanh toán: Ngày trên phiếu yêu cầu thanh toán
     - Số tiền: Số tiền thanh toán trên phiếu yêu cầu thanh toán
     - Chứng từ gốc: Liên kết với đơn hàng
     - Phương thức thanh toán: Lấy từ phương thức thanh toán trên phiếu yêu cầu thanh toán
     - Tham chiếu: Lấy từ mã gốc hoặc tên đơn hàng
  3. Hệ thống lưu và trả về chứng từ thanh toán mới
- Dữ liệu tự lấy:
  - Đối tác lấy từ Nhà cung cấp của đơn hàng
  - Công ty lấy từ Công ty của đơn hàng
  - Loại tiền tệ lấy từ Loại tiền tệ của phiếu yêu cầu thanh toán
  - Ngày lấy từ Ngày trên phiếu yêu cầu thanh toán
  - Số tiền lấy từ Số tiền thanh toán trên phiếu yêu cầu thanh toán
  - Tham chiếu lấy từ Mã gốc hoặc Tên đơn hàng
  - Phương thức thanh toán lấy từ Phương thức thanh toán trên phiếu yêu cầu thanh toán
- Kết quả: sinh chứng từ thanh toán; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Số tiền tạm ứng, Payment Currency | "Amount of advance must be positive." | [?] |
| Lưu thay đổi Số tiền tạm ứng, Payment Currency | "Amount of advance is greater than residual amount on %s" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Origin | Khóa khi luôn khóa trên một số màn hình | Không thể sửa |
| Payment Currency | Khóa khi luôn khóa trên một số màn hình | Không thể sửa |

Chi tiết điều kiện:
- Thêm mới: Chưa xác định [?]
- Xóa: Chưa xác định [?]
- Xóa chứng từ: Chưa xác định [?]

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Không có.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện thanh toán từ yêu cầu mua hàng, hệ thống tạo chứng từ Thanh toán.

Quy trình thực hiện:
1. Hệ thống tạo chứng từ Thanh toán từ yêu cầu mua hàng.
2. Chứng từ Thanh toán được tạo với các giá trị chuẩn bị từ yêu cầu mua hàng.

Chi tiết liên kết:
- Chứng từ tạo mới: Thanh toán.
- Hành vi: Hệ thống tạo chứng từ Thanh toán khi thực hiện thanh toán từ yêu cầu mua hàng.

> **Lưu ý:** Các bút toán Nợ/Có của chứng từ Thanh toán được xác định dựa trên cấu hình của hệ thống [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| user | có | có | có | có |

Hệ thống phân quyền dựa trên quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Quyền truy cập mẫu dữ liệu được gộp từ quyền mặc định của Odoo và quyền bổ sung qua nhóm người dùng. Quy tắc lọc bản ghi áp dụng cho mọi người nếu thỏa mãn đồng thời các quy tắc toàn cục, hoặc áp dụng cho nhóm nếu thỏa mãn ít nhất một quy tắc của nhóm đó.

Vì hệ thống không có trường Công ty trên mẫu dữ liệu và không có quy tắc lọc theo Công ty, người dùng chỉ thấy dữ liệu dựa trên các quy tắc khác [?]. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Chức năng thanh toán tạm ứng được thực hiện vượt phân quyền để đảm bảo quy trình nghiệp vụ.

Vai trò Người dùng có quyền Đọc, Ghi, Tạo và Xóa đối với mẫu dữ liệu thanh toán yêu cầu mua hàng [Code]. Vai trò Quản trị viên hệ thống có quyền tối đa trên mọi dữ liệu.

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-077 | Hệ thống sử dụng quyền hệ thống để tạo chứng từ thanh toán khi thực hiện thanh toán trước cho yêu cầu mua hàng. | - | Trung bình | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/purchase_requisition_payment_wizard.md#chuỗi-hàm-và-ghi-đè) | Giữ nguyên vì đây là hành vi thay đổi logic chuẩn để đảm bảo quy trình nghiệp vụ. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/purchase_requisition_payment_wizard.md](../../_tech/ke_toan_tai_chinh/purchase_requisition_payment_wizard.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
