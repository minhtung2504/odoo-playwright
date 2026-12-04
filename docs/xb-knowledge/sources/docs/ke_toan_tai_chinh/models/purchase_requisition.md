---
title: Hợp đồng mua hàng
linh_vuc: Mua hàng
loai: chung_tu
model: purchase.requisition
do_tin_cay: Code+View
cap_nhat: 2026-11-25
---
# Hợp đồng mua hàng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-25 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Hợp đồng mua hàng
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Tạo yêu cầu báo giá, xác nhận hợp đồng, xác thực hợp đồng, đóng hợp đồng, đưa về nháp, hủy hợp đồng, tạo hóa đơn, đăng ký thanh toán, yêu cầu thanh toán, xem bút toán nhật ký, xem khoản thanh toán, xem yêu cầu quy trình
- [Trường và công thức chính](#công-thức-tính): Số lượng thanh toán bằng tổng số lượng các bản ghi thanh toán liên quan đến hợp đồng
- [Nút chính](#nút-bấm-và-chức-năng): New Quotation, Confirm, Validate, Close, Reset to Draft, Cancel, Create Bill, Register Payment, Request Payment, Xem bút toán nhật ký, Xem khoản thanh toán, Xem yêu cầu quy trình
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Purchase Agreements

## Hỏi đáp nhanh

#### Hợp đồng mua hàng: Làm thế nào để hủy hợp đồng?
Cách hỏi khác: Hủy bỏ hợp đồng; Cách hủy hợp đồng
Chọn nút Cancel. Hệ thống sẽ chuyển chứng từ sang trạng thái hủy.
Xem mục Hủy.

#### Hợp đồng mua hàng: Nút Confirm có tác dụng gì?
Cách hỏi khác: Xác nhận hợp đồng; Nút Confirm làm gì
Hệ thống tự động cập nhật trường Mã tham chiếu và chuyển chứng từ sang trạng thái đã xác nhận. Điều kiện thực hiện là trạng thái hiện tại phải khác nháp.
Xem mục Xác nhận.

#### Hợp đồng mua hàng: Tại sao không thể bấm nút Cancel?
Cách hỏi khác: Lỗi không bấm được nút Cancel; Tại sao không hủy được hợp đồng
Hệ thống chỉ cho phép thực hiện khi trạng thái hiện tại không thuộc (nháp, đang xử lý, đang thực hiện).
Xem mục Quy trình.

#### Hợp đồng mua hàng: Làm thế nào để xem các bút toán nhật ký?
Cách hỏi khác: Xem bút toán; Xem nhật ký chuyển động
Chọn nút Xem bút toán nhật ký. Hệ thống hiển thị bút toán khi số lượng chuyển động nhỏ hơn hoặc bằng 0.
Xem mục Xem bút toán.

#### Hợp đồng mua hàng: Làm thế nào để xem yêu cầu quy trình?
Cách hỏi khác: Xem yêu cầu quy trình; Xem đề nghị
Chọn nút Xem yêu cầu quy trình. Hệ thống hiển thị thông tin yêu cầu quy trình khi số lượng đề nghị bằng 0.
Xem mục Xem yêu cầu quy trình.

#### Hợp đồng mua hàng: Làm thế nào để tạo hóa đơn?
Cách hỏi khác: Tạo hóa đơn; Nút Create Bill
Chọn nút Create Bill. Hệ thống thực hiện quy trình tạo hóa đơn. Điều kiện thực hiện là trạng thái khác đang thực hiện hoặc không có nút Tạo hóa đơn.
Xem mục Tạo hóa đơn.

#### Hợp đồng mua hàng: Số lượng chứng từ được tính như thế nào?
Cách hỏi khác: Cách tính số lượng chứng từ; Công thức tính số lượng chứng từ
Số lượng chứng từ bằng số lượng các bản ghi liên quan đến hợp đồng mà không có dòng thanh toán.
Xem mục Công thức tính

#### Hợp đồng mua hàng: Số lượng đơn hàng được tính như thế nào?
Cách hỏi khác: Cách tính số lượng đơn hàng; Công thức tính số lượng đơn hàng
Số lượng đơn hàng bằng số lượng đơn mua hàng liên quan đến hợp đồng.
Xem mục Công thức tính

#### Hợp đồng mua hàng: Làm thế nào để xem các bút toán nhật ký?
Cách hỏi khác: Xem bút toán nhật ký; Cách xem nhật ký bút toán
Hệ thống hiển thị bút toán khi Move Count bằng 0. Nhấn nút Xem bút toán nhật ký khi số lượng chuyển động nhỏ hơn hoặc bằng 0.
Xem mục Quy trình

#### Hợp đồng mua hàng: Làm thế nào để xem các khoản thanh toán?
Cách hỏi khác: Xem khoản thanh toán; Xem thanh toán tài khoản
Hệ thống hiển thị thanh toán tài khoản khi Payment Count bằng 0. Nhấn nút Xem khoản thanh toán khi số lượng thanh toán nhỏ hơn hoặc bằng 0.
Xem mục Quy trình

#### Hợp đồng mua hàng: Làm thế nào để xem yêu cầu quy trình?
Cách hỏi khác: Xem yêu cầu quy trình; Xem đề nghị quy trình
Hệ thống hiển thị thông tin yêu cầu quy trình khi SL Đề nghị bằng 0. Nhấn nút Xem yêu cầu quy trình khi số lượng đề nghị bằng 0.
Xem mục Quy trình

#### Hợp đồng mua hàng: Ai có quyền thực hiện các thao tác trên hợp đồng?
Cách hỏi khác: Phân quyền hợp đồng; Ai được làm các nút này
Chưa đủ dữ liệu trong tài liệu.
Xem mục Quy trình

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Purchase ‣ Orders ‣ Purchase Agreements.

Các danh mục cần khai báo trước:
- Nhà cung cấp
- Loại hợp đồng
- Đại diện mua hàng
- Công ty
- Sản phẩm
- Tiền tệ
- Nhật ký hóa đơn
- Project
- Payment Terms
- Job Order / Subcontractor Job
- Operation Type

Các tham số cần bật: không có.

Cách cấp số chứng từ: Hệ thống tự động cấp số theo quy tắc của loại chứng từ này với tiền tố BO.

## Quy trình

Hợp đồng mua hàng không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Tạo yêu cầu báo giá mới bằng nút New Quotation.
2. Xác nhận hợp đồng bằng nút Confirm. Hệ thống tự động cập nhật Mã tham chiếu.
3. Xác thực hợp đồng bằng nút Validate.
4. Đóng hợp đồng bằng nút Close.
5. Đưa hợp đồng về trạng thái nháp bằng nút Reset to Draft.
6. Hủy hợp đồng bằng nút Cancel.
7. Tạo hóa đơn bằng nút Create Bill.
8. Đăng ký thanh toán bằng nút Register Payment.
9. Yêu cầu thanh toán bằng nút Request Payment.
10. Xem các bút toán nhật ký bằng nút Xem bút toán nhật ký khi số lượng chuyển động nhỏ hơn hoặc bằng 0.
11. Xem các khoản thanh toán bằng nút Xem khoản thanh toán khi số lượng thanh toán nhỏ hơn hoặc bằng 0.
12. Xem yêu cầu quy trình bằng nút Xem yêu cầu quy trình khi số lượng đề nghị bằng 0.

Các nút chức năng và điều kiện thực hiện:

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **New Quotation** | - | Trạng thái khác mở |
| - | - | **Confirm** | - | Trạng thái khác nháp |
| - | - | **Validate** | - | Trạng thái khác đang xử lý |
| - | - | **Close** | - | Trạng thái không thuộc (mở, đang thực hiện) |
| - | - | **Reset to Draft** | - | Trạng thái khác hủy |
| - | - | **Cancel** | - | Trạng thái không thuộc (nháp, đang xử lý, đang thực hiện) |
| Nháp | - | **Danh sách yêu cầu mua hàng** | - | Trạng thái là nháp |
| - | - | **Create Bill** | - | Trạng thái khác đang thực hiện hoặc không Tạo hóa đơn |
| - | - | **Register Payment** | - | Trạng thái khác đang thực hiện hoặc không Tạo phiếu tạm ứng |
| - | - | **Request Payment** | - | Trạng thái khác đang thực hiện hoặc không Tạo phiếu tạm ứng |
| - | - | **Xem bút toán nhật ký** | - | Số lượng chuyển động nhỏ hơn hoặc bằng 0 |
| - | - | **Xem khoản thanh toán** | - | Số lượng thanh toán nhỏ hơn hoặc bằng 0 |
| - | - | **Xem yêu cầu quy trình** | - | Số lượng đề nghị bằng 0 |

> **Lưu ý:** Các quyền hạn và người thực hiện cho từng nút chưa xác định [?].

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn nút New Quotation.
2. Nhập các thông tin bắt buộc gồm: Mã tham chiếu, Loại hợp đồng, Công ty, Trạng thái, Tiền tệ.
3. Hệ thống tạo mới chứng từ với mã định danh bắt đầu bằng BO và có độ dài 5 ký tự.
Kết quả: Chứng từ được tạo mới với trạng thái ban đầu.

### Xác nhận
1. Chọn nút Confirm.
2. Hệ thống tự động cập nhật trường Mã tham chiếu.
Kết quả: Chứng từ chuyển sang trạng thái đã xác nhận.

### Hủy
1. Chọn nút Cancel.
Kết quả: Chứng từ chuyển sang trạng thái hủy.

### Đảo hoặc điều chỉnh
1. Chọn nút Reset to Draft.
Kết quả: Chứng từ quay về trạng thái dự thảo.

### Tạo hóa đơn
1. Chọn nút Create Bill.
Kết quả: Hệ thống thực hiện quy trình tạo hóa đơn.

### Tạo phiếu tạm ứng
1. Chọn nút Register Payment.
Kết quả: Hệ thống thực hiện quy trình tạo phiếu tạm ứng.

### Yêu cầu thanh toán
1. Chọn nút Request Payment.
Kết quả: Hệ thống thực hiện quy trình yêu cầu thanh toán.

### Xem yêu cầu quy trình
1. Chọn nút Xem yêu cầu quy trình.
Kết quả: Hệ thống hiển thị thông tin yêu cầu quy trình khi SL Đề nghị bằng 0.

### Xem bút toán
1. Chọn nút Xem bút toán.
Kết quả: Hệ thống hiển thị bút toán khi Move Count bằng 0.

### Xem thanh toán tài khoản
1. Chọn nút Xem thanh toán tài khoản.
Kết quả: Hệ thống hiển thị thanh toán tài khoản khi Payment Count bằng 0.

### Đóng chứng từ
1. Chọn nút Close.
Kết quả: Chứng từ được đóng lại.

## Kịch bản minh họa

Kịch bản này mô tả quy trình từ khi tạo yêu cầu báo giá đến khi hoàn tất thanh toán cho một hợp đồng mua hàng.

1. Người dùng tạo yêu cầu báo giá mới bằng nút New Quotation.
2. Người dùng xác nhận hợp đồng bằng nút Confirm. Hệ thống tự động cập nhật Mã tham chiếu.
3. Người dùng xác thực hợp đồng bằng nút Validate.
4. Người dùng tạo hóa đơn bằng nút Create Bill.
   - Hệ thống kiểm tra sổ nhật ký từ trường Sổ nhật ký hoặc cấu hình Sổ nhật ký yêu cầu của công ty.
   - Hệ thống lấy loại bút toán từ ngữ cảnh mặc định (mặc định là hóa đơn mua vào).
   - Hệ thống lấy thông tin đối tác từ địa chỉ hóa đơn của nhà cung cấp.
   - Hệ thống thu thập các dòng hóa đơn từ danh sách dòng của hợp đồng.
   - Hệ thống sinh hóa đơn với các thông tin: ID yêu cầu, ID sổ nhật ký, danh sách dòng hóa đơn, loại bút toán, loại tiền tệ và đối tác.
   - Hệ thống mở giao diện hóa đơn vừa tạo với các thiết lập không cho phép tạo mới hoặc xóa.
   - Bút toán Nợ/Có được ghi nhận theo trường cấu hình.
5. Người dùng đăng ký thanh toán bằng nút Register Payment.
   - Hệ thống ghi nhận số lượng thanh toán bằng tổng số lượng các bản ghi thanh toán liên quan đến hợp đồng.
   - Bút toán Nợ/Có được ghi nhận theo trường cấu hình.
6. Người dùng đóng hợp đồng bằng nút Close.

### Kịch bản kiểm tra bút toán và yêu cầu quy trình

Kịch bản này mô tả cách người dùng kiểm tra các dữ liệu liên quan đến hợp đồng khi các chỉ số đạt điều kiện cụ thể.

1. Người dùng kiểm tra các bút toán liên quan đến hợp đồng bằng nút Xem bút toán nhật ký khi số lượng chuyển động nhỏ hơn hoặc bằng 0.
   - Hệ thống xác định hành động mở cửa sổ bút toán.
   - Hệ thống thiết lập ngữ cảnh để không cho phép tạo mới hoặc xóa bút toán.
   - Hệ thống lọc danh sách bút toán dựa trên yêu cầu:
     - Nếu có hóa đơn đi kèm, hệ thống lọc bút toán có ID trùng với hóa đơn.
     - Nếu không có hóa đơn đi kèm, hệ thống lọc bút toán thuộc về hợp đồng này và có loại là hóa đơn đầu ra hoặc hóa đơn đầu vào.
   - Hệ thống mở cửa sổ danh sách bút toán.
2. Người dùng kiểm tra các yêu cầu quy trình bằng nút Xem yêu cầu quy trình khi số lượng đề nghị bằng 0.
   - Hệ thống xác định danh sách các khoản chi phí liên quan đến hợp đồng.
   - Hệ thống mở cửa sổ hiển thị danh sách các phiếu yêu cầu quy trình dựa trên ID của các khoản chi phí này.
   - Hệ thống thiết lập giá trị mặc định cho quy trình chi phí và quy trình X dựa trên quy trình của phiếu yêu cầu quy trình hiện tại.
3. Người dùng kiểm tra các khoản thanh toán bằng nút Xem khoản thanh toán khi số lượng thanh toán nhỏ hơn hoặc bằng 0.
   - Hệ thống hiển thị danh sách các bản ghi thanh toán liên quan đến hợp đồng.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (36 trường); 1 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mã tham chiếu | Reference | Nhập mã tham chiếu cho chứng từ. | Chuẩn Odoo |
| Chứng từ gốc | Source Document | Ghi lại chứng từ gốc liên quan. | Chuẩn Odoo |
| Số lượng đơn hàng | Number of Orders | Số lượng đơn hàng trong đơn hàng. | Chuẩn Odoo |
| Nhà cung cấp | Vendor | Chọn nhà cung cấp cho đơn hàng. | Chuẩn Odoo |
| Loại hợp đồng | Agreement Type | Chọn loại hợp đồng cho đơn hàng. | Chuẩn Odoo |
| Ngày đặt hàng | Ordering Date | Ghi lại ngày đặt hàng. | Chuẩn Odoo |
| Thời hạn hợp đồng | Agreement Deadline | Ghi lại thời hạn hợp đồng. | Chuẩn Odoo |
| Ngày giao hàng | Delivery Date | Ghi lại ngày giao hàng dự kiến. | Chuẩn Odoo |
| Đại diện mua hàng | Purchase Representative | Chọn người đại diện mua hàng. | Chuẩn Odoo |
| Mô tả | Description | Mô tả chi tiết nội dung. | Chuẩn Odoo |
| Công ty | Company | Chọn công ty quản lý. | Chuẩn Odoo |
| Sản phẩm cần mua | Products to Purchase | Danh sách sản phẩm cần mua. | Chuẩn Odoo |
| Sản phẩm | Product | Chọn sản phẩm cần mua. | Chuẩn Odoo |
| Trạng thái | Status | - | Chuẩn Odoo |
| Trạng thái hợp đồng khung | State Blanket Order | Theo dõi trạng thái hợp đồng khung. | Chuẩn Odoo |
| Số lượng | Is Quantity Copy | - | Chuẩn Odoo |
| Tiền tệ | Currency | Chọn loại tiền tệ. | Chuẩn Odoo |
| Is Required Journal | Is Required Journal | - | Tùy chỉnh Xboss |
| Nhật ký hóa đơn | Billing Journal | Chọn nhật ký hóa đơn. | Tùy chỉnh Xboss |
| Loại lựa chọn hợp đồng | Exclusive | - | Tùy chỉnh Xboss |
| Tạo hóa đơn | Is Create Bill | - | Tùy chỉnh Xboss |
| Tạo phiếu tạm ứng | Is Create Adv Payment | - | Tùy chỉnh Xboss |
| Bút toán | Journal Entry | Danh sách bút toán liên quan. | Tùy chỉnh Xboss |
| Move Count | Move Count | - | Tùy chỉnh Xboss |
| Payment Count | Payment Count | - | Tùy chỉnh Xboss |
| Thanh toán | Payments | Danh sách các khoản thanh toán. | Tùy chỉnh Xboss |
| Untaxed Amount | Untaxed Amount | - | Tùy chỉnh Xboss |
| Total | Total | - | Tùy chỉnh Xboss |
| Residual amount | Residual amount | Số dư khoản tạm ứng. | Tùy chỉnh Xboss |
| Project | Project | Chọn dự án liên quan. | Tùy chỉnh Xboss |
| Contract Number | Contract Number | - | Tùy chỉnh Xboss |
| Payment Terms | Payment Terms | - | Tùy chỉnh Xboss |
| SL Đề nghị | Request Count | - | Tùy chỉnh Xboss |
| Expenses | Expenses | - | Tùy chỉnh Xboss |
| Job Order / Subcontractor Job | Job Order / Subcontractor Job | - | Tùy chỉnh Xboss |
| Operation Type | Operation Type | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mã tham chiếu | Hệ thống điền | mặc định New | Luôn bắt buộc | Không sửa tay |
| Chứng từ gốc | Người dùng nhập | - | - | Khóa khi Trạng thái khác draft |
| Số lượng đơn hàng | Tự tính | tự tính từ Đơn mua hàng | - | Luôn sửa được |
| Nhà cung cấp | Người dùng nhập | - | Khi Số lượng là none | Khóa khi Trạng thái thuộc [ongoing, done] |
| Loại hợp đồng | Người dùng nhập | mặc định _get_type_id | Luôn bắt buộc | Khóa khi Trạng thái khác draft |
| Ngày đặt hàng | Người dùng nhập | - | - | Khóa khi Trạng thái không thuộc (draft, in_progress, open, ongoing) |
| Thời hạn hợp đồng | Người dùng nhập | - | - | Khóa khi Trạng thái không thuộc (draft, in_progress, open, ongoing) |
| Ngày giao hàng | Người dùng nhập | - | - | Khóa khi Trạng thái không thuộc (draft, in_progress, open, ongoing) |
| Đại diện mua hàng | Người dùng nhập | mặc định tính lúc tạo mới [Code]; mặc định theo màn hình hoặc nút mở chứng từ | - | Khóa khi Trạng thái không thuộc (draft, in_progress, open) |
| Mô tả | Người dùng nhập | - | - | Khóa khi Trạng thái không thuộc (draft, in_progress, open) |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Khóa khi Trạng thái khác draft |
| Sản phẩm cần mua | Người dùng nhập | - | - | Khóa khi Trạng thái là done |
| Sản phẩm | Tự lấy | lấy từ Sản phẩm cần mua | - | Luôn sửa được |
| Trạng thái | Người dùng nhập | mặc định draft | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình |
| Trạng thái hợp đồng khung | Tự tính | tự tính từ Trạng thái | - | Luôn sửa được |
| Số lượng | Tự lấy | lấy từ Loại hợp đồng | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tiền tệ | Người dùng nhập | mặc định tính lúc tạo mới [Code]; mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Nhà cung cấp | Luôn bắt buộc | Luôn sửa được |
| Is Required Journal | Tự lấy | lấy từ Công ty | - | Luôn sửa được |
| Nhật ký hóa đơn | Người dùng nhập | - | Khi Is Required Journal và Trạng thái thuộc [draft, sent] | Khóa khi Trạng thái không thuộc [draft, sent] |
| Loại lựa chọn hợp đồng | Tự lấy | lấy từ Loại hợp đồng | - | Luôn sửa được |
| Tạo hóa đơn | Tự lấy | lấy từ Loại hợp đồng | - | Luôn sửa được |
| Tạo phiếu tạm ứng | Tự lấy | lấy từ Loại hợp đồng | - | Luôn sửa được |
| Bút toán | Người dùng nhập | - | - | Luôn sửa được |
| Move Count | Tự tính | tự tính | - | Luôn sửa được |
| Payment Count | Tự tính | tự tính | - | Luôn sửa được |
| Thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| Untaxed Amount | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Total | Tự tính | tự tính (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Residual amount | Tự tính | tự tính từ Total (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Project | Người dùng nhập | - | - | Khóa khi Trạng thái khác draft |
| Contract Number | Người dùng nhập | - | - | Luôn sửa được |
| Payment Terms | Người dùng nhập | - | - | Khóa khi Trạng thái khác draft |
| SL Đề nghị | Tự tính | tự tính từ Expenses | - | Luôn sửa được |
| Expenses | Người dùng nhập | - | - | Luôn sửa được |
| Job Order / Subcontractor Job | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Operation Type | Người dùng nhập | - | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Mã tham chiếu: mặc định New
- Loại hợp đồng: mặc định _get_type_id
- Đại diện mua hàng: mặc định tính lúc tạo mới [Code]; mặc định theo màn hình hoặc nút mở chứng từ
- Công ty: mặc định tính lúc tạo mới [Code]
- Trạng thái: mặc định draft
- Tiền tệ: mặc định tính lúc tạo mới [Code]; mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Nhà cung cấp

Khi chọn hoặc đổi trường trên form:
- Khi đổi Nhà cung cấp: hệ thống điền Tiền tệ

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Untaxed Amount, Total, Residual amount

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| New Quotation | ẩn khi Trạng thái khác open | - | - | có |
| Confirm | ẩn khi Trạng thái khác draft | - | Chuẩn Odoo | có |
| Validate | ẩn khi Trạng thái khác in_progress | - | Chuẩn Odoo | chưa lập |
| Close | ẩn khi Trạng thái không thuộc (open, ongoing) | - | Chuẩn Odoo | có |
| Reset to Draft | ẩn khi Trạng thái khác cancel | - | Chuẩn Odoo | chưa lập |
| Cancel | ẩn khi Trạng thái không thuộc (draft, in_progress, ongoing) | - | Chuẩn Odoo | chưa lập |
| %(action_purchase_requisition_list)d | ẩn khi Trạng thái là draft | - | - | có |
| Create Bill | ẩn khi Trạng thái khác ongoing hoặc không Tạo hóa đơn | - | Tùy chỉnh Xboss | có |
| Register Payment | ẩn khi Trạng thái khác ongoing hoặc không Tạo phiếu tạm ứng | - | Tùy chỉnh Xboss | có |
| action_open_journal_entries | ẩn khi Move Count ≤ 0 | - | Tùy chỉnh Xboss | có |
| action_open_account_payments | ẩn khi Payment Count ≤ 0 | - | Tùy chỉnh Xboss | có |
| Request Payment | ẩn khi Trạng thái khác ongoing hoặc không Tạo phiếu tạm ứng | - | Tùy chỉnh Xboss | có |
| action_view_workflow_request | ẩn khi SL Đề nghị là 0 | - | Tùy chỉnh Xboss | có |

#### Create Bill
- Kích hoạt: nút Create Bill trên Hợp đồng mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác đang thực hiện hoặc không Tạo hóa đơn. Thiếu thì hệ thống báo "Please select a journal for blanket orders or configure in the company settings."
- Các bước xử lý:
  1. Hệ thống kiểm tra sổ nhật ký từ trường Sổ nhật ký hoặc từ cấu hình Sổ nhật ký yêu cầu của công ty.
  2. Hệ thống lấy loại bút toán từ ngữ cảnh mặc định (mặc định là hóa đơn mua vào).
  3. Hệ thống lấy thông tin đối tác từ địa chỉ hóa đơn của nhà cung cấp.
  4. Hệ thống thu thập các dòng hóa đơn từ danh sách dòng của hợp đồng.
  5. Hệ thống tạo hóa đơn với các thông tin: ID yêu cầu, ID sổ nhật ký, danh sách dòng hóa đơn, loại bút toán, loại tiền tệ và đối tác.
  6. Hệ thống mở giao diện hóa đơn vừa tạo với các thiết lập không cho phép tạo mới hoặc xóa.
- Dữ liệu tự lấy: Sổ nhật ký lấy từ trường Sổ nhật ký hoặc cấu hình Sổ nhật ký yêu cầu của công ty; Loại bút toán lấy từ ngữ cảnh mặc định; Đối tác lấy từ địa chỉ hóa đơn của nhà cung cấp; Danh sách dòng hóa đơn lấy từ danh sách dòng của hợp đồng.
- Kết quả: sinh hóa đơn ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Xem yêu cầu quy trình trên Hợp đồng mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: SL Đề nghị là 0
- Các bước xử lý:
  1. Hệ thống xác định danh sách các khoản chi phí liên quan đến hợp đồng
  2. Hệ thống mở cửa sổ hiển thị danh sách các phiếu yêu cầu quy trình dựa trên ID của các khoản chi phí này
  3. Hệ thống thiết lập giá trị mặc định cho quy trình chi phí và quy trình X dựa trên quy trình của phiếu yêu cầu quy trình hiện tại
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở cửa sổ xem danh sách yêu cầu quy trình; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình, không tự điền số tài khoản
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Mở bút toán trên Hợp đồng mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: số lượng Move Count ≤ 0
- Các bước xử lý:
  1. Hệ thống xác định hành động mở cửa sổ bút toán
  2. Hệ thống thiết lập ngữ cảnh để không cho phép tạo mới hoặc xóa bút toán
  3. Hệ thống lọc danh sách bút toán dựa trên yêu cầu:
     - Nếu có hóa đơn đi kèm, hệ thống lọc bút toán có ID trùng với hóa đơn
     - Nếu không có hóa đơn đi kèm, hệ thống lọc bút toán thuộc về hợp đồng này và có loại là hóa đơn đầu ra hoặc hóa đơn đầu vào
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở cửa sổ danh sách bút toán; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được
- Ví dụ (số liệu minh họa): Khi nhấn nút khi số lượng Move Count ≤ 0, hệ thống mở danh sách bút toán liên quan đến hợp đồng.

- Kích hoạt: nút Danh sách thanh toán hợp đồng trên Hợp đồng mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Payment Count ≤ 0
- Các bước xử lý:
  1. Hệ thống mở cửa sổ danh sách các thanh toán liên quan đến hợp đồng này.
  2. Hệ thống thiết lập bộ lọc để chỉ hiển thị các bản ghi có trường yêu cầu khớp với ID của hợp đồng hiện tại.
  3. Hệ thống cấu hình để người dùng không thể tạo mới hoặc xóa bản ghi trong danh sách này.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Request Payment
- Kích hoạt: nút Request Payment trên Hợp đồng mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ yêu cầu thanh toán với các thông tin mặc định:
     - Loại yêu cầu: yêu cầu thanh toán
     - Đối tác: lấy từ Nhà cung cấp
     - Tên: Request Advance Payment - [Tên hợp đồng]
     - Loại đối tác: Nhà cung cấp
     - Loại tiền tệ: lấy từ Loại tiền tệ của hợp đồng
     - Công ty: lấy từ Công ty của hợp đồng
- Dữ liệu tự lấy: Đối tác lấy từ Nhà cung cấp; Tên lấy từ Tên hợp đồng; Loại tiền tệ lấy từ Loại tiền tệ; Công ty lấy từ Công ty
- Kết quả: mở cửa sổ yêu cầu thanh toán; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Register Payment
- Kích hoạt: nút Register Payment trên Hợp đồng mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ đăng ký thanh toán với thông tin mặc định là Hợp đồng mua hàng hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Confirm
- Kích hoạt: nút Confirm trên Hợp đồng mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái khác dự thảo. Thiếu thì hệ thống báo "You cannot confirm agreement '%s' because there is no product line."
- Các bước xử lý:
  1. Kiểm tra dòng sản phẩm, nếu không có dòng sản phẩm hệ thống báo "You cannot confirm agreement '%s' because there is no product line."
  2. Kiểm tra loại hợp đồng và nhà cung cấp, nếu loại hợp đồng là không có số lượng và có nhà cung cấp, hệ thống kiểm tra các dòng sản phẩm:
     - Nếu đơn giá <= 0.0 hệ thống báo "You cannot confirm the blanket order without price."
     - Nếu số lượng sản phẩm <= 0.0 hệ thống báo "You cannot confirm the blanket order without quantity."
  3. Tạo thông tin nhà cung cấp cho các dòng sản phẩm nếu điều kiện tại bước 2 thỏa mãn.
  4. Cập nhật trạng thái hợp đồng:
     - Nếu thỏa mãn điều kiện tại bước 2, trạng thái chuyển thành Đang thực hiện (ongoing).
     - Nếu không thỏa mãn điều kiện tại bước 2, trạng thái chuyển thành Đang xử lý (in_progress).
  5. Nếu tên hợp đồng là New, hệ thống lấy số thứ tự tiếp theo từ chuỗi purchase.requisition.blanket.order và cập nhật vào tên hợp đồng.
- Dữ liệu tự lấy: Mã tham chiếu lấy từ cấu hình
- Kết quả: Mã tham chiếu được cập nhật; sinh Hợp đồng mua hàng ở trạng thái Đang thực hiện hoặc Đang xử lý; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Close
- Kích hoạt: nút Close trên Hợp đồng mua hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không thuộc (open, ongoing). Thiếu thì hệ thống báo "To close this purchase requisition, cancel related Requests for Quotation.

Imagine the mess if someone confirms these duplicates: double the order, double the trouble :)"
- Các bước xử lý:
  1. Kiểm tra nếu có đơn hàng nào đang ở trạng thái dự thảo, đã gửi hoặc chờ phê duyệt thì dừng xử lý và báo lỗi.
  2. Xóa thông tin nhà cung cấp của các dòng trong hợp đồng.
  3. Cập nhật trạng thái hợp đồng thành hoàn thành.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Trạng thái đổi thành hoàn thành; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Cancel, Reset to Draft, Validate.

## Công thức tính

Số lượng thanh toán
Số lượng thanh toán bằng tổng số lượng các bản ghi thanh toán liên quan đến hợp đồng.

Số lượng chứng từ
Số lượng chứng từ bằng số lượng các bản ghi liên quan đến hợp đồng mà không có dòng thanh toán.

Số lượng đơn hàng
Số lượng đơn hàng bằng số lượng đơn mua hàng liên quan đến hợp đồng.

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng (không có)

Số lượng đơn hàng

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu | "You can only delete draft or cancelled requisitions." | [?] |
| Bấm nút Confirm | "You cannot confirm agreement '%s' because there is no product line." | [?] |
| Bấm nút Confirm | "You cannot confirm the blanket order without price." | [?] |
| Bấm nút Confirm | "You cannot confirm the blanket order without quantity." | [?] |
| Bấm nút Close | "To close this purchase requisition, cancel related Requests for Quotation.  Imagine the mess if someone confirms these duplicates: double the order, double the trouble :)" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mã tham chiếu | Mọi trạng thái | Không sửa tay |
| Chứng từ gốc | Khác draft | Khóa |
| Nhà cung cấp | ongoing, done | Khóa |
| Loại hợp đồng | Khác draft | Khóa |
| Ngày đặt hàng | Không thuộc (draft, in_progress, open, ongoing) | Khóa |
| Thời hạn hợp đồng | Không thuộc (draft, in_progress, open, ongoing) | Khóa |
| Ngày giao hàng | Không thuộc (draft, in_progress, open, ongoing) | Khóa |
| Đại diện mua hàng | Không thuộc (draft, in_progress, open) | Khóa |
| Mô tả | Không thuộc (draft, in_progress, open) | Khóa |
| Công ty | Khác draft | Khóa |
| Sản phẩm cần mua | done | Khóa |
| Trạng thái | Một số màn hình | Khóa |
| Số lượng | Mọi trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Nhật ký hóa đơn | Không thuộc [draft, sent] | Khóa |
| Untaxed Amount | Mọi trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Total | Mọi trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Residual amount | Mọi trạng thái | Không sửa tay (tự tính hoặc tự lấy) |
| Project | Khác draft | Khóa |
| Payment Terms | Khác draft | Khóa |
| Job Order / Subcontractor Job | Một số màn hình | Khóa |

Hợp đồng mua hàng có thể thêm mới ở mọi trạng thái.
Hợp đồng mua hàng có thể xóa khi ở trạng thái dự thảo [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động (Cron) cho nghiệp vụ này.

Hệ thống không có hành động tự động (Server Action) hoặc gửi email tự động cho nghiệp vụ này.

Hệ thống không có cấu hình theo dõi thay đổi cho nghiệp vụ này.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện hành động tạo hóa đơn từ Hợp đồng mua hàng, hệ thống tự động tạo một hóa đơn trong phân hệ Kế toán.

Hệ thống lấy dữ liệu từ các trường cấu hình để tạo hóa đơn. Các tài khoản Nợ và Có được lấy từ các trường cấu hình tương ứng trên Hợp đồng mua hàng.

> **Lưu ý:** Hệ thống mở hóa đơn ngay sau khi tạo thành công.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Báo cáo liên quan

#### Hợp đồng mua hàng
* Vị trí mở báo cáo: Trong danh sách Hợp đồng mua hàng, chọn các bản ghi cần thiết và nhấn nút in.
* Người xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu và điều kiện chọn dòng: Dữ liệu lấy từ các bản ghi Hợp đồng mua hàng được chọn.
* Định dạng: PDF.
* Khổ giấy: Không có.
* In nhiều bản ghi: Không có.
* Ngôn ngữ in: Không có.
* Lưu bản in thành tệp đính kèm: Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| User | có | có | có | có |
| Administrator | có | - | - | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Quản lý mua hàng có quyền xem và quản lý yêu cầu mua hàng. Người dùng thuộc nhóm Nhân viên mua hàng có quyền xem, tạo và chỉnh sửa yêu cầu mua hàng.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn. Vì mẫu dữ liệu có trường công ty và có quy tắc lọc theo công ty, hệ thống đảm bảo dữ liệu giữa các công ty không bị lẫn lộn. Các quyền truy cập được gộp theo nhóm: người dùng có quyền nếu thuộc nhóm có quyền hoặc có quyền qua kế thừa nhóm.

Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Một số chức năng như Hủy và Hoàn thành được thực hiện vượt phân quyền để đảm bảo quy trình nghiệp vụ.

Vai trò Quản lý mua hàng có quyền thực hiện các hành động quản trị [?].
Vai trò Nhân viên mua hàng có quyền tạo và chỉnh sửa yêu cầu mua hàng [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Đơn mua hàng | Danh sách dòng con của chứng từ | Đơn mua hàng |
| Sản phẩm cần mua | Danh sách dòng con của chứng từ | Dòng yêu cầu mua hàng |
| Bút toán | Danh sách dòng con của chứng từ | Bút toán |
| Thanh toán | Danh sách dòng con của chứng từ | Thanh toán |
| Expenses | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/purchase_requisition.md](../../_tech/ke_toan_tai_chinh/purchase_requisition.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
