---
title: Dòng sao kê ngân hàng
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: account.bank.statement.line
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# Dòng sao kê ngân hàng

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Đối soát sao kê ngân hàng
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Chưa yêu cầu bóc tách đến Đang chờ bóc tách bằng nút Extract Labels
- [Trường và công thức chính](#công-thức-tính): Số tiền bằng Nợ hoặc Có nhân với âm một
- [Nút chính](#nút-bấm-và-chức-năng): Validate, Revert reconciliation, To Check, Set as Checked, Extract Labels, Journal Entry
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Dòng sao kê ngân hàng: Làm thế nào để đảo hoặc điều chỉnh đối chiếu?
Cách hỏi khác: Cách điều chỉnh đối chiếu?; Đảo đối chiếu như thế nào?
Nhấn nút Revert reconciliation khi trạng thái là không Đã đối chiếu. Thực hiện các thay đổi cần thiết và nhấn Save để lưu thay đổi. Kết quả là trạng thái đối chiếu của chứng từ được đưa về trạng thái chưa đối chiếu. Xem mục Đảo hoặc điều chỉnh đối chiếu.

#### Dòng sao kê ngân hàng: Làm thế nào để xác nhận đối chiếu?
Cách hỏi khác: Cách xác nhận đối chiếu?; Xác nhận đối chiếu như thế nào?
Nhấn nút Validate theo điều kiện trên màn hình và nhấn Save để lưu thay đổi. Chứng từ sẽ được xác nhận đối chiếu. Xem mục Xác nhận đối chiếu.

#### Dòng sao kê ngân hàng: Làm thế nào để tạo bút toán và xử lý thanh toán?
Cách hỏi khác: Cách tạo bút toán?; Cách xử lý thanh toán?
Nhấn nút Journal Entry để tạo bút toán, sau đó nhấn nút Xử lý thanh toán toàn bộ để xử lý thanh toán toàn bộ và nhấn Save để lưu thay đổi. Hệ thống sẽ tạo bút toán và cập nhật trạng thái thanh toán. Xem mục Tạo bút toán và xử lý thanh toán.

#### Dòng sao kê ngân hàng: Tại sao không thể sửa các trường như Bút toán hoặc Chi tiết giao dịch?
Cách hỏi khác: Tại sao không cho sửa Bút toán?; Tại sao không sửa được Chi tiết giao dịch?
Các trường này thuộc nhóm không sửa tay trong tất cả các trạng thái. Xem mục Sửa và xóa theo trạng thái.

#### Dòng sao kê ngân hàng: Làm thế nào để xóa chứng từ?
Cách hỏi khác: Cách xóa chứng từ?; Xóa chứng từ như thế nào?
Người dùng có thể xóa chứng từ khi chứng từ ở trạng thái Chưa yêu cầu bóc tách. Xem mục Sửa và xóa theo trạng thái.

#### Dòng sao kê ngân hàng: Làm thế nào để trích xuất nhãn khi không có nội dung?
Cách hỏi khác: Nếu không có nội dung thì trích xuất nhãn thế nào?
Hệ thống sẽ cập nhật trạng thái thành Đã xảy ra lỗi và thông báo nội dung là No content. Xem mục Extract Labels.

#### Dòng sao kê ngân hàng: Số tiền theo loại tiền tệ được tính như thế nào?
Cách hỏi khác: Cách tính số tiền quy đổi; Công thức quy đổi ngoại tệ
Số tiền theo loại tiền tệ được tính dựa trên sự hiện diện của trường Ngoại tệ và Ngày. Nếu dòng không có Ngoại tệ, giá trị là False. Nếu dòng có Ngoạn tệ và có Ngày, hệ thống lấy tỷ giá của ngày đó để quy đổi Số tiền sang Ngoại tệ dựa trên Tiền tệ sổ nhật ký và Công ty tại thời điểm Ngày.
Ví dụ minh họa: Số tiền là 1.000.000 VND, Ngoại tệ là USD, Ngày là 01/01/2024. Hệ thống lấy tỷ giá của ngày 01/01/2024 để quy đổi 1.000.000 VND sang USD.
Xem mục Số tiền theo loại tiền tệ.

#### Dòng sao kê ngân hàng: Các trường nào không thể sửa bằng tay?
Cách hỏi khác: Trường nào bị khóa; Danh sách trường không cho chỉnh sửa
Các trường sau không thể sửa bằng tay: Bút toán, Chi tiết giao dịch, Bank Connector Transaction, Bank Connector Account, D Bank Connector Connection Id, D Bank Connector Provider Id, External Transaction ID, Import ID, Tiền ra (sao kê), Tiền vào (sao kê), Số dư dòng (sao kê), % khớp tốt nhất, Chi tiết trạng thái bóc tách, AI đã khớp chứng từ, Mô hình đối soát AI.
Xem mục Sửa và xóa theo trạng thái.

#### Dòng sao kê ngân hàng: Có thể xóa chứng từ khi nào?
Cách hỏi khác: Cách xóa chứng từ; Điều kiện xóa chứng từ
Người dùng có thể xóa chứng từ khi chứng từ ở trạng thái Chưa yêu cầu bóc tách.
Xem mục Sửa và xóa theo trạng thái.

#### Dòng sao kê ngân hàng: Hệ thống có tự động thực hiện hành động nào không?
Cách hỏi khác: Chế độ chạy tự động; Cấu hình chạy tự động
Hệ thống có cấu hình chạy tự động cho nghiệp vụ trích xuất dòng sao kê ngân hàng đang chờ xử lý bằng AI. Khi quá trình chạy tự động hoàn tất, hệ thống gửi thông báo qua email cho người dùng. Hiện tại cấu hình này đang ở trạng thái không hoạt động.
Xem mục Tự động chạy và thông báo.

#### Dòng sao kê ngân hàng: Khi xác nhận đối soát hệ thống có liên kết với phân hệ nào không?
Cách hỏi khác: Liên kết với phân hệ khác; Tác động sang phân hệ khác
Khi thực hiện xác nhận trên Dòng sao kê ngân hàng, hệ thống tạo Dòng bút toán khi thực hiện xử lý đối soát dòng sao kê ngân hàng. Hệ thống tạo Bút toán hoặc hóa đơn khi thực hiện tính toán trao đổi bút toán. Các bút toán Nợ/Có được ghi theo trường cấu hình.
Xem mục Liên kết phân hệ khác.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập đường dẫn: Invoicing ‣ Banking & Cash ‣ Sao kê ngân hàng ‣ Đối soát sao kê ngân hàng.

Các danh mục cần khai báo trước:
*   Bút toán
*   Sao kê
*   Đối tác
*   Tiền tệ sổ nhật ký
*   Ngoại tệ
*   Bank Connector Transaction
*   Bank Connector Account
*   D Bank Connector Connection Id
*   D Bank Connector Provider Id
*   Mô hình đối soát AI

Cách cấp số chứng từ: không có.

## Quy trình

Chưa yêu cầu bóc tách -> Đang chờ bóc tách -> Đã xảy ra lỗi / Đã hoàn thành

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Chưa yêu cầu bóc tách | Đang chờ bóc tách | Extract Labels | - | Luôn |
| Đang chờ bóc tách | Đã xảy ra lỗi | - | - | Chưa xác định [?] |
| Đang chờ bóc tách | Đã hoàn thành | - | - | Chưa xác định [?] |
| Không Đã đối chiếu | - | Revert reconciliation | - | - |
| - | - | Validate | - | Theo điều kiện trên màn hình |
| - | - | To Check | - | Theo điều kiện trên màn hình |
| - | - | Set as Checked | - | Theo điều kiện trên màn hình |
| - | - | Full Paid | - | Luôn |
| - | - | Journal Entry | - | Luôn |
| - | - | Save | - | Luôn |

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Đảo hoặc điều chỉnh đối chiếu
1. Truy cập menu Đối soát sao kê ngân hàng.
2. Chọn chứng từ cần điều chỉnh.
3. Nhấn nút Revert reconciliation khi trạng thái là không Đã đối chiếu.
4. Thực hiện các thay đổi cần thiết.
5. Nhấn Save để lưu thay đổi.
Kết quả: Trạng thái đối chiếu của chứng từ được đưa về trạng thái chưa đối chiếu.

### Xác nhận đối chiếu
1. Truy cập menu Đối soát sao kê ngân hàng.
2. Chọn chứng từ cần xác nhận.
3. Nhấn nút Validate theo điều kiện trên màn hình.
4. Nhấn Save để lưu thay đổi.
Kết quả: Chứng từ được xác nhận đối chiếu.

### Kiểm tra và đánh dấu kiểm tra
1. Truy cập menu Đối soát sao kê ngân hàng.
2. Chọn chứng từ cần kiểm tra.
3. Nhấn nút To Check theo điều kiện trên màn hình.
4. Nhấn nút Set as Checked theo điều kiện trên màn hình.
5. Nhấn Save để lưu thay đổi.
Kết quả: Chứng từ được đánh dấu kiểm tra.

### Tạo bút toán và xử lý thanh toán
1. Truy cập menu Đối soát sao kê ngân hàng.
2. Chọn chứng từ cần xử lý.
3. Nhấn nút Journal Entry để tạo bút toán.
4. Nhấn nút Xử lý thanh toán toàn bộ để xử lý thanh toán toàn bộ.
5. Nhấn Save để lưu thay đổi.
Kết quả: Hệ thống tạo bút toán và cập nhật trạng thái thanh toán.

### Trích xuất nhãn
1. Truy cập menu Đối soát sao kê ngân hàng.
2. Chọn chứng từ cần trích xuất.
3. Nhấn nút Extract Labels.
Kết quả: Hệ thống thực hiện trích xuất nhãn cho chứng từ.

> **Lưu ý:** Các nút **Validate**, **To Check**, và **Set as Checked** chỉ hiển thị dựa trên điều kiện hiển thị trên màn hình.

## Kịch bản minh họa

Kịch bản này mô tả quy trình từ khi dòng sao kê chưa được xử lý đến khi hoàn thành đối soát thành công.

1. Trạng thái ban đầu: Dòng sao kê ở trạng thái Chưa yêu cầu bóc tách.
2. Bóc tách dữ liệu: Người dùng nhấn nút Extract Labels để chuyển dòng sao kê sang trạng thái Đang chờ bóc tách.
3. Xác thực và đối soát:
    - Người dùng nhấn nút Validate.
    - Hệ thống kiểm tra các thông tin bắt buộc như Đối tác và Phân bổ phân tích.
    - Hệ thống kiểm tra sự sai lệch giữa đối tác được chọn và dữ liệu trích xuất.
    - Hệ thống thực hiện khớp nối dòng giao dịch ngân hàng.
4. Kết quả:
    - Trạng thái dòng sao kê chuyển thành Đã hoàn thành.
    - Hệ thống tạo Dòng bút toán và Bút toán hoặc hóa đơn dựa trên tính toán trao đổi bút toán.
    - Bút toán Nợ/Có được ghi theo trường cấu hình.

Số liệu minh họa:
- Dòng có Nợ là 100.000, Số tiền = 100.000.
- Dòng có Có là 50.000, Số tiền = -50.000.
- Nếu dòng có Ngoại tệ là USD và Ngày là 01/01/2024, hệ thống lấy tỷ giá ngày 01/01/2024 để quy đổi Số tiền sang USD.

### Kịch bản hoàn tác đối soát

Kịch bản này mô tả quy trình khi người dùng cần hủy bỏ việc đối chiếu đã thực hiện trước đó.

1. Trạng thái ban đầu: Dòng sao kê đã được đối chiếu.
2. Hoàn tác: Người dùng nhấn nút Revert reconciliation.
3. Xử lý hệ thống:
    - Hệ thống gỡ bỏ sự đối chiếu của các dòng liên quan và xóa các bản ghi thanh toán liên quan.
    - Hệ thống cập nhật lại các dòng trên sao kê về trạng thái ban đầu bằng cách xóa các dòng hiện tại và tạo mới từ các giá trị mặc định.
    - Hệ thống cập nhật trường thông tin widget đối chiếu về giá trị False.
4. Kết quả:
    - Trạng thái đối chiếu của dòng sao kê và các dòng liên quan được đưa về trạng thái ban đầu.
    - Trạng thái đối chiếu của dòng sao kê trở về trạng thái Chưa đối chiếu.
    - Bút toán Nợ/Có được ghi theo trường cấu hình.

> **Lưu ý:** Các bút toán Nợ/Có được ghi theo trường cấu hình.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (44 trường); 7 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Bút toán | Journal Entry | Liên kết với bút toán sổ nhật ký. | Chuẩn Odoo |
| Sao kê | Statement | Liên kết với sao kê ngân hàng. | Chuẩn Odoo |
| Số thứ tự | Sequence | Số thứ tự của giao dịch. | Chuẩn Odoo |
| Đối tác | Partner | Chọn đối tác liên quan đến giao dịch. | Chuẩn Odoo |
| Số tài khoản ngân hàng | Bank Account Number | Số tài khoản ngân hàng. | Chuẩn Odoo |
| Tên đối tác | Partner Name | Tên của đối tác. | Chuẩn Odoo |
| Loại giao dịch | Transaction Type | Phân loại loại giao dịch. | Chuẩn Odoo |
| Nhãn | Label | Nhãn mô tả cho thanh toán. | Chuẩn Odoo |
| Tiền tệ sổ nhật ký | Journal Currency | Đơn vị tiền tệ của sổ nhật ký. | Chuẩn Odoo |
| Số tiền | Amount | - | Chuẩn bị ghi đè |
| Ngoại tệ | Foreign Currency | Đơn vị tiền tệ ngoại tệ. | Chuẩn Odoo |
| Số tiền theo loại tiền tệ | Amount in Currency | Số tiền quy đổi sang ngoại tệ. | Chuẩn Odoo |
| Mã quốc gia | Country Code | Mã quốc gia của giao dịch. | Chuẩn Odoo |
| Thông tin nội bộ | Internal Reference | Thông tin đánh mã nội bộ. | Chuẩn Odoo |
| Đã đối chiếu | Is Reconciled | Đánh dấu giao dịch đã đối chiếu. | Chuẩn Odoo |
| Chi tiết giao dịch | Transaction Details | - | Chuẩn Odoo |
| Bank Connector Transaction | Bank Connector Transaction | - | Tùy chỉnh Xboss |
| Bank Connector Account | Bank Connector Account | - | Tùy chỉnh Xboss |
| D Bank Connector Connection Id | D Bank Connector Connection Id | - | Tùy chỉnh Xboss |
| D Bank Connector Provider Id | D Bank Connector Provider Id | - | Tùy chỉnh Xboss |
| External Transaction ID | External Transaction ID | - | Tùy chỉnh Xboss |
| Is currency_id different from the currency_id | Is currency_id different from the currency_id | Xác định sự khác biệt về loại tiền tệ. | Tùy chỉnh Xboss |
| Độ chính xác Phân tích | Analytic Precision | Độ chính xác cho phân tích. | Tùy chỉnh Xboss |
| Có | Credit | Số tiền bên Có. | Tùy chỉnh Xboss |
| Nợ | Debit | Số tiền bên Nợ. | Tùy chỉnh Xboss |
| Import ID | Import ID | Mã định danh duy nhất cho nhập liệu. | Tùy chỉnh Xboss |
| Khóa trùng import | Khóa trùng import | Mã tham chiếu để khớp giao dịch. | Tùy chỉnh Xboss |
| Tiền ra (sao kê) | Tiền ra (sao kê) | Số tiền vào từ sao kê. | Tùy chỉnh Xboss |
| Tiền vào (sao kê) | Tiền vào (sao kê) | Số tiền ra từ sao kê. | Tùy chỉnh Xboss |
| Số dư dòng (sao kê) | Số dư dòng (sao kê) | Số dư dòng trên sao kê. | Tùy chỉnh Xboss |
| Số hóa đơn bóc tách | Extracted Invoice Number | Số hóa đơn được bóc tách. | Tùy chỉnh Xboss |
| Số hợp đồng bóc tách | Extracted Contract Number | Số hợp đồng được bóc tách. | Tùy chỉnh Xboss |
| Đợt thanh toán bóc tách | Extracted Payment Tranche | Đợt thanh toán được bóc tách. | Tùy chỉnh Xboss |
| Dự án bóc tách | Extracted Project | Dự án được bóc tách. | Tùy chỉnh Xboss |
| Văn bản số tiền bóc tách | Extracted Amount Text | Văn bản mô tả số tiền bóc tách. | Tùy chỉnh Xboss |
| % khớp tốt nhất | Best Match % | Tỷ lệ phần trăm khớp tốt nhất. | Tùy chỉnh Xboss |
| Ưu tiên khớp bóc tách | Extract Match Priority | Mức độ ưu tiên khớp bóc tách. | Tùy chỉnh Xboss |
| Từ khóa bộ lọc bóc tách | Extract Filter Keywords | Từ khóa lọc cho việc khớp dữ liệu. | Tùy chỉnh Xboss |
| Trạng thái bóc tách | Extract state | - | Tùy chỉnh Xboss |
| Chi tiết trạng thái bóc tách | Extract status | Chi tiết trạng thái bóc tách. | Tùy chỉnh Xboss |
| Mã lần import AI | AI Import Reference | Nhóm các dòng dữ liệu trong cùng một lần nhập liệu AI. | Tùy chỉnh Xboss |
| AI đã khớp chứng từ | AI Matched | Đánh dấu chứng từ đã được AI khớp hóa thành công. | Tùy chỉnh Xboss |
| Mô hình đối soát AI | AI Reconcile Model | Chọn mô hình đối soát AI được sử dụng cho dòng này. | Tùy chỉnh Xboss |
| Kết quả AI | AI Result | - | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Bút toán | Hệ thống điền | - | Luôn bắt buộc | Không sửa tay |
| Sao kê | Người dùng nhập | - | - | Luôn sửa được |
| Số thứ tự | Người dùng nhập | mặc định 1 | - | Luôn sửa được |
| Đối tác | Người dùng nhập | gán thêm khi lưu mới; điền khi đổi Manual account id, Manual partner id, Manual name | - | Luôn sửa được |
| Số tài khoản ngân hàng | Người dùng nhập | - | - | Luôn sửa được |
| Tên đối tác | Người dùng nhập | - | - | Luôn sửa được |
| Loại giao dịch | Người dùng nhập | - | - | Luôn sửa được |
| Nhãn | Người dùng nhập | - | Luôn bắt buộc trên màn hình | Luôn sửa được |
| Tiền tệ sổ nhật ký | Tự tính | tự tính (có lưu) | - | Luôn sửa được |
| Số tiền | Tự tính | gán thêm khi lưu mới; điền khi đổi Số tiền theo loại tiền tệ; tự tính từ Có, Nợ (có lưu) | - | Luôn sửa được |
| Ngoại tệ | Người dùng nhập | tự điền lúc tạo mới; gán thêm khi lưu mới | - | Luôn sửa được |
| Số tiền theo loại tiền tệ | Tự tính | gán thêm khi lưu mới; tự tính từ Ngoại tệ, Date, Số tiền, Company id (có lưu) | - | Luôn sửa được |
| Mã quốc gia | Tự lấy | lấy từ chứng từ liên quan | - | Luôn sửa được |
| Thông tin nội bộ | Tự tính | tự tính từ Date, Số thứ tự (có lưu) | - | Luôn sửa được |
| Đã đối chiếu | Tự tính | tự tính từ Journal id, Tiền tệ sổ nhật ký, Số tiền, Ngoại tệ (có lưu) | - | Luôn sửa được |
| Chi tiết giao dịch | Hệ thống điền | - | - | Không sửa tay |
| Bank Connector Transaction | Hệ thống điền | - | - | Không sửa tay |
| Bank Connector Account | Hệ thống điền | - | - | Không sửa tay |
| D Bank Connector Connection Id | Tự lấy | lấy từ Bank Connector Account | - | Không sửa tay (tự tính hoặc tự lấy) |
| D Bank Connector Provider Id | Tự lấy | lấy từ D Bank Connector Connection Id | - | Không sửa tay (tự tính hoặc tự lấy) |
| External Transaction ID | Hệ thống điền | - | - | Không sửa tay |
| Is currency_id different from the currency_id | Tự tính | tự tính từ Tiền tệ sổ nhật ký, Ngoại tệ | - | Luôn sửa được |
| Độ chính xác Phân tích | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Luôn sửa được |
| Có | Người dùng nhập | - | - | Luôn sửa được |
| Nợ | Người dùng nhập | - | - | Luôn sửa được |
| Import ID | Hệ thống điền | - | - | Không sửa tay |
| Khóa trùng import | Tự tính | tự tính từ Ref (có lưu) | - | Luôn sửa được |
| Tiền ra (sao kê) | Hệ thống điền | - | - | Không sửa tay |
| Tiền vào (sao kê) | Hệ thống điền | - | - | Không sửa tay |
| Số dư dòng (sao kê) | Hệ thống điền | - | - | Không sửa tay |
| Số hóa đơn bóc tách | Người dùng nhập | - | - | Luôn sửa được |
| Số hợp đồng bóc tách | Người dùng nhập | - | - | Luôn sửa được |
| Đợt thanh toán bóc tách | Người dùng nhập | - | - | Luôn sửa được |
| Dự án bóc tách | Người dùng nhập | - | - | Luôn sửa được |
| Văn bản số tiền bóc tách | Người dùng nhập | - | - | Luôn sửa được |
| % khớp tốt nhất | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Ưu tiên khớp bóc tách | Người dùng nhập | mặc định Không có quy tắc khớp | - | Luôn sửa được |
| Từ khóa bộ lọc bóc tách | Người dùng nhập | - | - | Luôn sửa được |
| Trạng thái bóc tách | Người dùng nhập | mặc định Chưa yêu cầu bóc tách | - | Luôn sửa được |
| Chi tiết trạng thái bóc tách | Người dùng nhập | - | - | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Mã lần import AI | Người dùng nhập | - | - | Luôn sửa được |
| AI đã khớp chứng từ | Hệ thống điền | - | - | Không sửa tay |
| Mô hình đối soát AI | Hệ thống điền | - | - | Không sửa tay |
| Kết quả AI | Tự tính | tự tính từ Trạng thái bóc tách, Mô hình đối soát AI, AI đã khớp chứng từ | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Ưu tiên khớp bóc tách:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Số hóa đơn | Số hóa đơn là ưu tiên hàng đầu. |
| Hợp đồng + Đợt + Dự án | Hợp đồng kết hợp với Đợt và Dự án là ưu tiên tiếp theo. |
| Khớp kết hợp một phần | Khớp kết hợp một phần được ưu tiên sau khi các điều kiện đơn lẻ. |
| Điều kiện đơn lẻ | Điều kiện đơn lẻ được ưu tiên sau khi các điều các kiện kết hợp. |
| Không có quy tắc khớp | - |

Giá trị của Trạng thái bóc tách:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chưa yêu cầu bóc tách | Chưa yêu cầu bóc tách. |
| Đang chờ bóc tách | Đang chờ bóc tách. |
| Đã xảy ra lỗi | Đần chờ bóc tách nhưng đã xảy ra lỗi. |
| Đã hoàn thành | Đần chờ bóc tách và đã hoàn thành. |

Giá trị của Kết quả AI:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| AI đang xử lý | AI đang xử lý. |
| AI đã khớp | AI đang khớp. |
| Dưới ngưỡng | Dưới ngưỡng. |
| AI lỗi | - |

## Giá trị tự động điền

Lúc tạo mới:
- Số thứ tự: mặc định 1
- Độ chính xác Phân tích: mặc định tính lúc tạo mới [Code]
- Ưu tiên khớp bóc tách: mặc định Không có quy tắc khớp
- Trạng thái bóc tách: mặc định Chưa yêu cầu bóc tách
- Ngoại tệ: tự điền lúc tạo mới; gán thêm khi lưu mới

Khi chọn hoặc đổi trường trên form:
- Khi đổi Số tiền theo loại tiền tệ: hệ thống điền Số tiền
- Khi đổi Manual account id, Manual partner id, Manual name, Manual amount, Manual analytic distribution: hệ thống điền Đối tác

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Ngoại tệ (gán thêm khi lưu mới), Số tiền (gán thêm khi lưu mới), Số tiền, Số tiền theo loại tiền tệ (gán thêm khi lưu mới), Số tiền theo loại tiền tệ, Đối tác (gán thêm khi lưu mới), Tiền tệ sổ nhật ký, Số tiền còn lại, Thông tin nội bộ, Đã đối chiếu, Khóa trùng import

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Revert reconciliation | ẩn khi không Đã đối chiếu | - | Chuẩn bị ghi đè | có |
| Validate | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| To Check | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| Set as Checked | ẩn khi theo điều kiện trên màn hình | - | Tùy chỉnh Xboss | có |
| action_manual_reference_full_paid | luôn hiện | - | Tùy chỉnh Xboss | có |
| Journal Entry | luôn hiện | - | Tùy chỉnh Xboss | có |
| Save | luôn hiện | - | - | có |
| Extract Labels | ẩn khi luôn | - | Tùy chỉnh Xboss | có |

#### Validate
- Kích hoạt: nút Validate trên Dòng sao kê ngân hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Chưa yêu cầu bóc tách, Đang chờ bóc tách, Đã xảy ra lỗi hoặc Đã hoàn thành.
- Các bước xử lý:
  1. Hệ thống kiểm tra các thông tin bắt buộc trên dòng giao dịch (như Đối tác, Phân bổ phân tích). Nếu thiếu, hệ thống báo "Please fill in the required information before validating:".
  2. Hệ thống kiểm tra sự sai lệch giữa các đối tác được chọn và dữ liệu trích xuất. Nếu có sai lệch, hệ thống hiển thị thông báo xác nhận.
  3. Hệ thống thực hiện khớp nối dòng giao dịch ngân hàng.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đổi thành Đã hoàn thành; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Revert reconciliation
- Kích hoạt: nút Revert reconciliation trên Dòng sao kê ngân hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Đã đối chiếu
- Các bước xử lý:
  1. Hệ thống thực hiện gỡ bỏ sự đối chiếu của các dòng liên quan và xóa các bản ghi thanh toán liên quan.
  2. Hệ thống cập nhật lại các dòng trên sao kê về trạng thái ban đầu bằng cách xóa các dòng hiện tại và tạo mới từ các giá trị mặc định.
  3. Hệ thống cập nhật trường thông tin widget đối chiếu về giá trị False.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đối chiếu của dòng sao kê và các dòng liên quan được đưa về trạng thái ban đầu; trạng thái đối chiếu của dòng sao kê trở về trạng thái chưa đối chiếu; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### To Check
- Kích hoạt: nút To Check trên Dòng sao kê ngân hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Đánh dấu trạng thái kiểm tra là True
  2. Kiểm tra điều kiện có thể đối chiếu
  3. Thực hiện xác thực đối chiếu
  4. Kiểm tra các trường bắt buộc của dòng đối chiếu
  5. Thực hiện đối chiếu dòng sao kê ngân hàng
  6. Kiểm tra sự sai lệch khi bóc tách
  7. Nếu có cảnh báo sai lệch, hệ thống tạo cửa sổ xác nhận đối chiếu và hiển thị cảnh báo
  8. Thực hiện các bước xác thực mặc định của hệ thống
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường To Check đổi giá trị; chưa xác định [?]
- Tác động phụ: chưa xác định [?]
- Hoàn tác: không hoàn tác được

#### Set as Checked
- Kích hoạt: nút Set as Checked trên Dòng sao kê ngân hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thiết lập trường Đánh dấu kiểm tra thành False.
  2. Hệ thống làm mới dữ liệu trên màn hình cho trường Đánh dấu kiểm tra.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường Đánh dấu kiểm tra đổi giá trị; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Extract Labels
- Kích hoạt: nút Extract Labels trên Dòng sao kê ngân hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống xác định nội dung cần bóc tách từ dữ liệu nguồn.
  2. Nếu không có nội dung để bóc tách, hệ thống cập nhật trạng thái thành Đã xảy ra lỗi và thông báo nội dung là No content.
  3. Hệ thống thực hiện bóc tách dựa trên các quy tắc định dạng (regex) để lấy các thông tin như số hóa đơn, số hợp đồng, đợt thanh toán, tên dự án.
  4. Hệ thống ưu tiên sử dụng kết quả từ quy tắc định dạng để đảm bảo tốc độ phản hồi trên giao diện.
  5. Hệ thống chỉ sử dụng trí tuệ nhân tạo khi có yêu cầu bắt buộc hoặc khi quy tắc định dạng không cho ra kết quả.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: cập nhật trạng thái bóc tách; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Journal Entry
- Kích hoạt: nút Journal Entry trên Dòng sao kê ngân hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở giao diện bút toán kế toán tương ứng với dòng sao kê ngân hàng hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Thanh toán đầy đủ theo tham chiếu thủ công trên Dòng sao kê ngân hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra trường Tham chiếu thủ công trong widget dòng đối chiếu. Nếu không có dữ liệu, hệ thống dừng xử lý.
  2. Hệ thống lấy danh sách các dòng bút toán từ widget dòng đối chiếu.
  3. Hệ thống xác định các dòng có tham chiếu trùng với Tham chiếu thủ công và có giá trị số tiền gốc chưa ký hiệu.
  4. Hệ thống xác định đối tác, nhật ký và loại tiền tệ cho từng dòng.
  5. Hệ thống tạo các dòng bút toán mới với số tiền lớn nhất có thể dựa trên số tiền gốc.
  6. Hệ thống xác định các dòng thanh khoản, dòng đối ứng và dòng xử lý chênh lệch từ thanh toán liên quan.
  7. Hệ thống tính toán số tiền còn lại sau khi trừ đi số tiền đã ghi nhận (Nợ hoặc Có).
  8. Hệ thống kiểm tra nếu số tiền còn lại bằng 0 thì bỏ qua.
  9. Hệ thống chuyển đổi số tiền còn lại sang loại tiền tệ của dòng bút toán.
  10. Hệ thống chuẩn bị dữ liệu cho các dòng bút toán mới bao gồm việc xác định số tiền dựa trên số dư còn lại và giới hạn tối đa của số tiền gốc.
- Dữ liệu tự lấy: Tham chiếu thủ công lấy từ widget dòng đối chiếu
- Kết quả: các dòng bút toán mới được cập nhật; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu có Sổ nhật ký và Ngoại tệ nhưng ngoại tệ trùng với loại tiền tệ của sổ nhật ký thì gán ngoại tệ về trống và đưa số tiền ngoại tệ về 0.
  2. Hệ thống ép buộc loại bút toán là bút toán nhập (entry).
  3. Hệ thống kiểm tra nếu không có Số tiền thì gán về 0.
  4. Hệ thống thực hiện tạo mới dòng sao kê.
  5. Hệ thống tính toán lại số dư bắt đầu của sổ sao kê (nếu không ở chế độ kiểm thử hoặc có cấu hình tạo trước giao dịch).
  6. Hệ thống tính toán lại số tiền (nếu có cấu hình nhập file).
  7. Hệ thống kiểm tra nếu có Số tài khoản nhưng chưa có Tài khoản ngân hàng của đối tác:
     - Tìm kiếm tài khoản ngân hàng của đối tác dựa trên số tài khoản.
     - Nếu tìm thấy, cập nhật tài khoản ngân hàng và đối tác vào bút toán.
     - Nếu số tài khoản của dòng sao kê khác với số tài khoản của tài khoản ngân hàng đối tác hiện tại, hệ thống xóa bỏ liên kết tài khoản ngân hàng của đối tác trên bút toán.
- Dữ liệu tự lấy: sổ nhật ký lấy từ sổ sao kê; loại bút toán lấy từ hệ thống; số tiền lấy từ hệ thống (nếu trống)
- Kết quả: sinh Dòng sao kê ngân hàng ở trạng thái Đã hoàn thành; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Công thức:
- Nếu dòng có Nợ: Số tiền = Nợ
- Nếu dòng có Có: Số tiền = Có * (-1)
- Trường hợp khác: Số tiền = 0

Ví dụ minh họa:
- Dòng có Nợ là 100.000, Số tiền = 100.000.
- Dòng có Có là 50.000, Số tiền = -50.000.

#### Số tiền theo loại tiền tệ
Công thức:
- Nếu dòng không có Ngoại tệ: Số tiền theo loại tiền tệ = False
- Nếu dòng có Ngoại tệ và có Ngày: Số tiền theo loại tiền tệ = Số tiền chuyển đổi sang Ngoại tệ dựa trên Tiền tệ sổ nhật ký và Công ty tại thời điểm Ngày.

Ví dụ minh họa:
- Số tiền là 1.000.000 VND, Ngoại tệ là USD, Ngày là 01/01/2024. Hệ thống lấy tỷ giá của ngày 01/01/2024 để quy đổi 1.000.000 VND sang USD.

#### Số tiền còn lại
Công thức:
- Nếu dòng có Tiền tệ sổ nhật ký, Số tiền, Ngoại tệ và Số tiền theo loại tiền tệ: Số tiền còn lại = Số tiền - Số tiền theo loại tiền tệ
- Trường hợp khác: Số tiền còn lại = chưa xác định [?]

#### Đã đối chiếu
Công thức:
- Nếu dòng có Tiền tệ sổ nhật ký, Số tiền, Ngoại tệ và Số tiền theo loại tiền tệ: Đã đối chiếu = Số tiền bằng 0
- Trường hợp khác: Đã đối chiếu = chưa xác định [?]

#### Kết quả AI
Công thức:
- Nếu dòng không có Mô hình đối soát AI: Kết quả AI = False
- Nếu Trạng thái bóc tách là 'waiting_extraction': Kết quả AI = 'processing'
- Nếu Trạng thái bóc tách là 'error_status': Kết quả AI = 'error'
- Nếu Trạng thái bóc tách là 'done':
    - Nếu AI đã khớp chứng từ là True: Kết quả AI = 'matched'
    - Nếu AI đã khớp chứng từ là False: Kết quả AI = 'below_threshold'
- Trường hợp khác: Kết quả AI = False

#### Khóa trùng import
Công thức:
- Khóa trùng import = Hàm tính toán dựa trên trường Ref

#### Is Tiền tệ sổ nhật ký different from the Ngoại tệ
Công thức:
- Is Tiền tệ sổ nhật ký different from the Ngoại tệ = ( Tiền tệ sổ nhật ký == Ngoại tệ )

#### Tiền tệ sổ nhật ký
Công thức:
- Tiền tệ sổ nhật ký = Tiền tệ của sổ nhật ký hoặc Tiền tệ của công ty

#### Số dư hiện tại
Công thức:
- Số dư hiện tại = chưa xác định [?]

#### Thông tin nội bộ
Công thức:
- Thông tin nội bộ = chưa xác định [?]

## Wizard

Mở từ nút Validate.

Cần chọn bản ghi Dòng sao kê trước khi mở.

Các trường nhập và mặc định:
- Dòng sao kê: Luôn bắt buộc, mặc định là -.
- Thông điệp cảnh báo: Không bắt buộc, mặc định là -.

Kết quả:
- Nút Validate anyway: Thực hiện xác nhận đối soát khi nhãn bóc tách không khớp. [Code]
- Nút Cancel: Đóng cửa sổ wizard. [Code]

Hủy được không: Có thể hủy bằng nút Cancel.

Giới hạn số bản ghi khi xử lý hàng loạt: Chưa xác định [?].

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Có, Nợ | "You cannot import or input values for credit and debit amounts together." | [?] |
| Lưu thay đổi Có, Nợ | "You cannot import or input negative values for credit or debit." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "A connector transaction can only create one statement line." | [?] |
| Lưu (ràng buộc cơ sở dữ liệu) | "A bank account transactions can be imported only once !" | [?] |
| Lưu thay đổi Số tiền, Số tiền theo loại tiền tệ, Tiền tệ sổ nhật ký, Ngoại tệ | "The foreign currency must be different than the journal one: %s" | [?] |
| Lưu thay đổi Số tiền, Số tiền theo loại tiền tệ, Tiền tệ sổ nhật ký, Ngoại tệ | "You can't provide an amount in foreign currency without specifying a foreign currency." | [?] |
| Lưu thay đổi Số tiền, Số tiền theo loại tiền tệ, Tiền tệ sổ nhật ký, Ngoại tệ | "You can't provide a foreign currency without specifying an amount in 'Amount in Currency' field." | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Bút toán | Tất cả | Không sửa tay |
| Chi tiết giao dịch | Tất cả | Không sửa tay |
| Bank Connector Transaction | Tất cả | Không sửa tay |
| Bank Connector Account | Tất cả | Không sửa tay |
| D Bank Connector Connection Id | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |
| D Bank Connector Provider Id | Tất cả | Không sửa tay (tự tính hoặc tự lấy) |
| External Transaction ID | Tất cả | Không sửa tay |
| Import ID | Tất cả | Không sửa tay |
| Tiền ra (sao kê) | Tất cả | Không sửa tay |
| Tiền vào (sao kê) | Tất cả | Không sửa tay |
| Số dư dòng (sao kê) | Tất cả | Không sửa tay |
| % khớp tốt nhất | Tất cả | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| Chi tiết trạng thái bóc tách | Tất cả | Khóa khi luôn khóa trên một số màn hình hoặc luôn khóa trên một số màn hình |
| AI đã khớp chứng từ | Tất cả | Không sửa tay |
| Mô hình đối soát AI | Tất cả | Không sửa tay |

Thêm và xóa dữ liệu
Người dùng có thể thêm hoặc xóa dữ liệu khi chứng từ ở trạng thái Chưa yêu cầu bóc tách.

Xóa chứng từ
Hệ thống cho phép xóa chứng từ khi ở trạng thái Chưa yêu cầu bóc tách.

> **Lưu ý:** Khi cập nhật dữ liệu, hệ thống kiểm tra đồng tiền ngoại tệ. Nếu nhập số tiền ở đơn vị ngoại tệ mà không xác định loại ngoại tệ hoặc nhập loại ngoại tệ mà không có số tiền, hệ thống sẽ báo lỗi.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [Code]

### Tự động chạy và thông báo

Hệ thống có cấu hình chạy tự động cho nghiệp vụ trích xuất dòng sao kê ngân hàng đang chờ xử lý bằng AI.

Cấu hình chạy tự động
- Tên nghiệp vụ: Bank Statement: AI Extract Pending Lines (Daily 07:00 AM)
- Tần suất: 1 ngày
- Trạng thái hoạt động: Không hoạt động
- Số lần gọi: -1
- Điều kiện kích hoạt: theo cấu hình khi cài [?]
- Bản ghi bị tác động: không có
- Người nhận: không có

Hệ thống thực hiện trích xuất các dòng sao kê ngân hàng có trạng thái chờ xử lý. Khi quá trình chạy tự động hoàn tất, hệ thống gửi thông báo qua email cho người dùng.

> **Lưu ý:** Hiện tại cấu hình này đang ở trạng thái không hoạt động.

## Liên kết phân hệ khác

Mức tin cậy: [Code]

### Liên kết phân hệ khác

Khi thực hiện xác nhận trên Dòng sao kê ngân hàng, hệ thống thực hiện các hành động sau:

Xác nhận đối soát khi nhãn bóc tách không khớp
Khi người dùng thực hiện xác nhận và hệ thống phát hiện cảnh báo về việc đối soát, hệ thống tạo cửa sổ Xác nhận đối soát khi nhãn bóc tách không khớp.

Dòng bút toán
Hệ thống tạo Dòng bút toán khi thực hiện xử lý đối soát dòng sao kê ngân hàng.

Bút toán hoặc hóa đơn
Hệ thống tạo Bút toán hoặc hóa đơn khi thực hiện tính toán trao đổi bút toán.

> **Lưu ý:** Các bút toán Nợ/Có được ghi theo trường cấu hình.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | - | - | - |
| Show Full Accounting Features | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng chỉ thấy dữ liệu thuộc công ty đang chọn do quy tắc lọc áp dụng cho mọi người. Quyền truy cập được gộp từ các nhóm: người dùng thuộc nhóm Người dùng kế toán có quyền đọc, ghi, tạo và xóa bản ghi. Người dùng thuộc nhóm Người dùng hóa đơn hoặc Người dùng chỉ đọc chỉ có quyền đọc.

Hệ thống kiểm tra quyền truy cập dựa trên các nhóm người dùng và quy tắc lọc đồng thời. Vì mẫu dữ liệu không có trường công ty và không có quy tắc lọc theo công ty, hệ thống dựa vào quy tắc lọc công ty mặc định của Odoo. Các trường, nút và menu được ẩn dựa trên nhóm người dùng. Một số chức năng chạy với quyền hệ thống để vượt phân quyền như Tìm hoặc tạo tài khoản ngân hàng, Chuẩn bị giá trị mặc định cho dòng bút toán, Đồng bộ hóa với bút toán, Tự động trích xuất bản ghi chờ và Kiểm tra lần thực hiện cuối cùng.

Vai trò của người dùng thuộc nhóm Người dùng kế toán có thể thực hiện đầy đủ các thao tác trên bản ghi. Các vai trò khác chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_bank_statement_line.md](../../_tech/ke_toan_tai_chinh/account_bank_statement_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
