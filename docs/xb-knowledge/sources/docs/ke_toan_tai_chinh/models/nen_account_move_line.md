---
title: Hạng mục bút toán
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.move.line
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Hạng mục bút toán

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý các bút toán
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Xem danh sách bút toán, chọn bút toán cần xử lý, thực hiện Reconcile Selected để khớp bút toán, thực hiện Register Payment để đăng ký thanh toán, thực hiện Validate để xác thực dữ liệu, thực hiện Set as Checked khi bút toán không còn ở trạng thái Chờ kiểm tra, thực hiện To Check khi bút toán đang ở trạng thái Chờ kiểm tra, thực hiện Revert reconciliation để hoàn tác việc khớp bút toán, thực hiện View Transfers để xem các bút toán không có Kết chuyển tới Phân bổ và không Kết chuyển từ Phân bổ, thực hiện View partially reconciled entries khi bút toán có Khoản nợ đã khớp và không Khoản có đã khớp
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Reconcile Selected, Register Payment, Validate, To Check, Set as Checked, Revert reconciliation, View Transfers, View partially reconciled entries, View Full Paid Reference
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Kế toán, kho và tài sản

## Hỏi đáp nhanh

#### Hạng mục bút toán: Làm thế nào để xem các bút toán đã khớp một phần?
Cách hỏi khác: Xem bút toán khớp một phần; Xem danh sách bút toán khớp một phần
Hệ thống hiển thị danh sách các bút toán liên quan khi người dùng nhấn nút -> View partially reconciled entries. Điều kiện áp dụng là bút toán có trạng thái Khớp hoặc không Khoản nợ đã khớp và không Khoản có đã khớp.
Xem mục Xem các bút toán đã khớp một phần.

#### Hạng mục bút toán: Làm thế nào để đăng ký thanh toán cho bút toán?
Cách hỏi khác: Cách đăng ký thanh toán; Làm sao để đăng ký thanh toán?
Hệ thống thực hiện quy trình đăng ký thanh toán cho bút toán sau khi người dùng nhấn nút Register Payment.
Xem mục Đăng ký thanh toán.

#### Hạng mục bút toán: Làm thế nào để kiểm tra và xác nhận bút toán?
Cách hỏi khác: Cách kiểm tra bút toán; Cách xác nhận bút toán
Người dùng nhấn nút To Check khi bút toán đang ở trạng thái Chờ kiểm tra, sau đó nhấn Set as Checked để chuyển trạng thái bút toán sang đã kiểm tra.
Xem mục Kiểm tra và xác nhận.

#### Hạng mục bút toán: Làm thế nào để hoàn tác việc khớp bút toán?
Cách hỏi khác: Cách hủy khớp bút toán; Làm sao để bỏ khớp bút toán?
Người dùng nhấn nút Revert reconciliation để hoàn tác việc khớp bút toán. Hệ thống sẽ yêu cầu xác nhận: Are you sure that the move should be unreconciled?
Xem mục Xác thực và hoàn tác.

#### Hạng mục bút toán: Tại sao không thể sửa một số trường dữ liệu?
Cách hỏi khác: Tại sao không sửa được?
Một số trường như Bút toán, Mẫu đối chiếu, Số tiền cơ sở và Khớp không cho phép sửa tay. Các trường khác như Ngày, Tài khoản, Nợ, Có và Số dư bị khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình.
Xem mục Sửa và xóa theo trạng thái.

#### Hạng mục bút toán: Làm thế nào để xem các bút toán kết chuyển?
Cách hỏi khác: Xem bút toán kết chuyển; Xem thông tin kết chuyển
Hệ thống hiển thị thông tin kết chuyển khi người dùng nhấn nút View Transfers. Điều kiện áp dụng là bút toán có trạng thái không Kết chuyển tới Phân bổ và không Kết chuyển từ Phân bổ.
Xem mục Xem các bút toán kết chuyển.

#### Hạng mục bút toán: Trường Sổ nhật ký có thể chỉnh sửa được không?
Cách hỏi khác: Sổ nhật ký có sửa được không?; Sổ nhật ký có cho phép sửa không?
Trường Sổ nhật ký là bắt buộc trên màn hình và tự tính từ Sổ nhật ký khả dụng, Cách thức thanh toán (có lưu).
Trường này thuộc nhóm Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình.
Xem mục Ghi nhận thanh toán.

#### Hạng mục bút toán: Trường Loại thanh toán lấy dữ liệu từ đâu?
Cách hỏi khác: Loại thanh toán lấy từ đâu?; Nguồn của Loại thanh toán là gì?
Trường Loại thanh toán tự tính từ Hạng mục bút toán (có lưu).
Trường này là bắt buộc trên màn hình.
Xem mục Ghi nhận thanh toán.

#### Hạng mục bút toán: Ai có quyền thực hiện các thao tác xác thực và hoàn tác?
Cách hỏi khác: Ai được thực hiện Validate và Revert reconciliation?; Quyền thực hiện xác thực là gì?
Mọi người dùng đều có quyền thực hiện các thao tác này.
Hệ thống yêu cầu xác nhận khi thực hiện Revert reconciliation.
Xem mục Xác thực và hoàn tác.

#### Hạng mục bút toán: Hệ thống tự động tạo dữ liệu gì khi thực hiện đối chiếu?
Cách hỏi khác: Đối chiếu tạo ra cái gì?; Các chứng từ liên quan khi đối chiếu?
Hệ thống tự động tạo Đối chiếu toàn bộ và Đối chiếu một phần khi thực hiện các hành động đối chiếu.
Hệ thống tạo Đối chiếu một phần khi thực hiện các hành động đối chiếu một phần.
Hệ thống tạo bút toán hoặc hóa đơn khi phát sinh chênh lệch tỷ giá.
Xem mục Liên kết phân hệ khác.

#### Hạng mục bút toán: Các trường nào không cho phép sửa tay?
Cách hỏi khác: Trường nào không sửa được?; Danh sách trường không sửa tay?
Các trường bao gồm: Bút toán, Công ty, Tiền tệ của công ty, Mẫu đối chiếu, Số tiền cơ sở, Khớp, Khoản nợ đã khớp, Khoản có đã khớp, Dòng hóa đơn liên công ty, Số lượng còn lại, Số lượng bên nợ, Số lượng bên có, Secondary UOM, Job Cost Lines, Tài sản, Tên TK.
Các trường này được thiết lập ở trạng thái Không sửa tay.
Xem mục Sửa và xóa theo trạng thái.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn Invoicing ‣ Review ‣ Control ‣ Journal Items để quản lý các bút toán.

Các danh mục cần khai báo trước bao gồm:
*   Bút toán
*   Sổ nhật ký
*   Công ty
*   Tiền tệ của công ty
*   Tài khoản
*   Tiền tệ
*   Đối tác
*   Mẫu đối chiếu
*   Dòng sao kê khởi tạo
*   Thuế khởi tạo
*   Khớp
*   Tài khoản gốc
*   Sản phẩm
*   Đơn vị tính
*   Bảng phân bổ
*   Dòng đơn mua hàng
*   Đơn mua
*   Đảo ngược của
*   Dòng hóa đơn liên công ty
*   Đối ứng thanh toán
*   Dịch chuyển kho
*   Giao nhận
*   Job Cost Center
*   Job Cost Line
*   Dòng nguồn của Mô hình kết chuyển tài khoản tự động

Cách cấp số chứng từ: không có.

## Quy trình

Chứng từ này không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Xem danh sách các bút toán và chọn các bút toán cần xử lý.
2. Thực hiện Reconcile Selected để khớp các bút toán.
3. Thực hiện Register Payment để đăng ký thanh toán.
4. Thực hiện Validate để xác thực dữ liệu theo điều kiện trên màn hình.
5. Thực hiện Set as Checked khi bút toán không còn ở trạng thái Chờ kiểm tra.
6. Thực hiện To Check khi bút toán đang ở trạng thái Chờ kiểm tra.
7. Thực hiện Revert reconciliation để hoàn tác việc khớp bút toán khi hệ thống yêu cầu xác nhận.
8. Thực hiện View Transfers để xem các bút toán không có Kết chuyển tới Phân bổ và không Kết chuyển từ Phân bổ.
9. Thực hiện -> View partially reconciled entries khi bút toán có Khoản nợ đã khớp và không Khoản có đã khớp.
10. Thực hiện **View Full Paid Reference** [Code].

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| - | - | **Reconcile Selected** | - | luôn |
| - | - | **Register Payment** | luôn | luôn |
| - | - | **Validate** | luôn | theo điều kiện trên màn hình |
| - | - | **To Check** | luôn | Chờ kiểm tra |
| - | - | **Set as Checked** | luôn | không Chờ kiểm tra |
| - | - | **Revert reconciliation** | luôn | theo điều kiện trên màn hình |
| - | - | **View Transfers** | luôn | không Kết chuyển tới Phân bổ và không Kết chuyển từ Phân bổ |
| - | - | **-> View partially reconciled entries** | luôn | Khớp hoặc không Khoản nợ đã khớp và không Khoản có đã khớp |
| - | - | **View Full Paid Reference** | luôn | luôn |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Khớp bút toán
1. Chọn các bút toán cần xử lý.
2. Nhấn Reconcile Selected.
3. Hệ thống thực hiện khớp các bút toán đã chọn.

### Xem các bút toán đã khớp một phần
1. Chọn bút toán có trạng thái Khớp hoặc không Khoản nợ đã khớp và không Khoản có đã khớp.
2. Nhấn -> View partially reconciled entries.
3. Hệ thống hiển thị danh sách các bút toán liên quan.

### Xem các bút toán kết chuyển
1. Chọn bút toán có trạng thái không Kết chuyển tới Phân bổ và không Kết chuyển từ Phân bổ.
2. Nhấn View Transfers.
3. Hệ thống hiển thị thông tin kết chuyển.

### Đăng ký thanh toán
1. Nhấn Register Payment.
2. Hệ thống thực hiện quy trình đăng ký thanh toán cho bút toán.

### Kiểm tra và xác nhận
1. Chọn bút toán có trạng thái Chờ kiểm tra.
2. Nhấn To Check.
3. Nhấn Set as Checked để chuyển trạng thái bút toán sang đã kiểm tra.

### Xác thực và hoàn tác
1. Nhấn Validate theo điều kiện hiển thị trên màn hình.
2. Nhấn Revert reconciliation để hoàn tác việc khớp bút toán. Hệ thống yêu cầu xác nhận: Are you sure that the move should be unreconciled?

### Chỉnh sửa và xem chi tiết
1. Nhấn edit để thay đổi thông tin bút toán.
2. Nhấn View để xem chi tiết nội dung bút toán.
3. Nhấn Full Paid để thực hiện thao tác liên quan đến thanh toán đầy đủ.

## Kịch bản minh họa

Mức tin cậy: [Code]

### Khớp và xử lý chênh lệch tỷ giá
Kịch bản này mô tả việc xử lý một Hạng mục bút toán phát sinh chênh lệch tỷ giá khi thực hiện đối chiếu.

1. Người dùng chọn các bút toán cần xử lý và nhấn Reconcile Selected.
2. Hệ thống tạo bút toán hoặc hóa đơn khi phát sinh chênh lệch tỷ giá.
3. Hệ thống tạo Đối chiếu toàn bộ hoặc Đối chiếu một phần tùy thuộc vào hành động đối chiếu của người dùng.
4. Người dùng nhấn Register Payment để đăng ký thanh toán.
5. Người dùng nhấn Validate để xác thực dữ liệu theo điều kiện trên màn hình.
6. Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình tương ứng.

Số liệu minh họa:
- Số tiền chênh lệch tỷ giá: 100.000 VNĐ (số liệu minh họa).
- Hệ thống tự động tạo bút toán hoặc hóa đơn cho khoản chênh lệch này.
- Bút toán Nợ/Có được ghi nhận theo cấu hình của loại khoản vay hoặc loại tài khoản tương ứng.

### Hoàn tác đối chiếu và xử lý khoản thanh toán
Kịch bản này mô tả việc hủy bỏ các bút toán đã đối chiếu và xử lý phân bổ trung tâm chi phí.

1. Người dùng nhấn nút Revert reconciliation trên Hạng mục bút toán.
2. Hệ thống thực hiện hủy bỏ các bút toán đã được đối chiếu.
3. Hệ thống kiểm tra các dòng có liên quan đến khoản tạm ứng của nhân viên hoặc phiếu chi chi phí khi loại quy trình là nhà cung cấp.
4. Nếu khoản thanh toán có phân bổ trung tâm chi phí, hệ thống cập nhật phân bổ trung tâm chi phí của khoản thanh toán vào các dòng của chứng từ liên quan.
5. Hệ thống ghi nhận bút toán Nợ/Có dựa trên các trường cấu hình tương ứng.

Số liệu minh họa:
- Khoản thanh toán có phân bổ trung tâm chi phí: 500.000 VNĐ (số liệu minh họa).
- Hệ thống tự động cập nhật phân bổ trung tâm chi phí vào các dòng liên quan sau khi thực hiện hoàn tác.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (149 trường); 29 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Bút toán | Journal Entry | Liên kết với bút toán gốc. | Chuẩn Odoo |
| Sổ nhật ký | Journal Id | Chọn sổ nhật ký để ghi nhận. | Chuẩn Odoo |
| Công ty | Company Id | Xác định công ty thực hiện giao dịch. | Chuẩn Odoo |
| Tiền tệ của công ty | Company Currency | Đơn vị tiền tệ của công ty. | Chuẩn Odoo |
| Số | Number | Số định danh cho bút toán. | Chuẩn Odoo |
| Trạng thái | Parent State | Trạng thái hiện tại của bút toán. | Chuẩn bị ghi đè |
| Ngày | Date | Ngày thực hiện giao dịch. | Chuẩn Odoo |
| Ngày hóa đơn | Invoice Date | Ngày phát hành hóa đơn. | Chuẩn bị ghi đè |
| Tham chiếu | Ref | Số tham chiếu cho giao dịch. | Chuẩn bị ghi đè |
| Kế toán Storno | Storno Accounting | Utility field to express whether the journal item is subject to storno accounting | Chuẩn bị ghi đè |
| Số thứ tự | Sequence | Số thứ tự của dòng bút toán. | Chuẩn Odoo |
| Loại | Move Type | Phân loại loại bút toán. | Chuẩn bị ghi đè |
| Tài khoản | Account | Chọn tài khoản kế toán. | Chuẩn Odoo |
| Diễn giải | Label | Diễn giải nội dung giao dịch. | Chuẩn bị ghi đè |
| Nợ | Debit | Số tiền ghi nợ. | Chuẩn Odoo |
| Có | Credit | Số tiền ghi có. | Chuẩn Odoo |
| Số dư | Balance | Số dư của dòng bút toán. | Chuẩn Odoo |
| Số dư tích lũy | Cumulated Balance | Số dư tích lũy theo điều kiện lọc. | Chuẩn Odoo |
| Số tiền theo loại tiền tệ | Amount in Currency | Số tiền quy đổi theo loại tiền tệ. | Chuẩn Odoo |
| Tiền tệ | Currency | Chọn loại tiền tệ của giao dịch. | Chuẩn Odoo |
| Cùng loại tiền tệ | Is Same Currency | Xác định có cùng loại tiền tệ không. | Chuẩn Odoo |
| Đối tác | Partner | Chọn đối tác liên quan. | Chuẩn Odoo |
| Mẫu đối chiếu | Reconciliation Model | Mẫu đối chiếu cho hóa đơn và thanh toán. | Chuẩn Odoo |
| Dòng sao kê khởi tạo | Originator Statement Line | Dòng sao kê tạo ra bút toán này. | Chuẩn Odoo |
| Thuế | Taxes | Các loại thuế áp dụng. | Chuẩn Odoo |
| Thuế khởi tạo | Originator Tax | Dòng thuế khởi tạo cho bút toán. | Chuẩn Odoo |
| Số tiền cơ sở | Base Amount | Số tiền làm cơ sở tính thuế. | Chuẩn Odoo |
| Thẻ | Tags | Các thẻ gắn với dòng bút toán. | Chuẩn Odoo |
| Đảo thẻ | Invert Tags | Xác định việc đảo ngược thẻ. | Chuẩn Odoo |
| Số tiền còn lại | Residual Amount | Số tiền còn lại chưa xử lý. | Chuẩn Odoo |
| Số tiền còn lại theo loại tiền tệ | Residual Amount in Currency | Số tiền còn lại theo loại tiền tệ. | Chuẩn Odoo |
| Đã đối chiếu | Reconciled | Xác định dòng đã được đối chiếu. | Chuẩn Odoo |
| Khớp | Matching | Liên kết với đối chiếu toàn bộ. | Chuẩn Odoo |
| Khoản nợ đã khớp | Matched Debits | Danh sách các khoản nợ đã khớp. | Chuẩn Odoo |
| Khoản có đã khớp | Matched Credits | Danh sách các khoản có đã khớp. | Chuẩn Odoo |
| # khớp | Matching # | Số định danh cho việc khớp nối. | Chuẩn Odoo |
| Hạch toán cấn trừ | Account Reconcile | Xác định hạch toán cấn trừ. | Chuẩn bị ghi đè |
| Nhóm nội bộ | Internal Type | Phân loại nhóm nội bộ. | Chuẩn bị ghi đè |
| Tài khoản gốc | Account Root | Liên kết với tài khoản gốc. | Chuẩn Odoo |
| Loại hiển thị | Display Type | Định dạng hiển thị của dòng bút toán. | Chuẩn Odoo |
| Sản phẩm | Product | Chọn sản phẩm cho dòng này. | Chuẩn Odoo |
| Đơn vị tính | Unit of Measure | Chọn đơn vị tính cho sản phẩm. | Chuẩn Odoo |
| Số lượng | Quantity | Nhập số lượng sản phẩm. | Chuẩn Odoo |
| Ngày đến hạn | Due Date | Nhập ngày đến hạn thanh toán. | Chuẩn Odoo |
| Đơn giá | Unit Price | Nhập đơn giá sản phẩm. | Chuẩn Odoo |
| Thành tiền trước thuế | Subtotal | Tính toán thành tiền trước thuế. | Chuẩn bị ghi đè |
| Tổng | Total | Tính toán tổng tiền. | Chuẩn bị ghi đè |
| Dòng phân tích | Analytic lines | Chọn các dòng phân tích chi phí. | Chuẩn Odoo |
| Phân bổ phân tích | Analytic Distribution | Phân bổ tỷ lệ phân tích. | Chuẩn Odoo |
| Ngày chiết khấu | Discount Date | Nhập ngày hưởng chiết khấu. | Chuẩn Odoo |
| Số tiền chiết khấu theo loại tiền tệ | Discount amount in Currency | Nhập số tiền chiết khấu. | Chuẩn Odoo |
| Ngày thanh toán | Payment Date | Nhập ngày thanh toán thực tế. | Chuẩn Odoo |
| Không follow-up | No Follow-up | Đánh dấu dòng này không cần theo dõi. | Chuẩn Odoo |
| Bảng phân bổ | Spread Board | Chọn bảng phân bổ tài khoản. | Tùy chỉnh Xboss |
| Spread Check | Spread Check | - | Tùy chỉnh Xboss |
| Dòng đơn mua hàng | Purchase Order Line | Chọn dòng chi tiết mua hàng. | Chuẩn Odoo |
| Đơn mua | Purchase Order | Chọn đơn mua hàng. | Chuẩn bị ghi đè |
| Đính kèm của bút toán | Move Attachment Ids | Đính kèm tài liệu liên quan. | Tùy chỉnh Xboss |
| Phát sinh KT | Reversed Move Line Ids | - | Tùy chỉnh Xboss |
| Đảo ngược của | Reversal of | Chọn dòng bút toán đảo ngược. | Tùy chỉnh Xboss |
| Kết chuyển tới Phân bổ | Transfer to Allocations | Chọn các dòng kết chuyển tới. | Tùy chỉnh Xboss |
| Số tiền đã kết chuyển | Transferred Amount | Số tiền đã kết chuyển. | Tùy chỉnh Xboss |
| Số tiền nguyên tệ kết chuyển | Transferred Amount Currency | Số tiền nguyên tệ đã kết chuyển. | Tùy chỉnh Xboss |
| Phần trăm kết chuyển | Transferred Percentage | Tỷ lệ phần trăm đã kết chuyển. | Tùy chỉnh Xboss |
| Số tiền kết chuyển | To Transfer Amount | Nhập số tiền cần kết chuyển. | Tùy chỉnh Xboss |
| Số tiền Nguyên tệ kết chuyển | To Transfer Amount Currency | Nhập số tiền nguyên tệ cần kết chuyển. | Tùy chỉnh Xboss |
| Tỷ lệ kết chuyển | To Transfer Percentage | Nhập tỷ lệ phần trăm cần kết chuyển. | Tùy chỉnh Xboss |
| Kết chuyển sang | Transferred To | Chọn các dòng đã kết chuyển sang. | Tùy chỉnh Xboss |
| Kết chuyển từ Phân bổ | Transfer From Allocations | Chọn các dòng kết chuyển từ. | Tùy chỉnh Xboss |
| Kết chuyển Từ | Transferred From | Chọn các dòng đã kết chuyển từ. | Tùy chỉnh Xboss |
| Chờ kiểm tra | To Check | Đánh dấu dòng chờ kiểm tra. | Tùy chỉnh Xboss |
| Thuê bao từ | Subscription From | Nhập ngày bắt đầu thuê bao. | Tùy chỉnh Xboss |
| Thuê bao đến | Subscription To | Nhập ngày kết thúc thuê bao. | Tùy chỉnh Xboss |
| Số giờ thuê bao | Subscription Hours | Nhập số giờ thuê bao. | Tùy chỉnh Xboss |
| Dòng hóa đơn liên công ty | Inter-Company Invoice Line | Chọn dòng hóa đơn liên công ty. | Tùy chỉnh Xboss |
| Nhóm | Group | - | Tùy chỉnh Xboss |
| Đã đối ứng | Countered | Chọn trạng thái đối ứng. | Tùy chỉnh Xboss |
| Phát sinh đã đối ứng | Countered Journal Items | Chọn các dòng đã đối ứng. | Tùy chỉnh Xboss |
| Tài khoản đối ứng | Countered Accounts | Chọn các tài khoản đối ứng. | Tùy chỉnh Xboss |
| Trường chỉ xem | Field Readonly | - | Tùy chỉnh Xboss |
| Ngày chứng từ | Doc. Date | Ghi nhận ngày phát sinh chứng từ. | Tùy chỉnh Xboss |
| Là dòng thuế giảm trừ | Is Tax Deduct | Xác định dòng thuế được giảm trừ. | Tùy chỉnh Xboss |
| Là dòng hóa đơn âm | Is Negative Invoice | Xác định dòng hóa đơn âm. | Tùy chỉnh Xboss |
| Là dòng hóa đơn giảm trừ | Is Invoice Deduct | Xác định dòng hóa đơn giảm trừ. | Tùy chỉnh Xboss |
| Là khoản khấu trừ theo điều khoản | Is Term Deduct | Xác định khoản khấu trừ theo điều khoản. | Tùy chỉnh Xboss |
| Là số dư đầu kỳ | Is Initial Balance | Xác định dòng số dư đầu kỳ. | Tùy chỉnh Xboss |
| Là bên nợ | Is Debit | Xác định dòng thuộc bên nợ. | Tùy chỉnh Xboss |
| Số lượng còn lại | Balance Qty | Theo dõi số lượng còn lại. | Tùy chỉnh Xboss |
| Số lượng bên nợ | Debit Qty | Theo dõi số lượng bên nợ. | Tùy chỉnh Xboss |
| Số lượng bên có | Credit Qty | Theo dõi số lượng bên có. | Tùy chỉnh Xboss |
| Là khoản cấn trừ thanh toán | Is Payment Write Off | Xác định khoản cấn trừ thanh toán. | Tùy chỉnh Xboss |
| Đối ứng thanh toán | Payment Counterpart | Liên kết với đối ứng thanh toán. | Tùy chỉnh Xboss |
| Ký hiệu hóa đơn | Serial Number | Ghi nhận ký hiệu hóa đơn. | Tùy chỉnh Xboss |
| Đối ứng có | Credit Counterparts | Liên kết các dòng đối ứng có. | Tùy chỉnh Xboss |
| Đối ứng nợ | Debit Counterparts | Liên kết các dòng đối ứng nợ. | Tùy chỉnh Xboss |
| Liên kết đối ứng | Counterparts | Liên kết các dòng đối ứng. | Tùy chỉnh Xboss |
| Giá trị đối ứng | Countered Amount | Theo dõi giá trị đã đối ứng. | Tùy chỉnh Xboss |
| Giá trị đối ứng nguyên tệ | Countered Amount Currency | Theo dõi giá trị đối ứng nguyên tệ. | Tùy chỉnh Xboss |
| Tình trạng đối ứng | Countered Status | Theo dõi tình trạng đối ứng. | Tùy chỉnh Xboss |
| Dịch chuyển kho | Stock Move | Liên kết với dịch chuyển kho. | Tùy chỉnh Xboss |
| Giao nhận | Stock Picking | Liên kết với giao nhận. | Tùy chỉnh Xboss |
| TK lưỡng tính | Is Flexible Account | Xác định tài khoản lưỡng tính. | Tùy chỉnh Xboss |
| Job Cost Center | Job Cost Center | Liên kết với trung tâm chi phí dự toán. | Tùy chỉnh Xboss |
| Job Cost Line | Job Cost Line | Liên kết với dòng chi phí dự toán. | Tùy chỉnh Xboss |
| Dòng nguồn của Mô hình kết chuyển tài khoản tự động | Automatic Transfer Model Source Line | Xác định dòng nguồn kết chuyển tự động. | Tùy chỉnh Xboss |
| Dòng đích của Mô hình kết chuyển tài khoản tự động | Automatic Transfer Model Destination Line | Xác định dòng đích kết chuyển tự động. | Tùy chỉnh Xboss |
| Dòng thanh toán | Payment Line | Liên kết với dòng thanh toán. | Tùy chỉnh Xboss |
| Loại trừ khỏi báo cáo luật định | Excluded in Legal Reports | Loại trừ khỏi báo cáo luật định. | Tùy chỉnh Xboss |
| Chi tiết lãi suất khoản vay | Loan Borrow Interest Line | Liên kết với chi tiết lãi suất khoản vay. | Tùy chỉnh Xboss |
| Chi tiết dòng lãi cho vay | Loan Lend Interest Line | Liên kết với chi tiết dòng lãi cho vay. | Tùy chỉnh Xboss |
| Product Manufacturer Ids | Product Manufacturer Ids | Liên kết với các nhà sản xuất sản phẩm. | Tùy chỉnh Xboss |
| Manufacturer | Manufacturer | Liên kết với nhà sản xuất sản phẩm. | Tùy chỉnh Xboss |
| Blanket Order Line | Blanket Order Line | Liên kết với dòng yêu cầu mua hàng. | Tùy chỉnh Xboss |
| Secondary Qty | Secondary Qty | Theo dõi số lượng phụ. | Tùy chỉnh Xboss |
| Secondary UOM | Secondary UOM | Liên kết với đơn vị tính phụ. | Tùy chỉnh Xboss |
| Use Secondary Unit | Use Secondary Unit | Xác định việc sử dụng đơn vị tính phụ. | Tùy chỉnh Xboss |
| Job Cost Lines | Job Cost Lines | Liên kết với các dòng chi phí dự toán. | Tùy chỉnh Xboss |
| Nhóm tài sản | Asset Category | Liên kết với nhóm tài sản. | Tùy chỉnh Xboss |
| Asset Start Date | Asset Start Date | Ghi nhận ngày bắt đầu tài sản. | Tùy chỉnh Xboss |
| Asset End Date | Asset End Date | - | Tùy chỉnh Xboss |
| Monthly Recurring Revenue | Monthly Recurring Revenue | Doanh thu định kỳ hàng tháng của tài sản. | Tùy chỉnh Xboss |
| Tài sản | Asset | Chọn tài sản liên quan. | Tùy chỉnh Xboss |
| Account Assets | Account Assets | Chọn danh sách tài sản. | Tùy chỉnh Xboss |
| Thu hộ / chi hộ | On-behalf Payment Distributions | Xác định các khoản thu hộ hoặc chi hộ. | Tùy chỉnh Xboss |
| Mã khế ước | Disbursement Code | Mã định danh cho khế ước. | Tùy chỉnh Xboss |
| Quy tắc tính lương | Salary Rule | Quy tắc tính lương tạo ra bút toán này. | Tùy chỉnh Xboss |
| Phí về kho cho đơn mua | Landed Cost for POs | Phí về kho cho đơn mua hàng. | Tùy chỉnh Xboss |
| Phí về kho cho phiếu kho | Landed Cost for Pickings | Phí về kho cho phiếu kho. | Tùy chỉnh Xboss |
| Phí về kho cho phiếu nhập kho hoàn thành | Landed Cost for Done Pickings | Phí về kho cho phiếu nhập kho hoàn thành. | Tùy chỉnh Xboss |
| Tên TK | Account Name | Tên tài khoản. | Tùy chỉnh Xboss |
| Job Cost Center | Job Cost Center | Trung tâm chi phí cho công việc của khách hàng. | Tùy chỉnh Xboss |
| Job Cost Line | Job Cost Line | Dòng chi phí cho công việc của khách hàng. | Tùy chỉnh Xboss |
| Dự án | Project | Dự án để đối soát. | Tùy chỉnh Xboss |
| Tên dự án | Project Name | Tên dự án để đối soát. | Tùy chỉnh Xboss |
| Dòng IPC | IPC Line | Danh sách các dòng IPC. | Tùy chỉnh Xboss |
| Chi tiết chi phí | Expenses | Chi tiết các khoản chi phí. | Tùy chỉnh Xboss |
| Yêu cầu thanh toán chi phí | APR Expenses | Các yêu cầu thanh toán chi phí. | Tùy chỉnh Xboss |
| Diễn giải thuế | Tax Description | Diễn giải cho phần thuế. | Tùy chỉnh Xboss |
| Chi tiết tạm ứng | Expense Advance Lines | Chi tiết các khoản tạm ứng. | Tùy chỉnh Xboss |
| Allocation Lines | Allocation Lines | Các dòng phân bổ thanh toán. | Tùy chỉnh Xboss |
| CDI Acceptance Source Line | CDI Acceptance Source Line | Dòng nguồn chấp nhận CDI. | Tùy chỉnh Xboss |
| Lot/Serial Number | Lot/Serial Number | Số lô hoặc số sê-ri. | Tùy chỉnh Xboss |
| Là hợp đồng liên danh | Is Joint Venture Agreement | Xác định xem có hợp đồng liên danh hay không. | Tùy chỉnh Xboss |
| Hóa đơn Điều chỉnh giảm | E-Invoice Credit Note Option | Chọn loại hóa đơn điều chỉnh giảm. | Tùy chỉnh Xboss |
| Anglo Saxon Cost | Anglo Saxon Cost | - | Tùy chỉnh Xboss |
| Is Already Out | Is Already Out | - | Tùy chỉnh Xboss |
| Warehouse | Warehouse | Kho lưu trữ hàng hóa. | Tùy chỉnh Xboss |
| Group Tax | Group Tax | Nhóm tài khoản quản trị. | Tùy chỉnh Xboss |
| S-Invoice Item Note | S-Invoice Item Note | Ghi chú cho từng mặt hàng trên hóa đơn. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Bút toán | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Sổ nhật ký | Tự lấy | lấy từ Bút toán | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Công ty | Tự lấy | lấy từ Bút toán | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tiền tệ của công ty | Tự lấy | lấy từ Bút toán | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số | Tự lấy | lấy từ Bút toán | - | Luôn sửa được |
| Trạng thái | Tự lấy | lấy từ Bút toán | - | Luôn sửa được |
| Ngày | Tự lấy | lấy từ Bút toán | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Ngày hóa đơn | Tự tính | tự tính từ Dòng thanh toán, Chi phí, Chi phí (có lưu) | - | Luôn sửa được |
| Tham chiếu | Tự tính | tự tính từ Dòng thanh toán, Chi phí, Chi phí (có lưu) | - | Luôn sửa được |
| Kế toán Storno | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Số thứ tự | Tự tính | tự tính từ Loại hiển thị (có lưu) | - | Luôn sửa được |
| Loại | Tự lấy | lấy từ Bút toán | - | Luôn sửa được |
| Tài khoản | Tự tính | tự điền lúc tạo mới; tự tính từ Nhóm tài sản (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Diễn giải | Tự tính | tự tính từ Sản phẩm (có lưu) | - | Luôn sửa được |
| Nợ | Tự tính | điền khi đổi Có; tự tính từ Số dư (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Có | Tự tính | điền khi đổi Nợ; tự tính từ Số dư (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Số dư | Tự tính | điền khi đổi Số tiền theo loại tiền tệ, Tiền tệ; điền khi đổi Nợ; điền khi đổi Có; tự tính từ Bút toán (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Số dư tích lũy | Tự tính | tự tính từ Order cumulated balance, Domain cumulated balance | - | Luôn sửa được |
| Số tiền theo loại tiền tệ | Tự tính | tự tính từ Tỷ giá, Số dư (có lưu) | - | Khóa khi Loại hiển thị khác Thuế hoặc Trạng thái khác draft hoặc luôn khóa trên một số màn hình |
| Tiền tệ | Tự tính | tự tính (có lưu) | Luôn bắt buộc | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Cùng loại tiền tệ | Tự tính | tự tính từ Tiền tệ, Tiền tệ của công ty | - | Luôn sửa được |
| Đối tác | Tự tính | mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Manual account id, Manual partner id, Manual name; tự tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc Loại khác entry |
| Mẫu đối chiếu | Hệ thống điền | - | - | Không sửa tay |
| Dòng sao kê khởi tạo | Tự lấy | lấy từ Bút toán | - | Luôn sửa được |
| Thuế | Tự tính | tự điền lúc tạo mới; tự tính từ Sản phẩm, Đơn vị tính (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Thuế khởi tạo | Tự lấy | lấy từ Dòng phân bổ thuế khởi tạo | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Số tiền cơ sở | Hệ thống điền | - | - | Không sửa tay |
| Thẻ | Người dùng nhập | - | - | Luôn sửa được |
| Đảo thẻ | Tự tính | tự tính từ Thuế, Dòng phân bổ thuế khởi tạo, Nợ, Có (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Số tiền còn lại | Tự tính | tự tính từ Nợ, Có, Số tiền theo loại tiền tệ, Tài khoản (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Số tiền còn lại theo loại tiền tệ | Tự tính | tự tính từ Nợ, Có, Số tiền theo loại tiền tệ, Tài khoản (có lưu) | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Đã đối chiếu | Tự tính | tự tính từ Nợ, Có, Số tiền theo loại tiền tệ, Tài khoản (có lưu) | - | Luôn sửa được |
| Khớp | Hệ thống điền | - | - | Không sửa tay |
| Khoản nợ đã khớp | Hệ thống điền | - | - | Không sửa tay |
| Khoản có đã khớp | Hệ thống điền | - | - | Không sửa tay |
| # khớp | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Hạch toán cấn trừ | Tự lấy | lấy từ Tài khoản | - | Luôn sửa được |
| Nhóm nội bộ | Tự lấy | lấy từ Tài khoản | - | Luôn sửa được |
| Tài khoản gốc | Tự lấy | lấy từ Tài khoản | - | Luôn sửa được |
| Loại hiển thị | Tự tính | tự tính từ Bút toán (có lưu) | Luôn bắt buộc | Luôn sửa được |
| Sản phẩm | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Đơn vị tính | Tự tính | tự tính từ Sản phẩm (có lưu) | - | Luôn sửa được |
| Số lượng | Tự tính | điền khi đổi Secondary Qty; tự tính từ Loại hiển thị (có lưu) | - | Khóa khi luôn khóa trên một số màn hình |
| Ngày đến hạn | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Đơn giá | Tự tính | tự điền lúc tạo mới; tự tính từ Sản phẩm, Đơn vị tính, Số lượng (có lưu) | - | Luôn sửa được |
| Thành tiền trước thuế | Tự tính | tự tính từ Số lượng, Chiết khấu (%), Đơn giá, Thuế (có lưu) | - | Luôn sửa được |
| Tổng | Tự tính | tự tính từ Số lượng, Chiết khấu (%), Đơn giá, Thuế (có lưu) | - | Luôn sửa được |
| Dòng phân tích | Người dùng nhập | - | - | Luôn sửa được |
| Phân bổ phân tích | Người dùng nhập | điền khi đổi Sản phẩm | - | Khóa khi luôn khóa trên một số màn hình |
| Ngày chiết khấu | Người dùng nhập | - | - | Luôn sửa được |
| Số tiền chiết khấu theo loại tiền tệ | Người dùng nhập | - | - | Luôn sửa được |
| Ngày thanh toán | Tự tính | tự tính từ Ngày chiết khấu, Ngày đến hạn | - | Khóa khi luôn khóa trên một số màn hình |
| Không follow-up | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Bảng phân bổ | Người dùng nhập | - | - | Luôn sửa được |
| Spread Check | Tự tính | tự tính từ Bảng phân bổ | - | Luôn sửa được |
| Dòng đơn mua hàng | Người dùng nhập | - | - | Luôn sửa được |
| Đơn mua | Tự lấy | lấy từ Dòng đơn mua hàng | - | Không sửa tay (tự tính hoặc tự lấy) |
| Đính kèm của bút toán | Tự tính | tự tính từ Bút toán, Thanh toán khởi tạo | - | Luôn sửa được |
| Phát sinh KT | Tự lấy | lấy từ Bút toán | - | Luôn sửa được |
| Đảo ngược của | Người dùng nhập | - | - | Luôn sửa được |
| Kết chuyển tới Phân bổ | Hệ thống điền | - | - | Không sửa tay |
| Số tiền đã kết chuyển | Tự tính | tự tính | - | Luôn sửa được |
| Số tiền nguyên tệ kết chuyển | Tự tính | tự tính | - | Luôn sửa được |
| Phần trăm kết chuyển | Tự tính | tự tính từ Số tiền đã kết chuyển, Số dư | - | Luôn sửa được |
| Số tiền kết chuyển | Tự tính | tự tính | - | Luôn sửa được |
| Số tiền Nguyên tệ kết chuyển | Tự tính | tự tính | - | Luôn sửa được |
| Tỷ lệ kết chuyển | Tự tính | tự tính từ Số tiền đã kết chuyển, Số dư | - | Luôn sửa được |
| Kết chuyển sang | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Kết chuyển từ Phân bổ | Hệ thống điền | - | - | Không sửa tay |
| Kết chuyển Từ | Người dùng nhập | - | - | Luôn sửa được |
| Chờ kiểm tra | Tự lấy | lấy từ Bút toán | - | Luôn sửa được |
| Thuê bao từ | Người dùng nhập | - | - | Luôn sửa được |
| Thuê bao đến | Người dùng nhập | - | - | Luôn sửa được |
| Số giờ thuê bao | Tự tính | tự tính từ Thuê bao từ, Thuê bao đến | - | Luôn sửa được |
| Dòng hóa đơn liên công ty | Hệ thống điền | - | - | Không sửa tay |
| Nhóm | Người dùng nhập | mặc định 0 | - | Luôn sửa được |
| Đã đối ứng | Tự tính | tự tính từ Phát sinh đã đối ứng (có lưu) | - | Luôn sửa được |
| Phát sinh đã đối ứng | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Tài khoản đối ứng | Tự tính | tự tính từ Phát sinh đã đối ứng (có lưu) | - | Luôn sửa được |
| Trường chỉ xem | Tự tính | tự tính | - | Luôn sửa được |
| Ngày chứng từ | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Là dòng thuế giảm trừ | Người dùng nhập | - | - | Luôn sửa được |
| Là dòng hóa đơn âm | Tự tính | tự tính từ Loại hiển thị, Tổng (có lưu) | - | Luôn sửa được |
| Là dòng hóa đơn giảm trừ | Người dùng nhập | - | - | Luôn sửa được |
| Là khoản khấu trừ theo điều khoản | Người dùng nhập | - | - | Luôn sửa được |
| Là số dư đầu kỳ | Tự lấy | lấy từ Bút toán | - | Luôn sửa được |
| Là bên nợ | Tự tính | tự tính từ Nợ (có lưu) | - | Luôn sửa được |
| Số lượng còn lại | Tự tính | tự tính từ Số dư, Số lượng (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số lượng bên nợ | Tự tính | tự tính từ Số dư, Số lượng (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Số lượng bên có | Tự tính | tự tính từ Số dư, Số lượng (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Là khoản cấn trừ thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| Đối ứng thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| Ký hiệu hóa đơn | Tự tính | tự tính từ Dòng thanh toán, Chi phí (có lưu) | - | Luôn sửa được |
| Đối ứng có | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Đối ứng nợ | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình |
| Liên kết đối ứng | Tự tính | tự tính từ Đối ứng nợ, Đối ứng có | - | Luôn sửa được |
| Giá trị đối ứng | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Giá trị đối ứng nguyên tệ | Tự tính | tự tính từ Số tiền theo loại tiền tệ (có lưu) | - | Luôn sửa được |
| Tình trạng đối ứng | Tự tính | mặc định Chưa đối ứng; tự tính từ Số dư, Giá trị đối ứng, Tiền tệ của công ty, Loại hiển thị (có lưu) | - | Luôn sửa được |
| Dịch chuyển kho | Tự lấy | lấy từ Bút toán | - | Luôn sửa được |
| Giao nhận | Tự lấy | lấy từ Dịch chuyển kho | - | Luôn sửa được |
| TK lưỡng tính | Tự lấy | lấy từ Tài khoản | - | Luôn sửa được |
| Job Cost Center | Người dùng nhập | - | - | Luôn sửa được |
| Job Cost Line | Người dùng nhập | - | - | Luôn sửa được |
| Dòng nguồn của Mô hình kết chuyển tài khoản tự động | Người dùng nhập | - | - | Luôn sửa được |
| Dòng đích của Mô hình kết chuyển tài khoản tự động | Người dùng nhập | - | - | Luôn sửa được |
| Dòng thanh toán | Người dùng nhập | - | - | Luôn sửa được |
| Loại trừ khỏi báo cáo luật định | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Chi tiết lãi suất khoản vay | Người dùng nhập | - | - | Luôn sửa được |
| Chi tiết dòng lãi cho vay | Người dùng nhập | - | - | Luôn sửa được |
| Product Manufacturer Ids | Tự lấy | lấy từ Sản phẩm | - | Luôn sửa được |
| Manufacturer | Người dùng nhập | - | - | Luôn sửa được |
| Blanket Order Line | Người dùng nhập | - | - | Luôn sửa được |
| Secondary Qty | Tự tính | tự tính từ Secondary UOM, Đơn vị tính, Số lượng, Sản phẩm (có lưu) | - | Luôn sửa được |
| Secondary UOM | Hệ thống điền | - | - | Không sửa tay |
| Use Secondary Unit | Tự lấy | lấy từ Sản phẩm | - | Luôn sửa được |
| Job Cost Lines | Hệ thống điền | - | - | Không sửa tay |
| Nhóm tài sản | Tự tính | tự tính từ Sản phẩm (có lưu) | - | Luôn sửa được |
| Asset Start Date | Tự tính | tự tính từ Nhóm tài sản (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Asset End Date | Tự tính | tự tính từ Nhóm tài sản (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Monthly Recurring Revenue | Tự tính | tự tính từ Nhóm tài sản (có lưu) | - | Không sửa tay (tự tính hoặc tự lấy) |
| Tài sản | Hệ thống điền | - | - | Không sửa tay |
| Account Assets | Người dùng nhập | - | - | Luôn sửa được |
| Thu hộ / chi hộ | Người dùng nhập | - | - | Luôn sửa được |
| Mã khế ước | Tự tính | tự tính từ Dòng thanh toán (có lưu) | - | Luôn sửa được |
| Quy tắc tính lương | Người dùng nhập | - | - | Luôn sửa được |
| Phí về kho cho đơn mua | Tự tính | tự tính | - | Luôn sửa được |
| Phí về kho cho phiếu kho | Tự tính | tự tính | - | Luôn sửa được |
| Phí về kho cho phiếu nhập kho hoàn thành | Tự tính | tự tính | - | Luôn sửa được |
| Tên TK | Tự lấy | lấy từ Tài khoản | - | Không sửa tay (tự tính hoặc tự lấy) |
| Job Cost Center | Người dùng nhập | - | - | Luôn sửa được |
| Job Cost Line | Người dùng nhập | - | - | Luôn sửa được |
| Dự án | Tự tính | tự tính từ Analytic account id, Phân bổ phân tích | - | Luôn sửa được |
| Tên dự án | Tự tính | tự tính từ Analytic account id, Phân bổ phân tích | - | Luôn sửa được |
| Dòng IPC | Người dùng nhập | - | - | Luôn sửa được |
| Chi tiết chi phí | Người dùng nhập | - | - | Luôn sửa được |
| Yêu cầu thanh toán chi phí | Người dùng nhập | - | - | Luôn sửa được |
| Diễn giải thuế | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Chi tiết tạm ứng | Người dùng nhập | - | - | Luôn sửa được |
| Allocation Lines | Người dùng nhập | - | - | Luôn sửa được |
| CDI Acceptance Source Line | Người dùng nhập | - | - | Luôn sửa được |
| Lot/Serial Number | Người dùng nhập | - | - | Luôn sửa được |
| Là hợp đồng liên danh | Tự lấy | lấy từ Bút toán | - | Luôn sửa được |
| Hóa đơn Điều chỉnh giảm | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Anglo Saxon Cost | Người dùng nhập | mặc định False | - | Luôn sửa được |
| Is Already Out | Người dùng nhập | - | - | Luôn sửa được |
| Warehouse | Người dùng nhập | - | - | Luôn sửa được |
| Group Tax | Người dùng nhập | - | - | Luôn sửa được |
| S-Invoice Item Note | Người dùng nhập | - | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Loại hiển thị:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Sản phẩm | Sản phẩm bán hàng |
| Giá vốn hàng bán | Giá vốn của sản phẩm |
| Thuế | Số tiền thuế |
| Chiết khấu | Nhóm chiết khấu |
| Làm tròn | Số tiền làm tròn |
| Điều khoản thanh toán | Điều khoản thanh toán |
| Phần | Phần của chứng từ |
| Ghi chú | Nội dung ghi chú |
| Chiết khấu thanh toán sớm | Chiết khấu thanh toán sớm |

Giá trị của Spread Check:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Linked | Đã liên kết |
| Unlinked | Chôn chưa liên kết |
| Unavailable | Không thể sử dụng |

Giá trị của Đã đối ứng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Không lấy được đối ứng | - |
| Đối ứng một phần | - |
| Đã đối ứng | - |

Giá trị của Tình trạng đối ứng:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chưa đối ứng | Chưa đối ứng |
| Đối ứng một phần | Đần đối ứng một phần |
| Đối ứng hoàn toàn | Đã đối ứng hoàn toàn |

Giá trị của Hóa đơn Điều chỉnh giảm:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đơn giá | Đơn giá của sản phẩm |
| Số lượng | Số lượng của sản phẩm |

## Giá trị tự động điền

Lúc tạo mới:
- Chiết khấu (%): mặc định 0.0
- Không follow-up: mặc định False
- Nhóm: mặc định 0
- Tình trạng đối ứng: mặc định Chưa đối ứng; tự tính từ Số dư, Giá trị đối ứng, Tiền tệ của công ty, Loại hiển thị (có lưu)
- Anglo Saxon Cost: mặc định False
- Tài khoản: tự điền lúc tạo mới; tự tính từ Nhóm tài sản (có lưu)
- Đơn giá: tự điền lúc tạo mới; tự tính từ Sản phẩm, Đơn vị tính, Số lượng (có lưu)
- Thuế: tự điền lúc tạo mới; tự tính từ Sản phẩm, Đơn vị tính (có lưu)
- Đối tác: mặc định theo màn hình hoặc nút mở chứng từ; điền khi đổi Manual account id, Manual partner id, Manual name; tự tính (có lưu)

Khi chọn hoặc đổi trường trên form:
- Khi đổi Manual account id, Manual partner id, Manual name, Manual amount, Manual analytic distribution, Manual journal id: hệ thống điền Đối tác
- Khi đổi Số tiền theo loại tiền tệ, Tiền tệ: hệ thống điền Số dư
- Khi đổi Nợ: hệ thống điền Số dư, Có
- Khi đổi Có: hệ thống điền Số dư, Nợ
- Khi đổi Sản phẩm: hệ thống điền Là dòng chi phí nhập kho, Phân bổ phân tích
- Khi đổi Secondary Qty: hệ thống điền Số lượng

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Tình trạng đối ứng, Tài khoản, Đơn giá, Thuế, Đối tác, Số dư, Có, Nợ, Số lượng, Ngày hóa đơn, Tham chiếu, Kế toán Storno, Số thứ tự, Diễn giải, Số tiền theo loại tiền tệ, Tiền tệ, Đảo thẻ, Số tiền còn lại, Số tiền còn lại theo loại tiền tệ, Đã đối chiếu, Loại hiển thị, Đơn vị tính, Thành tiền trước thuế, Tổng, Kết chuyển sang, Đã đối ứng, Phát sinh đã đối ứng, Tài khoản đối ứng, Ngày chứng từ, Là dòng hóa đơn âm, Là bên nợ, Số lượng còn lại, Số lượng bên nợ, Số lượng bên có, Ký hiệu hóa đơn, Giá trị đối ứng, Giá trị đối ứng nguyên tệ, Loại trừ khỏi báo cáo luật định, Secondary Qty, Nhóm tài sản, Asset Start Date, Asset End Date, Monthly Recurring Revenue, Mã khế ước, Diễn giải thuế, Hóa đơn Điều chỉnh giảm

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| -> View partially reconciled entries | ẩn khi Khớp hoặc không Khoản nợ đã khớp và không Khoản có đã khớp | - | Chuẩn bị ghi đè | có |
| edit | luôn hiện | - | - | có |
| Register Payment | luôn hiện | - | Chuẩn Odoo | chưa lập |
| Reconcile Selected | luôn hiện | account user | Tùy chỉnh Xboss | có |
| View Transfers | ẩn khi không Kết chuyển tới Phân bổ và không Kết chuyển từ Phân bổ | - | Tùy chỉnh Xboss | có |
| View | luôn hiện | - | Chuẩn Odoo | chưa lập |
| Validate | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| Revert reconciliation | ẩn khi theo điều kiện trên màn hình | - | Chuẩn bị ghi đè | có |
| To Check | ẩn khi Chờ kiểm tra | - | - | có |
| Set as Checked | ẩn khi không Chờ kiểm tra | - | - | có |
| action_manual_reference_full_paid | luôn hiện | - | Tùy chỉnh Xboss | có |

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống loại bỏ trường `tmp_type` nếu có trong dữ liệu đầu vào.
  2. Hệ thống kiểm tra và tính toán trường Số dư dựa trên sự chênh lệch giữa Nợ và Có nếu trường Số dư không được cung cấp.
  3. Hệ thống kiểm tra và định dạng lại trường Số khớp lệnh nếu giá trị không bắt đầu bằng chữ "I" và không có trong ngữ cảnh bỏ qua kiểm tra.
  4. Hệ thống thực hiện tạo mới bản ghi và đồng bộ hóa các dòng hóa đơn (Số tiền theo loại tiền tệ, Số dư, Tỷ giá, Tổng tiền hàng).
  5. Hệ thống thực hiện các logic sau khi tạo:
    - Cập nhật phân bổ kế hoạch phân tích cho các dòng có tổng hợp.
    - Kiểm tra và thực thi các trường bắt buộc trong kế hoạch phân tích động.
    - Kiểm tra ngày khóa thuế và ngày khóa năm tài chính đối với các bản ghi có trạng thái Đã ghi sổ.
    - Cập nhật mô tả lô hàng cho các dòng mua hàng nếu có tên.
    - Cập nhật mô tả dòng hóa đơn cho các dòng bán hàng.
- Dữ liệu tự lấy: không có
- Kết quả: sinh Hạng mục bút toán ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Revert reconciliation
- Kích hoạt: nút Revert reconciliation trên Hạng mục bút toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thực hiện hủy bỏ các bút toán đã được đối chiếu.
  2. Hệ thống kiểm tra các dòng có liên quan đến khoản tạm ứng của nhân viên hoặc phiếu chi chi phí (khi loại quy trình là nhà cung cấp).
  3. Nếu khoản thanh toán có phân bổ trung tâm chi phí, hệ thống cập nhật phân bổ trung tâm chi phí của khoản thanh toán vào các dòng của chứng từ liên quan.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: xóa các bút toán đối chiếu; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút -> View partially reconciled entries trên Khoản nợ đã khớp và không Khoản có đã khớp
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy danh sách các bút toán khớp với các bút toán hiện tại từ danh sách tất cả các dòng đã khớp [Code]
  2. Hệ thống lấy danh sách các bút toán khớp từ danh sách các dòng đã khớp [Code]
  3. Hệ thống tìm các bút toán khác không nằm trong danh sách vừa lấy nhưng có cùng ID khớp với các bút toán hiện tại [Code]
  4. Hệ thống mở giao diện khớp với bộ lọc bao gồm các bút toán khớp và các bút toán có cùng ID khớp [Code]
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở giao diện khớp; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### View Transfers
- Kích hoạt: nút View Transfers trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở cửa sổ hiển thị danh sách các bản ghi có mã định danh nguồn hoặc mã định danh đích trùng với mã định danh của chứng từ hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Validate
- Kích hoạt: nút Validate trên Hạng mục bút toán
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống lấy dữ liệu từ các dòng bút toán trong widget hoặc widget dòng đối chiếu.
  2. Hệ thống kiểm tra các dòng chưa có ID để tạo bút toán bù trừ (writeoff).
  3. Hệ thống tạo bút toán bù trừ cho các dòng có số tiền.
  4. Hệ thống kiểm tra nếu số lượng dòng bút toán còn lại ít hơn 1 thì báo lỗi "A reconciliation must involve at least 2 move lines."
  5. Hệ thống thực hiện đối chiếu các dòng bút toán với nhau.
- Dữ liệu tự lấy: dữ liệu từ widget hoặc widget dòng đối chiếu
- Kết quả: thực hiện đối chiếu; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Thanh toán toàn bộ theo tham chiếu thủ công trên chứng từ
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra danh sách dòng đối chiếu trong widget.
  2. Hệ thống lọc các dòng có loại là khác và có ID để lấy dữ liệu từ chứng từ kế toán.
  3. Hệ thống chuẩn bị dữ liệu cho từng dòng chứng từ kế toán bao gồm số tiền còn lại và quy đổi loại tiền tệ.
  4. Hệ thống xác định khả năng đối chiếu dựa trên tài khoản chờ xử lý.
  5. Hệ thống tính toán tổng số tiền và xác định các dòng cần đối chiếu.
  6. Hệ thống cập nhật thông tin vào widget đối chiếu.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Reconcile Selected trên Hạng mục bút toán
- Ai được chạy: account user. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: Hệ thống kiểm tra các điều kiện sau:
  - Nếu giao dịch không còn tồn tại: "The bank connector transaction no longer exists."
  - Nếu không chọn mục treo của ngân hàng kết nối cùng với các bút toán nhật ký để đối soát: "Select one connector bank suspense item together with the journal items to reconcile."
  - Nếu chọn bút toán cho nhiều hơn một giao dịch ngân hàng: "Select journalitems for exactly one bank transaction."
  - Nếu chọn chỉ mục treo của giao dịch ngân hàng mà không chọn mục thanh khoản của nó: "Select only the bank transaction suspense item, not its liquidity item."
  - Nếu không chọn ít nhất một bút toán đối ứng để đối soát: "Select at least one counterpart journal item to reconcile."
- Các bước xử lý:
  1. Xác định giao dịch ngân hàng từ ngữ cảnh hệ thống.
  2. Lọc các dòng từ giao dịch ngân hàng dựa trên ID giao dịch.
  3. Xác định mục treo của giao dịch ngân hàng.
  4. Kiểm tra các dòng ngân hàng được chọn có khớp với mục treo hay không.
  5. Thực hiện đối soát thủ công với các ứng viên được chọn.
  6. Chuyển hướng người dùng đến giao diện chi tiết của giao dịch.
- Dữ liệu tự lấy: giao dịch lấy từ ngữ cảnh hệ thống
- Kết quả: trạng thái đối soát của giao dịch chuyển thành đã đối soát; trạng thái đối soát của các bút toán liên quan được cập nhật; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: ghi đè thao tác Lưu thay đổi (tự động khi lưu thay đổi)
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống kiểm tra và ngăn chặn các hành vi sau:
     - Sử dụng tài khoản đã bị đánh dấu là không sử dụng (deprecated).
     - Chỉnh sửa các trường dữ liệu đã được mã hóa bảo mật (hashed).
     - Thay đổi các loại thuế liên quan đến bút toán đã được ghi sổ (posted).
     - Chỉnh sửa bút toán đã được đối chiếu (reconciled) trừ các trường không thuộc phạm vi pháp lý.
     - Thay đổi tài khoản thanh khoản (liquidity account) khác với tài khoản được cấu hình trong nhật ký.
  2. Hệ thống thực hiện các kiểm tra ràng buộc về tài khoản và nhật ký:
     - Kiểm tra tài khoản có bắt buộc phải cung cấp loại tiền tệ phụ hay không.
     - Kiểm tra tài khoản có được phép sử dụng trong nhật ký hiện tại hay không.
  3. Hệ thống thực hiện ghi dữ liệu và thực thi các logic tùy chỉnh:
     - Loại bỏ trường `tmp_type` nếu có trong dữ liệu thay đổi.
     - Cập nhật phân bổ phân tích (analytic distribution) nếu có thay đổi về số dư hoặc phân bổ phân tích.
     - Đồng bộ hóa các trường kế hoạch phân tích động.
     - Cập nhật mô tả lô hàng cho dòng mua hàng hoặc cập nhật mô tả dòng bán hàng nếu có thay đổi về tên hoặc dòng sản phẩm liên quan.
  4. Đối với các dòng thuộc phiếu chi phí (expense sheet):
     - Nếu thay đổi không ảnh hưởng đến cấu trúc thuế, hệ thống sẽ thực hiện ghi dữ liệu bỏ qua đồng bộ hóa thuế của phiếu chi phí.
- Dữ liệu tự lấy: không có
- Kết quả: cập nhật trạng thái các trường dữ liệu; không có
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): Register Payment, View.

## Công thức tính

không có

## Wizard

Mức tin cậy: [Code]

### Ghi nhận thanh toán
Mở từ nút Register Payment.
Cần chọn bản ghi trước khi mở.

Các trường nhập và mặc định:
* Ngày thanh toán: Luôn bắt buộc. Mặc định là ngày hiện tại.
* Số tiền: Tự tính từ Có thể chỉnh sửa công cụ, Số tiền cần thanh toán (tiền tệ của công ty), Số tiền cần thanh toán (ngoại tệ), Tiền tệ gốc (có lưu).
* Ẩn phần xoá bỏ: Tự tính từ Chế độ chiết khấu thanh toán sớm.
* Tham chiếu: Không bắt buộc.
* Nhóm thanh toán: Tự tính từ Có thể chỉnh sửa công cụ (có lưu).
* Chế độ chiết khấu thanh toán sớm: Tự tính từ Có thể chỉnh sửa công cụ, Ngày thanh toán, Tiền tệ, Số tiền.
* Tiền tệ: Luôn bắt buộc trên màn hình. Tự tính từ Sổ nhật ký (có lưu).
* Sổ nhật ký: Luôn bắt buộc trên màn hình. Tự tính từ Sổ nhật ký khả dụng, Cách thức thanh toán (có lưu).
* Sổ nhật ký khả dụng: Tự tính từ Loại thanh toán, Công ty, Có thể chỉnh sửa công cụ, Cách thức thanh toán.
* Ngân hàng đối tác khả dụng: Tự tính từ Có thể chỉnh sửa công cụ, Sổ nhật ký.
* Tài khoản người nhận: Bắt buộc khi Yêu cầu tài khoản ngân hàng đối tác và Có thể chỉnh sửa công cụ và (không Có thể nhóm thanh toán hoặc không Nhóm thanh toán). Tự tính từ Sổ nhật ký, Ngân hàng đối tác khả dụng (có lưu).
* Tiền tệ của công ty: Tự tính từ Công ty.
* URL mã QR: Tự tính từ Tài khoản người nhận, Số tiền, Tiền tệ, Phương thức thanh toán.
* Hạng mục bút toán: Tự điền lúc tạo mới.
* Loại thanh toán: Tự tính từ Hạng mục bút toán (có lưu).
* Loại đối tác: Tự tính từ Hạng mục bút toán (có lưu).
* Số tiền cần thanh toán (tiền tệ của công ty): Tự tính từ Hạng mục bút toán (có luv).
* Số tiền cần thanh toán (ngoại tệ): Tự tính từ Hạng mục bút toán (có lưu).
* Tiền tệ gốc: Tự tính từ Hạng mục bút toán (có lưu).
* Có thể chỉnh sửa công cụ: Tự tính từ Hạng mục bút toán (có lưu).
* Có thể nhóm thanh toán: Tự tính từ Hạng mục bút toán (có lưu).
* Công ty: Tự tính từ Hạng mục bút toán (có lưu).
* Khách hàng/Nhà cung cấp: Tự tính từ Hạng mục bút toán (có lưu).
* Phương thức thanh toán: Luôn bắt buộc trên màn hình. Tự tính từ Loại thanh toán, Sổ nhật ký (có lưu).
* Dòng phương thức thanh toán khả dụng: Tự tính từ Loại thanh toán, Sổ nhật ký, Tiền tệ.

Kết quả:
* Hệ thống thực hiện tạo các bản ghi thanh toán dựa trên dữ liệu nhập.
* Nếu tổng số tiền thanh toán là 1, hệ thống mở giao diện biểu mẫu của bản ghi thanh toán.
* Nếu tổng số tiền thanh toán khác 1, hệ thống mở giao diện danh sách và biểu mẫu của các bản ghi thanh toán.

Hủy được không: Chưa xác định [?].
Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?].

### Chi tiết phân bổ
Mở từ nút Chi tiết phân bổ.
Cần chọn bản ghi trước khi mở.

Các trường nhập và mặc định:
* ID dòng hóa đơn: Luôn bắt buộc.
* Bút toán: Tự tính từ ID dòng hóa đơn.
* Loại hóa đơn: Tự tính từ ID dòng hóa đơn (có lưu).
* Loại phân bổ: Tự tính từ ID dòng hóa đơn (có lưu).
* Danh sách loại hóa đơn cho phép: Tự tính từ Công ty, Loại hóa đơn.
* Bảng phân bổ: Bắt buộc khi Loại hành động phân bổ là link.
* Công ty: Luôn bắt buộc.
* Loại hành động phân bổ: Mặc định tính lúc tạo mới [Code].
* Mẫu phân bổ: Bắt buộc khi Loại hành động phân bổ là template.
* Sử dụng tài khoản dòng hóa đơn: Không bắt buộc.
* Tài khoản bảng cân đối kế toán / Tài khoản phân bổ: Bắt buộc khi Loại hành động phân bổ là new. Tự tính từ Loại hóa đơn, Công ty (có lưu).
* Tài khoản chi phí/doanh thu: Bắt buộc khi Sử dụng tài khoản dòng hóa đơn.
* Sổ nhật ký phân bổ: Bắt buộc khi Loại hành động phân bổ là new. Tự tính từ Loại hóa đơn, Công ty (có lưu).

Kết quả:
* Khi Loại hành động phân bổ là link: Hệ thống cập nhật ID phân bổ từ bản ghi hiện tại vào dòng hóa đơn.
* Khi Loại hành động phân bổ là new: Hệ thống thực hiện tính toán và tạo mới các bút toán phân bổ dựa trên loại hóa đơn và tài khoản được chỉ định.

Hủy được không: Chưa xác định [?].
Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Đối ứng có, Đối ứng nợ | "An Journal Item must not have both both credit and debit counterparts. It should have either only." | [?] |
| Lưu thay đổi Loại trừ khỏi báo cáo luật định, Phát sinh đã đối ứng | "You should also exclude journal items off report that are countered with this one. Here are the counterpart of this journal item: %s" | [?] |
| Lưu thay đổi Loại trừ khỏi báo cáo luật định, Phát sinh đã đối ứng | "You should also include journal items on report that are countered with this one. Here are the counterpart of this journal item: %s" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Subscription To must be later than or equal to the Subscription From!" | [?] |
| Lưu thay đổi Tài khoản, Thuế, Thuế khởi tạo, Đã đối chiếu | "If you want to use "Off-Balance Sheet" accounts, all the accounts of the journal entry must be of this type" | [?] |
| Lưu thay đổi Tài khoản, Thuế, Thuế khởi tạo, Đã đối chiếu | "You cannot use taxes on lines with an Off-Balance account" | [?] |
| Lưu thay đổi Tài khoản, Thuế, Thuế khởi tạo, Đã đối chiếu | "Lines from "Off-Balance Sheet" accounts cannot be reconciled" | [?] |
| Lưu thay đổi Đơn vị tính | "The Unit of Measure (UoM) '%s' you have selected for product '%s', is incompatible with its category : %s." | [?] |
| Lưu thay đổi Thuế, Dòng phân bổ thuế khởi tạo | "Taxes exigible on payment and on invoice cannot be mixed on the same journal item if they share some tag." | [?] |
| Lưu thay đổi # khớp, Khoản nợ đã khớp, Khoản có đã khớp | "Invalid matching number format" | [?] |
| Lưu thay đổi # khớp, Khoản nợ đã khớp, Khoản có đã khớp | "Should have number" | [?] |
| Lưu thay đổi # khớp, Khoản nợ đã khớp, Khoản có đã khớp | "A temporary number can not be used in a real matching" | [?] |
| Lưu thay đổi # khớp, Khoản nợ đã khớp, Khoản có đã khớp | "Should have partials" | [?] |
| Lưu thay đổi # khớp, Khoản nợ đã khớp, Khoản có đã khớp | "Should not be partial number" | [?] |
| Lưu thay đổi # khớp, Khoản nợ đã khớp, Khoản có đã khớp | "Should not be full number" | [?] |
| Lưu thay đổi # khớp, Khoản nợ đã khớp, Khoản có đã khớp | "Matching number should be the full reconcile" | [?] |
| Lưu | "You can't delete a posted journal item. Don’t play games with your accounting records; reset the journal entry to draft before deleting it." | [?] |
| Lưu | "You cannot delete a tax line as it would impact the tax report" | [?] |
| Lưu | "You cannot delete a payable/receivable line as it would not be consistent with the payment terms" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Wrong credit or debit value in accounting entry!" | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "The amount expressed in the secondary currency must be positive when account is debited and negative when account is credited. If the currency is the same as the one from the company, this amount must strictly be equal to the balance." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Missing required account on accountable line." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "Forbidden balance or account on non-accountable line" | [?] |

## Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái |
| :--- | :--- |
| Bút toán | Không sửa tay |
| Sổ nhật ký | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Công ty | Không sửa tay (tự tính hoặc tự lấy) |
| Tiền tệ của công ty | Không sửa tay (tự tính hoặc tự lấy) |
| Ngày | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Tài khoản | Khóa khi luôn khóa trên một số màn hình |
| Nợ | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Có | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Số dư | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Số tiền theo loại tiền tệ | Khóa khi Loại hiển thị khác Thuế hoặc Trạng thái khác draft hoặc luôn khóa trên một số màn hình |
| Tiền tệ | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Đối tác | Khóa khi luôn khóa trên một số màn hình hoặc Loại khác entry |
| Mẫu đối chiếu | Không sửa tay |
| Thuế | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Thuế khởi tạo | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Số tiền cơ sở | Không sửa tay |
| Đảo thẻ | Khóa khi luôn khóa trên một số màn hình |
| Số tiền còn lại | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Số tiền còn lại theo loại tiền tệ | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Khớp | Không sửa tay |
| Khoản nợ đã khớp | Không sửa tay |
| Khoản có đã khớp | Không sửa tay |
| # khớp | Khóa khi luôn khóa trên một số màn hình |
| Sản phẩm | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Số lượng | Khóa khi luôn khóa trên một số màn hình |
| Ngày đến hạn | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Phân bổ phân tích | Khóa khi luôn khóa trên một số màn hình |
| Ngày thanh toán | Khóa khi luôn khóa trên một số màn hình |
| Đơn mua | Không sửa tay (tự tính hoặc tự lấy) |
| Kết chuyển tới Phân bổ | Không sửa tay |
| Kết chuyển từ Phân bổ | Không sửa tay |
| Dòng hóa đơn liên công ty | Không sửa tay |
| Số lượng còn lại | Không sửa tay (tự tính hoặc tự lấy) |
| Số lượng bên nợ | Không sửa tay (tự tính hoặc tự lấy) |
| Số lượng bên có | Không sửa tay (tự tính hoặc tự lấy) |
| Đối ứng có | Khóa khi luôn khóa trên một số màn hình |
| Đối ứng nợ | Khóa khi luôn khóa trên một số màn hình |
| Secondary UOM | Không sửa tay |
| Job Cost Lines | Không sửa tay |
| Asset Start Date | Không sửa tay (tự tính hoặc tự lấy) |
| Asset End Date | Không sửa tay (tự tính hoặc tự lấy) |
| Monthly Recurring Revenue | Không sửa tay (tự tính hoặc tự lấy) |
| Tài sản | Không sửa tay |
| Tên TK | Không sửa tay (tự tính hoặc tự lấy) |

### Thêm và xóa dữ liệu

Dữ liệu được thêm vào khi trạng thái là `draft`.

Dữ liệu được xóa khi trạng thái là `draft`.

Chứng từ được xóa khi trạng thái là `draft`.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [UI]

### Tự động chạy và thông báo

Hệ thống không có cấu hình chạy tự động định kỳ (Cron).

Các hành động tự động được thực hiện thông qua hành động máy chủ trên Hạng mục bút toán:

*   Chuyển sang tài khoản: Thực hiện hành động thay đổi tài khoản.
*   Thay đổi kỳ: Thực hiện hành động thay đổi kỳ.
*   Thay đổi đối tác: Thực hiện hành động thay đổi đối tác.
*   Đối chiếu: Thực hiện hành động mở đối chiếu.
*   Bật báo cáo: Thực hiện hành động bật báo cáo.
*   Tắt báo cáo: Thực hiện hành động tắt báo cáo.

Hệ thống ghi lại lịch sử thay đổi cho các trường sau khi có tác động:
*   Tài khoản
*   Diễn giải
*   Số dư
*   Thuế
*   Thẻ
*   Ngày đến hạn
*   Loại trừ khỏi báo cáo luật định

Hệ thống tự động ghi lại nhật ký thay đổi khi có hành động tạo mới, chỉnh sửa hoặc xóa bản ghi.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Hệ thống tự động tạo các chứng từ và dữ liệu liên quan đến kế toán, kho và tài sản dựa trên các hành động nghiệp vụ:

Đối chiếu và xử lý chênh lệch
- Hệ thống tạo Đối chiếu toàn bộ và Đối chiếu một phần khi thực hiện các hành động đối chiếu.
- Hệ thống tạo Đối chiếu một phần khi thực hiện các hành động đối chiếu một phần.
- Hệ thống tạo bút toán hoặc hóa đơn khi phát sinh chênh lệch tỷ giá.
- Hệ thống tạo bút toán hoặc hóa đơn và dòng bút toán khi áp dụng chênh lệch giá.
- Hệ thống tạo lớp giá trị tồn kho khi áp dụng chênh lệch giá.

Quản lý tài sản và bán hàng
- Hệ thống tạo Tài sản khi thực hiện các hành động tạo tài sản hoặc tạo bút toán loại tài sản.
- Hệ thống tạo Chi tiết bán hàng khi thực hiện các hành động tạo lại dòng bán hàng.

Phân tích và xử lý khác
- Hệ thống tạo Dòng phân tích khi thực hiện các hành động tạo dòng phân tích.
- Hệ thống tạo bút toán hoặc hóa đơn khi thực hiện các hành động ghi xóa.

> **Lưu ý:** Các bút toán Nợ/Có được hệ thống tự động ghi nhận dựa trên các trường cấu hình tương ứng.

Các thông tin về thời điểm phát sinh cụ thể, trạng thái chứng từ sau khi tạo hoặc các bút toán Nợ/Có chi tiết chưa xác định [?].

## Báo cáo liên quan

Mức tin cậy: [?]

### Báo cáo liên quan

Journal Items
*   Vị trí mở: không có
*   Người xem: không có
*   Tham số lọc: không có
*   Nguồn dữ liệu và điều kiện chọn dòng: không có
*   Định dạng: tree, pivot, graph, kanban
*   Khổ giấy: không có
*   In nhiều bản ghi: không có
*   Ngôn ngữ in: không có
*   Lưu bản in thành tệp đính kèm: không có

Sales
*   Vị trí mở: không có
*   Người xem: không có
*   Tham số lọc: không có
*   Nguồn dữ liệu và điều kiện chọn dòng: không có
*   Định dạng: tree, pivot, graph, kanban
*   Khổ giấy: không có
*   In nhiều bản ghi: không có
*   Ngôn ngữ in: không có
*   Lưu bản in thành tệp đính kèm: không có

Purchases
*   Vị trí mở: không có
*   Người xem: không có
*   Tham số lọc: không có
*   Nguồn dữ liệu và điều kiện chọn dòng: không có
*   Định dạng: tree, pivot, graph, kanban
*   Khổ giấy: không có
*   In nhiều bản ghi: không có
*   Ngôn ngữ in: không có
*   Lưu bản in thành tệp đính kèm: không có

Bank and Cash
*   Vị trí mở: không có
*   Người xem: không có
*   Tham số lọc: không có
*   Nguồn dữ liệu và điều kiện chọn dòng: không có
*   Định dạng: tree, pivot, graph, kanban
*   Khổ giấy: không có
*   In nhiều bản ghi: không có
*   Ngôn ngữ in: không có
*   Lưu bản in thành tệp đính kèm: không có

Miscellaneous
*   Vị trí mở: không có
*   Người xem: không có
*   Tham số lọc: không có
*   Nguồn dữ liệu và điều kiện chọn dòng: không có
*   Định dạng: tree, pivot, graph, kanban
*   Khổ giấy: không có
*   In nhiều bản ghi: không có
*   Ngôn ngữ in: không có
*   Lưu bản in thành tệp đính kèm: không có

Partner Ledger
*   Vị trí mở: không có
*   Người xem: không có
*   Tham số lọc: không có
*   Nguồn dữ liệu và điều kiện chọn dòng: không có
*   Định dạng: tree, pivot, graph
*   Khổ giấy: không có
*   In nhiều bản ghi: không có
*   Ngôn ngữ in: không có
*   Lưu bản in thành tệp đính kèm: không có

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Billing Administrator | có | - | - | - |
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | có | có | có |
| Portal | có | - | - | - |
| Team Approver | có | - | - | - |
| purchase manager | có | có | có | có |
| purchase user | có | có | có | - |
| User: Own Documents Only | có | - | - | - |
| user | có | - | - | - |

Hệ thống áp dụng quy tắc lọc bản ghi để giới hạn dữ liệu hiển thị dựa trên quyền hạn của người dùng. Quy tắc lọc này áp dụng cho mọi người và được gộp từ quyền truy cập của nhóm. Trong Odoo 17, quyền truy cập của model được cộng gộp qua các nhóm; các quy tắc toàn cục phải thỏa mãn đồng thời, trong khi các quy tắc nhóm chỉ cần thỏa mãn một trong số đó.

Hệ thống có trường Công ty và áp dụng quy tắc lọc theo Công ty để đảm bảo người dùng chỉ thấy dữ liệu của công ty đang chọn. Các nhóm người dùng sẽ bị ẩn các trường, nút và menu không thuộc quyền hạn của họ. Hệ thống có các chức năng chạy quyền hệ thống để thực hiện các tác vụ vượt phân quyền.

Các vai trò cụ thể như sau:
- Nhóm quản lý hóa đơn có quyền xem và chỉnh sửa dòng bút toán.
- Nhóm người dùng mua hàng có quyền xem và chỉnh sửa dòng bút toán.
- Nhóm nhân viên bán hàng chỉ có quyền xem các dòng bút toán liên quan đến hóa đơn.
- Nhóm phê duyệt chi phí có quyền xem các dòng bút toán liên quan đến chi phí.
- Nhóm khách hàng (Portal) chỉ thấy các dòng hóa đơn không ở trạng thái hủy hoặc nháp.

> **Lưu ý:** Các quyền hạn cụ thể cho từng vai trò khác chưa xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Khoản nợ đã khớp | Danh sách dòng con của chứng từ | Đối chiếu một phần |
| Khoản có đã khớp | Danh sách dòng con của chứng từ | Đối chiếu một phần |
| Dòng phân tích | Danh sách dòng con của chứng từ | Dòng phân tích |
| Lớp giá trị tồn kho | Danh sách dòng con của chứng từ | Lớp giá trị tồn kho |
| Đính kèm của bút toán | Danh sách dòng con của chứng từ | Tài liệu đính kèm |
| Phát sinh KT | Danh sách dòng con của chứng từ | - |
| Kết chuyển tới Phân bổ | Danh sách dòng con của chứng từ | Tài khoản Kết chuyển / Phân bổ |
| Kết chuyển từ Phân bổ | Danh sách dòng con của chứng từ | Tài khoản Kết chuyển / Phân bổ |
| Đối ứng có | Danh sách dòng con của chứng từ | Liên kết đối ứng |
| Đối ứng nợ | Danh sách dòng con của chứng từ | Liên kết đối ứng |
| Thu hộ / chi hộ | Danh sách dòng con của chứng từ | Thu hộ / chi hộ |
| Chi tiết chi phí | Danh sách dòng con của chứng từ | Chi phí |
| Chi tiết tạm ứng | Danh sách dòng con của chứng từ | Chi tiết tạm ứng |
| Allocation Lines | Danh sách dòng con của chứng từ | Phân bổ thanh toán |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_move_line.md](../../_tech/ke_toan_tai_chinh/account_move_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
