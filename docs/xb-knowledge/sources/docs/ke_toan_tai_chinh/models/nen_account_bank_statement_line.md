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
- [Trường và công thức chính](#công-thức-tính): Số tiền bằng Nợ hoặc Có nhân với -1
- [Nút chính](#nút-bấm-và-chức-năng): Validate, Revert reconciliation, To Check, Set as Checked, Extract Labels, Full Paid Manually, Journal Entry
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): Invoicing, Banking & Cash

## Hỏi đáp nhanh

#### Dòng sao kê ngân hàng: Nút Validate có tác dụng gì?
Cách hỏi khác: **Xác nhận đối soát**; **Validate là gì**
Nút này thực hiện đối chiếu dòng sao kê ngân hàng. Hệ thống kiểm tra các thông tin bắt buộc, kiểm tra sự sai lệch giữa các đối tác được chọn và dữ liệu trích xuất trước khi thực hiện đối chiếu. Trạng thái chuyển sang **Đã hoàn thành** và hệ thống tạo bút toán **Nợ/Có** theo trường cấu hình. Xem mục **Validate**.

#### Dòng sao kê ngân hàng: Làm thế nào để trích xuất các nhãn liên quan?
Cách hỏi khác: **Lấy nhãn trích xuất**; **Extract Labels**
Nhấn nút **Extract Labels** trên chứng từ cần xử lý. Hệ thống xác định nội dung cần bóc tách từ dữ liệu nguồn và trích xuất các nhãn liên quan. Xem mục **Lấy nhãn trích xuất**.

#### Dòng sao kê ngân hàng: Tại sao không thể thêm hoặc xóa dữ liệu khi trạng thái đã bóc tách?
Cách hỏi khác: **Tại sao không cho sửa dữ liệu**; **Lỗi khi xóa dòng sao kê**
Người dùng chỉ có thể thêm hoặc xóa dòng sao kê ngân hàng khi trạng thái là **Chưa yêu cầu bóc tách**. Xem mục **Sửa và xóa theo trạng thái**.

#### Dòng sao kê ngân hàng: Làm thế nào để tạo bút toán cho việc đối soát?
Cách hỏi khác: **Tạo bút toán đối chiếu**; **Journal Entry**
Nhấn nút **Journal Entry** trên chứng từ cần xử lý, nhập thông tin vào trường **Bút toán** và nhấn **Save**. Hệ thống tạo bút toán cho việc đối soát. Xem mục **Tạo bút toán đối chiếu**.

#### Dòng sao kê ngân hàng: Hệ thống tính toán Số tiền như thế nào?
Cách hỏi khác: **Công thức tính Số tiền**; **Cách tính số tiền**
Số tiền tính dựa trên các trường **Có** và **Nợ**. Nếu dòng có **Có**, **Số tiền** = **Có** * (-1); nếu dòng có **Nợ**, **Số tiền** = **Nợ**; trường hợp khác, **Số tiền** = 0. Ví dụ số liệu minh họa: Dòng có **Nợ** là 100 thì **Số tiền** = 100; Dòng có **Có** là 100 thì **Số tiền** = -100. Xem mục **Công thức tính**.

#### Dòng sao kê ngân hàng: Trường Số tiền theo loại tiền tệ lấy từ đâu?
Cách hỏi khác: Cách tính Số tiền theo loại tiền tệ; Công thức Số tiền theo loại tiền tệ
Số tiền theo loại tiền tệ được tính bằng Số tiền chuyển đổi sang Ngoại tệ dựa trên Tiền tệ sổ nhật ký và Ngày tại Công ty.
Chưa đủ dữ liệu trong tài liệu.
Xem mục Công thức tính.

#### Dòng sao kê ngân hàng: Trường Tiền tệ sổ nhật ký lấy từ đâu?
Cách hỏi khác: Cách lấy Tiền tệ sổ nhật ký; Công thức Tiền tệ sổ nhật ký
Tiền tệ sổ nhật ký lấy từ Tiền tệ của Sổ nhật ký hoặc Tiền tệ của Công ty.
Chưa đủ dữ liệu trong tài liệu.
Xem mục Công thức tính.

#### Dòng sao kê ngân hàng: Kết quả AI được xác định như thế nào?
Cách hỏi khác: Công thức Kết quả AI; Cách tính Kết quả AI
Nếu Mô hình đối soát AI không có, Kết quả AI = False. Nếu Trạng thái bóc tách là 'waiting_extraction', Kết quả AI = 'processing'. Nếu Trạng thái bóc tách là 'error_status', Kết quả AI = 'error'. Nếu Trạng thái bóc tách là 'done', Kết quả AI = 'matched' nếu AI đã khớp chứng từ là True, ngược lại là 'below_threshold'. Các trường hợp khác, Kết quả AI = False.
Chưa đủ dữ liệu trong tài liệu.
Xem mục Công thức tính.

#### Dòng sao kê ngân hàng: Ai có quyền thực hiện nút Validate?
Cách hỏi khác: Ai được bấm Validate; Phân quyền nút Validate
Chưa đủ dữ liệu trong tài liệu.
Xem mục Nút bấm và chức năng.

#### Dòng sao kê ngân hàng: Hệ thống có liên kết với phân hệ nào khi xác nhận?
Cách hỏi khác: Liên kết phân hệ khi xác nhận; Ghi sổ sang kế toán
Khi thực hiện xác nhận trên Dòng sao kê ngân hàng, hệ thống thực hiện tính toán và tạo bút toán hoặc hóa đơn dựa trên logic trao đổi bút toán. Hệ thống thực hiện đối soát dòng sao kê ngân hàng để tạo dòng bút toán.
Chưa đủ dữ liệu trong tài liệu.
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

Tham số cần bật: không có.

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
2. Chọn chứng từ cần xử lý.
3. Nhấn nút Revert reconciliation khi trạng thái là không Đã đối chiếu.
4. Thực hiện các thay đổi cần thiết.
5. Nhấn Save để lưu thay đổi.
Kết quả: Trạng thái đối chiếu của chứng từ được đưa về trạng thái chưa đối chiếu.

### Xác nhận đối chiếu
1. Truy cập menu Đối soát sao kê ngân hàng.
2. Chọn chứng từ cần xử lý.
3. Nhấn nút Validate theo điều kiện trên màn hình.
4. Nhấn Save để lưu thay đổi.
Kết quả: Chứng từ được xác nhận đối chiếu.

### Đánh dấu kiểm tra
1. Truy cập menu Đối soát sao kê ngân hàng.
2. Chọn chứng từ cần xử lý.
3. Nhấn nút To Check theo điều kiện trên màn hình.
4. Nhấn nút Set as Checked theo điều kiện trên màn hình.
5. Nhấn Save để lưu thay đổi.
Kết quả: Chứng từ được đánh dấu kiểm tra.

### Tạo bút toán đối chiếu
1. Truy cập menu Đối soát sao kê ngân hàng.
2. Chọn chứng từ cần xử lý.
3. Nhấn nút Journal Entry.
4. Nhập thông tin vào trường Bút toán.
5. Nhấn Save để lưu thay đổi.
Kết quả: Hệ thống tạo bút toán cho việc đối soát.

### Lấy nhãn trích xuất
1. Truy cập menu Đối soát sao kê ngân hàng.
2. Chọn chứng từ cần xử lý.
3. Nhấn nút Extract Labels.
4. Nhấn Save để lưu thay đổi.
Kết quả: Hệ thống trích xuất các nhãn liên quan.

### Thanh toán đầy đủ thủ công
1. Truy cập menu Đối soát sao kê ngân hàng.
2. Chọn chứng từ cần xử lý.
3. Nhấn nút Full Paid Manually.
4. Nhấn Save để lưu thay đổi.
Kết quả: Hệ thống ghi nhận thanh toán đầy đủ thủ công.

> **Lưu ý:** Các nút **Validate**, **To Check**, **Set as Checked** chỉ hiển thị hoặc hoạt động dựa trên điều kiện hiển thị trên màn hình.

## Kịch bản minh họa

Kịch bản này mô tả quá trình từ khi dòng sao kê chưa được xử lý đến khi hoàn tất đối chiếu thành công.

1. Trạng thái ban đầu: Dòng sao kê ở trạng thái Chưa yêu cầu bóc tách.
2. Bóc tách dữ liệu: Người dùng nhấn nút Extract Labels. Hệ thống chuyển trạng thái sang Đang chờ bóc tách.
3. Xác nhận đối chiếu: Người dùng nhấn nút Validate.
   - Hệ thống kiểm tra các thông tin bắt buộc trên các dòng đối chiếu.
   - Hệ thống kiểm tra sự sai lệch giữa các đối tác được chọn và dữ liệu trích xuất.
   - Hệ thống thực hiện đối chiếu dòng sao kê ngân hàng.
4. Kết quả:
   - Trạng thái dòng sao kê chuyển sang Đã hoàn thành.
   - Hệ thống tạo bút toán Nợ/Có dựa trên các trường cấu hình.
   - Hệ thống tạo bút toán hoặc hóa đơn dựa trên logic trao đổi bút toán.
   - Hệ thống tạo dòng bút toán để đối soát dòng sao kê ngân hàng.

Số liệu minh họa:
- Dòng có Nợ là 100, Số tiền = 100.
- Dòng có Có là 100, Số tiền = -100.
- Số tiền theo loại tiền tệ được tính toán dựa trên Tiền tệ sổ nhật ký và Ngày tại Công ty.
- Số tiền còn lại = 100 - (Số tiền theo loại tiền tệ).

### Kịch bản gỡ bỏ đối chiếu

Kịch bản này mô tả việc hoàn tác khi một dòng sao kê đã được đối chiếu nhưng cần thay đổi thông tin.

1. Trạng thái ban đầu: Dòng sao kê ở trạng thái Đã đối chiếu.
2. Gỡ bỏ đối chiếu: Người dùng nhấn nút Revert reconciliation.
3. Xử lý hệ thống:
   - Hệ thống gỡ bỏ sự đối chiếu trên các dòng của dòng sao kê ngân hàng.
   - Hệ thống xóa các bản ghi thanh toán liên quan.
   - Hệ thống cập nhật lại các dòng của dòng sao kê ngân hàng về trạng thái ban đầu:
     - Thiết lập trường kiểm tra là False.
     - Xóa danh sách các dòng hiện tại và tạo mới các dòng dựa trên giá trị mặc định.
   - Hệ thống cập nhật trường thông tin widget dòng đối chiếu thành False.
4. Kết quả:
   - Trạng thái đối chiếu của dòng sao kê ngân hàng và các dòng liên quan trở về trạng thái chưa đối chiếu.
   - Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

> **Lưu ý:** Các bút toán Nợ/Có được ghi nhận dựa trên các trường cấu hình tương ứng.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (44 trường); 7 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Bút toán | Journal Entry | Liên kết với bút toán sổ nhật ký. | Chuẩn Odoo |
| Sao kê | Statement | Liên kết với sao kê ngân hàng. | Chuẩn Odoo |
| Số thứ tự | Sequence | Số thứ tự của giao dịch. | Chuẩn Odoo |
| Đối tác | Partner | Chọn đối tác thực hiện giao dịch. | Chuẩn Odoo |
| Số tài khoản ngân hàng | Bank Account Number | Nhập số tài khoản ngân hàng. | Chuẩn Odoo |
| Tên đối tác | Partner Name | Nhập tên đối tác. | Chuẩn Odoo |
| Loại giao dịch | Transaction Type | Chọn loại giao dịch. | Chuẩn Odoo |
| Nhãn | Label | Nhập nhãn cho giao dịch. | Chuẩn Odoo |
| Tiền tệ sổ nhật ký | Journal Currency | Chọn loại tiền tệ của sổ nhật ký. | Chuẩn Odoo |
| Số tiền | Amount | - | Chuẩn bị ghi đè |
| Ngoại tệ | Foreign Currency | Chọn loại ngoại tệ nếu có. | Chuẩn Odoo |
| Số tiền theo loại tiền tệ | Amount in Currency | Nhập số tiền theo loại ngoại tệ. | Chuẩn Odoo |
| Mã quốc gia | Country Code | Nhập mã quốc gia. | Chuẩn Odoo |
| Thông tin nội bộ | Internal Reference | Nhập thông tin nội bộ. | Chuẩn Odoo |
| Đã đối chiếu | Is Reconciled | Đánh dấu giao dịch đã đối chiếu. | Chuẩn Odoo |
| Chi tiết giao dịch | Transaction Details | - | Chuẩn Odoo |
| Bank Connector Transaction | Bank Connector Transaction | - | Tùy chỉnh Xboss |
| Bank Connector Account | Bank Connector Account | - | Tùy chỉnh Xboss |
| D Bank Connector Connection Id | D Bank Connector Connection Id | - | Tùy chỉnh Xboss |
| D Bank Connector Provider Id | D Bank Connector Provider Id | - | Tùy chỉnh Xboss |
| External Transaction ID | External Transaction ID | - | Tùy chỉnh Xboss |
| Is currency_id different from the currency_id | Is currency_id different from the currency_id | Xác định loại tiền tệ có khác biệt. | Tùy chỉnh Xboss |
| Độ chính xác Phân tích | Analytic Precision | - | Tùy chỉnh Xboss |
| Có | Credit | Nhập số tiền bên Có. | Tùy chỉnh Xboss |
| Nợ | Debit | Nhập số tiền bên Nợ. | Tùy chỉnh Xboss |
| Import ID | Import ID | Nhập mã định danh nhập khẩu. | Tùy chỉnh Xboss |
| Khóa trùng import | Khóa trùng import | Nhập mã tham chiếu giao dịch. | Tùy chỉnh Xboss |
| Tiền ra (sao kê) | Tiền ra (sao kê) | Nhập số tiền ra từ sao kê. | Tùy chỉnh Xboss |
| Tiền vào (sao kê) | Tiền vào (sao kê) | Nhập số tiền vào từ sao kê. | Tùy chỉnh Xboss |
| Số dư dòng (sao kê) | Số dư dòng (sao kê) | Nhập số dư dòng từ sao kê. | Tùy chỉnh Xboss |
| Số hóa đơn bóc tách | Extracted Invoice Number | Nhập số hóa đơn bóc tách. | Tùy chỉnh Xboss |
| Số hợp đồng bóc tách | Extracted Contract Number | Nhập số hợp đồng bóc tách. | Tùy chỉnh Xboss |
| Đợt thanh toán bóc tách | Extracted Payment Tranche | Nhập đợt thanh toán bóc tách. | Tùy chỉnh Xboss |
| Dự án bóc tách | Extracted Project | Nhập tên dự án bóc tách. | Tùy chỉnh Xboss |
| Văn bản số tiền bóc tách | Extracted Amount Text | Nhập văn bản số tiền bóc tách. | Tùy chỉnh Xboss |
| % khớp tốt nhất | Best Match % | - | Tùy chỉnh Xboss |
| Ưu tiên khớp bóc tách | Extract Match Priority | - | Tùy chỉnh Xboss |
| Từ khóa bộ lọc bóc tách | Extract Filter Keywords | - | Tùy chỉnh Xboss |
| Trạng thái bóc tách | Extract state | - | Tùy chỉnh Xboss |
| Chi tiết trạng thái bóc tách | Extract status | - | Tùy chỉnh Xboss |
| Mã lần import AI | AI Import Reference | Nhóm các dòng dữ liệu trong cùng một lần nhập liệu AI. | Tùy chỉnh Xboss |
| AI đã khớp chứng từ | AI Matched | Đánh dấu chứng từ đã được AI khớp hóa thành công. | Tùy chỉnh Xboss |
| Mô hình đối soát AI | AI Reconcile Model | Chọn mô hình đối soát AI được sử dụng cho dòng dữ liệu này. | Tùy chỉnh Xboss |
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
| Số hóa đơn | Số hóa đơn được ưu tiên khớp trước. |
| Hợp đồng + Đợt + Dự án | Hợp đồng, Đợt và Dự án được ưu tiên khớp trước. |
| Khớp kết hợp một phần | Khập kết hợp một phần được ưu tiên. |
| Điều kiện đơn lẻ | Điều kiện đơn lẻ được ưu tiên. |
| Không có quy tắc khớp | Không có quy hiện thị quy tắc khớp. |

Giá trị của Trạng thái bóc tách:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Chưa yêu cầu bóc tách | Chưa yêu cầu bóc tách. |
| Đang chờ bóc tách | - |
| Đã xảy ra lỗi | Đã xảy ra lỗi. |
| Đã hoàn thành | Đã hoàn thành. |

Giá trị của Kết quả AI:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| AI đang xử lý | AI đang xử lý. |
| AI đã khớp | AI đã khớp. |
| Dưới ngưỡng | Dười ngưỡng. |
| AI lỗi | AI lỗi. |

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
  1. Hệ thống kiểm tra các thông tin bắt buộc trên các dòng đối chiếu. Nếu thiếu thông tin, hệ thống báo "Please fill in the required information before validating:".
  2. Hệ thống kiểm tra sự sai lệch giữa các đối tác được chọn và dữ liệu trích xuất. Nếu có sai lệch, hệ thống hiển thị thông báo xác nhận.
  3. Hệ thống thực hiện đối chiếu dòng sao kê ngân hàng.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái Đã hoàn thành; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Revert reconciliation
- Kích hoạt: nút Revert reconciliation trên Dòng sao kê ngân hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Đã đối chiếu
- Các bước xử lý:
  1. Hệ thống thực hiện gỡ bỏ sự đối chiếu trên các dòng của dòng sao kê ngân hàng.
  2. Hệ thống xóa các bản ghi thanh toán liên quan.
  3. Hệ thống cập nhật lại các dòng của dòng sao kê ngân hàng về trạng thái ban đầu:
     - Thiết lập trường kiểm tra là False.
     - Xóa danh sách các dòng hiện tại và tạo mới các dòng dựa trên giá trị mặc định.
  4. Hệ thống cập nhật trường thông tin widget dòng đối chiếu thành False.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đối chiếu của dòng sao kê ngân hàng trở về trạng thái chưa đối chiếu; trạng thái đối chiếu của các dòng liên quan trở về trạng thái chưa đối chiếu; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### To Check
- Kích hoạt: nút To Check trên Dòng sao kê ngân hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Đánh dấu trạng thái To Check là True
  2. Kiểm tra điều kiện có thể đối chiếu
  3. Kiểm tra các trường bắt buộc của dòng đối chiếu
  4. Thực hiện đối chiếu dòng sao kê ngân hàng
  5. Nếu không có thông báo bỏ qua lỗi bóc tách và có cảnh báo lỗi bóc tách, hệ thống tạo cửa sổ xác nhận đối chiếu
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trường To Check đổi giá trị; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Set as Checked
- Kích hoạt: nút Set as Checked trên Dòng sao kê ngân hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống thiết lập trường Đánh dấu kiểm tra thành False
  2. Hệ thống làm mới dữ liệu trên màn hình cho trường Đánh dấu kiểm tra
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
  2. Nếu không có nội dung để bóc tách, hệ thống cập nhật trạng thái thành Đã xảy ra lỗi và nội dung bóc tách là No content.
  3. Hệ thống thực hiện bóc tách dựa trên các quy tắc từ khóa và biểu thức chính quy.
  4. Hệ thống kiểm tra sự hiện diện của các thông tin cốt lõi bao gồm Số hóa đơn, Số hợp đồng, Đợt thanh toán và Tên dự án.
  5. Hệ thống ưu tiên sử dụng kết quả từ từ khóa và biểu thức chính quy để đảm bảo tốc độ phản hồi giao diện.
- Dữ liệu tự lấy: chưa xác định [?] lấy từ chưa xác định [?]
- Kết quả: trạng thái bóc tách cập nhật; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Journal Entry
- Kích hoạt: nút Journal Entry trên Dòng sao kê ngân hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống mở giao diện bút toán tương ứng với dòng sao kê hiện tại.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]; chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Thanh toán toàn bộ theo tham chiếu thủ công trên Dòng sao kê ngân hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: chưa xác định [?]
- Các bước xử lý:
  1. Hệ thống kiểm tra trường Tham chiếu thủ công trong widget dòng đối chiếu. Nếu không có dữ liệu, hệ thống dừng xử lý.
  2. Hệ thống lấy danh sách các dòng bút toán từ widget dòng đối chiếu.
  3. Hệ thống xác định các dòng có Tham chiếu thủ công trùng với giá trị trong widget và có số tiền gốc chưa thanh toán.
  4. Hệ thống xác định loại tiền tệ và đơn vị tiền tệ của công ty cho từng dòng.
  5. Hệ thống tính toán số tiền tối đa có thể thanh toán dựa trên số dư còn lại của dòng bút toán.
  6. Hệ thống xác định các dòng thanh khoản, dòng đối ứng và dòng bù trừ từ chứng từ thanh toán liên quan.
  7. Hệ thống tính toán tổng số tiền cần thanh toán sau khi quy đổi về loại tiền tệ của dòng bút toán.
  8. Hệ thống tạo dòng bút toán mới với số tiền tối đa được phép, đảm bảo không vượt quá số dư còn lại.
  9. Hệ thống thực hiện khớp nối dựa trên số tiền đã tính toán.
- Dữ liệu tự lấy: các dòng bút toán lấy từ widget dòng đối chiếu
- Kết quả: cập nhật trạng thái dòng sao kê; sinh bút toán mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Tạo mới
- Kích hoạt: tự động khi tạo mới
- Ai được chạy: không có
- Điều kiện trước: không có
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu dòng sao kê có thông tin sổ nhật ký nhưng thiếu thông tin nhật ký, hệ thống sẽ tự động lấy thông tin nhật ký từ sổ sao kê tương ứng.
  2. Hệ thống kiểm tra nếu dòng sao kê có thông tin loại tiền tệ nước ngoài nhưng trùng với loại tiền tệ của sổ nhật ký, hệ thống sẽ xóa thông tin loại tiền tệ nước ngoài và đưa số tiền ngoại tệ về 0.
  3. Hệ thống thiết lập loại bút toán là "Nhập" (entry).
  4. Hệ thống lưu trữ thông tin tài khoản đối ứng để xử lý sau khi tạo.
  5. Hệ thống thực hiện tạo dòng sao kê.
  6. Hệ thống tính toán lại số dư bắt đầu của sổ sao kê nếu không nằm trong chế độ kiểm thử hoặc có cấu hình tạo sổ trước giao dịch.
  7. Hệ thống tính toán lại số tiền nếu có cấu hình nhập từ tệp tin.
  8. Hệ thống kiểm tra số tài khoản trên dòng sao kê:
    - Nếu có số tài khoản nhưng chưa có tài khoản ngân hàng của đối tác, hệ thống tìm kiếm tài khoản ngân hàng của đối tác dựa trên số tài khoản. Nếu tìm thấy, hệ thống cập nhật tài khoản ngân hàng và đối tác cho bút toán.
    - Nếu số tài khoản trên dòng sao kê khác với số tài khoản của tài khoản ngân hàng đối tác hiện tại, hệ thống xóa liên kết tài khoản ngân hàng của đối tác trên bút toán.
- Dữ liệu tự lấy: nhật ký lấy từ sổ sao kê; loại bút toán lấy từ hệ thống; số tiền lấy từ hệ thống (nếu không nhập)
- Kết quả: tạo mới dòng sao kê ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

## Công thức tính

Số tiền
*   Công thức:
    *   Nếu dòng có Có, Số tiền = Có * (-1)
    *   Nếu dòng có Nợ, Số tiền = Nợ
    *   Trường hợp khác, Số tiền = 0
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Nếu dòng không có cả Có và Nợ, hệ thống mặc định Số tiền là 0.

Số tiền theo loại tiền tệ
*   Công thức: Số tiền theo loại tiền tệ = Số tiền chuyển đổi sang Ngoại tệ dựa trên Tiền tệ sổ nhật ký và Ngày tại Công ty
*   Làm tròn: Không có
*   Ngày: Ngày
*   Tỷ giá: Lấy theo Ngày
*   Trường hợp biên: Nếu không có Ngoại tệ, Số tiền theo loại tiền tệ là False.

Số tiền còn lại
*   Công thức: Số tiền còn lại = Số tiền - Số tiền theo loại tiền tệ
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Không có

Tiền tệ sổ nhật ký
*   Công thức: Tiền tệ sổ nhật ký = Tiền tệ của Sổ nhật ký hoặc Tiền tệ của Công ty
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Không có

Tiền tệ khác với Tiền tệ của Công ty
*   Công thức: Tiền tệ khác với Tiền tệ của Công ty = (Tiền tệ sổ nhật ký khác Ngoại tệ)
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Không có

Kết quả AI
*   Công thức:
    *   Nếu Mô hình đối soát AI không có, Kết quả AI = False
    *   Nếu Trạng thái bóc tách là 'waiting_extraction', Kết quả AI = 'processing'
    *   Nếu Trạng thái bóc tách là 'error_status', Kết quả AI = 'error'
    *   Nếu Trạng thái bóc tách là 'done', Kết quả AI = 'matched' nếu AI đã khớp chứng từ là True, ngược lại là 'below_threshold'
    *   Trường hợp khác, Kết quả AI = False
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Không có

Khóa trùng import
*   Công thức: Khóa trùng import = Hàm tính toán dựa trên trường Ref
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Chưa xác định [?]

Số dư hiện tại
*   Công thức: Không có
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Chưa xác định [?]

Đã đối chiếu
*   Công thức: Chưa xác định [?]
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Chưa xác định [?]

Thông tin nội bộ
*   Công thức: Chưa xác định [?]
*   Làm tròn: Không có
*   Ngày: Không có
*   Tỷ giá: Không có
*   Trường hợp biên: Chưa xác định [?]

Ví dụ minh họa
*   Số liệu minh họa:
    *   Dòng có Nợ là 100, Số tiền = 100.
    *   Dòng có Có là 100, Số tiền = -100.
    *   Dòng không có Nợ và Có, Số tiền = 0.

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
Người dùng có thể thêm dữ liệu vào dòng sao kê ngân hàng khi trạng thái là Chưa yêu cầu bóc tách.

Xóa dữ liệu
Người dùng có thể xóa dòng sao kê ngân hàng khi trạng thái là Chưa yêu cầu bóc tách.

> **Lưu ý:** Hệ thống kiểm tra đồng nhất giữa loại tiền tệ và số tiền. Hệ thống báo lỗi nếu người dùng nhập số tiền ở loại tiền tệ khác mà không định nghĩa loại tiền tệ đó, hoặc nhập loại tiền tệ mà không có số tiền.

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Hệ thống có cấu hình chạy tự động cho nghiệp vụ trích xuất dòng sao kê ngân hàng bằng AI.

Cấu hình chạy tự động
- Tên nghiệp vụ: Bank Statement: AI Extract Pending Lines (Daily 07:00 AM)
- Tần suất: 1 ngày
- Trạng thái hoạt động: Không hoạt động
- Số lượng bản ghi xử lý: 20
- Điều kiện chọn bản ghi: Không có
- Cập nhật bắt buộc: Không
- Xử lý lỗi: Chưa xác định [?]

Hành động tự động
- Hành động: Hệ thống thực hiện trích xuất các dòng sao kê còn đang chờ xử lý.
- Bản ghi bị tác động: Các dòng sao kê ngân hàng.
- Người nhận: Chưa xác định [?].

Thông báo và theo dõi
- Email: Chưa xác định [?].
- Việc cần làm: Chưa xác định [?].
- Theo dõi thay đổi: Chưa xác định [?].
- Tác động phụ: Chưa xác định [?].

## Liên kết phân hệ khác

Mức tin cậy: [Code]

Khi thực hiện xác nhận trên Dòng sao kê ngân hàng, hệ thống thực hiện các liên kết sau:

### Xác nhận đối soát khi nhãn bóc tách không khớp
Khi người dùng thực hiện xác nhận, hệ thống kiểm tra các trường bắt buộc trong dòng đối soát. Nếu phát hiện cảnh báo về việc trích xuất không khớp, hệ thống tạo cửa sổ Xác nhận đối soát khi nhãn bóc tách không khớp.

### Bút toán hoặc hóa đơn
Hệ thống thực hiện tính toán và tạo bút toán hoặc hóa đơn dựa trên logic trao đổi bút toán.

### Dòng bút toán
Hệ thống thực hiện đối soát dòng sao kê ngân hàng để tạo dòng bút toán.

> **Lưu ý:** Các bút toán Nợ/Có được ghi nhận dựa trên các trường cấu hình tương ứng.

Các hành vi khác chưa xác định [?].

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Show Accounting Features - Readonly | có | - | - | - |
| Billing | có | - | - | - |
| Show Full Accounting Features | có | có | có | có |

Mức tin cậy: [UI]

Hệ thống áp dụng quyền truy cập dựa trên nhóm người dùng và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng kế toán có quyền xem, tạo, chỉnh sửa và xóa bản ghi dòng báo cáo ngân hàng. Các nhóm khác như Người dùng hóa đơn và Người dùng chỉ đọc chỉ có quyền xem.

Quy tắc lọc bản ghi áp dụng cho mọi người, chỉ cho phép xem dữ liệu thuộc công ty đang chọn. Vì model có trường công ty và có quy tắc lọc theo công ty, dữ liệu được bảo vệ chặt chẽ giữa các đơn vị. Các trường, nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng.

Hệ thống thực hiện một số chức năng vượt phân quyền để đảm bảo vận hành như tìm hoặc tạo tài khoản ngân hàng, chuẩn bị giá trị mặc định cho dòng báo cáo, đồng bộ hóa với chứng từ và chạy các tác vụ tự động.

> **Lưu ý:** Các quyền cụ thể cho từng vai trò khác ngoài nhóm kế toán chưa xác định [?].

## Các thành phần liên quan

Không có model phụ dạng dòng chi tiết.

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/account_bank_statement_line.md](../../_tech/ke_toan_tai_chinh/account_bank_statement_line.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
