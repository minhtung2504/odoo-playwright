---
title: Phiếu điều chuyển
linh_vuc: -
loai: chung_tu
model: document.transfer
do_tin_cay: Code+View
cap_nhat: 2026-11-26
---
# Phiếu điều chuyển

-

> **Lưu ý:** Bản nháp do Ollama (xb-docs-slim:latest) sinh ngày 2026-11-26 từ mã nguồn; cần BA duyệt trước khi dùng đào tạo.

## Thẻ tra cứu nhanh

- [Là gì](#các-trường): Phiếu điều chuyển dùng để quản lý việc luân chuyển tài liệu.
- [Ai thao tác](#phân-quyền): không có
- [Quy trình](#quy-trình): Người dùng tạo phiếu điều chuyển, nhấn Submit để gửi, nhấn Done để hoàn tất hoặc Cancel để hủy.
- [Trường và công thức chính](#công-thức-tính): không có
- [Nút chính](#nút-bấm-và-chức-năng): Nút Submit chuyển trạng thái sang Đã gửi và sinh chứng từ.
- [Chặn chính](#quy-tắc-chặn): không có
- [Sang phân hệ khác](#liên-kết-phân-hệ-khác): không có

## Hỏi đáp nhanh

#### Phiếu điều chuyển: Tại sao không thể chuyển sang trạng thái quá trình xử lý?
Cách hỏi khác: Lỗi khi Set In Process; Không cho phép chuyển sang In Process
Hệ thống báo lỗi nếu loại vận hành không thuộc (transfer, request) hoặc trạng thái không phải là draft hoặc submitted. Xem mục Set In Process.

#### Phiếu điều chuyển: Bấm nút Submit thì hệ thống làm gì?
Cách hỏi khác: Nút Submit có tác dụng gì; Quy trình Submit
Hệ thống tự động điền vị trí đích gợi ý, kiểm tra các dòng chứng từ, kiểm tra loại phiếu cho mượn/trả, cập nhật trạng thái sang Đã gửi và thực hiện xử lý mã điều chuyển chứng từ. Điều kiện trước là trạng thái phải là Dự thảo. Xem mục Submit.

#### Phiếu điều chuyển: Làm thế nào để hủy phiếu điều chuyển?
Cách hỏi khác: Cách hủy phiếu; Nút Cancel
Hệ thống lọc các phiếu chưa ở trạng thái hủy và cập nhật trạng thái cho các phiếu này thành trạng thái hủy, đồng thời xóa lịch sử vị trí của các phiếu điều chuyển. Điều kiện trước là phiếu điều chuyển phải ở trạng thái hoàn tất và là bản ghi mới nhất. Xem mục Hủy.

#### Phiếu điều chuyển: Tại sao không thể hủy phiếu nhận hàng?
Cách hỏi khác: Lỗi hủy phiếu nhận hàng; Không cho phép hủy Receipt
Hệ thống báo lỗi "The receipt cannot be canceled!" nếu phiếu thuộc loại nhận hàng. Xem mục Cancel.

#### Phiếu điều chuyển: Làm thế nào để hoàn tất phiếu điều chuyển?
Cách hỏi khác: Nút Done; Hoàn tất phiếu
Hệ thống kiểm tra các dòng tài liệu, xác định và thực hiện hoàn tất các bản ghi loại yêu cầu (request), cập nhật trạng thái sang hoàn thành (done) và ghi nhận người thực hiện/ngày thực hiện cho các bản ghi khác. Điều kiện trước là trạng thái phải thuộc (draft, submitted, process). Xem mục Done.

#### Phiếu điều chuyển: Các trường bắt buộc phải nhập khi tạo mới là gì?
Cách hỏi khác: Cần điền những thông tin nào khi tạo phiếu?
Người dùng phải điền Loại vận hành và Trạng thái.
Xem mục Cấu hình trước khi dùng.

#### Phiếu điều chuyển: Hệ thống tự động điền Vị trí đích gợi ý từ đâu?
Cách hỏi khác: Vị trí đích gợi ý lấy từ đâu?
Hệ thống tự động điền Vị trí đích gợi ý cho các dòng chưa có vị trí đích nếu loại phiếu là Nhận hoặc Điều chuyển và có dữ liệu tại trường Chọn vị trí đích hỗ trợ.
Xem mục Nút bấm và chức năng > Submit.

#### Phiếu điều chuyển: Ai có quyền thực hiện các thao tác trên phiếu?
Cách hỏi khác: Ai được phép bấm nút Submit?
Chưa đủ dữ liệu trong tài liệu.
Xem mục Nút bấm và chức năng > Submit.

#### Phiếu điều chuyển: Số liệu trên báo cáo mã QR lấy từ đâu?
Cách hỏi khác: Báo cáo mã QR lấy dữ liệu từ đâu?
Dữ liệu từ Phiếu điều chuyển.
Xem mục Báo cáo liên quan > Báo cáo mã QR Phiếu điều chuyển.

#### Phiếu điều chuyển: Làm thế nào để đưa phiếu về bản nháp?
Cách hỏi khác: Cách đưa phiếu điều chuyển về trạng thái dự thảo?
Nhấn nút Set to Draft để đưa phiếu điều chuyển về bản nháp. Hệ thống sẽ cập nhật trạng thái của các bản ghi không phải hoàn tất về bản thảo, cập nhật các dòng điều chuyển và xóa các bản ghi có loại là hủy.
Xem mục Hướng dẫn thao tác > Đảo hoặc điều chỉnh.

## Cấu hình trước khi dùng

Mức tin cậy: [UI]

Truy cập menu Documents ‣ Document Transfers để thực hiện các thao tác liên quan đến Phiếu điều chuyển.

Hệ thống yêu cầu khai báo các danh mục sau trước khi sử dụng:
* Công ty
* Người gửi
* Người nhận
* Người chịu trách nhiệm
* Yêu cầu tài liệu
* Phiếu mượn
* Chọn nhanh vị trí đích
* Yêu cầu
* Người quản lý nội dung

Hệ thống tự động cấp số chứng từ theo quy tắc sau:
* Tiền tố: DTF
* Độ dài: 8 ký tự
* Loại cấp số: Tùy chỉnh

Các trường bắt buộc phải nhập khi tạo chứng từ:
* Loại vận hành
* Trạng thái

## Quy trình

Phiếu điều chuyển không có trường trạng thái. Các bước chính của chức năng bao gồm:

1. Tạo phiếu điều chuyển mới.
2. Nhấn Set to Draft khi trạng thái khác Submit.
3. Nhấn Submit khi trạng thái khác Draft.
4. Nhấn Set In Process khi trạng thái khác Submit và Loại vận hành thuộc transfer hoặc request.
5. Nhấn Done khi trạng thái thuộc Submit hoặc Process.
6. Nhấn Cancel khi trạng thái thuộc Cancel, Draft, Submit, hoặc Done.
7. Nhấn Create a lend khi Loại vận hành khác Request, trạng thái khác Done, hoặc Phiếu mượn khác sai.
8. Nhấn Return Document khi Loại vận hành khác Lend, trạng thái khác Done, hoặc Tất cả tài liệu được trả lại.
9. Nhấn Tạo hoặc mở khoản vay từ yêu cầu khi Loại vận hành khác Request hoặc trạng thái khác Done.
10. Nhấn Mở yêu cầu điều chuyển khi Loại vận hành khác Lend hoặc không Yêu cầu tài liệu.
11. Nhấn Xem mã QR để xem mã QR.

## Hướng dẫn thao tác

Mức tin cậy: [UI]

### Tạo mới
1. Chọn menu Transfer hoặc Request hoặc Lend hoặc Return hoặc Receive hoặc Destroy.
2. Nhấn nút Create a lend để tạo mới.
3. Điền thông tin vào các trường bắt buộc gồm Loại vận hành và Trạng thái.
4. Hệ thống cấp số Document Transfer Code với tiền tố DTF và độ dài 8 ký tự.
Kết quả: Phiếu điều chuyển được tạo mới với trạng thái ban đầu.

### Xác nhận
1. Nhấn nút Submit để chuyển trạng thái phiếu điều chuyển.
Kết quả: Phiếu điều chuyển chuyển sang trạng thái đã gửi.

### Hoàn thành
1. Nhấn nút Done để hoàn tất phiếu điều chuyển.
Kết quả: Phiếu điều chuyển chuyển sang trạng thái hoàn thành.

### Hủy
1. Nhấn nút Cancel để hủy phiếu điều chuyển.
2. Xác nhận thông báo Confirm cancellation?.
Kết quả: Phiếu điều chuyển chuyển sang trạng thái hủy.

### Đảo hoặc điều chỉnh
1. Nhấn nút Set In Process để đưa phiếu điều chuyển vào quá trình xử lý.
2. Nhấn nút Set to Draft để đưa phiếu điều chuyển về bản nháp.
3. Nhấn nút Return Document để trả lại tài liệu.
4. Nhấn nút Tạo hoặc mở khoản vay từ yêu cầu để thực hiện nghiệp vụ liên quan đến yêu cầu.
5. Nhấn nút Mở yêu cầu điều chuyển để mở yêu cầu điều chuyển.
Kết quả: Trạng thái phiếu điều chuyển thay đổi theo hành động tương ứng.

### Xem thông tin
1. Nhấn nút Xem mã QR để xem mã QR.
Kết quả: Hệ thống hiển thị mã QR của phiếu điều chuyển.

## Kịch bản minh họa

Kịch bản này mô tả quy trình gửi một phiếu điều chuyển loại Nhận từ trạng thái Dự thảo sang Đã gửi.

1. Người dùng tạo mới Phiếu điều chuyển với Loại vận hành là Nhận.
2. Người dùng nhập các dòng tài liệu cần điều chuyển và chọn vị trí đích tại trường Chọn vị trí đích hỗ trợ.
3. Người dùng nhấn nút Submit.
4. Hệ thống tự động điền Vị trí đích gợi ý cho các dòng chưa có vị trí đích dựa trên dữ liệu tại trường Chọn vị trí đích hỗ trợ.
5. Hệ thống kiểm tra các dòng chứng từ và yêu cầu phải có ít nhất một dòng chứng từ.
6. Hệ thống cập nhật trạng thái của Phiếu điều chuyển từ Dự thảo sang Đã gửi.
7. Hệ thống thực hiện xử lý mã điều chuyển chứng từ và gửi thông báo hoạt động.
8. Hệ thống sinh chứng từ ở trạng thái Đã gửi.
9. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Loại vận hành: Nhận
- Vị trí đích gợi ý: Kho A
- Trạng thái sau khi nhấn Submit: Đã gửi

### Kịch bản đưa Phiếu điều chuyển vào quá trình xử lý

Kịch bản này mô tả việc chuyển trạng thái của một phiếu điều chuyển loại chuyển giao (transfer) từ trạng thái Dự thảo sang Quá trình xử lý.

1. Người dùng tạo Phiếu điều chuyển với Loại vận hành là chuyển giao và trạng thái là Dự thảo.
2. Người dùng thêm ít nhất một dòng tài liệu đính kèm.
3. Người dùng nhấn nút Set In Process.
4. Hệ thống kiểm tra các dòng tài liệu đính kèm và kiểm tra trùng lặp tài liệu.
5. Hệ thống gửi thông báo phản hồi cho hoạt động kiểm tra dữ liệu để xem xét.
6. Hệ thống cập nhật trạng thái của Phiếu điều chuyển sang Quá trình xử lý.
7. Hệ thống sinh Phiếu điều chuyển ở trạng thái Quá trình xử lý.
8. Hệ thống ghi nhận bút toán Nợ/Có theo trường cấu hình.

Số liệu minh họa:
- Loại vận hành: chuyển giao
- Trạng thái ban đầu: Dự thảo
- Trạng thái sau khi nhấn Set In Process: Quá trình xử lý

## Các trường

Nhãn tiếng Việt lấy từ bản dịch của module, rồi từ bảng thuật ngữ nội bộ; trường chưa có bản dịch ghi giống nhãn tiếng Anh.

Chỉ liệt kê trường có trên màn hình hoặc do Xboss thêm/sửa (33 trường); 0 trường chuẩn không hiện trên màn hình được bỏ qua.

### Ý nghĩa và nguồn gốc

| Nhãn tiếng Việt | Nhãn tiếng Anh | Dùng để làm gì | Nguồn gốc |
|---|---|---|---|
| Mã số | Transfer No. | Nhập mã số định danh cho tài liệu. | Tùy chỉnh Xboss |
| Công ty | Company | Chọn công ty quản lý tài liệu. | Tùy chỉnh Xboss |
| Loại vận hành | Operation Type | Chọn loại hình vận hành tài liệu. | Tùy chỉnh Xboss |
| Trạng thái | State | Xem trạng thái hiện tại của tài liệu. | Tùy chỉnh Xboss |
| Người gửi | Sender | Chọn người gửi tài liệu. | Tùy chỉnh Xboss |
| Người nhận | Receiver | Chọn người nhận tài liệu. | Tùy chỉnh Xboss |
| Ngày yêu cầu | Request Date | Nhập ngày yêu cầu tài liệu. | Tùy chỉnh Xboss |
| Mô tả | Description | Mô tả chi tiết nội dung tài liệu. | Tùy chỉnh Xboss |
| Ngày trả lại | Return Date | Nhập ngày trả lại tài liệu. | Tùy chỉnh Xboss |
| Người chịu trách nhiệm | Responsible | Chọn người chịu trách nhiệm quản lý. | Tùy chỉnh Xboss |
| Ngày | Date | Ngày và giờ thực hiện thao tác. | Tùy chỉnh Xboss |
| Quản trị điều chuyển | Transfer Admin | Xác định quyền quản trị điều chuyển. | Tùy chỉnh Xboss |
| Có thể hoàn thành | Can Done | Xác định khả năng hoàn thành. | Tùy chỉnh Xboss |
| Có thể thực hiện | Can Process | Xác định khả năng thực hiện. | Tùy chỉnh Xboss |
| Yêu cầu tài liệu | Document Request | Liên kết với phiếu điều chuyển. | Tùy chỉnh Xboss |
| Các phiếu mượn | Lend from requests | Danh sách các phiếu mượn. | Tùy chỉnh Xboss |
| Phiếu mượn | Lend from request | Chọn phiếu mượn liên quan. | Tùy chỉnh Xboss |
| Phiếu mượn | Call Card | Chọn phiếu mượn. | Tùy chỉnh Xboss |
| Những lần trả lại | Returns | Danh sách các lần trả lại. | Tùy chỉnh Xboss |
| Dòng điều chuyển | Transfer Lines | Danh sách các dòng điều chuyển. | Tùy chỉnh Xboss |
| Lịch sử lưu trữ | Location History | Lịch sử các vị trí lưu trữ. | Tùy chỉnh Xboss |
| Tất cả tài liệu được trả lại | All Documents Returned | Xác định trạng thái trả lại đầy đủ. | Tùy chỉnh Xboss |
| Tên tài liệu | Document Name | Nhập tên tài liệu. | Tùy chỉnh Xboss |
| Miền lọc tài liệu | Document Domain | Nhập miền lọc tài liệu. | Tùy chỉnh Xboss |
| Giá trị mã QR | QR Code Value | Lưu trữ giá trị mã QR. | Tùy chỉnh Xboss |
| Ngày hiệu lực | Expiry Date | Nhập ngày hết hạn của tài liệu. | Tùy chỉnh Xboss |
| Thẻ phân loại | Tag Ids | Chọn các thẻ phân loại. | Tùy chỉnh Xboss |
| Chọn nhanh vị trí đích | Assistant Selector Destination Location | Chọn nhanh vị trí lưu trữ đích. | Tùy chỉnh Xboss |
| Chọn nhanh tài liệu | Assistant Selector Documents | Chọn nhanh danh sách tài liệu. | Tùy chỉnh Xboss |
| Assistant Selector Documents Domain | Assistant Selector Documents Domain | - | Tùy chỉnh Xboss |
| Yêu cầu | Access Request | Liên kết với yêu cầu quyền truy cập. | Tùy chỉnh Xboss |
| Người quản lý nội dung | Document Owner | Chọn người quản lý nội dung. | Tùy chỉnh Xboss |
| Là chủ sở hữu | Is Owner | Xác định quyền chủ sở hữu. | Tùy chỉnh Xboss |

### Nhập liệu

| Nhãn tiếng Việt | Ai nhập hay tự tính | Giá trị mặc định / tự lấy | Bắt buộc khi | Sửa được khi |
|---|---|---|---|---|
| Mã số | Người dùng nhập | - | - | Khóa khi Trạng thái khác draft |
| Công ty | Người dùng nhập | mặc định tính lúc tạo mới [Code] | - | Khóa khi Trạng thái khác draft |
| Loại vận hành | Hệ thống điền | mặc định tính lúc tạo mới [Code]; mặc định theo màn hình hoặc nút mở chứng từ | Luôn bắt buộc | Không sửa tay |
| Trạng thái | Hệ thống điền | mặc định tính lúc tạo mới [Code] | Luôn bắt buộc | Không sửa tay |
| Người gửi | Người dùng nhập | điền khi đổi Loại vận hành | Khi Loại vận hành không thuộc (destroy, receive) | Khóa khi Trạng thái khác draft hoặc (Yêu cầu và không Là chủ sở hữu) hoặc Trạng thái khác draft |
| Người nhận | Người dùng nhập | điền khi đổi Loại vận hành | Khi Loại vận hành không thuộc (destroy, request, transfer) | Khóa khi Trạng thái khác draft và không (Loại vận hành là request và Trạng thái là submit) hoặc (Yêu cầu và không Quản trị điều chuyển và (không Là chủ sở hữu hoặc Người nhận)) hoặc Trạng thái khác draft |
| Ngày yêu cầu | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Khi Loại vận hành thuộc (lend, transfer) | Khóa khi Trạng thái khác draft hoặc (Yêu cầu và không Là chủ sở hữu) hoặc Trạng thái khác draft |
| Mô tả | Người dùng nhập | - | - | Khóa khi Trạng thái thuộc (done, cancel) |
| Ngày trả lại | Người dùng nhập | mặc định tính lúc tạo mới [Code] | Khi Loại vận hành là lend | Khóa khi Trạng thái khác draft hoặc (Yêu cầu và không Là chủ sở hữu) hoặc Trạng thái khác draft |
| Người chịu trách nhiệm | Người dùng nhập | - | - | Khóa khi Trạng thái là done |
| Ngày | Người dùng nhập | - | - | Khóa khi Trạng thái là done |
| Quản trị điều chuyển | Tự tính | tự tính từ Uid, Loại vận hành | - | Luôn sửa được |
| Có thể hoàn thành | Tự tính | tự tính từ Uid, Loại vận hành | - | Luôn sửa được |
| Có thể thực hiện | Tự tính | tự tính từ Uid, Loại vận hành | - | Luôn sửa được |
| Yêu cầu tài liệu | Người dùng nhập | - | - | Luôn sửa được |
| Các phiếu mượn | Người dùng nhập | - | - | Luôn sửa được |
| Phiếu mượn | Tự tính | tự tính từ Các phiếu mượn | - | Luôn sửa được |
| Phiếu mượn | Người dùng nhập | - | Khi Loại vận hành là return | Khóa khi Trạng thái khác draft |
| Những lần trả lại | Người dùng nhập | - | - | Luôn sửa được |
| Dòng điều chuyển | Hệ thống điền | điền khi đổi Loại vận hành, Phiếu mượn; điền khi đổi Chọn nhanh tài liệu | - | Không sửa tay |
| Lịch sử lưu trữ | Hệ thống điền | - | - | Không sửa tay |
| Tất cả tài liệu được trả lại | Tự tính | tự tính từ Dòng điều chuyển | - | Luôn sửa được |
| Tên tài liệu | Tự tính | tự tính từ Dòng điều chuyển | - | Luôn sửa được |
| Miền lọc tài liệu | Tự tính | tự tính từ Loại vận hành, Phiếu mượn | - | Luôn sửa được |
| Giá trị mã QR | Người dùng nhập | - | - | Luôn sửa được |
| Ngày hiệu lực | Người dùng nhập | điền khi đổi Thẻ phân loại | - | Khóa khi Trạng thái thuộc (done, cancel) |
| Thẻ phân loại | Người dùng nhập | - | - | Khóa khi (Yêu cầu và không Là chủ sở hữu) hoặc Trạng thái khác draft |
| Chọn nhanh vị trí đích | Người dùng nhập | - | - | Khóa khi Trạng thái không thuộc (draft, submit) |
| Chọn nhanh tài liệu | Người dùng nhập | điền khi đổi Chọn nhanh tài liệu | - | Khóa khi Trạng thái không thuộc (draft, submit) |
| Assistant Selector Documents Domain | Tự tính | tự tính từ Loại vận hành | - | Khóa khi Trạng thái không thuộc (draft, submit) |
| Yêu cầu | Người dùng nhập | - | - | Luôn sửa được |
| Người quản lý nội dung | Người dùng nhập | - | - | Khóa khi (Yêu cầu và không Là chủ sở hữu) hoặc Trạng thái khác draft |
| Là chủ sở hữu | Tự tính | tự tính từ Uid, Người quản lý nội dung | - | Luôn sửa được |



## Giá trị tự động điền

Lúc tạo mới:
- Công ty: mặc định tính lúc tạo mới [Code]
- Loại vận hành: mặc định tính lúc tạo mới [Code]; mặc định theo màn hình hoặc nút mở chứng từ
- Trạng thái: mặc định tính lúc tạo mới [Code]
- Ngày yêu cầu: mặc định tính lúc tạo mới [Code]
- Ngày trả lại: mặc định tính lúc tạo mới [Code]

Khi chọn hoặc đổi trường trên form:
- Khi đổi Thẻ phân loại: hệ thống điền Ngày hiệu lực
- Khi đổi Loại vận hành: hệ thống điền Người nhận, Người gửi
- Khi đổi Loại vận hành, Phiếu mượn: hệ thống điền Dòng điều chuyển
- Khi đổi Chọn nhanh tài liệu: hệ thống điền Dòng điều chuyển

## Nút bấm và chức năng

| Nút | Hiện khi | Nhóm quyền | Nguồn gốc | Phiếu |
|---|---|---|---|---|
| Submit | ẩn khi Trạng thái khác draft | - | Tùy chỉnh Xboss | có |
| Set In Process | ẩn khi không Có thể thực hiện hoặc Loại vận hành không thuộc (transfer, request) hoặc Trạng thái khác submit | - | Tùy chỉnh Xboss | có |
| Done | ẩn khi không Có thể hoàn thành hoặc Trạng thái không thuộc (submit, process) | - | Tùy chỉnh Xboss | có |
| Cancel | ẩn khi Trạng thái thuộc (cancel, draft, submit, done) | - | Tùy chỉnh Xboss | có |
| Create a lend | ẩn khi Loại vận hành khác request hoặc Trạng thái khác done hoặc Phiếu mượn khác sai | - | Tùy chỉnh Xboss | có |
| Set to Draft | ẩn khi Trạng thái khác submit | - | Tùy chỉnh Xboss | có |
| Return Document | ẩn khi Loại vận hành khác lend hoặc Trạng thái khác done hoặc Tất cả tài liệu được trả lại | - | Tùy chỉnh Xboss | có |
| action_make_or_open_lend_from_request | ẩn khi Loại vận hành khác request hoặc Trạng thái khác done | - | Tùy chỉnh Xboss | có |
| action_open_transfer_request | ẩn khi Loại vận hành khác lend hoặc không Yêu cầu tài liệu | - | Tùy chỉnh Xboss | có |
| action_view_hash_qr_code | luôn hiện | - | - | có |

#### Submit
- Kích hoạt: nút Submit trên Phiếu điều chuyển
- Ai được chạy: không xác định [?]
- Điều kiện trước: Trạng thái phải là Dự thảo. Thiếu thì hệ thống báo "All document transfers must be in 'draft' state !"
- Các bước xử lý:
  1. Hệ thống tự động điền Vị trí đích gợi ý cho các dòng chưa có vị trí đích nếu loại phiếu là Nhận hoặc Điều chuyển và có dữ liệu tại trường Chọn vị trí đích hỗ trợ [Code]
  2. Hệ thống kiểm tra các dòng chứng từ; nếu chưa có dòng chứng từ hệ thống báo "You must add a document before you can continue !" [Code]
  3. Hệ thống kiểm tra loại phiếu là Cho mượn để yêu cầu ngày trả [Code]
  4. Hệ thống kiểm tra loại phiếu là Trả để yêu cầu thẻ cho mượn và kiểm tra các chứng từ trả phải nằm trong thẻ cho mượn [Code]
  5. Hệ thống kiểm tra trạng thái Dự thảo của tất cả phiếu điều chuyển [Code]
  6. Hệ thống cập nhật trạng thái của các phiếu điều chuyển từ Dự thảo sang Đã gửi
  7. Hệ thống thực hiện xử lý mã điều chuyển chứng từ
  8. Hệ thống gửi thông báo hoạt động
  9. Hệ thống gửi phản hồi hoạt động cho loại hoạt động dữ liệu cần xem xét [Code]
- Dữ liệu tự lấy: Vị trí đích gợi ý lấy từ trường Chọn vị trí đích hỗ trợ
- Kết quả: Trạng thái đổi sang Đã gửi; sinh chứng từ ở trạng thái Đã gửi; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi thông báo hoạt động
- Hoàn tác: không hoàn tác được

#### Set to Draft
- Kích hoạt: nút Set to Draft trên Phiếu điều chuyển
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái không phải là hoàn tất. Thiếu thì hệ thống báo "Document transfers in 'done' state cannot be set to draft !"
- Các bước xử lý:
  1. Hệ thống kiểm tra trạng thái của Phiếu điều chuyển.
  2. Nếu trạng thái là hoàn tất, hệ thống báo lỗi và dừng xử lý.
  3. Nếu trạng thái không phải là hoàn tất, hệ thống cập nhật trạng thái của các bản ghi không phải hoàn tất về bản thảo.
  4. Hệ thống cập nhật các dòng điều chuyển.
  5. Hệ thống xóa các bản ghi có loại là hủy.
  6. Hệ thống hiển thị phản hồi hoạt động cho loại dữ liệu cần xem xét.
  7. Hệ thống mở khóa các bản ghi có dòng điều chuyển thuộc về bản ghi bị khóa.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Trạng thái đổi thành bản thảo; sinh Phiếu điều chuyển ở trạng thái bản thảo; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Set In Process
- Kích hoạt: nút Set In Process trên Phiếu điều chuyển
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Loại vận hành phải thuộc (transfer, request) và Trạng thái phải là draft hoặc submitted. Thiếu thì hệ thống báo "Only transfers and requests are allowed to set to 'in process' state !" hoặc "All document transfers must be in 'draft' or 'submitted' states !"
- Các bước xử lý:
  1. Hệ thống kiểm tra các dòng tài liệu đính kèm. Nếu loại phiếu không phải là request, hệ thống yêu cầu phải có ít nhất một dòng tài liệu.
  2. Hệ thống kiểm tra trùng lặp tài liệu. Nếu phát hiện tài liệu đã được thêm vào phiếu cho vay hoặc tài liệu trong phiếu hiện tại đã ở trạng thái hoàn tất, hệ thống báo "There are documents added to the loan slip!"
  3. Hệ thống gửi thông báo phản hồi cho hoạt động kiểm tra dữ liệu để xem xét.
  4. Hệ thống cập nhật Trạng thái của phiếu sang quá trình xử lý.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Trạng thái đổi giá trị; sinh Phiếu điều chuyển ở trạng thái process; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: gửi thông báo phản hồi cho hoạt động kiểm tra dữ liệu để xem xét
- Hoàn tác: không hoàn tác được

#### Done
- Kích hoạt: nút Done trên Phiếu điều chuyển
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Trạng thái phải thuộc (draft, submitted, process). Nếu không hệ thống báo "All document transfers must be in 'draft' or 'submitted' states !"
- Các bước xử lý:
  1. Kiểm tra các dòng tài liệu:
     - Nếu không có dòng tài liệu nào, hệ thống báo "You must add a document before you can continue !"
     - Kiểm tra trùng lặp: Nếu phát hiện tài liệu đã được cho vay hoặc tài liệu cùng loại đã hoàn thành, hệ thống báo "There are documents added to the loan slip!"
  2. Xác định các bản ghi loại yêu cầu (request) và thực hiện hoàn tất yêu cầu cho các bản ghi này.
  3. Đối với các bản ghi khác không phải loại yêu cầu:
     - Kiểm tra tính hợp lệ của vị trí cho từng dòng tài liệu.
     - Cập nhật trạng thái của bản ghi sang hoàn thành (done).
     - Ghi nhận người thực hiện và ngày thực hiện.
     - Cập nhật vị trí đích nếu có.
     - Tạo lịch sử tài liệu.
     - Nếu bản ghi thuộc loại hủy (destroy), thực hiện quy trình hủy tài liệu.
  4. Thực hiện hành vi mặc định của hệ thống cho hành động hoàn thành.
  5. Ghi nhận phản hồi cho hoạt động xem xét dữ liệu.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: Trạng thái đổi thành hoàn thành (done); sinh chứng từ ở trạng thái chưa xác định [?]; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: ghi chatter
- Hoàn tác: không hoàn tác được

#### Cancel
- Kích hoạt: nút Cancel trên Phiếu điều chuyển
- Ai được chạy: không xác định [?]
- Điều kiện trước: Phiếu điều chuyển phải ở trạng thái hoàn tất và phải là bản ghi mới nhất. Nếu không thỏa mãn hệ thống báo "You can only cancel the latest document transfer !"
- Các bước xử lý:
  1. Hệ thống kiểm tra các phiếu điều chuyển đã hoàn tất.
  2. Nếu có phiếu nào không phải là bản ghi mới nhất, hệ thống báo "You can only cancel the latest document transfer !"
  3. Hệ thống kiểm tra các phiếu loại nhận hàng.
  4. Nếu là phiếu nhận hàng, hệ thống báo "The receipt cannot be canceled!"
  5. Hệ thống lọc các phiếu chưa ở trạng thái hủy.
  6. Hệ thống cập nhật trạng thái cho các phiếu này thành trạng thái hủy.
  7. Hệ thống xóa lịch sử vị trí của các phiếu điều chuyển.
- Dữ liệu tự lấy: không có
- Kết quả: trạng thái đổi thành trạng thái hủy; không sinh chứng từ mới; bút toán Nợ/Có theo trường cấu hình
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

- Kích hoạt: nút Yêu cầu chuyển tài liệu trên Phiếu điều chuyển
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Loại vận hành khác lend hoặc không Yêu cầu tài liệu.
- Các bước xử lý:
  1. Hệ thống mở giao diện biểu mẫu cho yêu cầu chuyển tài liệu.
- Dữ liệu tự lấy: chưa xác định [?]
- Kết quả: chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Create a lend
- Kích hoạt: nút Create a lend trên Phiếu điều chuyển
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Loại vận hành khác request hoặc Trạng thái khác done hoặc Phiếu mượn khác sai
- Các bước xử lý:
  1. Hệ thống kiểm tra nếu có ID phiếu mượn yêu cầu thì mở phiếu mượn đó
  2. Nếu không có ID phiếu mượn yêu cầu, hệ thống chuẩn bị dữ liệu cho phiếu mượn mới
  3. Hệ thống thiết lập người gửi mặc định là người nhận của yêu cầu
  4. Hệ thống thiết lập người nhận mặc định là người gửi của yêu cầu
  5. Hệ thống thiết lập ID yêu cầu điều chuyển mặc định là ID của yêu cầu hiện tại
  6. Hệ thống thiết lập danh sách dòng mặc định từ danh sách dòng của yêu cầu với các thông tin:
     - ID tài liệu lấy từ ID địa điểm đích của dòng
     - ID địa điểm nguồn lấy từ ID địa điểm nguồn của dòng
     - ID địa điểm đích lấy từ ID địa điểm đích của dòng
     - Ghi chú lấy từ ghi chú của dòng
  7. Hệ thống mở giao diện phiếu mượn với các dữ liệu mặc định trên
- Dữ liệu tự lấy: các trường lấy từ yêu cầu điều chuyển
- Kết quả: mở giao diện phiếu mượn; chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

#### Return Document
- Kích hoạt: nút Return Document trên Phiếu điều chuyển
- Ai được chạy: chưa xác định [?]
- Điều kiện trước: Loại vận hành khác lend hoặc Trạng thái khác done hoặc Tất cả tài liệu được trả lại
- Các bước xử lý:
  1. Hệ thống xác định hành động mở giao diện cho việc trả lại tài liệu
  2. Hệ thống thiết lập tên mới cho chứng từ trả lại là Return for [Tên phiếu điều chuyển]
  3. Hệ thống thiết lập loại chứng từ mặc định là return
  4. Hệ thống thiết lập ID phiếu điều chuyển gốc vào trường ID phiếu điều chuyển cho
  5. Hệ thống thiết lập người gửi mặc định là người nhận của phiếu điều chuyển hiện tại
  6. Hệ thống thiết lập người nhận mặc định là người gửi của phiếu điều chuyển hiện tại
  7. Hệ thống mở giao diện biểu mẫu cho chứng từ trả lại
- Dữ liệu tự lấy: không có
- Kết quả: sinh Phiếu cho ở trạng thái chưa xác định [?]
- Tác động phụ: không có
- Hoàn tác: không hoàn tác được

Các nút dưới đây chưa lập phiếu (vượt giới hạn số phiếu của lần chạy): .

## Công thức tính

không có

## Wizard

Không có wizard gắn với chứng từ này.

## Quy tắc chặn

| Khi làm | Hệ thống báo | Cách xử lý |
|---|---|---|
| Lưu thay đổi Dòng điều chuyển | "There are documents added to the loan slip!" | [?] |
| Bấm nút Submit | "All document transfers must be in 'draft' state !" | [?] |
| Bấm nút Set In Process | "Only transfers and requests are allowed to set to 'in process' state !" | [?] |
| Bấm nút Set In Process | "All document transfers must be in 'draft' or 'submitted' states !" | [?] |
| Bấm nút Done | "All document transfers must be in 'draft' or 'submitted' states !" | [?] |
| Bấm nút Cancel | "You can only cancel the latest document transfer !" | [?] |
| Bấm nút Cancel | "The receipt cannot be canceled!" | [?] |
| Bấm nút Set to Draft | "Document transfers in 'done' state cannot be set to draft !" | [?] |

## Sửa và xóa theo trạng thái

Mức tin cậy: [Code]

### Sửa và xóa theo trạng thái

| Nhóm trường | Trạng thái | Khả năng chỉnh sửa |
| :--- | :--- | :--- |
| Mã số | Khác dự thảo | Khóa |
| Công ty | Khác dự thảo | Khóa |
| Loại vận hành | Mọi trạng thái | Không sửa tay |
| Trạng thái | Mọi trạng thái | Không sửa tay |
| Người gửi | Khác dự thảo hoặc (Yêu cầu và không Là chủ sở hữu) | Khóa |
| Người nhận | Khác dự thảo và không (Loại vận hành là yêu cầu và Trạng thái là gửi) hoặc (Yêu cầu và không Quản trị điều chuyển và (không Là chủ sở hữu hoặc Người nhận)) | Khóa |
| Ngày yêu cầu | Khác dự thảo hoặc (Yêu cầu và không Là chủ sở hữu) | Khóa |
| Mô tả | Thuộc (hoàn thành, hủy) | Khóa |
| Ngày trả lại | Khác dự thảo hoặc (Yêu cầu và không Là chủ sở hữu) | Khóa |
| Người chịu trách nhiệm | Là hoàn thành | Khóa |
| Ngày | Là hoàn thành | Khóa |
| Phiếu mượn | Khác dự thảo | Khóa |
| Dòng điều chuyển | Mọi trạng thái | Không sửa tay |
| Lịch sử lưu trữ | Mọi trạng thái | Không sửa tay |
| Ngày hiệu lực | Thuộc (hoàn thành, hủy) | Khóa |
| Thẻ phân loại | (Yêu cầu và không Là chủ sở hữu) hoặc Khác dự thảo | Khóa |
| Chọn nhanh vị trí đích | Không thuộc (dự thảo, gửi) | Khóa |
| Chọn nhanh tài liệu | Không thuộc (dự thảo, gửi) | Khóa |
| Phạm vi chọn tài liệu hỗ trợ | Không thuộc (dự thảo, gửi) | Khóa |
| Người quản lý nội dung | (Yêu cầu và không Là chủ sở hữu) hoặc Khác dự thảo | Khóa |

Chi tiết thêm/xóa:
- Hệ thống cho phép thêm mới Phiếu điều chuyển ở mọi trạng thái [?].
- Hệ thống cho phép xóa Phiếu điều chuyển khi ở trạng thái dự thảo (draft).

Suy ra từ code và view, chưa đối chiếu trên giao diện thật.

## Tự động chạy và thông báo

Mức tin cậy: [?]

### Tự động chạy và thông báo

Không có cấu hình Cron cho nghiệp vụ này.

Không có hành động tự động.

Không có thông báo qua email.

Không có việc cần làm.

Hệ thống ghi vết thay đổi cho các trường sau trên Phiếu điều chuyển:
- Loại vận hành
- Trạng thái
- Người gửi
- Người nhận
- Ngày yêu cầu
- Ngày trả lại
- Người chịu trách nhiệm
- Ngày
- Phiếu mượn

## Liên kết phân hệ khác

Không có phát sinh sang phân hệ khác trong dữ kiện.

## Báo cáo liên quan

Mức tin cậy: [UI]

### Báo cáo liên quan

#### Báo cáo mã QR Phiếu điều chuyển
* Đường dẫn truy cập: Menu Phiếu điều chuyển > Chọn phiếu điều chuyển > Nút In báo cáo mã QR.
* Quyền xem: Chưa xác định [?].
* Tham số lọc: Chưa xác định [?].
* Nguồn dữ liệu: Dữ liệu từ Phiếu điều chuyển.
* Điều kiện chọn dòng: Chưa xác định [?].
* Định dạng: HTML.
* Khổ giấy: Chưa xác định [?].
* Gộp bản ghi: Chưa xác định [?].
* Ngôn ngữ in: Chưa xác định [?].
* Lưu bản in thành tệp đính kèm: Chưa xác định [?].

## Phân quyền

| Nhóm | Xem | Sửa | Tạo | Xóa |
|---|---|---|---|---|
| Storage User | có | có | có | có |
| user | có | có | có | có |

Hệ thống phân quyền dựa trên sự kết hợp giữa quyền truy cập mẫu dữ liệu và quy tắc lọc bản ghi. Người dùng thuộc nhóm Người dùng hệ thống và nhóm Người dùng lưu trữ tài liệu đều có quyền Đọc, Ghi, Tạo và Xóa bản ghi.

Quy tắc lọc bản ghi áp dụng cho mọi người: chỉ thấy dữ liệu thuộc công ty đang chọn. Đối với nhóm Người dùng hệ thống, hệ thống áp dụng quy tắc lọc bản ghi dựa trên người tạo, người gửi hoặc người nhận. Người dùng thuộc nhóm Người dùng lưu trữ tài liệu có quyền xem toàn bộ bản ghi. Người dùng thuộc nhóm Người dùng hệ thống có quyền xem các bản ghi có người theo dõi là chính họ.

Hệ thống hỗ trợ đa công ty vì mẫu dữ liệu có trường Công ty và có quy tắc lọc theo công ty. Các nút và menu được ẩn hoặc hiện dựa trên nhóm người dùng. Hệ thống hỗ trợ các chức năng vượt phân quyền cho các tác vụ cụ thể.

Vai trò Người dùng hệ thống có quyền Đọc, Ghi, Tạo và Xóa bản ghi [?].
Vai trò Người dùng lưu trữ tài liệu có quyền Đọc, Ghi, Tạo và Xóa bản ghi [?].

## Các thành phần liên quan

| Thành phần | Quan hệ | Ghi chú |
|---|---|---|
| Các phiếu mượn | Danh sách dòng con của chứng từ | Phiếu điều chuyển |
| Những lần trả lại | Danh sách dòng con của chứng từ | Phiếu điều chuyển |
| Dòng điều chuyển | Danh sách dòng con của chứng từ | Dòng chuyển tài liệu |
| Lịch sử lưu trữ | Danh sách dòng con của chứng từ | Lịch sử vị trí lưu trữ tài liệu |

## Đánh giá hiện trạng

Chưa có phát hiện nào qua bước xét lại code. [Code]

## Xem thêm

- Hồ sơ kỹ thuật (cho người có quyền đọc code): [_tech/hanh_chinh/document_transfer.md](../../_tech/hanh_chinh/document_transfer.md)
- Tài liệu Odoo 17.0 cho phần chuẩn: https://www.odoo.com/documentation/17.0/
