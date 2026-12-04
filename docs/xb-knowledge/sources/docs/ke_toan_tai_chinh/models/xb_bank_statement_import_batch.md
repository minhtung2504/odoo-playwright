---
title: xb.bank.statement.import.batch
linh_vuc: Kế toán & Tài chính
loai: chung_tu
model: xb.bank.statement.import.batch
do_tin_cay: Code+View
cap_nhat: 2026-11-27
---
# xb.bank.statement.import.batch

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-27 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Quản lý các tệp sao kê ngân hàng đã nhập vào hệ thống
- [Ai thao tác](#phân-quyền): Người dùng thuộc nhóm Nhóm kế toán
- [Quy trình](#quy-trình): Nháp đến Đã preview và Đã import hoặc Lỗi
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Đối soát công nợ, Mở sao kê, Mở sổ nhật ký ngân hàng, Re-run AI on errors, Re-run AI on all
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### xb.bank.statement.import.batch: Lô nhập sao kê: Nút Re-run AI on errors làm gì?
Cách hỏi khác: Chức năng của nút Re-run AI on errors là gì?; Bấm nút Re-run AI on errors thì hệ thống xử lý thế nào?
<đáp: Hệ thống thực hiện chạy lại AI cho các dòng lỗi. Hệ thống sẽ kiểm tra quyền của người dùng, kiểm tra các dòng đang trong trạng thái chờ hoặc đang chạy để báo lỗi nếu cần, sau đó lọc các dòng chưa được đối soát và lọc tiếp các dòng có mô hình đối soát AI đang ở trạng thái lỗi để đưa vào hàng đợi đối soát AI. Nếu không có dòng nào thỏa mãn điều kiện hoặc không có mô hình đối soát AI nào khớp, hệ thống sẽ báo lỗi tương ứng.>
Xem mục Nút bấm và chức năng

#### xb.bank.statement.import.batch: Lô nhập sao kê: Tại sao không thể chạy lại AI khi hệ thống đang xử lý?
Cách hỏi khác: Tại sao báo lỗi khi bấm Re-run AI?; Vì sao không chạy được AI khi đang có dòng chờ?
<đáp: Hệ thống sẽ báo lỗi nếu phát hiện có dòng đang trong trạng thái chờ hoặc đang chạy đối soát. Thông báo lỗi cụ thể là: "The AI is still reconciling these imports, wait until it is done: [tên các dòng]".>
Xem mục Nút bấm và chức năng

#### xb.bank.statement.import.batch: Lô nhập sao kê: Nút Re-run AI on all có tác động gì đến các gợi ý hiện tại?
Cách hỏi khác: Chạy lại AI trên tất cả có thay thế gợi ý cũ không?; Nút Re-run AI on all làm gì?
<đáp: Hệ thống thực hiện chạy lại AI cho tất cả các dòng chưa được đối soát. Khi nhấn nút này, hệ thống sẽ hiển thị thông báo xác nhận rằng các gợi ý AI hiện tại sẽ bị thay thế.>
Xem mục Nút bấm và chức năng

#### xb.bank.statement.import.batch: Lô nhập sao kê: Làm sao nếu chọn sai sổ nhật ký khi nhấn nút Mở sổ nhật ký ngân hàng?
Cách hỏi khác: Làm sao nếu chọn sai sổ nhật ký?; Có cách nào sửa nếu chọn sai sổ nhật ký không?
<đáp: Chưa đủ dữ liệu trong tài liệu [?].>
Xem mục Nút bấm và chức năng

#### xb.bank.statement.import.batch: Lô nhập sao kê: Khi nào hệ thống báo lỗi không có dòng nào để chạy lại AI?
Cách hỏi khác: Tại sao báo lỗi không có dòng nào để chạy lại?; Điều kiện nào dẫn đến lỗi không có dòng để chạy lại?
<đáp: Hệ thống báo lỗi "There is no unreconciled line to re-run the AI on." nếu sau khi lọc các dòng chưa được đối soát mà không có dòng nào thỏa mãn điều kiện. Điều này xảy ra khi thực hiện cả hai chức năng Re-run AI on errors và Re-run AI on all.>
Xem mục Nút bấm và chức năng

#### xb.bank.statement.import.batch: Lô nhập sao kê: Nút Mở sao kê thực hiện chức năng gì?
Cách hỏi khác: Bấm nút Mở sao kê thì hệ thống làm gì?; Chức năng của nút Mở sao kê là gì?
<đáp: Hệ thống thực hiện mở sao kê. Điều kiện để thực hiện là chứng từ phải có trạng thái không Sao kê.>
Xem mục Hướng dẫn thao tác

#### xb.bank.statement.import.batch: Lô nhập sao kê ngân hàng: Khi chạy lại AI trên tất cả, hệ thống có thay thế các gợi ý hiện tại không?
Cách hỏi khác: Re-run AI on all thay thế gợi ý; Chạy lại AI trên tất cả có thay thế không
Xem mục Re-run AI on all
Có, hệ thống sẽ thay thế các gợi ý AI hiện tại. Khi nhấn nút Re-run AI on all, hệ thống hiển thị xác nhận: Re-run the AI on every unreconciled line of this import? The current AI suggestions will be replaced.

#### xb.bank.statement.import.batch: Lô nhập sao kê ngân hàng: Các trường nào tự động điền khi tạo mới?
Cách hỏi khác: Tự động điền khi tạo mới; Giá trị mặc định khi tạo mới
Xem mục Giá trị tự động điền
Các trường sau sẽ tự động điền: Source Channel mặc định là File Excel, State mặc định là Nháp, Chế độ import mặc định là 1 tài khoản ngân hàng.

#### xb.bank.statement.import.batch: Lô nhập sao kê ngân hàng: Ai có quyền thực hiện các chức năng chạy lại AI?
Cách hỏi khác: Quyền chạy lại AI; Ai được chạy Re-run AI
Xem mục Phân quyền
Người dùng thuộc nhóm quyền re reconcile ai được thực hiện. Các nút Chạy lại AI trên lỗi và Chạy lại AI trên tất cả bị ẩn đối với các nhóm không được cấp quyền.

#### xb.bank.statement.import.batch: Lô nhập sao kê ngân hàng: Khi lưu chứng từ, các trường nào được hệ thống tự động gán giá trị?
Cách hỏi khác: Tự động gán giá trị khi lưu; Trường tự điền khi lưu
Xem mục Giá trị tự động điền
Hệ thống tự động gán giá trị cho trường Currency Id và Company Id khi lưu.

#### xb.bank.statement.import.batch: Lô nhập sao kê ngân hàng: Hệ thống có cho phép sửa đổi các trường nào khi trạng thái là Đã import không?
Cách hỏi khác: Sửa trường nào khi Đã import; Chỉnh sửa khi Đã import
Xem mục Sửa và xóa theo trạng thái
Không, các trường Connector Id, Sao kê, Statement Lines, Statement Id, File sao kê gốc và Source File Sha256 đều không cho sửa tay khi ở trạng thái Đã import.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

### Cấu hình trước khi dùng

Truy cập vào menu Invoicing ‣ Banking & Cash ‣ Sao kê ngân hàng ‣ Lịch sử import để quản lý các tệp sao kê đã nhập vào hệ thống.

Các danh mục cần khai báo trước bao gồm:
* Format Id
* Sổ nhật ký ngân hàng
* Connector Id
* Currency Id
* Company Id
* Statement Id

Các tham số cần bật: không có.

Cách cấp số chứng từ: không có.

## Quy trình

Nháp -> Đã preview -> Đã import / Lỗi

| Từ | Sang | Nút hoặc tự động | Ai | Điều kiện |
| :--- | :--- | :--- | :--- | :--- |
| Nháp | Đã preview | Đối soát công nợ | - | Trạng thái khác Đã import |
| Nháp | Đã preview | Mở sao kê | - | Không Sao kê |
| Nháp | Đã preview | Mở sổ nhật ký ngân hàng | - | Chế độ import khác Nhiều tài khoản ngân hàng hoặc không Sổ nhật ký ngân hàng |
| Nháp | Đã preview | Re-run AI on errors | Nhóm quyền re reconcile ai | Không Ai Error Line Count hoặc AI đối soát thuộc (Đã gửi AI đối soát, AI đang đối soát) |
| Nháp | Đã preview | Re-run AI on all | Nhóm quyền re reconcile ai | Trạng thái khác Đã import hoặc AI đối soát thuộc (Đã gửi AI đối soát, AI đang đối soát) |

> **Lưu ý:** Khi nhấn nút Re-run AI on all, hệ thống hiển thị xác nhận: Re-run the AI on every unreconciled line of this import? The current AI suggestions will be replaced.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Truy cập menu Lịch sử import.
2. Chọn tạo mới chứng từ.
3. Nhập các thông tin bắt buộc:
   - Name
   - Sổ nhật ký ngân hàng
   - State
   - Chế độ import
4. Lưu chứng từ.

### Đối soát công nợ
1. Chọn chứng từ có trạng thái khác Đã import.
2. Nhấn nút Đối soát công nợ.
3. Hệ thống thực hiện đối soát công nợ.

### Mở sao kê
1. Chọn chứng từ có trạng thái không Sao kê.
2. Nhấn nút Mở sao kê.
3. Hệ thống thực hiện mở sao kê.

### Mở sổ nhật ký ngân hàng
1. Chọn chứng từ có Chế độ import khác Nhiều tài khoản ngân hàng hoặc không Sổ nhật ký ngân hàng.
2. Nhấn nút Mở sổ nhật ký ngân hàng.
3. Hệ thống thực hiện mở sổ nhật ký ngân hàng.

### Re-run AI on errors
1. Chọn chứng từ có trạng thái không Ai Error Line Count hoặc AI đối soát thuộc (Đã gửi AI đối soát, AI đang đối soát).
2. Nhấn nút Re-run AI on errors.
3. Hệ thống thực hiện chạy lại AI cho các dòng lỗi.

### Re-run AI on all
1. Chọn chứng từ có trạng thái khác Đã import hoặc AI đối soát thuộc (Đã gửi AI đối soát, AI đang đối soát).
2. Nhấn nút Re-run AI on all.
3. Xác nhận thông báo: Re-run the AI on every unreconciled line of this import? The current AI suggestions will be replaced.
4. Hệ thống thực hiện chạy lại AI cho tất cả các dòng chưa đối soát.

## Kịch bản minh họa

Kịch bản này áp dụng khi người dùng nhập một lô sao kê chỉ chứa một bản ghi duy nhất và hệ thống được cấu hình để mở trực tiếp giao diện chi tiết.

1. Người dùng tạo lô nhập sao kê với trạng thái Nháp.
2. Người dùng nhấn nút Mở báo cáo sao kê.
3. Hệ thống kiểm tra số lượng sao kê trong lô và xác định chỉ có duy nhất 1 sao kê.
4. Hệ thống mở trực tiếp giao diện chi tiết của sao kê đó.
5. Người dùng nhấn nút Đối soát công nợ.
6. Hệ thống gọi quy trình xử lý đối soát dựa trên nhật ký và các dòng giao dịch của sao kê.
7. Người dùng nhấn nút Mở sổ nhật ký (với điều kiện Chế độ nhập khác Nhiều tài khoản ngân hàng hoặc không Sổ nhật ký ngân hàng).
8. Hệ thống kiểm tra số lượng sổ nhật ký được chọn và mở giao diện biểu mẫu của sổ nhật ký đó.

Số liệu minh họa:
- Số lượng sao kê trong lô: 1
- Trạng thái ban đầu: Nháp
- Kết quả: Mở giao diện chi tiết sao kê và giao diện biểu mẫu sổ nhật ký.

### Nhập lô sao kê có nhiều bản ghi và yêu cầu đối soát lại bằng AI
Kịch bản này áp dụng khi lô sao kê có nhiều bản ghi và người dùng muốn chạy lại quy trình đối soát tự động bằng AI.

1. Người dùng tạo lô nhập sao kê với trạng thái Nháp.
2. Người dùng nhấn nút Re-run AI on errors (với điều kiện không có dòng lỗi hoặc AI đối soát thuộc trạng thái Đã gửi AI đối soát, AI đang đối soát).
3. Hệ thống thực hiện xử lý đối soát dựa trên AI cho các dòng lỗi.
4. Người dùng nhấn nút Re-run AI on all.
5. Hệ thống hiển thị xác nhận: Re-run the AI on every unreconciled line of this import? The current AI suggestions will be replaced.
6. Người dùng xác nhận để hệ thống chạy lại đối soát cho toàn bộ các dòng chưa đối soát.
7. Người dùng nhấn nút Đối soát công nợ để hệ thống gọi quy trình xử lý đối soát dựa trên nhật ký và các dòng giao dịch của sao kê.

Số liệu minh họa:
- Trạng thái ban đầu: Nháp
- Trạng thái sau khi nhấn nút: Đã preview
- Kết quả: Hệ thống cập nhật gợi ý đối soát từ AI.

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (30 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Name | Name | Tên của bản ghi. | Tùy chỉnh Xboss |
| Format Id | Format Id | Chọn định dạng dữ liệu. | Tùy chỉnh Xboss |
| Sổ nhật ký ngân hàng | Bank Journal | Chọn sổ nhật ký ngân hàng. | Tùy chỉnh Xboss |
| Số tài khoản | Account No | Số tài khoản. | Tùy chỉnh Xboss |
| Số tài khoản | Account No(s) | Số tài khoản. | Tùy chỉnh Xboss |
| Sổ nhật ký ngân hàng | Bank Journal(s) | Chọn các sổ nhật ký ngân hàng. | Tùy chỉnh Xboss |
| Sổ nhật ký ngân hàng | Journal Names | Danh sách tên sổ nhật ký ngân hàng. | Tùy chỉnh Xboss |
| Connector Id | Connector Id | Chọn bộ kết nối. | Tùy chỉnh Xboss |
| Source Channel | Source Channel | Chọn kênh nguồn dữ liệu. | Tùy chỉnh Xboss |
| Filename | Filename | Tên tệp tin. | Tùy chỉnh Xboss |
| State | State | Trạng thái của bản ghi. | Tùy chỉnh Xboss |
| Opening Balance | Opening Balance | Số dư đầu kỳ. | Tùy chỉnh Xboss |
| Closing Balance | Closing Balance | Số dư cuối kỳ. | Tùy chỉnh Xboss |
| Currency Id | Currency Id | Chọn loại tiền tệ. | Tùy chỉnh Xboss |
| Company Id | Company Id | Chọn công ty. | Tùy chỉnh Xboss |
| Số dòng | Line Count | Số lượng dòng dữ liệu. | Tùy chỉnh Xboss |
| Chế độ import | Import Mode | Chọn chế độ nhập liệu. | Tùy chỉnh Xboss |
| Sao kê | Statement | Chọn các bản sao kê. | Tùy chỉnh Xboss |
| Statement Lines | Statement Lines | Chọn các dòng sao kê. | Tùy chỉnh Xboss |
| Statement Id | Statement Id | Chọn bản sao kê. | Tùy chỉnh Xboss |
| Error Message | Error Message | Nội dung thông báo lỗi. | Tùy chỉnh Xboss |
| Metadata Json | Metadata Json | Dữ liệu bổ sung từ tệp tin. | Tùy chỉnh Xboss |
| File sao kê gốc | File sao kê gốc | Tệp tin sao kê gốc. | Tùy chỉnh Xboss |
| Source File Sha256 | Source File Sha256 | Mã băm của tệp tin. | Tùy chỉnh Xboss |
| Cảnh báo | Cảnh báo | Nội dung cảnh báo. | Tùy chỉnh Xboss |
| Từ ngày | From Date | Ngày bắt đầu. | Tùy chỉnh Xboss |
| Đến ngày | To Date | Ngày kết thúc. | Tùy chỉnh Xboss |
| Line Ids | Line Ids | Danh sách các dòng dữ liệu. | Tùy chỉnh Xboss |
| AI đối soát | AI Reconciliation | Trạng thái đối soát bằng AI. | Tùy chỉnh Xboss |
| Ai Error Line Count | Ai Error Line Count | Số lượng dòng lỗi từ AI. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Name | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Format Id | Người dùng nhập | - | - | Luôn sửa được |
| Sổ nhật ký ngân hàng | Người dùng nhập | - | Luôn bắt buộc | Luôn sửa được |
| Số tài khoản | Tự tính | tự tính | - | Luôn sửa được |
| Số tài khoản | Tự tính | tự tính | - | Luôn sửa được |
| Sổ nhật ký ngân hàng | Tự tính | tự tính từ Sổ nhật ký ngân hàng | - | Luôn sửa được |
| Sổ nhật ký ngân hàng | Tự tính | tự tính | - | Luôn sửa được |
| Connector Id | Hệ thống điền | - | - | Không sửa tay |
| Source Channel | Người dùng nhập | mặc định File Excel | Luôn bắt buộc | Luôn sửa được |
| Filename | Người dùng nhập | - | - | Luôn sửa được |
| State | Người dùng nhập | mặc định Nháp | Luôn bắt buộc | Luôn sửa được |
| Opening Balance | Người dùng nhập | - | - | Luôn sửa được |
| Closing Balance | Người dùng nhập | - | - | Luôn sửa được |
| Currency Id | Tự tính | tự tính từ Sổ nhật ký ngân hàng (có lưu) | - | Luôn sửa được |
| Company Id | Tự tính | tự tính từ Sổ nhật ký ngân hàng (có lưu) | - | Luôn sửa được |
| Số dòng | Người dùng nhập | - | - | Luôn sửa được |
| Chế độ import | Người dùng nhập | mặc định 1 tài khoản ngân hàng | Luôn bắt buộc | Luôn sửa được |
| Sao kê | Hệ thống điền | - | - | Không sửa tay |
| Statement Lines | Hệ thống điền | - | - | Không sửa tay |
| Statement Id | Tự tính | tự tính từ Sao kê | - | Không sửa tay (tự tính hoặc tự lấy) |
| Error Message | Người dùng nhập | - | - | Luôn sửa được |
| Metadata Json | Người dùng nhập | - | - | Luôn sửa được |
| File sao kê gốc | Hệ thống điền | - | - | Không sửa tay |
| Source File Sha256 | Hệ thống điền | - | - | Không sửa tay |
| Cảnh báo | Tự tính | tự tính từ Metadata Json | - | Luôn sửa được |
| Từ ngày | Người dùng nhập | - | - | Luôn sửa được |
| Đến ngày | Người dùng nhập | - | - | Luôn sửa được |
| Line Ids | Người dùng nhập | - | - | Luôn sửa được |
| AI đối soát | Tự tính | tự tính | - | Luôn sửa được |
| Ai Error Line Count | Tự tính | tự tính | - | Luôn sửa được |

### Trường lựa chọn

Giá trị của Source Channel:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| File Excel | Nguồn dữ liệu từ file Excel |
| Webhook | Nguồn dữ liệu từ Webhook |
| API pull | Nguồn dữ liệu từ API pull |

Giá trị của State:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Nháp | Trạng thái Nháp |
| Đã preview | Trạng thái Đã preview |
| Đã import | Trạng thái Đã import |
| Lỗi | Trạng thái Lỗi |

Giá trị của Chế độ import:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| 1 tài khoản ngân hàng | Chế độ import cho 1 tài khoản ngân hàng |
| Nhiều tài khoản ngân hàng | Chế độ import lặp lại cho nhiều tài khoản ngân hàng |

Giá trị của AI đối soát:

| Giá trị | Ý nghĩa nghiệp vụ |
|---|---|
| Đã gửi AI đối soát | Trạng thái gửi yêu cầu đối soát cho AI |
| AI đang đối soát | Tr trạngạng thái đang thực hiện đối soát bởi AI |
| AI đối soát xong | Trạng thái đã hoàn thành đối soát bởi AI |
| AI đối soát xong (có lỗi) | Trạng thái đã hoàn soát đối soát bởi AI và có lỗi |

## Giá trị tự động điền

Lúc tạo mới:
- Source Channel: mặc định File Excel
- State: mặc định Nháp
- Chế độ import: mặc định 1 tài khoản ngân hàng

Khi lưu (trường tính có lưu và giá trị gán thêm):
- Currency Id, Company Id

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Đối soát công nợ | ẩn khi State khác Đã import | - | Tùy chỉnh Xboss | có |
| action_open_statement | ẩn khi không Sao kê | - | Tùy chỉnh Xboss | có |
| action_open_journals | ẩn khi Chế độ import khác Nhiều tài khoản ngân hàng hoặc không Sổ nhật ký ngân hàng | - | Tùy chỉnh Xboss | có |
| Re-run AI on errors | ẩn khi không Ai Error Line Count hoặc AI đối soát thuộc (Đã gửi AI đối soát, AI đang đối soát) | re reconcile ai | Tùy chỉnh Xboss | có |
| Re-run AI on all | ẩn khi State khác Đã import hoặc AI đối soát thuộc (Đã gửi AI đối soát, AI đang đối soát) | re reconcile ai | Tùy chỉnh Xboss | có |

- Kích hoạt: nút Mở báo cáo sao kê trên lô nhập sao kê
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái Nháp
- Các bước xử lý:
  1. Hệ thống kiểm tra số lượng sao kê trong lô
  2. Nếu lô có duy nhất 1 sao kê, hệ thống mở trực tiếp giao diện chi tiết của sao kê đó
  3. Nếu lô có nhiều hơn 1 sao kê, hệ thống mở danh sách các sao kê thuộc lô này
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Đối soát công nợ
- Kích hoạt: nút Đối soát công nợ trên lô nhập sao kê
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: trạng thái khác Đã import.
- Các bước xử lý:
  1. Hệ thống gọi quy trình xử lý đối soát dựa trên nhật ký và các dòng giao dịch của sao kê.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Mở sổ nhật ký trên Lô nhập khẩu sao kê ngân hàng
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Chế độ import khác Nhiều tài khoản ngân hàng hoặc không Sổ nhật ký ngân hàng
- Các bước xử lý:
  1. Hệ thống kiểm tra số lượng sổ nhật ký được chọn
  2. Nếu chọn 1 sổ nhật ký, hệ thống mở giao diện biểu mẫu của sổ nhật ký đó
  3. Nếu chọn nhiều sổ nhật ký, hệ thống mở giao diện danh sách các sổ nhật ký được chọn
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: mở cửa sổ sổ nhật ký; không sinh chứng từ mới; không có bút toán
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Re-run AI on errors
- Kích hoạt: nút Re-run AI on errors trên lô nhập khẩu
- Ai được chạy: nhóm quyền re reconcile ai. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: trạng thái không có số lượng dòng lỗi AI hoặc trạng thái AI đối soát thuộc (Đã gửi AI đối soát, AI đang đối soát).
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền sử dụng của người dùng.
  2. Hệ thống kiểm tra các dòng đang trong trạng thái chờ hoặc đang chạy. Nếu có, hệ thống báo lỗi: "The AI is still reconciling these imports, wait until it is done: [tên các dòng]".
  3. Hệ thống lọc các dòng chưa được đối soát.
  4. Nếu chọn chạy lỗi, hệ thống lọc tiếp các dòng có mô hình đối soát AI và đang ở trạng thái lỗi.
  5. Nếu không có dòng nào thỏa mãn điều kiện, hệ thống báo lỗi: "There is no unreconciled line to re-run the AI on."
  6. Hệ thống thực hiện đưa các dòng vào hàng đợi đối soát AI. Nếu không có mô hình đối soát AI nào khớp với các bút toán ngân hàng của các dòng này, hệ thống báo lỗi: "No AI Reconcile Model matches the bank journals of these lines."
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đối soát AI của các dòng được cập nhật; sinh hàng đợi đối soát AI ở trạng thái chờ; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Re-run AI on all
- Kích hoạt: nút Re-run AI on all trên lô nhập khẩu
- Ai được chạy: nhóm quyền re reconcile ai. Chạy với quyền hệ thống (bỏ qua phân quyền): không
- Điều kiện trước: trạng thái khác Đã import hoặc AI đối soát thuộc (Đã gửi AI đối soát, AI đang đối soát).
- Các bước xử lý:
  1. Hệ thống kiểm tra quyền của người dùng thực hiện.
  2. Hệ thống kiểm tra xem có dòng nào đang trong trạng thái chờ hoặc đang chạy đối soát hay không. Nếu có, hệ thống báo lỗi: "The AI is still reconciling these imports, wait until it is done: [tên các lô đang chạy]"
  3. Hệ thống lọc ra các dòng chưa được đối soát.
  4. Hệ thống kiểm tra xem có dòng nào chưa đối soát hay không. Nếu không có, hệ thống báo lỗi: "There is no unreconciled line to re-run the AI on."
  5. Hệ thống thực hiện đưa các dòng vào hàng đợi đối soát của AI. Nếu không có mô hình đối soát AI nào khớp với các bút toán ngân hàng của các dòng này, hệ thống báo lỗi: "No AI Reconcile Model matches the bank journals of these lines."
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: trạng thái đối soát của các dòng được cập nhật; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

> **Lưu ý:** Khi nhấn nút, hệ thống sẽ hiển thị thông báo xác nhận: "Re-run the AI on every unreconciled line of this import? The current AI suggestions will be replaced."

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

Không có quy tắc chặn riêng được khai báo bằng ràng buộc hay thông báo lỗi trong code.

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Nháp | Đã preview | Đã import | Lỗi |
| :--- | :--- | :--- | :--- | :--- |
| Connector Id | Sửa được | Sửa được | Không sửa tay | Sửa được |
| Sao kê | Sửa được | Sửa được | Không sửa tay | Sửa được |
| Statement Lines | Sửa được | Sửa được | Không sửa tay | Sửa được |
| Statement Id | Sửa được | Sửa được | Không sửa tay | Sửa được |
| File sao kê gốc | Sửa được | Sửa được | Không sửa tay | Sửa được |
| Source File Sha256 | Sửa được | Sửa được | Không sửa tay | Sửa được |

Chi tiết thay đổi:
- Thêm mới: Thực hiện được ở mọi trạng thái.
- Xóa chứng từ: Chưa xác định [?].

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

không có

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Không có.

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Billing | có | có | có | - |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Nhóm kế toán có quyền xem, tạo và chỉnh sửa các bản ghi trong danh sách nhập khẩu sao kê ngân hàng.

Quy tắc lọc bản ghi hiện chưa có quy định cụ thể [?]. Đối với hệ thống đa công ty, mẫu dữ liệu có trường Công ty và hệ thống áp dụng quy tắc lọc theo công ty. Các quyền truy cập và quy tắc lọc được gộp theo cơ chế: quyền mẫu dữ liệu cộng gộp qua nhóm, quy tắc toàn cục phải thỏa mãn đồng thời, và quy tắc nhóm chỉ cần thỏa mãn một trong các điều kiện.

Các nút Chạy lại AI trên lỗi và Chạy lại AI trên tất cả bị ẩn đối với các nhóm không được cấp quyền. Hệ thống cho phép thực hiện các chức năng vượt phân quyền khi cần thiết. Vai trò cụ thể của từng người dùng chưa được xác định [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Line Ids | Danh sách dòng con của chứng từ | - |

## Đánh giá hiện trạng

| Mã | Phát hiện | Ảnh hưởng | Mức | Tin cậy | Bằng chứng | Đề xuất |
|---|---|---|---|---|---|---|
| HT-KT-088 | Trường Tên sổ sách không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_statement_import_batch.md#trường) | Giữ nguyên. |
| HT-KT-089 | Trường Kết nối cổng thanh toán không xuất hiện trên bất kỳ giao diện nào. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_statement_import_batch.md#trường) | Giữ nguyên. |
| HT-KT-090 | Trường Kênh nguồn không xuất hiện trên giao diện người dùng. | Không ảnh hưởng đến nghiệp vụ vì trường này không được hiển thị. | Thấp | Code | [Hồ sơ kỹ thuật](../../_tech/ke_toan_tai_chinh/xb_bank_statement_import_batch.md#trường) | Giữ nguyên. |

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/ke_toan_tai_chinh/xb_bank_statement_import_batch.md](../../_tech/ke_toan_tai_chinh/xb_bank_statement_import_batch.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_loan.md](../security/accounting_loan.md)
- Phân quyền chi tiết của lĩnh vực: [accounting_spread.md](../security/accounting_spread.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
